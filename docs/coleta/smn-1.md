# Campeonato de Saint-Martin (liga do lado francês de São Martinho) — coleta de dados

Gerado por `python coleta/smn-1/importar.py`. Pacote em `data/coleta/smn-1/pacote/`.

**Edições:** 54, uma por título da liga de Saint-Martin, como a lista de campeões da RSSSF (`stmartinchamp.html`, seção "Saint-Martin": 52 títulos de 1970/71 a 2024/25, sem o vice), mais 1970 (campeão desconhecido, "not known", com as tabelas dos dois grupos) e 2018/19 (interrompida; o Junior Stars é o campeão declarado pela D-225, de 24/12/2026, sem vice). Escopo aprovado pelo Guilherme em 23/12/2026 (opção A): 2017/18 (furacões Irma e Maria) e 2019/20 não foram disputadas; depois de 2021/22 a temporada passa a ser por ano ("2023", de janeiro a abril; o ogol a chama de 2022/23); em 1999/00 o título saiu de um quadrangular final, em 2014/15 e 2020/21 de semifinais e final e em 2015/16 do "SMFA Playoff", todos depois da fase regular. Ficam de fora a liga de Saint-Barthélemy (a outra ilha da coletividade, com campeonato próprio), a Division d'Excellence (2011/12 a 2013/14, com clubes de Sint Maarten e Saint-Barthélemy), a Ligue du Nord de 2008/09 (só o registro dos clubes), as copas (Coupe de Saint-Martin, Coupe de Noël, Coupe des Îles du Nord/CCISM, Trophée des Clubs Champions), a Rencontre des Champions 2023 e a 2ª divisão.

**Edições sem jogos (40) e com parte dos jogos (9):** 1970/71 a 1998/99, 2001/02, 2003/04 a 2007/08, 2021/22 e 2023/24 só o campeão; 1970 só as tabelas dos grupos (sem números quase); 2000/01 e 2024/25 só a tabela final; 1999/00 (o quadrangular final), 2002/03, 2008/09 a 2012/13, 2014/15 e 2023 com parte dos jogos. Completos: 2013/14, 2015/16, 2016/17 e a fase regular de 2020/21; 2018/19, interrompida, com os 5 jogos conhecidos.

**Fonte:** RSSSF (`data/coleta/smn-1/rsssf/`: as páginas `tabless/stmartinAA.html` até 2008/09 e, de 2009/10 em diante, a seção de Saint-Martin das páginas das Antilhas Francesas `tablesf/frantAAAA.html`, que também servem à glp-1 e à mtq-1). A ESPN não cobre a liga; o ogol fica só para os escudos.

**Clubes:** nomes e identidades no começo de `coleta/smn-1/clubes_smn.py` (Orléans Attackers = Attackers = Attackers SM; Saint-Louis Stars = St.-Louis = Saint-Louis ACSM; Junior Stars = Junior; FC Marigot A e B em 2016/17...). O A.R.C. (Antillian Racing Club) e o Shell, do grupo B de 1970, são do lado holandês da ilha e ficam com o país SXM (Sint Maarten).

