# Campeonato São-Cristovense (SKNFA Premier League / Super League) — coleta de dados

Gerado por `python coleta/skn-1/importar.py`. Pacote em `data/coleta/skn-1/pacote/`.

**Edições:** 50, uma por título, como a lista de campeões da RSSSF (`stkittschamp.html`, "Saint Kitts"). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A: os 50 títulos): 1951/52 a 1998 um campeão por ano (os "unknown" sem edição), quase só o campeão; de 1999 a 2025/26 a página de cada temporada (fase de liga, fase final e a final em dois ou três jogos). 2008/09 só a Super League 2009 (a Premier League da temporada foi anulada); 2018/19 (abandonada) e 2020/21 (não disputada) sem edição. A liga regional de Névis fica de fora; a 2026/27 (`stkitts2027.html`) fica para depois da final.

**Edições sem jogos (22) e com parte dos jogos (11):** de 1951/52 a 1998 só o campeão (1976 com a tabela da página; 1978 com a tabela e os jogos da página, faltando 3 resultados e 9 placares; 1996 e 1997 com um jogo).

**Fonte:** RSSSF (`data/coleta/skn-1/rsssf/`). A ESPN não cobre a liga; o ogol só para os escudos.

**Clubes:** nomes e identidades no começo de `coleta/skn-1/clubes_skn.py` (Superstars = Village Superstars; Cayon FC = Cayon Rockets; Strikers / Trinity Strikers = St. Thomas Trinity Strikers; SPD United = Saddlers United, D-210 A: "SPD United were renamed Saddlers United", stkitts2018; Electrofab Soho = Soho, 1978). Homônimos de clubes do banco levam o país: Rovers FC, Manchester United, Blackpool, Santos, Benfica e Chelsea (São Cristóvão e Névis).

**Pontos:** 3 por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1951/52 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Rovers FC (São Cristóvão e Névis) | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1963 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Manchester United (São Cristóvão e Névis) | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1964 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santos (São Cristóvão e Névis) | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1965 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Manchester United (São Cristóvão e Névis) | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1974 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Santos (São Cristóvão e Névis) | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1975 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Rivals | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1976 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Santos (São Cristóvão e Névis) | RSSSF (stkitts76) |
| 1977 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Rivals | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1978 | 9 | 33 (33) | 99 | 61 | 0 / 0 | Village Superstars | RSSSF (stkitts78) |
| 1980 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Village Superstars | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1981 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1984 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1986 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Garden Hotspurs | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1987 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1988 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1989 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1990 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Garden Hotspurs | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1991 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Village Superstars | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1992 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1993 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1994 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Garden Hotspurs | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1995 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1996 | 2 | 1 (1) | 2 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1997 | 2 | 1 (1) | 5 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1998 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Newtown United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 1999 | 3 | 4 (4) | 10 | 0 | 0 / 0 | St. Paul's United | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 2000/01 | 7 | 12 (12) | 15 | 0 | 0 / 0 | Garden Hotspurs | RSSSF (stkitts00) |
| 2001/02 | 6 | 12 (12) | 32 | 0 | 0 / 0 | Cayon Rockets | lista de campeões da RSSSF (stkittschamp.html; campeão e vice) |
| 2002/03 | 7 | 71 (71) | 203 | 0 | 0 / 0 | Village Superstars | RSSSF (stkitts03 + jogos da fase final) |
| 2003/04 | 7 | 72 (72) | 204 | 32 | 2 / 0 | Newtown United | RSSSF (stkitts04 + jogos da fase final) |
| 2004/05 | 7 | 25 (25) | 50 | 0 | 0 / 0 | Village Superstars | RSSSF (stkitts05) |
| 2005/06 | 7 | 72 (72) | 201 | 0 | 0 / 0 | Village Superstars | RSSSF (stkitts06 + jogos da fase final) |
| 2006/07 | 9 | 81 (80) | 235 | 8 | 2 / 0 | Newtown United | RSSSF (stkitts07 + jogos da fase final) |
| 2007/08 | 9 | 81 (81) | 212 | 86 | 0 / 0 | Newtown United | RSSSF (stkitts08 + jogos da fase final) |
| 2008/09 | 13 | 85 (84) | 257 | 186 | 2 / 0 | St. Paul's United | RSSSF (stkitts09 + jogos da fase final) |
| 2009/10 | 10 | 98 (98) | 341 | 283 | 2 / 0 | Newtown United | RSSSF (stkitts2010 + jogos da fase final) |
| 2010/11 | 9 | 117 (117) | 355 | 277 | 2 / 0 | Village Superstars | RSSSF (stkitts2011 + jogos da fase final) |
| 2011/12 | 9 | 8 (8) | 17 | 4 | 0 / 0 | Newtown United | RSSSF (stkitts2012) |
| 2012/13 | 10 | 98 (98) | 274 | 1 | 2 / 0 | Conaree | RSSSF (stkitts2013 + jogos da fase final) |
| 2013/14 | 10 | 143 (143) | 435 | 0 | 2 / 0 | St. Paul's United | RSSSF (stkitts2014 + jogos da fase final) |
| 2014/15 | 10 | 143 (143) | 479 | 21 | 2 / 0 | St. Paul's United | RSSSF (stkitts2015 + jogos da fase final) |
| 2015/16 | 10 | 144 (144) | 493 | 0 | 2 / 0 | Cayon Rockets | RSSSF (stkitts2016 + jogos da fase final) |
| 2016/17 | 10 | 143 (143) | 446 | 0 | 2 / 0 | Cayon Rockets | RSSSF (stkitts2017 + jogos da fase final) |
| 2017/18 | 10 | 143 (143) | 409 | 4 | 2 / 0 | Village Superstars | RSSSF (stkitts2018 + jogos da fase final) |
| 2019/20 | 12 | 149 (149) | 581 | 0 | 2 / 0 | St. Paul's United | RSSSF (stkitts2020 + jogos da fase final) |
| 2021/22 | 12 | 149 (149) | 472 | 7 | 2 / 0 | St. Paul's United | RSSSF (stkitts2021 + jogos da fase final) |
| 2023 | 12 | 150 (150) | 444 | 0 | 2 / 0 | Village Superstars | RSSSF (stkitts2023 + jogos da fase final) |
| 2024 | 10 | 98 (98) | 300 | 0 | 2 / 0 | St. Paul's United | RSSSF (stkitts2024 + jogos da fase final) |
| 2025 | 10 | 98 (98) | 370 | 0 | 2 / 0 | St. Paul's United | RSSSF (stkitts2025 + jogos da fase final) |
| 2025/26 | 10 | 98 (98) | 364 | 0 | 2 / 0 | United Old Road Jets | RSSSF (stkitts2026 + jogos da fase final) |

