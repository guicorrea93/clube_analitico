# Campeonato Turco-Caicense (liga de Turks e Caicos) — coleta de dados

Gerado por `python coleta/tca-1/importar.py`. Pacote em `data/coleta/tca-1/pacote/`.

**Edições:** 27, uma por título da lista de campeões da RSSSF (`turkscaicoschamp.html`, 27 títulos de 1999 a 2025/26; a lista não traz o vice). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): 1999 a National Western Union Football League, a primeira liga; 2000 a liga de 4 clubes; 2001 a Micro Soccer League (jogos de menos de 30 minutos; fase de liga e mata-mata, e o SWA Sharks campeão no mata-mata com mais derrotas que vitórias); 2002 o Men's Summer Tournament (2 grupos e mata-mata); 2002/03 a Western Union FL; 2003/04 a 2008/09 a liga (MFL League em 2004/05 e 2005/06); 2009/10 e 2010/11 a MFL Super4s; 2012 a 2014/15 a WIV Provo Premier League; de 2016 em diante a Provo Premier League. 2014 e 2014/15, 2019 e 2019/20 são temporadas diferentes no mesmo ano civil. De 2019/20 em diante Apertura, Clausura e a final da PPL ("PPL Final") são fases da temporada, com um campeão. 2020/21 não teve campeonato. Ficam de fora as copas (President's/Turks Head/PPL Cup, CMBS, Fidelity, FA Cup, a copa de 2000 e a de 2002/03), o KPMG Provo 7 Championship de 2001 e o 2026/27, em andamento.

**Edições sem jogos (1) e com parte dos jogos (2):** 2007/08 só com a tabela final; 2000 (9 dos 12 jogos) e 2005/06 (até a 9ª rodada) com parte dos jogos.

**Fonte:** RSSSF (`data/coleta/tca-1/rsssf/`). A ESPN não cobre a liga; o ogol (1998/99 a 2025/26) só entra nos escudos.

**Clubes:** nomes e identidades no começo de `coleta/tca-1/clubes_tca.py` (Academy Eagles = AFC Academy = Academy = Academy Jaguars, como a lista, e o Academy Eagles júnior de 2018 a 2019/20 à parte; PWC Athletic = KPMG United; Teachers FC = Pedagogue FC; Provopool FC = ProvoPool Celtic...).