**Pontos:** 3 por vitória, 2 pelo empate e 1 pela derrota em 1999/00 e 2000/01 ("3-2-1 point system"); 4, 2 e 1 de 2008/09 em diante ("the point system in Saint-Martin is 4/win, 2/draw, 1/loss"); o W.O. não dá o ponto da derrota. Sem a pontuação conhecida nas edições só com o campeão até 2007/08.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1970 | 10 | 0 (0) | 0 | 0 | 0 / 0 | None | RSSSF (stmartin70: as tabelas dos dois grupos de 17/06/1970 ("Tables (Jun 17, 1970)"), lado a lado) |
| 1970/71 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1971/72 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1972/73 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1973/74 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1974/75 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1975/76 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1976/77 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1977/78 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1978/79 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1979/80 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1980/81 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1981/82 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1982/83 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1983/84 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1984/85 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1985/86 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1986/87 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1987/88 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1988/89 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1989/90 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1991/92 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1992/93 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1993/94 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1995/96 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1996/97 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Saint-Louis Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 1997/98 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jah Rebels | lista de campeões da RSSSF (stmartinchamp.html) |
| 1998/99 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Jah Rebels | lista de campeões da RSSSF (stmartinchamp.html) |
| 1999/00 | 6 | 6 (6) | 16 | 0 | 0 / 0 | Junior Stars | RSSSF (stmartin00) |
| 2000/01 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Club (Saint-Martin) | RSSSF (stmartin01) |
| 2001/02 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Orléans Attackers | lista de campeões da RSSSF (stmartinchamp.html) |
| 2002/03 | 10 | 1 (1) | 0 | 0 | 0 / 0 | Junior Stars | RSSSF (stmartin03: parte da tabela final ("Final Table": 1º, 2º e 8º)) |
| 2003/04 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Juventus de Saint-Martin | lista de campeões da RSSSF (stmartinchamp.html) |
| 2004/05 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Orléans Attackers | lista de campeões da RSSSF (stmartinchamp.html) |
| 2005/06 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Orléans Attackers | lista de campeões da RSSSF (stmartinchamp.html) |
| 2006/07 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Orléans Attackers | lista de campeões da RSSSF (stmartinchamp.html) |
| 2007/08 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Orléans Attackers | lista de campeões da RSSSF (stmartinchamp.html) |
| 2008/09 | 10 | 10 (10) | 38 | 0 | 0 / 0 | Saint-Louis Stars | RSSSF (stmartin09) |
| 2009/10 | 6 | 9 (9) | 22 | 0 | 0 / 0 | Orléans Attackers | RSSSF (frant2010, tabela parcial) |
| 2010/11 | 7 | 36 (36) | 101 | 0 | 0 / 0 | Junior Stars | RSSSF (frant2011: o topo da tabela final ("Top Final Table", sem números)) |
| 2011/12 | 7 | 34 (34) | 97 | 0 | 0 / 0 | FC Concordia | RSSSF (frant2012: o topo da tabela final ("Top Final Table") e a tabela dos outros pelos jogos conhecidos, sem os gols) |
| 2012/13 | 8 | 10 (10) | 35 | 0 | 0 / 0 | Orléans Attackers | RSSSF (frant2013) |
| 2013/14 | 7 | 63 (63) | 234 | 0 | 1 / 0 | Junior Stars | RSSSF (frant2014) |
| 2014/15 | 6 | 24 (24) | 89 | 0 | 0 / 0 | Orléans Attackers | RSSSF (frant2015) |
| 2015/16 | 6 | 37 (37) | 130 | 0 | 2 / 0 | FC Concordia | RSSSF (frant2016 + jogos da fase final) |
| 2016/17 | 7 | 42 (42) | 250 | 0 | 1 / 0 | FC Marigot | RSSSF (frant2017) |
| 2018/19 | 7 | 5 (5) | 21 | 0 | 0 / 1 | Junior Stars | RSSSF (frant2019) |
| 2020/21 | 6 | 32 (32) | 110 | 0 | 1 / 0 | Junior Stars | RSSSF (frant2021 + jogos da fase final) |
| 2021/22 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 2023 | 6 | 1 (1) | 7 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 2023/24 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | lista de campeões da RSSSF (stmartinchamp.html) |
| 2024/25 | 4 | 0 (0) | 0 | 0 | 0 / 0 | Junior Stars | RSSSF (frant2025) |

## Conferência e correções, edição a edição

### 1970