## Conferência e correções, edição a edição

### 1951/52

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1963

- campeão e vice pela lista da RSSSF; a página (stkitts63) dá também o 3º, Rivals: entra em 3º, sem números (SKN1-017)
- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1964

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1965

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1974

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1975

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1976

- a classificação é a tabela da página ("final standings or almost"; uma tabela com um gol a menos que os sofridos), sem os jogos; 2 pontos por vitória
- só a tabela da página ("final standings or almost"), sem os jogos

### 1977

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1978

- a página stkitts78 ("St Kitts league championship 1978 (Carib football league) - First Division") tem a tabela de 9 clubes e os jogos de 10/08 a 25/10/1978: 27 com placar, 6 só com o vencedor ("bt") e 3 sem resultado (ficam de fora); a própria página avisa "table missing three results and nine scores": a classificação é a tabela (2 pontos por vitória), com Electrofab Soho e Sun Island Chelsea rebaixados (SKN1-017)
- datas no começo da linha ("10- 8-78"); o Newtown United 4-3 Santos vem sem data ("  -  -78")
- clubes: Del Monte Rovers = Rovers FC; Sun Island Chelsea = Chelsea; Electrofab Soho = Soho (clube novo, de Sandy Point: "Electrofab Soho (Sandy Point league champions)", stkitts78)
- vitória do mandante sem placar conhecido — Blackburns Benfica (São Cristóvão e Névis) (1978-09-24)
- vitória do mandante sem placar conhecido — Santos (São Cristóvão e Névis) Chelsea (São Cristóvão e Névis) (1978-09-25)
- vitória do mandante sem placar conhecido — Village Superstars Rivals (1978-09-28)
- vitória do mandante sem placar conhecido — Newtown United Soho (1978-10-01)
- vitória do mandante sem placar conhecido — Rovers FC (São Cristóvão e Névis) Blackburns (1978-10-02)
- vitória do mandante sem placar conhecido — Rivals Chelsea (São Cristóvão e Névis) (1978-10-05)

### 1980

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1981

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1984

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1986

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1987

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1988

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1989

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1990

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1991

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1992

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1993

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1994

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1995

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1996

