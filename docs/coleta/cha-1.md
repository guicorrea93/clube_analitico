# Campeonato Chadiano (1ª divisão) — coleta de dados

Gerado por `python coleta/cha-1/importar.py`. Pacote em `data/coleta/cha-1/pacote/`.

**Edições:** 34, de 1961/62 a 2025/26, como a lista de campeões da RSSSF (`tsjachamp.html`, "Number of Titles (32 known)"): 32 com campeão e 2016 e 2017 sem campeão (abandonadas). Temporadas como a lista: duas metades até 2000/01, ano civil de 2005 a 2008, 2009/10, 2013, 2014/15 (a LINAFOOT 2015), ano civil de 2016 a 2023 e 2025/26. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12.

**Decisões do Guilherme (24/12, opção A em todas):** 2010, 2011, 2012 e 2014 (só a liga de N'Djaména) ficam de fora; 2001/02, 2002/03 (campeão desconhecido) e 2003/04 (não disputado) ficam de fora; 2016 e 2017 entram sem campeão, com o que a RSSSF põe sob o "Championnat National" (em 2016 a Zona de N'Djaména da 1ª fase; em 2017 as zonas e a fase final até o abandono); os títulos antigos entram como a lista os dá, só com o campeão; rótulos como a lista; em 2019 as datas da RSSSF (junho; o ogol diz outubro); 2014/15 com o campeão, os 14 resultados conhecidos e a classificação só com os pontos; homônimos de cidades diferentes separados, com a cidade no nome; de 2018 a 2023 a RSSSF é a base e o ogol a conferência.

**Fora do pacote:** os anos de campeão desconhecido (1962/63, 1963/64, 1966/67 a 1970/71, 1973/74 a 1977/78, 1986/87, 2001/02 e 2002/03), os não disputados (1978 a 1986, 2003/04, 2010, 2011, 2012, 2014, 2021, 2024 e 2025), a 2026/27 (em andamento), as ligas regionais (a de N'Djaména ou do Chari-Baguirmi e as zonas das "Regional Leagues"), as copas, a supercopa e a 2ª divisão.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 2009/10 em diante a fase nacional, com só a final em 2013 e os resultados conhecidos em 2014/15); ogol (Campeonato do Chade: os jogos de 2013 e de 2018 a 2023, para conferir data e placar); Wikipédia (a lista de campeões do artigo en "Chad Premier League", 2ª fonte do campeão; a do fr "Championnat du Tchad de football", 3ª fonte; as tabelas dos artigos de temporada, 3ª fonte da tabela).

**Clubes:** o nome com a cidade ("Renaissance de N'Djaména", "Gazelle de Sarh"), porque há muitos homônimos; grafias de uma página a outra juntadas pela cidade e pela zona. Regras em `coleta/cha-1/clubes_cha.py`.

**Regras:** o placar é o da RSSSF (o oficial, quando ela dá o placar decidido fora de campo). A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e mata-mata, o campeão e o finalista em cima e os outros pela posição no grupo e pelos pontos. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1961/62 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Renaissance de N'Djaména | sem jogos (só o campeão) |
| 1964/65 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Renaissance de N'Djaména | sem jogos (só o campeão) |
| 1965/66 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Renaissance de N'Djaména | sem jogos (só o campeão) |
| 1971/72 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Yal Club | sem jogos (só o campeão) |
| 1972/73 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Yal Club | sem jogos (só o campeão) |
| 1987/88 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Elect-Sport de N'Djaména | sem jogos (só o campeão) |
| 1988/89 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Renaissance de N'Djaména | sem jogos (só o campeão) |
| 1989/90 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Elect-Sport de N'Djaména | sem jogos (só o campeão) |
| 1990/91 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Tourbillon FC | sem jogos (só o campeão) |
| 1991/92 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Elect-Sport de N'Djaména | sem jogos (só o campeão) |
| 1992/93 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Postel 2000 | sem jogos (só o campeão) |
| 1993/94 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Renaissance d'Abéché | sem jogos (só o campeão) |
| 1994/95 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Postel 2000 | sem jogos (só o campeão) |
| 1995/96 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS CotonTchad de N'Djaména | sem jogos (só o campeão) |
| 1996/97 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Tourbillon FC | sem jogos (só o campeão) |
| 1997/98 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS CotonTchad de N'Djaména | sem jogos (só o campeão) |
| 1998/99 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Renaissance d'Abéché | sem jogos (só o campeão) |
| 1999/00 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Tourbillon FC | sem jogos (só o campeão) |
| 2000/01 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Tourbillon FC | sem jogos (só o campeão) |
| 2005 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Renaissance de N'Djaména | sem jogos (só o campeão) |
| 2006 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Renaissance de N'Djaména | sem jogos (só o campeão) |
| 2007 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Renaissance de N'Djaména | sem jogos (só o campeão) |
| 2008 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Elect-Sport de N'Djaména | sem jogos (só o campeão) |
| 2009/10 | 4 | 2 (2) | 11 | 0 | 0 / 0 | Gazelle de N'Djaména | jogos incompletos (só um jogo da 1ª rodada e a final) |
| 2013 | 2 | 1 (1) | 1 | 0 | 0 / 0 | Foullah Edifice de N'Djaména | jogos incompletos (só a final) |
| 2014/15 | 12 | 14 (14) | 39 | 0 | 0 / 0 | Gazelle de N'Djaména | jogos incompletos (só 14 resultados conhecidos e a classificação final só com os pontos) |
| 2016 | 6 | 16 (16) | 46 | 0 | 1 / 0 | — | temporada não terminada |
| 2017 | 15 | 72 (72) | 178 | 0 | 2 / 0 | — | temporada não terminada |
| 2018 | 12 | 34 (34) | 101 | 0 | 2 / 0 | Elect-Sport de N'Djaména | 2 grupos + mata-mata |
| 2019 | 12 | 31 (31) | 150 | 4 | 2 / 0 | Elect-Sport de N'Djaména | 2 grupos + mata-mata |
| 2020 | 12 | 29 (29) | 95 | 2 | 1 / 0 | Gazelle de N'Djaména | 2 grupos + mata-mata |
| 2022 | 12 | 31 (31) | 128 | 0 | 2 / 0 | Elect-Sport de N'Djaména | 2 grupos + mata-mata |
| 2023 | 12 | 31 (31) | 117 | 1 | 2 / 0 | AS PSI | 2 grupos + mata-mata |
| 2025/26 | 12 | 132 (132) | 358 | 0 | 1 / 0 | Aiglons de N'Djaména | pontos corridos |

## Conferência e correções, edição a edição

### 1961/62

- a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos "presumably refer to winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league" (decisão do Guilherme: entram como a lista os dá)

### 1964/65

- a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos "presumably refer to winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league" (decisão do Guilherme: entram como a lista os dá)

### 1965/66

- a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos "presumably refer to winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league" (decisão do Guilherme: entram como a lista os dá)

### 1971/72

- a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos "presumably refer to winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league" (decisão do Guilherme: entram como a lista os dá)

### 1972/73

- a RSSSF só traz o campeão; a nota da lista diz que vários campeões antigos "presumably refer to winners of the Ligue de Chari Baguirmi (N'Djaména regional league) rather than a national league" (decisão do Guilherme: entram como a lista os dá)

### 1987/88

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá); a nota [*1] da lista cita uma notícia de que o Elect-Sport ganhou a final da Ligue de Chari Baguirmi contra o Renaissance (1-0, 30/07/1988)