- a página: 2 grupos de 5 clubes, os 2 primeiros de cada um às semifinais; o grupo B tinha 2 clubes do lado holandês da ilha (Sint Maarten), o A.R.C. (Antillian Racing Club) e o Shell, que ficam com o país SXM; os grupos iam até 14/07 e o campeão não é conhecido ("eventual champions not known, A.R.C. presumably reached at least the semifinals")
- a classificação são os dois grupos lado a lado (1º do A, 1º do B, 2º do A...), sem números: só o A.R.C. (12) e o Shell (8) têm os pontos; o Juniors desistiu (presumido o Junior Stars, campeão de 1970/71) e o Concordia é presumido o FC Concordia (a página não diz)
- a página da RSSSF tem só as tabelas dos dois grupos de 17/06/1970, sem os jogos (o grupo A sem os números, o B só com os pontos dos dois primeiros)

### 1970/71

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1971/72

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1972/73

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1973/74

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1974/75

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1975/76

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1976/77

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1977/78

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1978/79

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1979/80

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1980/81

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1981/82

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1982/83

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1983/84

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1984/85

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1985/86

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1986/87

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1987/88

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1988/89

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1989/90

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1990/91

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1991/92

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1992/93

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1993/94

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1994/95

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1995/96

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1996/97

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1997/98

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1998/99

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 1999/00

- "3-2-1 point system" (a página): 3 pontos por vitória, 2 pelo empate e 1 pela derrota; o W.O. dá a derrota por 0-3 sem o ponto ("forfeiting teams receive a 0-3 loss without points"): daí o -1 do Jah Rebels e o -2 do Orléans Attackers no quadrangular
- o título saiu do quadrangular final ("Championship Playoff"), em turno único: a página dá os jogos numa tabela de confrontos simétrica (cada jogo aparece dos dois lados), sem o mando; Sporting Club x Orléans Attackers (3-0) foi W.O., e no Jah Rebels x Orléans Attackers os dois perderam por W.O. (entra como não disputado)
- a classificação é a tabela do quadrangular e, depois, os 2 clubes que ficaram na 1ª fase (United Stars e Saint-Louis Stars), com a tabela da 1ª fase; a linha do United Stars dá 17 pontos para 1 vitória, 5 empates e 3 derrotas (16 pela conta), daí o ajuste de +1
- a página não tem os jogos da 1ª fase; as copas (Coupe de Saint-Martin, Coupe du 11 Novembre, Coupe de Noël, Coupe du 14 Juillet) ficam de fora
- decidido fora de campo — Sporting Club (Saint-Martin) Orléans Attackers (s/d): mando não conhecido (tabela de confrontos simétrica)

### 2000/01

- "3-2-1 point system", com pontos de bônus entre colchetes (Sporting Club e Saint-Louis Stars 4, United Stars 3): é o ajuste da classificação; o Orléans Attackers tem 2 pontos a menos que a conta (23 para 5-2-6), e a página não diz por quê
- o campeão vem com dúvida na página ("Champions (?)"); a lista dá o Sporting Club
- Junior Stars e Jah Rebels desistiram depois do 1º turno (os jogos do 2º turno contra eles entraram como W.O. de 3-0, "entered as 3:0 forfeits"): ficam no fim da classificação, com a campanha do 1º turno, que a página diz que não fecha ("table does not add up"; 16 pontos para 3 vitórias, 2 empates e 2 derrotas, 15 pela conta)
- a Coupe de Saint-Martin, a Coupe de France e o torneio de clubes de Saint-Martin e Sint Maarten ("Club Tournament Saint-Martin/Sint Maarten") ficam de fora
- a página da RSSSF tem só a tabela final, sem os jogos

### 2001/02

- a lista dá "Attackers": é o Orléans Attackers (clubes_smn.py)
- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 2002/03

- a página: o último jogo (18ª rodada, 06/04/2003: o Junior Stars venceu o FC Marigot, sem placar) e parte da tabela final (1º Junior Stars, 2º Attackers, 8º FC Marigot); 10 participantes
- vitória do mandante sem placar conhecido — Junior Stars FC Marigot (2003-04-06)