**Pontos:** 3 por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1999 | 4 | 12 (12) | 71 | 0 | 1 / 0 | Tropic All Stars | RSSSF (turkscaicos99) |
| 2000 | 4 | 9 (9) | 49 | 0 | 0 / 0 | Masters | RSSSF (turkscaicos00) |
| 2001 | 10 | 53 (53) | 120 | 2 | 1 / 0 | SWA Sharks FC | RSSSF (turkscaicos01 + jogos da fase final) |
| 2002 | 8 | 31 (31) | 131 | 0 | 2 / 0 | Beaches FC | RSSSF (turkscaicos02 + jogos da fase final) |
| 2002/03 | 5 | 31 (30) | 149 | 0 | 0 / 1 | Caribbean All Stars FC | RSSSF (turkscaicos03) |
| 2003/04 | 5 | 30 (29) | 146 | 0 | 1 / 0 | PWC Athletic | RSSSF (turkscaicos04) |
| 2004/05 | 5 | 28 (28) | 137 | 0 | 1 / 0 | PWC Athletic | RSSSF (turkscaicos05) |
| 2005/06 | 6 | 25 (25) | 144 | 0 | 0 / 0 | Cost Right FC | RSSSF (turkscaicos06) |
| 2006/07 | 6 | 29 (29) | 156 | 0 | 1 / 0 | Beaches FC | RSSSF (turkscaicos07) |
| 2007/08 | 5 | 0 (0) | 0 | 0 | 0 / 0 | PWC Athletic | RSSSF (turkscaicos08) |
| 2008/09 | 5 | 30 (30) | 138 | 0 | 1 / 0 | Digi FC | RSSSF (turkscaicos09) |
| 2009/10 | 4 | 24 (24) | 115 | 0 | 1 / 0 | Academy Eagles | RSSSF (turkscaicos2010) |
| 2010/11 | 4 | 24 (24) | 145 | 0 | 1 / 0 | Provopool FC | RSSSF (turkscaicos2011) |
| 2012 | 5 | 20 (20) | 98 | 0 | 1 / 0 | Cheshire Hall | RSSSF (turkscaicos2012) |
| 2013 | 5 | 20 (20) | 90 | 0 | 1 / 0 | Cheshire Hall | RSSSF (turkscaicos2013) |
| 2014 | 7 | 43 (42) | 207 | 0 | 1 / 0 | Academy Eagles | RSSSF (turkscaicos2014) |
| 2014/15 | 6 | 44 (30) | 141 | 0 | 1 / 0 | Academy Eagles | RSSSF (turkscaicos2015) |
| 2016 | 7 | 42 (42) | 221 | 0 | 1 / 0 | Academy Eagles | RSSSF (turkscaicos2016) |
| 2017 | 7 | 41 (41) | 238 | 0 | 3 / 0 | Beaches FC | RSSSF (turkscaicos2017 + jogos da fase final) |
| 2018 | 6 | 30 (30) | 150 | 0 | 1 / 0 | Academy Eagles | RSSSF (turkscaicos2018) |
| 2019 | 6 | 35 (35) | 161 | 5 | 1 / 0 | Academy Eagles | RSSSF (turkscaicos2019 + jogos da fase final) |
| 2019/20 | 7 | 47 (47) | 242 | 0 | 1 / 0 | SWA Sharks FC | RSSSF (turkscaicos2020 + jogos da fase final) |
| 2021/22 | 6 | 61 (60) | 250 | 6 | 2 / 0 | SWA Sharks FC | RSSSF (turkscaicos2021 + jogos da fase final) |
| 2022/23 | 5 | 45 (34) | 170 | 0 | 2 / 0 | SWA Sharks FC | RSSSF (turkscaicos2023 + jogos da fase final) |
| 2023/24 | 5 | 32 (32) | 115 | 0 | 2 / 0 | Academy Eagles | RSSSF (turkscaicos2024 + jogos da fase final) |
| 2024/25 | 7 | 43 (43) | 242 | 6 | 2 / 0 | SWA Sharks FC | RSSSF (turkscaicos2025 + jogos da fase final) |
| 2025/26 | 8 | 57 (57) | 277 | 2 | 2 / 0 | Academy Eagles | RSSSF (turkscaicos2026 + jogos da fase final) |

## Conferência e correções, edição a edição

### 1999

- a primeira liga ("National Western Union Football League"); o Tropic All Stars era um time só de haitianos (a página)

### 2000

- a página tem 9 dos 12 jogos; os outros 3 (Beaches x Sans Complex, Masters x Beaches, Provo x Sans Complex) só com um placar provável entre colchetes ("[7-0?]", "[8-2?]", "[3-3?]"), que fica de fora; a própria página avisa que a tabela final não fecha com os resultados conhecidos ("final table cannot be made to fit"): a classificação é a tabela da página
- a copa de 2000 ("Cup 2000", campeão Masters), no fim da página, fica de fora

### 2001

- a Micro Soccer League (jogos de menos de 30 minutos, "matches apparently last less than 30 minutes"): fase de liga e mata-mata dos 8 primeiros; o SWA Sharks foi campeão no mata-mata com mais derrotas que vitórias (a página); o KPMG Provo 7 Championship, no começo da página, fica de fora
- os jogos da 3ª rodada vêm marcados como deduzidos ("[inferred]"), e 5 jogos só dizem quem venceu ("bt"/"lt"): entram como vitória sem placar
- o empate sem placar "Allegro drw Atlas [0-3?]" (1ª rodada) fica de fora: a tabela da página tem um jogo e um empate a mais para os dois
- a tabela não traz os gols sofridos de quem teve vitória sem placar ("goals against not listed") e conta nos gols pró os dessas vitórias: ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- Coxco e Allegro dividiram o 3º lugar ("both teams share third place", 0-0 na disputa): o Coxco fica em 3º pela fase de liga
- empate sem placar conhecido — Allegro Atlas FC (2001-01-13): 0-3?
- vitória do visitante sem placar conhecido — Johnston Coxco (2001-01-27)
- vitória do mandante sem placar conhecido — Pogue Mahone Atlas FC (2001-01-27)
- vitória do mandante sem placar conhecido — Allegro BWIC (2001-01-27)
- vitória do visitante sem placar conhecido — Pogue Mahone Coxco (2001-03-10)
- vitória do mandante sem placar conhecido — Projetech Atlas FC (2001-03-24)

