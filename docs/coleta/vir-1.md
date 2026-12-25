# Campeonato Virginense Americano (título nacional das Ilhas Virgens Americanas) — coleta de dados

Gerado por `python coleta/vir-1/importar.py`. Pacote em `data/coleta/vir-1/pacote/`.

**Edições:** 19, uma por título nacional, como a seção "Overall championship" da lista de campeões da RSSSF (`usamaagdchamp.html`, 18 títulos de 1997/98 a 2025, com o vice), e 2019/20, abandonada pela covid-19, sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): só a fase nacional. Até 2016/17, em 2022/23, 2024 e 2025 é o quadrangular final entre os 2 primeiros da liga de Saint Croix e os 2 de Saint Thomas/Saint John ("Association Club Championship", "Association's Cup", "Federation Cup", "USVI Championship"; "Premier League Championship" em 2024 e 2025, com o mesmo formato); 2018/19 e 2019/20 a Premier League de verdade, com clubes das duas ilhas. Ficam de fora as ligas de Saint Croix e de Saint Thomas, os anos sem disputa (2000/01, 2002/03, 2003/04, 2009/10, 2010/11, 2017/18, 2020/21 e 2021/22), os dois torneios que a lista diz não serem oficiais (UWS Upsetters em 2000/01 e Waitikubuli em 2002/03) e as copas.

**Edições sem jogos (1) e com parte dos jogos (0):** 1997/98 só com o campeão e o vice da lista.

**Fonte:** RSSSF (`data/coleta/vir-1/rsssf/`). A ESPN e o ogol não cobrem a liga.

**Clubes:** nomes e identidades no começo de `coleta/vir-1/clubes_vir.py` (United We Stand = UWS Upsetters; Helenites = Hellenites; Unique = Unique and Tropical = Unique Tropical; Laraza = LRVI; Positive Vibes Victory separado do Positive Vibes e do Haitian Victory...).

**Pontos:** 3 por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1997/98 | 0 | 0 (0) | 0 | 0 | 0 / 0 | MI Roc Masters | lista de campeões da RSSSF (usamaagdchamp.html) |
| 1999/00 | 4 | 3 (3) | 11 | 6 | 0 / 0 | United We Stand | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2001/02 | 4 | 3 (3) | 3 | 1 | 0 / 0 | Haitian Stars (Ilhas Virgens Americanas) | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2004/05 | 4 | 6 (6) | 19 | 8 | 0 / 0 | Positive Vibes | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2005/06 | 4 | 4 (4) | 29 | 0 | 0 / 0 | New Vibes | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2006/07 | 4 | 4 (4) | 10 | 1 | 0 / 0 | Helenites | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2007/08 | 4 | 6 (6) | 33 | 2 | 1 / 0 | Positive Vibes | RSSSF (usamaagd08) |
| 2008/09 | 4 | 4 (4) | 9 | 9 | 0 / 0 | New Vibes | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2011/12 | 4 | 4 (4) | 15 | 0 | 0 / 0 | Helenites | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2012/13 | 4 | 4 (4) | 14 | 0 | 0 / 0 | New Vibes | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2013/14 | 2 | 2 (2) | 4 | 4 | 0 / 0 | Helenites | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2014/15 | 4 | 4 (4) | 20 | 17 | 0 / 0 | Helenites | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2015/16 | 4 | 4 (4) | 22 | 22 | 0 / 0 | Raymix | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2016/17 | 4 | 4 (4) | 11 | 1 | 0 / 0 | Raymix | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2018/19 | 8 | 45 (45) | 226 | 3 | 1 / 0 | Helenites | RSSSF (usamaagd2019 + jogos da fase final) |
| 2019/20 | 9 | 41 (26) | 131 | 0 | 1 / 0 | None | RSSSF (usamaagd2020) |
| 2022/23 | 4 | 4 (4) | 13 | 0 | 0 / 0 | New Vibes | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2024 | 4 | 4 (4) | 21 | 0 | 0 / 0 | Rovers (Ilhas Virgens Americanas) | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2025 | 4 | 4 (4) | 21 | 0 | 0 / 0 | Helenites | calculada (fase alcançada, pontos, saldo, gols pró) |

## Conferência e correções, edição a edição

### 1997/98

- a lista da RSSSF marca a temporada com "?" ("presumably the first time an overall title was played for"); a página da temporada tem só alguns jogos do St. John United na liga de Saint Thomas ("MI Roc Masters probably won championship", de Saint Thomas)
- só o campeão e o vice (lista da RSSSF, usamaagdchamp.html): a página da temporada (usamaagd98) tem só jogos da liga de Saint Thomas, nenhum da fase nacional; temporada incerta: a lista marca a temporada com "?" ("1997/98?"); a Wikipédia en (USVISF Premier League) dá o título em 1998/99 e a 1997/98 como "not played" (revisão de 24/12, VIR1-002)

### 1999/00

- a fase nacional ("National Championship (Federation Cup)") tem só as semifinais e a final, sem datas; o "Championship Playoff" Waitikubuli x UWS Upsetters (0-0 e 0-5), no alto da página, é o desempate da liga de Saint Thomas e fica de fora