### 2003/04

- só o campeão (lista da RSSSF, stmartinchamp.html): a RSSSF não tem página desta temporada

### 2004/05

- participantes (10, a página): United Stars, FC Concordia, Jah Rebels, Junior Stars, Juventus, FC Marigot, Orleans Attackers, ASC St-Louis Stars, Sporting Club e Tigers; a classificação tem só o campeão
- a Coupe des Îles du Nord (com clubes de Saint-Barthélemy) e a liga de Saint-Barthélemy ficam de fora
- só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada traz só os 10 participantes e o campeão

### 2005/06

- participantes (10, a página, com a cidade): FC Concordia (Concordia), Jah Rebels, Junior Stars, Juventus de Saint-Martin, FC Marigot, Sporting Club e Tigers (Marigot), Orléans Attackers (Orléans), St-Louis Stars (St-Louis) e United Star (Grand-Case); a classificação tem só o campeão
- campeão: a lista dá o Orleans Attackers, com a nota "other sources: Junior Stars", e a página "Champions: Attackers (other sources: Junior Stars)"; a CONCACAF ("Signals") deu o FC Beach-Hôtel, de Saint-Barthélemy, o que a RSSSF acha errado: fica o da lista
- só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada traz só os 10 participantes, com a cidade, e o campeão

### 2006/07

- só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada dá só o campeão de Saint-Martin ("Champions: Orleans Attackers FC") e a liga de Saint-Barthélemy

### 2007/08

- só o campeão (lista da RSSSF, stmartinchamp.html): a página da temporada traz só a liga e as copas de Saint-Barthélemy

### 2008/09

- a página ("Championnat de Saint-Martin 2009") tem só as rodadas 8 e 9 e a tabela final com interrogação ("Final (?) Table"), com 9 jogos por clube (turno único de 10 clubes): a classificação é essa tabela
- 4 pontos por vitória, 2 pelo empate e 1 pela derrota (a tabela fecha assim); o Mixte Stars tem 1 ponto a menos ("[-1]")
- a Ligue du Nord (o registro dos 17 clubes de Saint-Martin e Saint-Barthélemy), a liga e as copas de Saint-Barthélemy ficam de fora
- decidido fora de campo — FC Flamingo Mixte Stars (s/d): awarded 3-0

### 2009/10

- a página tem as rodadas 1, 2 e 6 e duas tabelas: a da 2ª rodada ("table suggest 3-2-1 point system") e a da 6ª, só com os jogos e os pontos ("table suggest 4-2-1 point system"): a classificação é a da 6ª rodada, sem vice (o 2º depois de 6 rodadas não é o vice); o campeão vem declarado ("Champions: Attackers")
- a Coupe de Saint-Martin, a Coupe de Noël e a liga de Saint-Barthélemy ficam de fora
- decidido fora de campo — Saint-Louis Stars FC Marigot (s/d): awarded 0-3, forfeit
- decidido fora de campo — FC Concordia Saint-Louis Stars (s/d): awarded 3-0, forfeit

### 2010/11

