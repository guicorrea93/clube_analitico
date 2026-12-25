# Campeonato Bermudense (liga unificada de Bermudas) — coleta de dados

Gerado por `python coleta/ber-1/importar.py`. Pacote em `data/coleta/ber-1/pacote/`.

**Edições:** 63, uma por título da liga unificada (Bermuda Football Union, de 1963/64; depois Premier Division), como a lista de campeões da RSSSF (`bermchamp.html`, 62 títulos com o vice), e 2020/21, abandonado sem campeão. Escopo aprovado pelo Guilherme (opção A, 16/12/2026; coleta em 22/12): de cada página só a 1ª divisão; as copas, as divisões de baixo, a liga profissional (ISL League) e as repescagens ficam de fora; as ligas separadas de antes de 1963 (B.F.A., B.F.C., B.F.L.) ficam para depois, como competições próprias.

**Edições sem jogos (22) e com parte dos jogos (13):** 1977/78 a 1994/95 só o campeão e o vice; 1963/64 a 1976/77 e 1997/98 a 1999/00 com parte dos jogos (ou só a tabela).

**Fonte:** RSSSF (`data/coleta/ber-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/ber-1/clubes_ber.py` (PHC Zebras = Pembroke Hamilton Club; Somerset Trojans = Somerset Cricket Club; North Village = Red Devils = Rams...).

**Pontos:** 2 por vitória nas tabelas dos anos 1960 e 1970 e 3 de 1995/96 em diante.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1963/64 | 12 | 16 (16) | 64 | 0 | 0 / 0 | Young Men's Social Club | RSSSF (berm64) |
| 1964/65 | 12 | 1 (1) | 4 | 0 | 0 / 0 | Young Men's Social Club | RSSSF (berm65) |
| 1965/66 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Young Men's Social Club | RSSSF (berm66) |
| 1966/67 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Somerset Trojans | RSSSF (berm67) |
| 1967/68 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Somerset Trojans | lista de campeões da RSSSF (bermchamp.html) |
| 1968/69 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Somerset Trojans | lista de campeões da RSSSF (bermchamp.html) |
| 1969/70 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Somerset Trojans | lista de campeões da RSSSF (bermchamp.html) |
| 1970/71 | 8 | 0 (0) | 0 | 0 | 0 / 0 | PHC Zebras | RSSSF (berm71) |
| 1971/72 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Devonshire Colts | lista de campeões da RSSSF (bermchamp.html) |
| 1972/73 | 10 | 3 (3) | 13 | 0 | 0 / 0 | Devonshire Colts | RSSSF (berm73) |
| 1973/74 | 10 | 0 (0) | 0 | 0 | 0 / 0 | North Village Community Club | RSSSF (berm74) |
| 1974/75 | 10 | 34 (34) | 108 | 0 | 0 / 0 | Hotels International | RSSSF (berm75, tabela parcial) |
| 1975/76 | 0 | 0 (0) | 0 | 0 | 0 / 0 | North Village Community Club | lista de campeões da RSSSF (bermchamp.html) |
| 1976/77 | 10 | 0 (0) | 0 | 0 | 0 / 0 | PHC Zebras | RSSSF (berm77) |
| 1977/78 | 0 | 0 (0) | 0 | 0 | 0 / 0 | North Village Community Club | lista de campeões da RSSSF (bermchamp.html) |
| 1978/79 | 0 | 0 (0) | 0 | 0 | 0 / 0 | North Village Community Club | lista de campeões da RSSSF (bermchamp.html) |
| 1979/80 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Hotels International | lista de campeões da RSSSF (bermchamp.html) |
| 1980/81 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Southampton Rangers | lista de campeões da RSSSF (bermchamp.html) |
| 1981/82 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Somerset Trojans | lista de campeões da RSSSF (bermchamp.html) |
| 1982/83 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Somerset Trojans | lista de campeões da RSSSF (bermchamp.html) |
| 1983/84 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Somerset Trojans | lista de campeões da RSSSF (bermchamp.html) |
| 1984/85 | 0 | 0 (0) | 0 | 0 | 0 / 0 | PHC Zebras | lista de campeões da RSSSF (bermchamp.html) |
| 1985/86 | 0 | 0 (0) | 0 | 0 | 0 / 0 | PHC Zebras | lista de campeões da RSSSF (bermchamp.html) |
| 1986/87 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Somerset Trojans | lista de campeões da RSSSF (bermchamp.html) |
| 1987/88 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Dandy Town Hornets | lista de campeões da RSSSF (bermchamp.html) |
| 1988/89 | 0 | 0 (0) | 0 | 0 | 0 / 0 | PHC Zebras | lista de campeões da RSSSF (bermchamp.html) |
| 1989/90 | 0 | 0 (0) | 0 | 0 | 0 / 0 | PHC Zebras | lista de campeões da RSSSF (bermchamp.html) |
| 1990/91 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Boulevard Blazers | lista de campeões da RSSSF (bermchamp.html) |
| 1991/92 | 0 | 0 (0) | 0 | 0 | 0 / 0 | PHC Zebras | lista de campeões da RSSSF (bermchamp.html) |
| 1992/93 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Somerset Trojans | lista de campeões da RSSSF (bermchamp.html) |
| 1993/94 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Dandy Town Hornets | lista de campeões da RSSSF (bermchamp.html) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Boulevard Blazers | lista de campeões da RSSSF (bermchamp.html) |
| 1995/96 | 10 | 90 (90) | 282 | 0 | 0 / 1 | Vasco da Gama (Bermudas) | RSSSF (berm96) |
| 1996/97 | 10 | 90 (90) | 292 | 0 | 0 / 1 | Devonshire Colts | RSSSF (berm97) |
| 1997/98 | 10 | 44 (44) | 131 | 0 | 0 / 0 | Vasco da Gama (Bermudas) | lista de campeões da RSSSF (bermchamp.html) |
| 1998/99 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Vasco da Gama (Bermudas) | RSSSF (berm99) |
| 1999/00 | 10 | 45 (45) | 148 | 0 | 0 / 0 | PHC Zebras | RSSSF (berm00) |
| 2000/01 | 8 | 57 (56) | 157 | 0 | 0 / 1 | Dandy Town Hornets | RSSSF (berm01) |
| 2001/02 | 8 | 56 (56) | 145 | 0 | 0 / 1 | North Village Community Club | RSSSF (berm02) |
| 2002/03 | 8 | 56 (56) | 185 | 0 | 1 / 0 | North Village Community Club | RSSSF (berm03) |
| 2003/04 | 8 | 57 (56) | 186 | 151 | 1 / 0 | Dandy Town Hornets | RSSSF (berm04) |
| 2004/05 | 8 | 56 (56) | 198 | 6 | 1 / 0 | Devonshire Cougars | RSSSF (berm05) |
| 2005/06 | 8 | 56 (56) | 214 | 0 | 1 / 0 | North Village Community Club | RSSSF (berm06) |
| 2006/07 | 8 | 56 (56) | 216 | 0 | 1 / 0 | Devonshire Cougars | RSSSF (berm07) |
| 2007/08 | 8 | 56 (56) | 186 | 150 | 0 / 1 | PHC Zebras | RSSSF (berm08) |
| 2008/09 | 8 | 56 (56) | 152 | 134 | 1 / 0 | Devonshire Cougars | RSSSF (berm09) |
| 2009/10 | 10 | 90 (90) | 327 | 271 | 1 / 0 | Dandy Town Hornets | RSSSF (berm2010) |
| 2010/11 | 10 | 90 (90) | 318 | 0 | 1 / 0 | North Village Community Club | RSSSF (berm2011) |
| 2011/12 | 10 | 90 (90) | 343 | 296 | 1 / 0 | Dandy Town Hornets | RSSSF (berm2012) |
| 2012/13 | 10 | 90 (90) | 332 | 0 | 1 / 0 | Devonshire Cougars | RSSSF (berm2013) |
| 2013/14 | 10 | 90 (90) | 336 | 0 | 1 / 0 | Dandy Town Hornets | RSSSF (berm2014) |
| 2014/15 | 10 | 91 (90) | 279 | 0 | 1 / 0 | Somerset Trojans | RSSSF (berm2015) |
| 2015/16 | 10 | 90 (90) | 326 | 0 | 1 / 0 | Dandy Town Hornets | RSSSF (berm2016) |
| 2016/17 | 10 | 90 (90) | 283 | 0 | 1 / 0 | Robin Hood FC | RSSSF (berm2017) |
| 2017/18 | 10 | 90 (90) | 401 | 0 | 1 / 0 | PHC Zebras | RSSSF (berm2018) |
| 2018/19 | 10 | 90 (90) | 375 | 0 | 1 / 0 | PHC Zebras | RSSSF (berm2019) |
| 2019/20 | 10 | 90 (90) | 309 | 0 | 1 / 0 | North Village Community Club | RSSSF (berm2020) |
| 2020/21 | 11 | 46 (44) | 134 | 0 | 1 / 0 | None | RSSSF (berm2021) |
| 2021/22 | 11 | 110 (110) | 434 | 0 | 1 / 0 | Dandy Town Hornets | RSSSF (berm2022) |
| 2022/23 | 10 | 90 (90) | 353 | 0 | 1 / 0 | PHC Zebras | RSSSF (berm2023) |
| 2023/24 | 10 | 90 (90) | 339 | 0 | 1 / 0 | PHC Zebras | RSSSF (berm2024) |
| 2024/25 | 10 | 90 (90) | 347 | 0 | 1 / 0 | North Village Community Club | RSSSF (berm2025) |
| 2025/26 | 10 | 91 (90) | 340 | 0 | 1 / 0 | Dandy Town Hornets | RSSSF (berm2026) |

## Conferência e correções, edição a edição

### 1963/64

- a página tem a tabela final e parte dos jogos (a tabela é a classificação)

### 1964/65

- sem ocorrências

### 1965/66

- sem ocorrências

### 1966/67

- sem ocorrências

### 1967/68

- sem ocorrências

### 1968/69

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1969/70

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1970/71

- sem ocorrências

### 1971/72

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1972/73

- sem ocorrências

### 1973/74

- sem ocorrências

### 1974/75

- "YMSC 1-1 1-1 PHC" repete os dois jogos PHC x YMSC da lista do PHC: sai (BER1-009); o YMSC x Devonshire Cougars aparece duas vezes e o YMSC x Devonshire Colts nenhuma (fica, com a observação)
- a classificação com os números que a página dá (jogos e pontos de todos; campanha de YMSC, PHC e BAA e gols de Hotels, Trojans, YMSC, PHC e BAA) (BER1-010)
- corrigido — Young Men's Social Club x PHC Zebras (None): repete os dois jogos PHC x YMSC da lista do PHC (l.34)
- corrigido — PHC Zebras x Young Men's Social Club (None): repete os dois jogos PHC x YMSC da lista do PHC (l.34)

### 1975/76

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1976/77

- sem ocorrências

### 1977/78

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1978/79

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1979/80

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1980/81

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1981/82

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1982/83

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1983/84

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1984/85

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1985/86

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1986/87

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1987/88

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1988/89

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1989/90

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1990/91

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada; vice duvidoso na lista da RSSSF ("Hamilton International (?)") (BER1-020)

### 1991/92

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1992/93

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1993/94

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1994/95

- só o campeão e o vice (lista da RSSSF, bermchamp.html): a RSSSF não tem os jogos desta temporada

### 1995/96

- os jogos vêm como "Southampton-Vasco 1-3" (os nomes ligados por hífen): lidos como jogo; a tabela diverge dos jogos em 4 clubes (placares da página que não fecham com ela)
- tabela publicada x jogos — berm96:14: St. George's Colts tabela [18, 8, 2, 8, 26, 30] jogos [17, 7, 2, 8, 23, 29] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — berm96:14: Dandy Town Hornets tabela [18, 7, 4, 7, 46, 30] jogos [18, 6, 4, 8, 34, 34] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — berm96:14: PHC Zebras tabela [18, 7, 3, 8, 26, 28] jogos [18, 8, 3, 7, 28, 24] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — berm96:14: Devonshire Colts tabela [18, 5, 8, 5, 18, 16] jogos [18, 5, 8, 5, 20, 16] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — berm96:14: Somerset Eagles tabela [18, 1, 0, 17, 13, 85] jogos [19, 2, 0, 17, 16, 78] — sobram 1 jogo(s) do clube na página

### 1996/97

- a Dudley Eve Cup (os 4 primeiros depois de 9 rodadas), na mesma seção da página, fica de fora
- tabela publicada x jogos — berm97:14: PHC Zebras tabela [18, 5, 4, 9, 32, 33] jogos [18, 5, 4, 9, 33, 33] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 1997/98

- a página tem só a tabela da 9ª rodada e a nota do fim: 1 Vasco, 2 Dandy Town Hornets e 3 Boulevard Blazers pela nota; Hotels International e PHC Zebras rebaixados; os outros que jogaram entram no fim, sem posição (BER1-003)
- tabela berm98:14 fora da conferência: tabela depois da 9ª rodada: não é a classificação (a lista dá o campeão e o vice)
- tabela berm98:91 fora da conferência: a mesma tabela da 9ª rodada, repetida no fim da seção: não é a classificação

### 1998/99

- a página tem a tabela e 4 jogos; a grade dos resultados conhecidos ("home/away not sure") fica de fora
- a tabela é parcial (16 e 17 jogos): a ordem final do 8º ao 10º não é conhecida; rebaixados Devonshire Cougars (campeão da First Division de 1999/00, berm00) e Hamilton Parish (abaixo da linha de corte, na First Division de 1999/00); o Somerset Trojans (9º, 7 pontos tirados) fica na 1ª (BER1-002)
- a tabela é parcial (16 e 17 jogos): a ordem final do 8º ao 10º não é conhecida; rebaixados Devonshire Cougars (na 2ª divisão em 1999/00) e Hamilton Parish (BER1-002)

### 1999/00

- Southampton Rangers não rebaixado: ficou na 1ª divisão com a saída do Vasco ("Vasco later pulled out for 2000/01, giving Southampton Rangers a place in the league", berm00; berm01) (BER1-004)
- empate sem placar conhecido — Southampton Rangers St. David's (s/d)

### 2000/01

- jogos sem placar na página ("drw", "bt", "lt"): os empates sem placar ("drw") entram como empate sem placar conhecido (revisão de 24/12, BER1-011); a tabela diverge nos gols
- tabela publicada x jogos — berm01:16: Devonshire Colts tabela [14, 7, 5, 2, 27, 19] jogos [14, 7, 5, 2, 18, 16] — a diferença vem de Devonshire Cougars x Devonshire Colts (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — berm01:16: PHC Zebras tabela [14, 4, 5, 5, 26, 27] jogos [14, 4, 5, 5, 19, 20] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — berm01:16: Devonshire Cougars tabela [14, 4, 5, 5, 16, 19] jogos [14, 4, 5, 5, 13, 18] — a diferença vem de Devonshire Cougars x Devonshire Colts (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — berm01:16: Wolves SC tabela [14, 3, 6, 5, 21, 22] jogos [14, 3, 6, 5, 14, 19] — a diferença vem de Southampton Rangers x Wolves SC (2001-01-14), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — berm01:16: Somerset Trojans tabela [14, 4, 3, 7, 19, 24] jogos [14, 4, 3, 7, 16, 19] — a diferença vem de Devonshire Colts x Somerset Trojans (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — berm01:16: Southampton Rangers tabela [14, 1, 1, 12, 12, 41] jogos [14, 1, 1, 12, 12, 31] — a diferença vem de Devonshire Colts x Southampton Rangers (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- vitória do visitante sem placar conhecido — Devonshire Cougars Devonshire Colts (s/d)
- empate sem placar conhecido — Wolves SC PHC Zebras (s/d)
- vitória do mandante sem placar conhecido — Devonshire Colts Somerset Trojans (s/d)
- abandonado/suspenso, sem valer — Dandy Town Hornets North Village Community Club (2000-12-15): abandoned at 1-1 in halftime due to floodlight
- vitória do mandante sem placar conhecido — Devonshire Colts Southampton Rangers (s/d)
- vitória do visitante sem placar conhecido — Southampton Rangers Wolves SC (2001-01-14)
- empate sem placar conhecido — PHC Zebras Wolves SC (s/d)
- vitória do mandante sem placar conhecido — Devonshire Cougars Southampton Rangers (s/d)
- vitória do visitante sem placar conhecido — Somerset Trojans Devonshire Colts (s/d)
- vitória do visitante sem placar conhecido — Southampton Rangers Somerset Trojans (2001-02-18)
- empate sem placar conhecido — Devonshire Colts PHC Zebras (2001-02-18)
- empate sem placar conhecido — Wolves SC Devonshire Cougars (2001-02-18)

### 2001/02

- placares que não fecham com a tabela (a página marca alguns com "?") e jogos que faltam: a tabela diverge nos gols de 8 clubes
- tabela publicada x jogos — berm02:16: North Village Community Club tabela [14, 9, 0, 5, 27, 18] jogos [14, 9, 0, 5, 21, 12] — a diferença vem de North Village Community Club x Devonshire Colts (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — berm02:16: Dandy Town Hornets tabela [14, 6, 5, 3, 21, 18] jogos [14, 6, 5, 3, 18, 15] — a diferença vem de St. George's Colts x Dandy Town Hornets (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — berm02:16: Devonshire Cougars tabela [14, 6, 4, 4, 31, 20] jogos [14, 6, 4, 4, 25, 14] — a diferença vem de Dandy Town Hornets x Devonshire Cougars (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — berm02:16: Somerset Trojans tabela [14, 6, 4, 4, 22, 14] jogos [14, 6, 4, 4, 20, 14] — a diferença vem de St. George's Colts x Somerset Trojans (2001-12-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — berm02:16: PHC Zebras tabela [14, 6, 3, 5, 25, 21] jogos [14, 6, 3, 5, 21, 20] — a diferença vem de PHC Zebras x North Village Community Club (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — berm02:16: Devonshire Colts tabela [14, 6, 2, 6, 16, 30] jogos [14, 6, 2, 6, 14, 27] — a diferença vem de North Village Community Club x Devonshire Colts (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — berm02:16: Wolves SC tabela [14, 5, 1, 8, 21, 25] jogos [14, 5, 1, 8, 19, 23] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — berm02:16: St. George's Colts tabela [14, 2, 1, 11, 7, 24] jogos [14, 2, 1, 11, 7, 20] — a diferença vem de St. George's Colts x Dandy Town Hornets (s/d), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- vitória do mandante sem placar conhecido — North Village Community Club Devonshire Colts (s/d)
- empate sem placar conhecido — Devonshire Cougars Wolves SC (s/d): inferred
- vitória do mandante sem placar conhecido — PHC Zebras North Village Community Club (s/d)
- vitória do visitante sem placar conhecido — St. George's Colts Dandy Town Hornets (s/d)
- vitória do visitante sem placar conhecido — Dandy Town Hornets Devonshire Cougars (s/d)
- vitória do visitante sem placar conhecido — North Village Community Club Dandy Town Hornets (2001-12-09)
- empate sem placar conhecido — PHC Zebras Devonshire Colts (2001-12-09): inferred
- vitória do visitante sem placar conhecido — St. George's Colts Somerset Trojans (2001-12-09)
- vitória do visitante sem placar conhecido — Devonshire Cougars North Village Community Club (2002-01-06)

### 2002/03

- sem ocorrências

### 2003/04

- abandonado/suspenso, sem valer — Dandy Town Hornets Somerset Eagles (2004-01-11): abandoned at 1-1 in 30'

### 2004/05

- sem ocorrências

### 2005/06

- sem ocorrências

### 2006/07

- o "9.PHC ... Relegated" do fim da página é da Commercial League (3º nível): o PHC Zebras da Premier fica sem a marca (BER1-001, FIM_REBAIXADOS do ler_rsssf.py)

### 2007/08

- PHC Zebras x North Village: a tabela dá uma vitória a mais ao PHC e um empate a mais ao North Village do que os jogos da página; os pontos publicados (30 e 29) são os dos jogos: na classificação, V-E-D dos jogos (PHC 9-3-2, North Village 8-5-1), sem ajuste de pontos (BER1-008)
- tabela publicada x jogos — berm08:16: PHC Zebras tabela [14, 10, 2, 2, 30, 12] jogos [14, 9, 3, 2, 30, 12] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — berm08:16: North Village Community Club tabela [14, 7, 6, 1, 35, 18] jogos [14, 8, 5, 1, 35, 18] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2008/09

- sem ocorrências

### 2009/10

- sem ocorrências

### 2010/11

- a página tem os 90 jogos (os 9 do St. David's em casa, "Saint David's", entram desde a revisão de 24/12; BER1-005)

### 2011/12

- decidido fora de campo — Boulevard Blazers Devonshire Cougars (2012-01-29): awarded 0-3; originally 1-3
- decidido fora de campo — Somerset Trojans Boulevard Blazers (2012-02-05): awarded 3-0, Blazers dns

### 2012/13

- sem ocorrências

### 2013/14

- sem ocorrências

### 2014/15

- abandonado/suspenso, sem valer — Flanagan's Onions Somerset Trojans (2014-10-11): abandoned at 0-0 at half-time due to unplayable pitch

### 2015/16

- sem ocorrências

### 2016/17

- sem ocorrências

### 2017/18

- sem ocorrências

### 2018/19

- decidido fora de campo — PHC Zebras Paget Lions (2019-04-07): awarded 3-0, Paget dns

### 2019/20

- decidido fora de campo — Southampton Rangers X'roads Warriors (2019-09-22): awarded 0-3; originally 5-0, Rangers fielded ineligible player (Kieshon Wilson)
- decidido fora de campo — Somerset Trojans Southampton Rangers (2020-03-01): awarded 3-0; abandoned at 0-1 in 67' due to fighting among Southampton Rangers players
- decidido fora de campo — Boulevard Blazers Somerset Trojans (s/d): awarded 0-0 on May 27
- decidido fora de campo — Dandy Town Hornets Southampton Rangers (s/d): awarded 0-0 on May 27
- decidido fora de campo — Devonshire Cougars X'roads Warriors (s/d): awarded 0-0 on May 27
- decidido fora de campo — PHC Zebras North Village Community Club (s/d): awarded 0-0 on May 27
- decidido fora de campo — Somerset Eagles Robin Hood FC (s/d): awarded 0-0 on May 27

### 2020/21

- campeonato abandonado (pandemia de covid-19), sem campeão; a classificação é a tabela da parada ("Table at abandonment", conferida com os jogos; BER1-021)
- abandonado/suspenso, sem valer — North Village Community Club Somerset Eagles (2020-11-22): abandoned at 2-1 in 74' due to unplayable pitch
- abandonado/suspenso, sem valer — Dandy Town Hornets St. George's Colts (2020-11-22): abandoned at 0-0 in 83' due to unplayable pitch

### 2021/22

- decidido fora de campo — X'roads Warriors Devonshire Cougars (2021-12-19): awarded 0-3, X'roads forfeited

### 2022/23

- decidido fora de campo — Boulevard Blazers Robin Hood FC (2022-11-10): awarded 3-0, Robin Hood forfeited
- decidido fora de campo — Robin Hood FC Somerset Trojans (2022-11-06): awarded 0-3, Robin Hood forfeited

### 2023/24

- sem ocorrências

### 2024/25

- sem ocorrências

### 2025/26

- abandonado/suspenso, sem valer — Boulevard Blazers X'roads Warriors (2026-01-31): abandoned at 0-1 at half-time due to bad weather