### 2002

- o Men's Summer Tournament (2 grupos de 4 e mata-mata); a final (Beaches x Barefoot) foi abandonada em 2-2 aos 86' e o Beaches declarado campeão ("Beaches declared champions"); o Barefoot fica como vice
- a disputa do 5º ao 8º lugar ("Semifinals places 5-8" e "Sixth Place Match") entra como fase; o Parrot Cay "apparently withdrawn"
- corrigido — Parrot Cay FC x Catholic Church FC (2002-06-01): jogo dado fora de campo ("awarded"): 0-3 para o Catholic Church
- corrigido — Beaches FC x Provo FC (2002-06-09): jogo dado fora de campo ("awarded"): 3-0 para o Beaches
- corrigido — SWA Sharks FC x Parrot Cay FC (2002-06-23): jogo dado fora de campo ("awarded"): 3-0 para o SWA Sharks ("Parrot Cay apparently withdrawn")
- decidido fora de campo — Parrot Cay FC 0-3 Catholic Church FC (2002-06-01): awarded
- decidido fora de campo — Beaches FC 3-0 Provo FC (2002-06-09): awarded
- decidido fora de campo — SWA Sharks FC 3-0 Parrot Cay FC (2002-06-23): awarded
- abandonado/suspenso, sem valer — Beaches FC Barefoot FC (2002-06-30): abandoned at 2-2 in 86'

### 2002/03

- a tabela tira do RMC Master Hammer os pontos e os gols do 9-0 sobre o SWA Sharks de 25/01/2003 ("points and goals not awarded to Master Hammer"), mas conta o jogo para o SWA Sharks: os gols pró do Master Hammer na tabela são 9 a menos que nos jogos, e os pontos dele ficam com o ajuste de -3 da tabela; fica o placar de campo
- Caribbean All Stars x SWA Sharks de 01/02/2003 (2-0) foi anulado ("apparently annulled") e jogado de novo em 03/03 (1-0)
- a copa ("Turks and Caicos Islands Cup 2002/03"), no fim da página, fica de fora
- tabela publicada x jogos — turkscaicos03:16: RMC Master Hammer FC tabela [12, 9, 1, 2, 44, 13] jogos [12, 9, 1, 2, 53, 13] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- não jogado — Caribbean All Stars FC SWA Sharks FC (2003-02-01): originally 2-0; apparently annulled

### 2003/04

- PWC Athletic (KPMG United) x Caribbean All Stars de 05/05/2004 foi abandonado e não conta na tabela
- a Fidelity Cup, no fim da página, fica de fora
- abandonado/suspenso, sem valer — PWC Athletic Caribbean All Stars FC (2004-05-05)

### 2004/05

- os dois últimos jogos (KPMG x Caribbean All Stars e Cost Right x Provopool) vêm sem placar: a página não sabe se foram jogados ("uncertain whether final two matches were played"); a tabela não os conta

### 2005/06

- os resultados das últimas rodadas não são conhecidos ("remaining results not known; Cost Right FC won league"): a classificação é a tabela da página, que fecha com os 25 jogos conhecidos
- a FA Cup, no fim da página, fica de fora

### 2006/07

- PWC Athletic x Provo Haitian Stars (24/03/2007) vem sem placar e a tabela não o conta; dois jogos vêm como "awarded?" (3-0 contra o Cost Right): ficam como na página, que os conta como 3-0
- a President's (League) Cup, no fim da página, fica de fora

### 2007/08

- a página tem só a tabela final
- só a tabela final (a página da RSSSF não tem os jogos desta temporada)

### 2008/09

- a President's Cup 2009, no fim da página, fica de fora

### 2009/10

- "AFC Academy" é o Academy Eagles (a lista de campeões) e "AFC National" é outro clube; a President's Cup, no fim da página, fica de fora

### 2010/11

- decidido fora de campo — Academy Eagles Provopool FC (2011-02-19): awarded 3-0, Provopool dns

### 2012

- HAB FC x SWA Sharks FC e SWA Sharks FC x HAB FC, os dois em 7/4 e os dois W.O. do HAB, existem: a página marcou os dois jogos para o mesmo dia, em dois tempos de 45 minutos ("both matches ... were to be played at Apr 7 over one half of 45 minutes each"); ficam os dois, com a observação, e a exceção na trava do jogo em dobro (DOBROS_OK; TCA1-002)
- decidido fora de campo — HAB FC SWA Sharks FC (2012-04-07): awarded 0-3, HAB dns
- decidido fora de campo — SWA Sharks FC HAB FC (2012-04-07): awarded 3-0, HAB dns