- a classificação é o topo da tabela final ("Top Final Table": Junior Stars, Juventus de Saint-Martin, FC Marigot, sem números) e, depois, os outros na ordem da tabela dos jogos conhecidos ("based on known results", sem os gols de parte dos jogos); as rodadas 12 a 14 estão quase todas sem placar
- parte dos jogos vem só com o vencedor ("bt"/"lt"; a diferença de gols que alguns trazem, "by 3 goals", não entra) e um foi W.O. ("Attackers w/o St-Louis Stars"); Attackers x FC Marigot ("drw") entra como empate sem placar conhecido
- "Note that the point system in Saint-Martin and Saint-Barthélemy is 4/win, 2/draw, 1/loss" (a página); 5 datas em dúvida ("[Jan 29,30]", "[Mar 25?]", "[Mar ?]", "[May ?]", "[May 26?]") ficam sem data
- artilheiros: a página dá John Addi "Cham" e Ryan Steward (Junior Stars), 14 gols ("Topscorers"); ficam fora do pacote, por serem de uma fonte só (D-75; a Wikipédia en não tem 2010-11: revisão de 24/12)
- a Coupe de Noël e a Coupe CCISM ficam de fora
- corrigido — Orléans Attackers x Saint-Louis Stars (None): "Attackers w/o St-Louis Stars": W.O. a favor do Attackers (o Saint-Louis Stars perdeu todos os jogos menos um empate)
- vitória do mandante sem placar conhecido — FC Marigot FC Concordia (s/d)
- vitória do mandante sem placar conhecido — Junior Stars FC Concordia (2011-03-18)
- vitória do visitante sem placar conhecido — Saint-Louis Stars Orléans Attackers (2011-03-18)
- vitória do visitante sem placar conhecido — FC Marigot Juventus de Saint-Martin (2011-03-18)
- vitória do visitante sem placar conhecido — Saint-Louis Stars FC Concordia (2011-04-08)
- vitória do mandante sem placar conhecido — Juventus de Saint-Martin United Stars (2011-04-09)
- empate sem placar conhecido — Orléans Attackers FC Marigot (2011-04-10)
- vitória do visitante sem placar conhecido — Saint-Louis Stars FC Marigot (2011-04-29)
- vitória do visitante sem placar conhecido — Juventus de Saint-Martin FC Marigot (2011-04-26)
- vitória do visitante sem placar conhecido — FC Concordia Junior Stars (2011-04-27)
- W.O./pontos para o mandante — Orléans Attackers Saint-Louis Stars (s/d)

### 2011/12

- a classificação é o topo final ("Top Final Table": FC Concordia 42 pontos e Attackers 39, os dois com 12 jogos) e os outros pela tabela dos jogos conhecidos ("Table with other know results", 6 ou 7 jogos), sem os gols; o FC Marigot perdeu 1 ponto ("FC Marigot 1 point deducted")
- Attackers 3-0 FC Concordia e FC Concordia 3-5 Attackers vêm com "[annulled?]" e ficam anulados: o FC Concordia terminou sem derrota (9 vitórias e 3 empates), como a tabela final mostra
- FC Marigot x FC Concordia ("awarded 0-4 (inferred)") e Junior Stars x United Stars ("awarded 4-0") foram decididos fora de campo; parte dos jogos vem só com o vencedor ("bt"/"lt"), e o empate sem placar ("drw") entra como empate sem placar conhecido; não há as rodadas 12 e 13
- os dois primeiros foram à Division d'Excellence 2012/13 (com clubes de Sint Maarten e Saint-Barthélemy), que fica de fora, como o Trophée des Clubs Champions, a Coupe de Saint-Martin, a Coupe CCISM e a Coupe des Îles du Nord
- decidido fora de campo — FC Marigot FC Concordia (2011-11-18): awarded 0-4 (inferred)
- decidido fora de campo — Junior Stars United Stars (s/d): awarded 4-0
- anulado — Orléans Attackers 3-0 FC Concordia (s/d): annulled?
- vitória do mandante sem placar conhecido — Orléans Attackers FC Marigot (s/d)
- vitória do visitante sem placar conhecido — United Stars Juventus de Saint-Martin (s/d)
- empate sem placar conhecido — Saint-Louis Stars Juventus de Saint-Martin (2012-01-13)
- anulado — FC Concordia 3-5 Orléans Attackers (2012-04-01): annulled?

### 2012/13