### 2001/02

- a disputa do 3º lugar ("Third Place Match [Feb 24, 2002]") está na página sem os clubes e sem o placar: Helenites e Rovers, os perdedores das semifinais, ficam empatados em 3º pela fase alcançada

### 2004/05

- antes das semifinais houve uma rodada ("Round 1 [Mar 13]") com os mesmos 4 clubes; a página não explica o formato, e os jogos entram como 1ª fase
- Rovers 4-1 Positive Vibes vem com a dúvida "[1-4?]" na página (o Collister Fahie, autor do 1º gol, jogava no Positive Vibes, que fez os 2 gols dele na final): fica o 4-1 da página, com a dúvida na observação do jogo

### 2005/06

- sem ocorrências

### 2006/07

- a disputa do 3º lugar é "New Vibes bt Chelsea": a página diz só quem venceu, sem o placar
- vitória do mandante sem placar conhecido — New Vibes Chelsea United (2007-02-11)

### 2007/08

- o "Association's Cup" foi jogado em turno único ("played as single round robin"), sem final: campeão o 1º da tabela (Positive Vibes, com o mesmo número de pontos do New Vibes e saldo melhor)

### 2008/09

- corrigido — Skills x Helenites (2009-02-08): W.O. para o Skills na disputa do 3º lugar ("Helenites dns")
- W.O./pontos para o mandante — Skills Helenites (2009-02-08): Helenites dns

### 2011/12

- sem ocorrências

### 2012/13

- sem ocorrências

### 2013/14

- a fase nacional foi só a final, em ida e volta, entre os campeões das ligas de Saint Croix e de Saint Thomas: 1-0 para o Positive Vibes e 3-0 para o Helenites

### 2014/15

- sem ocorrências

### 2015/16

- o Unique entrou no lugar do Rovers, 2º da liga de Saint Croix, em 11/02/2016 ("for unknown reasons")

### 2016/17

- "Positive Vibes Victory" ("Pos. Vibes Victory", "Positive Vibes V.") aparece só nesta temporada, quando nem o Positive Vibes nem o Haitian Victory jogam a liga de Saint Thomas: pode ser a fusão dos dois, mas a página não diz, e o clube fica separado (clubes_vir.py)

### 2018/19

- a Premier League de verdade, com 4 clubes de cada ilha ("teams play those of same island twice and of other island once"), e o mata-mata dos 4 primeiros; sem disputa do 3º lugar (a página põe Unique em 3º e Raymix em 4º pelo saldo das semifinais)
- as duas semifinais de volta vêm com a nota "both fielded an ineligible player; on Feb 14 it was decided the result stood", em duas linhas, ao lado dos dois jogos: fica no UWS x Unique, e os placares valem
- a tabela da fase regular aparece duas vezes na página (no começo e depois dos jogos), igual
- corrigido — Helenites x Unique (2018-11-11): jogo adiado para 13/01/2019, onde a página dá o placar (Helenites 1-3 Unique): a linha da 5ª rodada não conta
- W.O./pontos para o visitante — Rovers (Ilhas Virgens Americanas) 0-3 Raymix (2018-12-16): awarded 0-3 win to Raymix; Rovers forfeited

### 2019/20

- campeonato abandonado ("league suspended as of Mar 14 due to Covid-19 pandemic and eventually abandoned"): 26 jogos disputados; os adiados e os que não chegaram a ser jogados ("n/p") ficam como não disputados; a classificação é a tabela da parada, que fecha com os jogos
- não jogado — Helenites Rovers (Ilhas Virgens Americanas) (2019-11-10)
- não jogado — Prankton Unique (2019-11-10)
- não jogado — United We Stand Raymix (2019-11-10)
- não jogado — Laraza Waitikubuli United (2019-11-10)
- não jogado — Helenites Unique (2019-11-17)
- não jogado — Helenites United We Stand (2020-04-12)
- não jogado — United We Stand Laraza (2020-03-19)
- não jogado — Waitikubuli United New Vibes (2020-03-29)
- não jogado — Prankton United We Stand (2020-02-23)
- não jogado — United We Stand Unique (2020-03-29)
- não jogado — United We Stand Raymix (2020-03-08)
- não jogado — New Vibes Helenites (2020-03-15)
- não jogado — United We Stand Waitikubuli United (2020-03-15)
- não jogado — Laraza Rovers (Ilhas Virgens Americanas) (2020-03-22)
- não jogado — Prankton Raymix (2020-03-22)

### 2022/23

- o "Association Club Championship" voltou depois de 5 anos sem título nacional (furacão em 2017/18 e covid-19)

### 2024

- a federação chamou o quadrangular de "Premier League Championship", mas o formato é o do antigo Association's Cup (a página), não o da Premier League de 2018/19 e 2019/20

### 2025

- "Premier League Championship", com o formato do antigo Association's Cup; o CAPA (Champion Athletic Performance Academy) foi campeão da liga de Saint Croix