### 2013

- sem ocorrências

### 2014

- abandonado/suspenso, sem valer — Trailblazers FC Rozo FC (2014-02-22): abandoned at half-time

### 2014/15

- o Trailblazers se fundiu com o Flamingo (que não chegou a jogar) depois da 1ª rodada, no Mango Reef Trailblazers, que desistiu depois de mais um jogo: todos os resultados dele foram anulados e os jogos que faltavam não foram disputados; Cheshire Hall 7-1 SWA Sharks foi anulado (jogadores irregulares do Cheshire Hall) e jogado de novo (5-5)
- as rodadas da página não seguem a ordem das datas ("the originally fixtured rounds have no chronological meaning anymore"): valem as datas
- anulado — Trailblazers FC 0-17 Academy Eagles (2014-11-23): annulled
- anulado — Cheshire Hall 7-1 SWA Sharks FC (2014-11-23): annulled due to ineligible players Cheshire Hall
- não jogado — Flamingo FC Rozo FC (2014-11-28)
- anulado — SWA Sharks FC 8-0 Trailblazers FC (2014-11-30): annulled
- não jogado — Trailblazers FC Rozo FC (2014-12-13): initailly awarded 0-3, MR Trailblazers dns; later annulled
- não jogado — Teachers FC Trailblazers FC (2015-01-17)
- não jogado — Trailblazers FC Beaches FC (2015-01-24)
- decidido fora de campo — SWA Sharks FC Rozo FC (2015-05-26): awarded 3-0, Rozo could not field a team
- não jogado — Trailblazers FC Cheshire Hall (2015-02-24)
- não jogado — Trailblazers FC SWA Sharks FC (2015-05-05)
- não jogado — Academy Eagles Trailblazers FC (2015-03-21)
- decidido fora de campo — Rozo FC Beaches FC (2015-05-23): awarded 0-3, Rozo could not field a team
- não jogado — Trailblazers FC Teachers FC (2015-05-23)
- decidido fora de campo — Rozo FC Teachers FC (2015-03-10): awarded 0-3, Rozo could not field a team
- não jogado — Cheshire Hall Trailblazers FC (2015-03-10)
- decidido fora de campo — Rozo FC SWA Sharks FC (2015-05-19): awarded 0-3, Rozo could not field a team
- não jogado — Beaches FC Trailblazers FC (2015-04-21)
- não jogado — Rozo FC Trailblazers FC (2015-05-12)

### 2016

- o Grand Turk United desistiu por volta de 19/05/2016 e os 4 jogos que faltavam foram dados aos adversários por 3-0, sem data na página
- decidido fora de campo — Teachers FC Grand Turk United FC (s/d): awarded 3-0
- decidido fora de campo — Grand Turk United FC SWA Sharks FC (s/d): awarded 0-3
- decidido fora de campo — Full Physic FC Grand Turk United FC (s/d): awarded 3-0
- decidido fora de campo — Grand Turk United FC Cheshire Hall (s/d): awarded 0-3

### 2017

- fase regular em turno único; os 4 primeiros jogaram uma liga ("Champions Playoff") e os 2 primeiros dela a final (Beaches 4-4 Academy, 7-6 nos pênaltis); os 3 últimos jogaram o "Plate Playoff" e a final dele (o 5º lugar)
- Beaches x Academy do Champions Playoff não foi jogado ("not played due to irrelevance") e foi dado como 0-0, como a tabela conta
- decidido fora de campo — Beaches FC Academy Eagles (2017-05-16): awarded 0-0; not played due to irrelevance
- decidido fora de campo — Academy Eagles Small World United FC (2017-04-01): awarded 3-0; Small World United showed with insufficiently many players

### 2018

- o time principal da Academy passou a se chamar Academy Jaguars (aqui Academy Eagles, como a lista de campeões) e o time júnior, novo na liga, Academy Eagles (aqui "Academy Eagles (2018)")
- decidido fora de campo — Academy Eagles Full Physic FC (2018-06-16): awarded 3-0, Full Physic could not field a team
- decidido fora de campo — Cheshire Hall Beaches FC (2018-08-25): awarded 3-0, Beaches could not field a team
- decidido fora de campo — Beaches FC Academy Eagles (2018) (2018-08-04): awarded 0-3, Beaches could not field a team