### 1988/89

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1989/90

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1990/91

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1991/92

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1992/93

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1993/94

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1994/95

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1995/96

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1996/97

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1997/98

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1998/99

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 1999/00

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 2000/01

- a RSSSF só traz o campeão (não há página da temporada); a nota da lista diz que vários campeões antigos talvez sejam os da liga de N'Djaména (decisão do Guilherme: entram como a lista os dá)

### 2005

- a página da RSSSF (tsja05) só traz o campeão nacional ("National champions: Renaissance FC (N'Djaména)") e o jogo da Zona 6 (Sarh) do inter-regiões, que classifica para a fase nacional

### 2006

- a página da RSSSF (tsja06) só traz o campeão nacional ("National champions: Renaissance FC (N'Djaména)") e os jogos da Zona 6 (Sarh) do inter-regiões

### 2007

- a RSSSF só traz o campeão (não há página da temporada: a tsja07 dá 404)

### 2008

- a página da RSSSF (tsja08) só traz os 13 classificados das ligas regionais e o campeão ("National Championship [Nov 20 - Dec 1] Champions: Elect Sport (N'Djamena)"), sem jogos

### 2009/10

- jogos incompletos (só um jogo da 1ª rodada e a final)
- a página da RSSSF (tsja09, "National Championship") só traz um jogo da 1ª rodada (ASLAD de Moundou 5-2 AS Mairie de Moussoro, 27/12/2009) e a final (Gazelle 3-1 Renaissance d'Abéché, 03/01/2010)

### 2013

- jogos incompletos (só a final)
- a página da RSSSF só traz a final (Foullah Edifice 1-0 AS Clando de Bébédjia, 24/11) de um torneio de 12 clubes jogado de 17 a 24/11 em N'Djaména; o Elect-Sport d'Abéché foi um dos outros participantes
- ogol: 1 jogos casados (edição 82567 do ogol, 1 jogos)

### 2014/15

- "Elect-Sport 1-0 champions Sarh": o adversário é o AS Kokaga, o "AS Kokaga (champions Sarh)" da lista de participantes (clubes_cha.py).
- A Wikipédia en (artigo da temporada, "source: FTFA", atualizado em 15/06/2017) traz uma tabela com vitórias, empates, derrotas e gols, mas que não fecha: o Renaissance de N'Djaména com 25 jogos e 54 pontos (a RSSSF: 48), o AS Mirim e o FC Kebbi com 27 jogos e os mesmos números, o AS Wadi-Fira com 19, num campeonato de 22 rodadas; os pontos batem com a RSSSF em 7 dos 12 clubes. Fica a classificação da RSSSF, só com os pontos (decisão do Guilherme). O artigo também dá o Beadoum Monde (Gazelle, 28) como artilheiro: fica de fora (uma fonte só).
- jogos incompletos (só 14 resultados conhecidos e a classificação final só com os pontos)
- a LINAFOOT 2015, 1ª edição com 12 clubes (de 07/02/2015; parada por falta de dinheiro e retomada em agosto): a página só traz 14 resultados (quase todos do Renaissance de N'Djaména) e a classificação final só com os pontos (Gazelle 54); "later, the federation decided to inscribe Ascot and Renaissance for the African club competition following a controversy over a Gazelle player with contracts with two clubs" (a Wikipédia en diz que o AS CotonTchad chegou a ser proclamado campeão e depois o título voltou ao Gazelle); fica o Gazelle da lista

### 2016

- LINAFOOT 2016 suspensa por falta de dinheiro ("competition suspended for financial reasons") depois da 1ª fase da Zona de N'Djaména, sem a fase final; sem campeão (a lista da RSSSF: "abandoned")
- só a Zona de N'Djaména da 1ª fase tem jogos (15 e 1 não jogado; o Gazelle em 1º); a tabela da página é a classificação
- não jogado — Renaissance de N'Djaména Tourbillon FC (2016-08-10): Tourbillon FC dns
- decidido fora de campo — Foullah Edifice de N'Djaména Tourbillon FC (s/d): awarded 3-0; Tourbillon FC dns

### 2017

- O Gazelle de N'Djaména, 1º da Zona 1, foi excluído no início da fase final ("Gazelle dns and excluded", jogo n/p com o AS CotonTchad de N'Djaména): fica depois dos 11 clubes da fase final, com a campanha da Zona 1.
- Zona 2: o "Play off" Aslycod de Doba x Sonacim FC ("bt": o Lycod venceu, sem placar) entra no grupo da Zona 2; a Zona 2 classificou o AS CotonTchad de Moundou, o Lycod e o Abeilles du Mandoul (que não tem jogo na zona). Zona 3: só 3 jogos (o Eléphant de Zakouma também se classificou, sem jogo na zona).
- Championnat National 2016/17 abandonado na fase final ("tournament apparently abandoned"); sem campeão (a lista da RSSSF: "abandoned")
- a fase de zonas (Zona 1, N'Djaména, completa; Zonas 2 e 3 com poucos jogos) e a fase final de 11 clubes até o abandono, com a tabela dos resultados conhecidos (AS CotonTchad de N'Djaména em 1º); o Gazelle foi excluído no início da fase final; os 11 da fase final jogaram o campeonato de 2018 com o Gazelle
- corrigido — AS Lycod de Doba x Sonacim FC (None): o play-off da Zona 2 não tem data na página (ficava com a de 19/05, dos jogos de cima)
- decidido fora de campo — Renaissance de N'Djaména Tourbillon FC (2017-05-18): awarded 0-3; originally 2-2
- decidido fora de campo — Renaissance de N'Djaména 1-1 Foullah Edifice de N'Djaména (2017-05-21): awarded 0-3; originally 1-1
- decidido fora de campo — Tourbillon FC 1-0 Foullah Edifice de N'Djaména (2017-06-08): awarded 0-3; originally 1-0
- W.O./pontos para o mandante — AS Lycod de Doba Sonacim FC (s/d): bt
- W.O./pontos para o mandante — AS Wadi-Fira Ouaddaï FC (2017-05-13): bt
- não jogado — Gazelle de N'Djaména AS CotonTchad de N'Djaména (2017-10-07): Gazelle dns and excluded
- não jogado — Foullah Edifice de N'Djaména Renaissance de N'Djaména (2017-10-07): Renaissance dns

### 2018

- dois grupos de 6, semifinais, disputa do 3º lugar e final (15/09 a 07/10/2018)
- ogol: 34 jogos casados (edição 130093 do ogol, 34 jogos)

### 2019

- Na lista "Top goalscorers" da Wikipédia en o artilheiro é o Hassane Brahim (Elect-Sport, sem os gols) e no artigo da temporada o Goyam César (Avenir de Sarh, 10); a RSSSF diz "Topscorer: Brahim Hassan (TP Elect-Sport)", sem os gols: o artilheiro fica de fora (sem duas fontes com os gols).
- dois grupos de 6 e a final (09 a 25/06/2019, as datas da RSSSF; o ogol tem os mesmos dias em outubro, decisão do Guilherme: ficam as da RSSSF)
- ogol: 31 jogos casados (edição 141907 do ogol, 31 jogos)
- data diferente no ogol em 31 jogos: o mesmo dia, +4 mês(es) (RSSSF 2019-06-09 a 2019-06-25; ogol 2019-10-09 a 2019-10-25); ficam as da RSSSF

### 2020

- O ogol dá 0-0 em AS Mine de Faya x AS Santos de Moussoro (27/09), que a RSSSF dá como não jogado ("n/p"; a tabela conta 4 jogos de cada um), e em Espoir de Bongor x Or Noir de Doba e AS Mairie de Binder x Renaissance d'Abéché (06/10, 5ª rodada do grupo B), que a RSSSF lista sem resultado (" - "): os 0-0 do ogol parecem marcadores de jogo sem resultado; ficam os da RSSSF (os dois últimos fora do pacote).
- Djarabé de Moundou x Renaissance de N'Djaména (06/10): a RSSSF só diz que o Djarabé perdeu ("lt"); o ogol dá 0-1. Fica sem placar, como a RSSSF.
- dois grupos de 6 e a final (27/09 a 08/10/2020, todos os jogos em N'Djaména; a página da RSSSF se chama "Chad 2019/20", a lista diz 2020); o Foullah Edifice perdeu todos os jogos por W.O. (um jogador com duas licenças); dois jogos da 5ª rodada do grupo B sem resultado
- O ogol troca o mandante e o visitante (mesma data, placar espelhado) em 1 jogo (Gazelle de N'Djaména x Renaissance de N'Djaména (2020-10-08)); fica o mando da RSSSF.
- ogol: 28 jogos casados (edição 159098 do ogol, 31 jogos)
- tabela tsja2020:93 fora da conferência: tabela do grupo B depois da 4ª rodada (de 5): não é a final
- decidido fora de campo — AS CotonTchad de N'Djaména Foullah Edifice de N'Djaména (2020-09-27): awarded 3-0; originally 1-3
- não jogado — AS Mine de Faya AS Santos de Moussoro (2020-09-27)
- decidido fora de campo — AS Mirim de Mongo Foullah Edifice de N'Djaména (2020-09-29): awarded 3-0; originally 0-2
- decidido fora de campo — Foullah Edifice de N'Djaména AS Santos de Moussoro (2020-10-01): awarded 0-3; originally 5-1
- decidido fora de campo — Foullah Edifice de N'Djaména AS Mine de Faya (2020-10-03): awarded 0-3; originally 2-0
- decidido fora de campo — Foullah Edifice de N'Djaména Gazelle de N'Djaména (2020-10-05): awarded 0-3; originally 1-0
- W.O./pontos para o visitante — Djarabé de Moundou Renaissance de N'Djaména (2020-10-06): lt

### 2022

- O ogol chama o Gazelle de Sarh de "Gazelle FC" (com o código do Gazelle de N'Djaména) e o Espoir de Guéra de "Espoir De Bongor" (com o código do Espoir de Bongor) nos 9 jogos deles no grupo A; os placares e as datas batem com a RSSSF (clubes_cha.py liga os dois nomes em 2022).
- dois grupos de 6 e a final (03 a 17/07/2022, todos os jogos em N'Djaména)
- ogol: 31 jogos casados (edição 175333 do ogol, 31 jogos)

### 2023

- dois grupos de 6 e a final (12 a 23/07/2023; a página da RSSSF se chama "Chad 2022/23", a lista diz 2023)
- ogol: 31 jogos casados (edição 184133 do ogol, 31 jogos)

### 2025/26

- liga nacional de 12 clubes em pontos corridos (13/12/2025 a 06/06/2026), "which replaced the championship playoff of 2025"; o Foullah Edifice de Moussoro foi ao play-off do rebaixamento (resultado não publicado) e o Scorpion caiu
- decidido fora de campo — Scorpion de Faya Université de Moundou (2025-12-20): awarded 3-0
- decidido fora de campo — Scorpion de Faya Eléphant de Zakouma (2026-01-03): awarded 3-0
- decidido fora de campo — Eland de Derby Foullah Edifice de Moussoro (2026-01-24): awarded 3-0
- decidido fora de campo — Scorpion de Faya Foullah Edifice de Moussoro (2026-03-28): awarded 3-0
- decidido fora de campo — AS PSI Scorpion de Faya (2026-05-24): awarded 3-0