- a página só tem um jogo da fase final (Newtown 1-1 Cayon); campeão Newtown pela página e pela lista

### 1997

- a página só tem a 1ª rodada (Cayon 5-0 Newtown, "temporarily awarded to Cayon"); campeão Newtown

### 1998

- só o campeão (lista da RSSSF, stkittschamp.html): a RSSSF não tem os jogos desta temporada

### 1999

- Premier Division interrompida por um furacão; a página só tem alguns resultados da fase de liga ("only known results") e a final em três jogos (St. Paul's United x Garden Hotspurs)
- St. Peter's rebaixado pela página de 2000/01 ("Relegated to First Division: St. Peter's FC"): entra no fim da classificação, sem posição (SKN1-003)
- decidido fora de campo — Garden Hotspurs Cayon Rockets (1999-11-07): 2 points awarded to G.H.

### 2000/01

- 2 pontos por vitória; "Championship Playoff" é o turno entre os quatro primeiros, e a final é em três jogos; a Division 1 da página fica de fora
- vitória do visitante sem placar conhecido — Saddlers FC Village Superstars (2000-10-25)

### 2001/02

- os "Playoffs" são o turno do Final Four (a 3ª rodada sem placar na página); final em dois jogos
- o jogo de pré-temporada ("Pre-Season Match ? [Sep 23]", Cayon Rockets 1-1 Garden Hotspurs) fica de fora (SKN1-006); os jogos de fevereiro ficam sem rodada e a "Round 1" do Final Four com a rodada 1 (SKN1-009)
- a tabela " 1.Garden Hotspurs 3 3 0 0 10- 2 9" é a da 3ª rodada (só o 1º): campeão e vice pela lista, sem números; a Premier Division tinha 7 clubes (o Blackburns não tem jogo na página); rebaixados pela página ("Relegated: Blackburns FC and St. Peter's FC"): o St. Peter's entra no fim, sem posição; o Blackburns jogou 2002/03 na 1ª divisão e fica sem a marca (SKN1-003, SKN1-005)
- Cayon Rockets bt Village Superstars e Garden Hotspurs bt Newtown United: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- corrigido — Cayon Rockets x Garden Hotspurs (2001-09-23): jogo de pré-temporada ("Pre-Season Match ? [Sep 23]"), fora da liga
- tabela stkitts02:33 fora da conferência: tabela depois da 3ª rodada, só com o 1º colocado (não é a final)
- vitória do mandante sem placar conhecido — Cayon Rockets Village Superstars (s/d)
- vitória do mandante sem placar conhecido — Garden Hotspurs Newtown United (s/d)

### 2002/03

- sem ocorrências

### 2003/04

- sem ocorrências

### 2004/05

- 1º jogo da final St Peter's bt Village Superstars: vitória sem placar ("bt", "beat"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)
- o jogo extra da final ("Final Playoff") vem com "[0-3?]" na página: fica o placar de campo (1-2)
- St. Paul's United com 13 pontos na tabela (3 V, 6 E: seriam 15) e sem nota na página: o ajuste de -2 fica
- empate sem placar conhecido — Newtown United St. Peter's (2005-02-19)
- vitória do visitante sem placar conhecido — Village Superstars Garden Hotspurs (2005-02-19)
- vitória do visitante sem placar conhecido — Old Road United St. Thomas Trinity Strikers (2005-02-20)
- vitória do mandante sem placar conhecido — Garden Hotspurs St. Thomas Trinity Strikers (2005-02-26)
- empate sem placar conhecido — St. Paul's United St. Peter's (2005-02-27)
- vitória do visitante sem placar conhecido — Newtown United Village Superstars (2005-03-05)
- vitória do mandante sem placar conhecido — St. Peter's Village Superstars (2005-03-26)

### 2005/06

- "Championship Playoff" é o turno entre os quatro primeiros; o 3º jogo da final não foi jogado (Village Superstars já tinha vencido os dois)
- a 15ª rodada repete os dois jogos da 14ª com a mesma data (St Paul's x St Peter's "inferred; reported 0-1" e Newtown x Garden Hotspurs): ficam os dois, e a data da 15ª fica desconhecida; a classificação é a tabela
- decidido fora de campo — Village Superstars Cayon Rockets (2006-03-11): awarded 3-0; Cayon dns
- não jogado — Cayon Rockets Conaree (2006-03-15): cancelled

### 2006/07

- a tabela da fase final dá ao Newtown United 3 jogos e "2 0 2" (os jogos: 2 vitórias e 1 derrota): consertada
- 28/03/2007: a página põe o Cayon em dois jogos (St Peters 2-1 Cayon e WAHS x Cayon, abandonado): ficam os dois
- abandonado/suspenso, sem valer — Washington Archibald High School Cayon Rockets (2007-03-28): abandoned at 2-0 in 30'

### 2007/08

- abandonado/suspenso, sem valer — Conaree Mantab (2007-10-25): abandoned at 2-0 in 68' due to heavy rain

### 2008/09

- só a SKNFA Digicel Super League 2009: a Premier League da temporada (sem os clubes rebeldes) foi anulada depois da eleição da federação, e a "Continuation of Premier League" ficou de fora
- corrigido — Challengers United x Parsons United (2009-05-14): não disputado; os pontos (3-0) aparentemente dados ao Challengers United ("not played; apparently awarded")
- decidido fora de campo — Challengers United 3-0 Parsons United (2009-05-14): not played; apparently awarded
- decidido fora de campo — Parsons United Washington Archibald High School (2009-06-27): awarded 0-3, Parsons dns
- decidido fora de campo — Washington Archibald High School Lodge Patriots (2009-07-04): awarded 3-0, Lodge dns
- abandonado/suspenso, sem valer — Challengers United St. Thomas Trinity Strikers (2009-07-05): abandoned at 2-0 in 69'; St Thomas walked off

### 2009/10

- sem ocorrências

### 2010/11

- St Pauls 4-2 St Peters, abandonado aos 42' (o goleiro do St Peters, expulso, não quis sair): "result stood", o placar vale
- decidido fora de campo — Mantab Challengers United (2011-05-22): awarded 3-0

### 2011/12

- a página só tem a tabela da fase de liga, o Final Four e a final: a classificação é a tabela publicada

### 2012/13

- decidido fora de campo — St. Peter's Cayon Rockets (2013-04-13): awarded 0-3, originally 2-2

### 2013/14

- decidido fora de campo — Village Superstars St. Thomas Trinity Strikers (2014-01-26): awarded 3-0, originally 1-1
- decidido fora de campo — Mantab Newtown United (2014-01-26): awarded 3-0, originally 1-3
- decidido fora de campo — Village Superstars Newtown United (2014-05-06): awarded 3-0, jersey clash; Newtown held responsible

### 2014/15

- decidido fora de campo — Garden Hotspurs Mantab (2014-11-08): awarded 0-3, originally 4-1
- decidido fora de campo — Saddlers United Garden Hotspurs (2015-02-08): awarded 3-0; originally 0-4
- decidido fora de campo — Garden Hotspurs St. Thomas Trinity Strikers (2015-04-25): awarded 3-0, St. Thomas dns

### 2015/16

- decidido fora de campo — Bath United Cayon Rockets (2016-02-02): awarded 0-3, Bath dns

### 2016/17

- decidido fora de campo — St. Paul's United St. Peter's (2017-02-26): awarded 0-3, originally 1-1

### 2017/18

- sem ocorrências

### 2019/20

- a temporada parou em março de 2020 (pandemia); o Super Six e a final foram jogados em novembro e dezembro de 2020 (a página dá as datas sem o ano)
- decidido fora de campo — Newtown United Saddlers United (2019-11-24): awarded 0-3; originally 4-3; award may be revoked
- decidido fora de campo — Newtown United United Old Road Jets (2020-02-02): awarded 0-3; originally 2-0

### 2021/22

- decidido fora de campo — St. Paul's United Conaree (2021-03-05): awarded 3-0
- decidido fora de campo — Saddlers United Cayon Rockets (2022-07-15): awarded 0-3, Saddlers dns

### 2023

- o playoff de acesso e descenso vem no meio da página (antes do Super Six e da final) e fica de fora
- decidido fora de campo — Village Superstars Bath United (2023-05-05): awarded 3-0, Bath dns
- decidido fora de campo — Garden Hotspurs St. Paul's United (2023-07-15): awarded 0-3, Hotspurs dns

### 2024

- sem ocorrências

### 2025

- decidido fora de campo — Security Forces United Sandy Point (2025-07-13): awarded 0-3, Security Forces forfeited
- decidido fora de campo — Village Superstars Bath United (2025-08-10): awarded 3-0, Bath dns

### 2025/26

- pontos tirados na tabela: Village Superstars 2 e St. Paul's United 6 (nota da página)