- a página tem só as 3 primeiras rodadas (10 jogos com placar; Saint-Louis Stars x Flamingo e Juventus x Flamingo sem placar) e a tabela delas; o resto do calendário (rodadas 4 a 14) vem sem placar e o campeão vem declarado ("Champions: Attackers"): a classificação é a tabela das 3 rodadas, sem vice
- Juventus de Saint-Martin 1-3 Attackers: o placar é o deduzido pela RSSSF ("inferred; reported 3-1")
- a Division d'Excellence 2012/13, a Coupe de Saint-Martin e a Coupe des Îles du Nord ficam de fora

### 2013/14

- a tabela final fecha com os 63 jogos (turno triplo de 7 clubes, 18 jogos cada); 8 jogos foram decididos fora de campo (W.O.), um deles a vitória dada sem gols ao Saint-Louis Stars ("awarded 0-0 win")
- os jogos remarcados para o fim de junho de 2014 ficam com a data da página; 7 jogos ficam sem data ("[Dec 7?]", "[date?]", "[dates?; originally fixtured Jan 24-26]", "[date?; originally fixtured for Mar 22]", "[date?; originally fixtured for Apr 5]")
- Saint-Louis Stars 3-4 FC Marigot: o placar é o deduzido pela RSSSF ("inferred, reported 2-4")
- a Division d'Excellence 2013/14 (provavelmente cancelada, sem resultado) e a Coupe de l'Alliance des Îles du Nord ficam de fora
- corrigido — Saint-Louis Stars x United Stars (None): vitória dada ao Saint-Louis Stars sem gols ("awarded 0-0 win to St.-Louis, United Stars forfeited"; o leitor não achava o lado no "St."), como a tabela conta
- W.O./pontos para o mandante — Saint-Louis Stars United Stars (s/d): awarded win to St.-Louis; United Stars forfeited
- decidido fora de campo — Juventus de Saint-Martin Junior Stars (2014-06-29): awarded 3-0, Junior Stars forfeited
- decidido fora de campo — United Stars FC Marigot (s/d): awarded 0-3, United Stars forfeited
- decidido fora de campo — Orléans Attackers Junior Stars (2014-02-01): awarded 0-3, Attackers forfeited
- decidido fora de campo — United Stars FC Concordia (s/d): possibly awarded 0-3
- decidido fora de campo — Saint-Louis Stars United Stars (2014-05-10): awarded 3-0, United Stars forfeited
- decidido fora de campo — United Stars Juventus de Saint-Martin (2014-06-07): awarded 0-3, United Stars forfeited
- decidido fora de campo — FC Marigot Orléans Attackers (2014-06-29): awarded 0-3, Marigot forfeited

### 2014/15

- a página tem parte da fase regular (as rodadas 5 e 6 "not known, possibly postponed", sem a 11ª, e as 13 e 14 sem placar) e a tabela da 4ª rodada; o título saiu dos playoffs (semifinais e final: Attackers 3-1 St.-Louis Stars): a classificação vai pela fase alcançada (campeão, vice, semifinalistas) e, dentro dela, pela tabela da 4ª rodada
- as semifinais vêm só com o vencedor ("lt"); 2 jogos com a data em dúvida ("[Apr ?]", "[May 11?]") ficam sem data
- a Coupe de Saint-Martin e a Cup Tournament 2015 ficam de fora
- decidido fora de campo — Junior Stars FC Concordia (2015-03-28): awarded 3-0
- decidido fora de campo — FC Marigot Saint-Louis Stars (2015-04-25): St.-Louis forfeited; awarded 3-0
- vitória do visitante sem placar conhecido — FC Marigot Saint-Louis Stars (2015-06-06)
- vitória do visitante sem placar conhecido — Junior Stars Orléans Attackers (2015-06-07)

### 2015/16