### 2019

- fase regular, 1ª rodada do playoff (3º x 6º e 4º x 5º), semifinais e final
- decidido fora de campo — Cheshire Hall Beaches FC (2019-07-02): awarded 0-3, Cheshire Hall could not field a team

### 2019/20

- Apertura, Clausura e um playoff entre os 2 primeiros de cada torneio; o Clausura foi suspenso depois de 2 rodadas e abandonado (covid-19), o playoff cancelado e o SWA Sharks declarado campeão como vencedor do Apertura ("declared champions as Apertura winners")
- Beaches x Academy Jaguars (Apertura) foi abandonado em 3-4 aos 69' (o Beaches saiu de campo) e o placar ficou
- decidido fora de campo — Blue Hills FC SWA Sharks FC (2020-02-13): awarded 0-3, Blue Hills dns
- decidido fora de campo — Flamingo FC SWA Sharks FC (2020-02-08): awarded 0-3, Flamingo dns

### 2021/22

- a final da PPL (Blue Hills, vencedor do Apertura, x SWA Sharks, do Clausura) terminou 2-2 no tempo normal (0-2 no intervalo) e o SWA Sharks ganhou na prorrogação (4-2)
- decidido fora de campo — Beaches FC Blue Hills FC (2022-05-22): awarded 0-3, Beaches forfeited
- não jogado — Flamingo FC Beaches FC (2022-06-18): neither could field a team
- decidido fora de campo — Beaches FC Teachers FC (2022-06-25): awarded 0-3, Beaches could not field a team
- decidido fora de campo — Academy Eagles Beaches FC (2022-07-02): awarded 3-0, Beaches forfeited

### 2022/23

- o Blue Hills desistiu no meio do Apertura e todos os jogos dele foram anulados: fica fora da edição; a tabela da página já não conta esses jogos
- a final da PPL foi cancelada: o SWA Sharks ganhou o Apertura e o Clausura
- Academy Eagles x Beaches (Clausura) não foi jogado ("not refixtured due to irrelevance")
- corrigido — Blue Hills FC x Beaches FC (2022-11-27): o Blue Hills desistiu do Apertura e todos os jogos dele foram anulados ("withdrew; all results annulled"); antes, o jogo tinha sido dado ao adversário
- corrigido — Blue Hills FC x Flamingo FC (2022-12-04): o Blue Hills desistiu do Apertura e todos os jogos dele foram anulados ("withdrew; all results annulled"); antes, o jogo tinha sido dado ao adversário
- corrigido — Teachers FC x Blue Hills FC (2022-12-10): o Blue Hills desistiu do Apertura e todos os jogos dele foram anulados ("withdrew; all results annulled"); antes, o jogo tinha sido dado ao adversário
- anulado — Academy Eagles 1-2 Blue Hills FC (2022-11-05): annulled
- anulado — SWA Sharks FC 2-4 Blue Hills FC (2022-11-13): annulled
- anulado — Blue Hills FC Beaches FC (2022-11-27): annulled; earlier awarded 0-3, Blue Hills forfeited
- anulado — Blue Hills FC Flamingo FC (2022-12-04): annulled; earlier awarded 0-3, Blue Hills forfeited
- anulado — Teachers FC Blue Hills FC (2022-12-10): annulled; earlier awarded 3-0, Blue Hills forfeited
- não jogado — Academy Eagles Beaches FC (2023-04-26)

### 2023/24

- a final da PPL foi cancelada: o Academy Eagles ganhou o Apertura e o Clausura; o Flamingo saiu antes do Clausura ("withdrew or excluded")
- decidido fora de campo — Teachers FC Flamingo FC (2023-12-09): awarded 3-0, Flamingo dns

### 2024/25

- a final da PPL terminou 3-3 na prorrogação e o SWA Sharks ganhou nos pênaltis (5-4)

### 2025/26

- decidido fora de campo — Provo United SC Teachers FC (2026-03-21): awarded 3-0, Teachers could not field a team
- decidido fora de campo — SWA Sharks FC Beaches FC (2026-04-18): awarded 3-0, Beaches forfeited