- o título saiu do "SMFA Playoff" (grupos, semifinais, disputa do 3º lugar e final: FC Concordia 3-1 FC Marigot) depois da fase regular, que o FC Marigot venceu: a lista dá o FC Concordia
- o grupo 2 do playoff não tem resultados ("Junior Stars and Saint-Louis Stars qualified for semifinals"); FC Marigot x Junior Stars (semifinal) vem só com o vencedor e a disputa do 3º lugar foi W.O. ("Saint-Louis forfeited")
- a fase regular fecha com a tabela final; o Orléans Attackers, com 5 W.O., tem 6 pontos a menos que a conta e o Saint-Louis Stars, com 1, tem 1 a menos ("[-6]", "[-1]")
- FC Concordia x Orléans Attackers aparece duas vezes em 19/03/2016, na 5ª rodada (3-0) e na 10ª (W.O. de 3-0), as duas com o Concordia em casa: as duas contam na tabela e ficam como a página dá, com a observação "a página lista o jogo em duas rodadas" (provavelmente a página repete o jogo da 10ª rodada na 5ª, mas não há outra fonte; SMN1-003)
- "Jun 23" na 3ª rodada é erro de digitação por 23/01 (corrigido)
- corrigido — FC Concordia x Orléans Attackers (2016-03-19): o jogo aparece também na 10ª rodada (SMN1-003): fica, com a observação
- corrigido — FC Concordia x Orléans Attackers (2016-03-19): o jogo aparece também na 5ª rodada (SMN1-003): fica, com a observação
- corrigido — Junior Stars x Saint-Louis Stars (2016-05-22): "w/o" na disputa do 3º lugar: W.O. a favor do Junior Stars ("Saint-Louis forfeited")
- decidido fora de campo — Orléans Attackers FC Marigot (2016-01-10): awarded 0-3, Attackers forfeited
- decidido fora de campo — United Stars Orléans Attackers (2016-01-17): awarded 3-0, Attackers forfeited
- decidido fora de campo — Orléans Attackers Junior Stars (2016-04-10): awarded 0-3, Attackers forfeited
- decidido fora de campo — Saint-Louis Stars Orléans Attackers (2016-03-12): awarded 3-0, Attackers forfeited
- decidido fora de campo — Junior Stars Saint-Louis Stars (2016-03-18): awarded 3-0, Saint-Louis forfeited
- decidido fora de campo — FC Concordia Orléans Attackers (2016-03-19): awarded 3-0, Attackers forfeited
- vitória do mandante sem placar conhecido — FC Marigot Junior Stars (s/d)
- W.O./pontos para o mandante — Junior Stars Saint-Louis Stars (2016-05-22): Saint-Louis forfeited

### 2016/17

- a tabela final fecha com os 42 jogos (turno duplo de 7 clubes); o FC Marigot teve dois times, o A (o campeão, que fica como FC Marigot) e o B (FC Marigot B, à parte)
- Saint-Louis Stars e Junior Stars empatam com 32 pontos: o Saint-Louis fica em 2º pelo confronto direto, que a página dá entre colchetes
- a tabela da metade ("Halfway Table") fica fora da conferência
- decidido fora de campo — Junior Stars FC Flamingo (2017-03-18): awarded 3-0; Flamingo forfeited
- decidido fora de campo — FC Concordia FC Flamingo (2017-03-22): awarded 3-0; Flamingo forfeited

### 2018/19

- campeonato interrompido (a lista: "abandoned"); o Junior Stars é o campeão declarado (D-225, opção A; SMN1-001): o Le Pélican de 03/12/2019 ("Les équipes engagées Saint-Martin : Junior Stars (Champion 2018/2019)") e a Wikipédia en (Saint-Martin Senior League) dão o título a ele, e a página diz "according to some sources Junior were declared champions"; sem vice; a página tem só 5 jogos de janeiro e fevereiro de 2019 e uma tabela
- a tabela não traz o FC Flamingo (6-0 no United Stars em 27/01), que entra na classificação pela soma do jogo; a linha do United Stars (2 jogos, 1-9 nos gols) não fecha com os jogos (1-3 e 0-2 dão 1-5; com o 0-6 seriam 3 jogos e 1-11): a divergência é da página
- "Junior" é o Junior Stars ("formerly Junior Stars")
- campeonato interrompido; campeão declarado (Le Pélican, 03/12/2019: "Junior Stars (Champion 2018/2019)"; a página da RSSSF: "according to some sources Junior were declared champions"; a lista da RSSSF: "abandoned")
- tabela publicada x jogos — frant2019:1165: United Stars tabela [2, 0, 0, 2, 1, 9] jogos [2, 0, 0, 2, 1, 5] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- corrigido — FC Concordia x FC Marigot (2019-02-02): "[forfeit Marigot]": W.O. do FC Marigot, com o placar dado de 3-0 (a tabela conta os gols)
- decidido fora de campo — FC Concordia 3-0 FC Marigot (2019-02-02): forfeit Marigot

### 2020/21

- o título saiu das semifinais e da final depois da fase regular; a página tem só uma semifinal (FC Concordia 0-2 Junior Stars; Phoenicks x Attackers não está) e a final só com o vencedor ("Junior Stars bt Phoenicks")
- a fase regular fecha com a tabela final (30 jogos); Flamingo x Attackers (1-1) teve a vitória dada ao Flamingo, com os gols mantidos ("awarded win to Flamingo; originally 1-1; goals stood"); o Flamingo perdeu 7 jogos por W.O. e tem 7 pontos a menos
- corrigido — Junior Stars x Saint-Louis Stars (2021-05-09): "possibly annulled": a tabela final conta o jogo (Junior Stars 4-2 Saint-Louis Stars), e ele fica valendo
- W.O./pontos para o mandante — FC Flamingo 1-1 Orléans Attackers (2021-02-07): awarded win to Flamingo; originally 1-1; goals stood
- decidido fora de campo — FC Concordia FC Flamingo (2021-03-11): awarded 3-0; Flamingo forfeited
- decidido fora de campo — FC Flamingo Phoenicks (2021-03-20): awarded 0-3; Flamingo forfeited
- decidido fora de campo — FC Flamingo Orléans Attackers (2021-04-03): awarded 0-3; Flamingo forfeited
- decidido fora de campo — FC Concordia FC Flamingo (2021-04-18): awarded 3-0; Flamingo forfeited
- decidido fora de campo — Phoenicks FC Flamingo (2021-05-01): awarded 3-0; Flamingo forfeited
- decidido fora de campo — FC Flamingo Saint-Louis Stars (2021-05-15): awarded 0-3; Flamingo forfeited
- decidido fora de campo — FC Flamingo Junior Stars (2021-05-30): awarded 0-3; Flamingo forfeited
- vitória do mandante sem placar conhecido — Junior Stars Phoenicks (s/d)

### 2021/22

- só o campeão (lista da RSSSF, stmartinchamp.html): a página das Antilhas Francesas de 2021/22 (frant2022) não tem a seção de Saint-Martin

### 2023

- a temporada de janeiro a abril de 2023 (o ogol a chama de 2022/23): a página tem só o calendário das rodadas 1 e 10 e 1 placar (Junior Stars 5-2 Orléans Attackers, 30/04); participantes (6): Elite U-20, United Stars, Orléans Attackers, St.-Louis Stars, Phoenicks e Junior Stars
- a classificação tem só o campeão ("Champions: Junior Stars"); a Rencontre des Champions (Junior Stars 7-0 FC Arawak, de Saint-Barthélemy) fica de fora

### 2023/24

- só o campeão (lista da RSSSF, stmartinchamp.html): a página das Antilhas Francesas de 2023/24 (frant2024) não tem a seção de Saint-Martin

### 2024/25

- a página chama de "2025" a temporada; tabela final com 4 clubes; Junior Stars e Orléans Attackers com 1 ponto a menos ("[-1]")
- "Saint-Louis ACSM" é o Saint-Louis Stars
- a página da RSSSF tem só a tabela final, sem os jogos

