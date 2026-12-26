# Campeonato Namibiano (1ª divisão) — coleta de dados

Gerado por `python coleta/nam-1/importar.py`. Pacote em `data/coleta/nam-1/pacote/`.

**Edições:** 36, de 1985 a 2025/26, como a lista de campeões da RSSSF (`namichamp.html`, "Number of Titles (including NNSL (since 1985), 36)"): todas com campeão, 6 da NNSL (1985 a 1990, antes da independência) e 30 desde 1991. Temporadas: ano civil de 1985 a 1996, 1997/98, 1999 e 2000 de ano civil, duas metades de 2001/02 em diante. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12.

**Decisões do Guilherme (23/12, opção A em todas):** começa em 1985, com a NNSL (a 1ª liga nacional, antecessora da Premier League); as ligas regionais do Sudoeste Africano (1961 a 1980), o SWA Championship de 1977 e a liga paralela de 1985 a 1989 (Central Football League / ASA) ficam de fora; a liga de transição de 2021 fica de fora; a temporada de jul/1997 a jul/1998 é a "1997/98" (a lista diz "1998"); os anos com dados parciais entram com o campeão e o que houver; em 2018/19 os jogos do Young African (expulso) ficam de fora e vale a tabela oficial, com 15 clubes.

**Fora do pacote:** as ligas regionais e o SWA Championship (1961 a 1980), a Central Football League (1985 a 1989), 1997, 2016/17, 2019/20 e 2021/22 (não disputados), a liga de transição de 2021, a 2026/27 (em andamento), os play-offs de acesso e rebaixamento (1990, 1991, 1992, 2013/14), as copas e a 2ª divisão.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1985 a 1996 só a tabela final, a tabela parcial, a ordem ou o campeão e os participantes, com 2 jogos em 1985 e o playoff do título de 1994; parte dos jogos de 1997/98 a 2004/05; a temporada inteira de 2005/06 em diante, menos 2011/12, só com a tabela); ogol (Liga Namibiana: os jogos de 2012/13 a 2024/25, sem 2016/17 e 2023/24, para conferir data e placar); Wikipédia (as listas de campeões do en e do fr, 2ª fonte do campeão; o vice de 2022/23 em diante; a lista de artilheiros do en; as tabelas dos artigos de temporada em inglês ou em francês, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF; os que mudaram de nome são um só, pelas notas das páginas; a franquia vendida (Bucks Buccaneers) é outro clube; nomes genéricos ou repetidos em outro país levam a cidade. Regras em `coleta/nam-1/clubes_nam.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1991, 3 de 1992 em diante). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1985 | 8 | 2 (2) | 7 | 0 | 0 / 0 | United Africa Tigers | jogos incompletos (só os 2 jogos da última rodada) |
| 1986 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Chelsea de Grootfontein | sem jogos (só a tabela final) |
| 1987 | 7 | 0 (0) | 0 | 0 | 0 / 0 | Black Africa | sem jogos (só a classificação incompleta) |
| 1988 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Blue Waters | sem jogos (só a tabela final) |
| 1989 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Black Africa | sem jogos (só a classificação incompleta) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Orlando Pirates de Windhoek | sem jogos (só o campeão) |
| 1991 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Eleven Arrows | sem jogos (só a tabela final) |
| 1992 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Ramblers de Windhoek | sem jogos (só a tabela final) |
| 1993 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Chief Santos | sem jogos (só a tabela final) |
| 1994 | 15 | 4 (4) | 10 | 0 | 0 / 0 | African Stars | jogos incompletos (só os 4 jogos do playoff do título) |
| 1995 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Black Africa | sem jogos (só a classificação incompleta) |
| 1996 | 15 | 0 (0) | 0 | 0 | 0 / 0 | Blue Waters | sem jogos (só a classificação incompleta) |
| 1997/98 | 12 | 133 (133) | 400 | 0 | 0 / 0 | Black Africa | jogos incompletos (131 dos 132 jogos com resultado; 4 sem placar) |
| 1999 | 12 | 119 (119) | 420 | 0 | 0 / 0 | Black Africa | jogos incompletos (119 dos 132 jogos) |
| 2000 | 14 | 168 (168) | 575 | 0 | 0 / 0 | Blue Waters | jogos incompletos (168 dos 182 jogos) |
| 2001/02 | 9 | 200 (200) | 677 | 0 | 0 / 0 | Liverpool de Okahandja | jogos incompletos (200 dos 240 jogos) |
| 2002/03 | 16 | 166 (166) | 513 | 0 | 0 / 0 | Chief Santos | jogos incompletos (164 dos 240 jogos com resultado; 23 sem placar) |
| 2003/04 | 16 | 185 (185) | 612 | 78 | 0 / 0 | Blue Waters | jogos incompletos (185 dos 240 jogos com resultado; 35 sem placar) |
| 2004/05 | 16 | 233 (233) | 671 | 0 | 0 / 0 | Civics | jogos incompletos (232 dos 240 jogos com resultado; 24 sem placar) |
| 2005/06 | 12 | 134 (134) | 434 | 0 | 1 / 0 | Civics | pontos corridos |
| 2006/07 | 12 | 132 (132) | 364 | 0 | 1 / 0 | Civics | pontos corridos |
| 2007/08 | 12 | 134 (134) | 326 | 213 | 1 / 0 | Orlando Pirates de Windhoek | pontos corridos |
| 2008/09 | 12 | 132 (132) | 366 | 0 | 1 / 0 | African Stars | pontos corridos |
| 2009/10 | 12 | 132 (132) | 349 | 176 | 1 / 0 | African Stars | pontos corridos |
| 2010/11 | 12 | 133 (133) | 314 | 76 | 1 / 0 | Black Africa | pontos corridos |
| 2011/12 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Black Africa | sem jogos (só a tabela final) |
| 2012/13 | 12 | 132 (132) | 341 | 0 | 1 / 0 | Black Africa | pontos corridos |
| 2013/14 | 12 | 135 (135) | 322 | 0 | 1 / 0 | Black Africa | pontos corridos |
| 2014/15 | 16 | 242 (242) | 604 | 0 | 1 / 0 | African Stars | pontos corridos |
| 2015/16 | 16 | 240 (240) | 579 | 0 | 1 / 0 | United Africa Tigers | pontos corridos |
| 2017/18 | 16 | 240 (240) | 601 | 0 | 1 / 0 | African Stars | pontos corridos |
| 2018/19 | 15 | 211 (211) | 547 | 0 | 1 / 0 | Black Africa | pontos corridos |
| 2022/23 | 16 | 242 (242) | 608 | 0 | 1 / 0 | African Stars | pontos corridos |
| 2023/24 | 16 | 240 (240) | 529 | 0 | 1 / 0 | African Stars | pontos corridos |
| 2024/25 | 16 | 244 (244) | 503 | 0 | 1 / 0 | African Stars | pontos corridos |
| 2025/26 | 16 | 241 (241) | 532 | 0 | 1 / 0 | African Stars | pontos corridos |

## Conferência e correções, edição a edição

### 1985

- A RSSSF dá a ordem do 5º ao 8º com Black Africa, Orlando Pirates e Benfica empatados (" 5.Black Africa / .Orlando Pirates / .Benfica / 8.Eleven Arrows"): os três ficam em 5º.
- jogos incompletos (só os 2 jogos da última rodada)
- a página só traz os 2 jogos da última rodada (20/out) e a tabela final parcial: os jogos e os pontos dos 4 primeiros e só a ordem do 5º ao 8º (Black Africa, Orlando Pirates e Benfica empatados em 5º)

### 1986

- a página só traz a tabela final ("Reported Final Table"), sem os jogos

### 1987

- a página só traz a tabela final parcial ("Top Final Table": do 1º ao 5º e os dois últimos) e uma tabela de 20/nov ("Reported Table (Nov 20)", com 20 a 26 jogos por clube), sem os jogos; o Sorrento Bucs e o Hungry Lions não caíram (a liga passou a 16 clubes em 1988)

### 1988

- a página só traz a tabela final ("Reported Final Table"), sem os jogos; ela mesma avisa que a tabela tem "arithmetically absurd records for various clubs" (3 vitórias a mais que derrotas, saldo total +41)

### 1989

- a página só traz a ordem final dos 16 clubes, sem números

### 1990

- A lista de campeões da RSSSF e a Wikipédia en ("Previous champions") dão o Orlando Pirates; a Wikipédia fr começa a lista em 1991.
- a página só traz as tabelas dos três grupos em 11/jul ("Reported Tables (Jul 11)", antes do fim da fase de grupos) e diz do playoff do título "no data available"; o campeão (Orlando Pirates) vem da página e da lista; o play-off de rebaixamento do começo de 1991 fica de fora

### 1991

- a página só traz a tabela de 3/out ("Reported Table (Oct 3)", com o campeão), sem os jogos; o Nampol caiu direto e o Sorento Bucs no play-off de rebaixamento (fora do pacote), em que o Civics ficou

### 1992

- a página só traz a tabela final, sem os jogos; o Black Africa e o Tigers ganharam o play-off de rebaixamento (fora do pacote) e ficaram

### 1993

- a página só traz a tabela final ("Reported Final Table"), sem os jogos; ela mesma avisa que os pontos do Young Ones e do Ramblers não fecham com as vitórias e os empates; o Eleven Arrows jogou como "Black Arrows"; os dois últimos não caíram (a liga passou a 15 clubes)

### 1994

- Final do playoff do título: 0-0 no tempo normal; na disputa de pênaltis, com 2-0 para o African Stars, o goleiro do Liverpool se recusou a continuar e a final foi dada ao Stars (ver CORRIGE). O 3º lugar (Ramblers 3-2 Tigers) e a final dão as quatro primeiras posições (ORDEM_FINAL); os outros vêm pela posição no grupo e pelos pontos.
- A Wikipédia pt (sem fontes, desatualizada) dá o Black Africa campeão; a RSSSF, a Wikipédia en e a fr dão o African Stars: fica a RSSSF.
- jogos incompletos (só os 4 jogos do playoff do título)
- a página só traz as tabelas finais dos três grupos (sem os jogos) e os 4 jogos do playoff do título; a final (0-0) foi dada ao African Stars porque o goleiro do Liverpool se recusou a continuar na disputa de pênaltis, com 2-0 para o Stars; o Eleven Arrows jogou como "Black Arrows"
- corrigido — African Stars x Liverpool de Okahandja (1994-10-29): a nota de baixo da página: 0-0 no tempo normal e a final dada ao African Stars
- decidido fora de campo — African Stars Liverpool de Okahandja (1994-10-29): match finished 0-0; abandoned at 2-0 in the penalty shoot-out (the Liverpool keeper refused to continue); awarded to African Stars

### 1995

- a página só traz o campeão (Black Africa), o 3º (Civics) e os outros participantes conhecidos, sem posição ("further participants not known")

### 1996

- "Explorers Eleven Arrows" (só na lista de participantes) fica como o Eleven Arrows (o Explorer XI não aparece depois de 1990); a conferir.
- a página só traz o campeão (Blue Waters), o 4º (Civics), os rebaixados (Namib Woestyn e Benfica) e os outros participantes, sem posição

### 1997/98

- A RSSSF dá 11 confrontos com o mesmo mando nos dois turnos (Liverpool de Okahandja x Blue Waters, Chief Santos x Young Ones de Windhoek, Blue Waters x African Stars, Blue Waters x Young Ones de Windhoek, Oshakati City x Civics, Chief Santos x Civics, Orlando Pirates de Windhoek x Young Ones de Windhoek, African Stars x Orlando Pirates de Windhoek, Oshakati City x Liverpool de Okahandja, Orlando Pirates de Windhoek x Desert Rollers e Desert Rollers x Liverpool de Okahandja); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- Os "Missing Matches" do fim da página ficam sem data (CONSERTA_TEXTO); a linha que repete o Blue Waters x Chief Santos abandonado de 25/abr sai (CORRIGE); "Rollers v Chief Santos [away win]" e "Liverpool v Blue Waters [home win]" (4/jul) entram só com o vencedor.
- jogos incompletos (131 dos 132 jogos com resultado; 4 sem placar)
- a tabela final é a "oficial", que a própria página diz estar errada (um gol pró a mais que contra; o saldo do Blue Waters não fecha com nenhum arranjo dos jogos)
- corrigido — Blue Waters x Chief Santos (None): linha que repete o jogo abandonado de 25/abr ("see Apr 25")
- abandonado/suspenso, sem valer — Liverpool de Okahandja Chief Santos (1997-10-04): Liverpool dns
- decidido fora de campo — Liverpool de Okahandja Chief Santos (1997-12-06): awarded 2-0 to Liverpool
- decidido fora de campo — Blue Waters Life Fighters (1998-04-18): awarded 2-0 to Blue Waters, Fighters dns
- abandonado/suspenso, sem valer — Blue Waters Chief Santos (1998-04-25): abandoned at 0-1 after penalty award to Blue Waters
- decidido fora de campo — Oshakati City Liverpool de Okahandja (1998-06-13): awarded 2-0 to Oshakati, Liverpool dns
- decidido fora de campo — Chief Santos Liverpool de Okahandja (1998-06-14): awarded 2-0 to Santos, Liverpool dns
- W.O./pontos para o visitante — African Stars Liverpool de Okahandja (s/d): lt; 2-3?
- W.O./pontos para o visitante — Desert Rollers Chief Santos (1998-07-04): lt; away win
- W.O./pontos para o mandante — Liverpool de Okahandja Blue Waters (1998-07-04): bt; home win

### 1999

- A RSSSF dá 1 confronto com o mesmo mando nos dois turnos (Orlando Pirates de Windhoek x Life Fighters, em 14/jun e 1/nov); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- jogos incompletos (119 dos 132 jogos)
- a página avisa que a tabela final tem "some obvious discrepancies with the given results"

### 2000

- jogos incompletos (168 dos 182 jogos)
- a página avisa que a tabela final "does not fit reported results"

### 2001/02

- A RSSSF dá 15 confrontos com o mesmo mando nos dois turnos (United Africa Tigers x Civics, African Stars x Touch & Go, Life Fighters x Young Ones de Windhoek, Hotflames x Touch & Go, Civics x Bee Bob Brothers, United Africa Tigers x Orlando Pirates de Windhoek, Liverpool de Okahandja x Orlando Pirates de Windhoek, Civics x Touch & Go, Ramblers de Windhoek x Black Africa, Ramblers de Windhoek x Hotflames, Liverpool de Okahandja x United Stars de Rundu, Liverpool de Okahandja x Touch & Go, African Stars x Ramblers de Windhoek, Blue Waters x Bee Bob Brothers e Life Fighters x United Stars de Rundu); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- O "Final Ranking" traz o Black Africa depois de uma linha em branco, sem a posição (30 jogos, 38 pontos): fica logo depois do 4º, com a observação; os 4 rebaixados vêm como "13. / . / . / ." e ficam todos em 13º.
- jogos incompletos (200 dos 240 jogos)
- a classificação é o "Final Ranking" da página: os pontos do 1º ao 3º, o 4º (Ramblers) sem números, a campanha do Black Africa (sem a posição; 38 pontos) e os 4 rebaixados (13º a 16º, sem a ordem); a tabela da página não tem as rodadas 12 a 15
- decidido fora de campo — Black Africa Touch & Go (2002-05-04): awarded 2-0, Touch & Go dns
- decidido fora de campo — Blue Waters Touch & Go (2002-05-05): awarded 2-0, Touch & Go dns

### 2002/03

- A RSSSF dá 4 confrontos com o mesmo mando nos dois turnos (Blue Waters x Eleven Arrows, Civics x United Africa Tigers, Liverpool de Okahandja x Friends de Rehoboth e Liverpool de Okahandja x Life Fighters); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- "Liverpool lost 0-3 at home (to Ramblers?)" fica de fora: a página não tem certeza do adversário.
- jogos incompletos (164 dos 240 jogos com resultado; 23 sem placar)
- W.O./pontos para o mandante — United Africa Tigers Friends de Rehoboth (2002-09-28): bt; data incerta
- W.O./pontos para o mandante — African Stars Life Fighters (2002-09-28): bt; data incerta
- abandonado/suspenso, sem valer — Ramblers de Windhoek Friends de Rehoboth (2002-10-18): abandoned at 1-0 in 2nd half due to light failure; will be replayed
- W.O./pontos para o visitante — Ramblers de Windhoek Friends de Rehoboth (s/d): lt; jogo repetido (o primeiro foi suspenso)
- não jogado — Liverpool de Okahandja Orlando Pirates de Windhoek (2002-11-03): match officials dns
- W.O./pontos para o visitante — Liverpool de Okahandja Orlando Pirates de Windhoek (2003-02-02): lt; replay or awarded?; by 2 goals?; data entre 02/02/2003 e 08/02/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — African Stars Young Ones de Windhoek (2003-02-01): bt; by 1 goal
- W.O./pontos para o visitante — Eleven Arrows Life Fighters (2003-02-01): lt; by 1 goal
- W.O./pontos para o mandante — United Africa Tigers Liverpool de Okahandja (2003-02-01): bt; by 2 goals
- W.O./pontos para o visitante — Liverpool de Okahandja Chief Santos (2003-02-08): lt; by 1 goal
- W.O./pontos para o visitante — Oshakati City Eleven Arrows (2003-02-08): lt; by 1 goal
- W.O./pontos para o mandante — Ramblers de Windhoek Cuca Tops (2003-02-08): bt; by 3 goals
- W.O./pontos para o mandante — Life Fighters African Stars (2003-02-08): bt; by 2 goals
- W.O./pontos para o visitante — Friends de Rehoboth Black Africa (2003-02-09): lt; by 3 goals
- W.O./pontos para o mandante — Oshakati City Blue Waters (2003-02-09): bt; by 1 goal
- W.O./pontos para o mandante — Benfica de Tsumeb Eleven Arrows (2003-02-09): bt; by 1 goal
- W.O./pontos para o mandante — Liverpool de Okahandja Cuca Tops (2003-02-09): bt; by 2 goals
- W.O./pontos para o mandante — Orlando Pirates de Windhoek African Stars (2003-02-09): bt; by 3 goals
- W.O./pontos para o mandante — United Africa Tigers Young Ones de Windhoek (2003-02-09): bt; by 4 goals

### 2003/04

- A RSSSF dá 11 confrontos com o mesmo mando nos dois turnos (Blue Waters x United Africa Tigers, Friends de Rehoboth x Oshakati City, Orlando Pirates de Windhoek x Benfica de Tsumeb, Blue Waters x Friends de Rehoboth, Eleven Arrows x Friends de Rehoboth, Life Fighters x African Stars, Liverpool de Okahandja x Oshakati City, Civics x African Stars, United Africa Tigers x Liverpool de Okahandja, My Dae Chiefs x Black Africa e Civics x Eleven Arrows); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- Rodadas 5 e 6: a página dá dois placares possíveis em 4 jogos ("1-0 or 2-1"): entram só com o resultado (CONSERTA_TEXTO).
- O Liverpool e o SK Windhoek se juntaram em 17/mai ("Liverpool merged with Sport Klub Windhoek"); o "Liverpool/SKW" do fim da temporada fica como o Liverpool de Okahandja.
- jogos incompletos (185 dos 240 jogos com resultado; 35 sem placar)
- W.O./pontos para o mandante — United Africa Tigers Friends de Rehoboth (2003-10-12): bt; inferred, played later
- W.O./pontos para o mandante — Friends de Rehoboth Oshakati City (2003-10-19): bt; by 2 goals
- W.O./pontos para o mandante — Civics Life Fighters (2003-10-25): bt; 1-0 or 2-1; data entre 25/10/2003 e 26/10/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Civics Ramblers de Windhoek (2003-10-25): bt; 3-1 or 2-0; data entre 25/10/2003 e 26/10/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Life Fighters African Stars (2003-10-25): bt; 3-2 or 2-1; data entre 25/10/2003 e 26/10/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Benfica de Tsumeb Liverpool de Okahandja (2003-10-25): bt; by 2 goals; data entre 25/10/2003 e 26/10/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Benfica de Tsumeb United Africa Tigers (2003-10-25): bt; by 1 goal; data entre 25/10/2003 e 26/10/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Liverpool de Okahandja Oshakati City (2003-10-25): bt; by 1 goal; data entre 25/10/2003 e 26/10/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Oshakati City United Africa Tigers (2003-10-25): bt; by 1 goal; data entre 25/10/2003 e 26/10/2003 (a página dá só o intervalo)
- W.O./pontos para o visitante — Liverpool de Okahandja Life Fighters (2003-11-07): lt; data entre 07/11/2003 e 08/11/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Eleven Arrows Black Africa (2003-11-07): bt; data entre 07/11/2003 e 08/11/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Benfica de Tsumeb Golden Bees (2003-11-07): bt; inferred; data entre 07/11/2003 e 08/11/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Eleven Arrows My Dae Chiefs (2003-11-09): bt
- W.O./pontos para o visitante — Life Fighters Orlando Pirates de Windhoek (2004-01-31): lt; data entre 31/01/2004 e 01/02/2004 (a página dá só o intervalo)
- W.O./pontos para o visitante — African Stars United Africa Tigers (2003-11-30): lt
- W.O./pontos para o mandante — Oshakati City My Dae Chiefs (2003-11-30): bt
- W.O./pontos para o mandante — Blue Waters Life Fighters (2004-02-07): bt
- W.O./pontos para o mandante — Benfica de Tsumeb African Stars (2004-02-07): bt
- W.O./pontos para o visitante — Golden Bees Orlando Pirates de Windhoek (2004-02-07): lt
- W.O./pontos para o mandante — Chief Santos Friends de Rehoboth (2004-02-07): bt
- W.O./pontos para o mandante — United Africa Tigers My Dae Chiefs (2004-02-07): bt
- W.O./pontos para o visitante — Blue Waters Ramblers de Windhoek (2004-02-08): lt
- W.O./pontos para o mandante — Eleven Arrows Life Fighters (2004-02-08): bt
- W.O./pontos para o visitante — United Africa Tigers Black Africa (2004-02-08): lt
- W.O./pontos para o mandante — Liverpool de Okahandja My Dae Chiefs (2004-02-08): bt
- W.O./pontos para o mandante — Chief Santos African Stars (2004-03-28): bt
- W.O./pontos para o visitante — My Dae Chiefs Life Fighters (2004-03-28): lt
- W.O./pontos para o mandante — Civics Black Africa (s/d): bt
- W.O./pontos para o visitante — African Stars Civics (2004-06-18): lt

### 2004/05

- A RSSSF dá 3 confrontos com o mesmo mando nos dois turnos (Ramblers de Windhoek x Civics, Ramblers de Windhoek x Benfica de Tsumeb e Ramblers de Windhoek x Chief Santos); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- O 11º (Golden Bees) foi ao play-off de acesso e rebaixamento e do 12º ao 16º a um play-off a mais ("Qualifying Playoff"), os dois fora do pacote: os seis caíram (SITUACAO_FIXA); o Friends ganhou o "Qualifying Playoff" e perdeu o play-off.
- jogos incompletos (232 dos 240 jogos com resultado; 24 sem placar)
- W.O./pontos para o mandante — Friends de Rehoboth Golden Bees (2004-10-10): bt
- W.O./pontos para o mandante — United Africa Tigers Golden Bees (2004-10-24): bt
- W.O./pontos para o mandante — Orlando Pirates de Windhoek Friends de Rehoboth (2004-10-31): bt
- W.O./pontos para o mandante — Life Fighters King Kauluma Palace (2004-10-31): bt
- W.O./pontos para o mandante — Eleven Arrows Deportivo Alaves de Rehoboth (2004-11-06): bt
- W.O./pontos para o visitante — Oshakati City United Africa Tigers (2004-11-06): lt
- W.O./pontos para o visitante — King Kauluma Palace Civics (2004-11-06): lt
- W.O./pontos para o mandante — Ramblers de Windhoek Benfica de Tsumeb (2004-11-06): bt
- W.O./pontos para o visitante — Life Fighters Orlando Pirates de Windhoek (2004-11-06): lt
- W.O./pontos para o mandante — Eleven Arrows Friends de Rehoboth (2004-11-07): bt
- W.O./pontos para o visitante — Oshakati City Civics (2004-11-07): lt
- W.O./pontos para o visitante — Golden Bees Orlando Pirates de Windhoek (2004-11-07): lt
- W.O./pontos para o mandante — Blue Waters Oshakati City (2004-11-13): bt
- W.O./pontos para o visitante — African Stars Ramblers de Windhoek (2004-11-13): lt
- W.O./pontos para o visitante — Deportivo Alaves de Rehoboth Civics (2004-11-13): lt
- W.O./pontos para o visitante — Friends de Rehoboth United Africa Tigers (2004-11-13): lt
- W.O./pontos para o mandante — Blue Waters King Kauluma Palace (2004-11-14): bt
- W.O./pontos para o mandante — Eleven Arrows Oshakati City (2004-11-14): bt
- W.O./pontos para o visitante — Friends de Rehoboth Civics (2004-11-14): lt
- W.O./pontos para o visitante — Deportivo Alaves de Rehoboth United Africa Tigers (2004-11-14): lt
- abandonado/suspenso, sem valer — Benfica de Tsumeb African Stars (2004-11-21): abandoned at 0-0 in 30'
- W.O./pontos para o mandante — Golden Bees Friends de Rehoboth (2005-01-30): bt
- decidido fora de campo — Life Fighters United Africa Tigers (2005-04-02): awarded 0-2; not played due to lack of security personnel

### 2005/06

- A RSSSF dá 1 confronto com o mesmo mando nos dois turnos (Ramblers de Windhoek x United Africa Tigers, em 12/nov e 27/mai); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- abandonado/suspenso, sem valer — Touch & Go United Africa Tigers (2006-02-04): abandoned at 0-1 in first half due to rain
- abandonado/suspenso, sem valer — Touch & Go United Africa Tigers (2006-02-18): abandoned due to rain; jogo repetido (o primeiro foi suspenso)

### 2006/07

- sem ocorrências

### 2007/08

- não jogado — Black Africa African Stars (2007-12-12): postponed after Black Africa (in the person of their assistent
- abandonado/suspenso, sem valer — Ramblers de Windhoek SK Windhoek (2008-03-02): abandoned at 2-0 in 35' due to rain

### 2008/09

- sem ocorrências

### 2009/10

- decidido fora de campo — Eleven Arrows United Stars de Rundu (2009-11-29): awarded 2-0; abandoned at 2-1 in 35', United Stars walked off

### 2010/11

- não jogado — Eleven Arrows United Africa Tigers (2010-09-25): Tigers dns
- decidido fora de campo — Orlando Pirates de Windhoek Blue Boys de Swakopmund (2011-03-19): awarded 3-0; abandoned at 3-0 in 75'; Blue Boys walked off

### 2011/12

- a página só traz a tabela final, sem os jogos

### 2012/13

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 3 jogos (Black Africa x African Stars, Civics x Orlando Pirates de Windhoek e FC Ongos, que a RSSSF chama de Tura Magic, x SK Windhoek); fica o mando da RSSSF.
- ogol: 129 jogos casados (edição 51783 do ogol, 132 jogos)

### 2013/14

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 4 jogos (African Stars x Ramblers de Windhoek, United Africa Tigers x African Stars, Black Africa x Ramblers de Windhoek e African Stars x United Africa Tigers; nos 4 o ogol também dá outra data, de 1 a 10 dias de diferença); fica o mando da RSSSF.
- Orlando Pirates de Windhoek x African Stars da rodada 1: a RSSSF dá o mesmo mando da rodada 12 e o ogol o mando ao contrário; fica o do ogol (CORRIGE).
- O 11º (Rundu Chiefs) perdeu o play-off de acesso e rebaixamento (fora do pacote) e caiu (SITUACAO_FIXA). O Ramblers vendeu a franquia à Universidade da Namíbia (o UNAM de 2014/15): ficam clubes separados.
- o play-off de acesso e rebaixamento (em Tsumeb) fica de fora; o African Stars foi expulso em 25/jul e readmitido em 27/ago
- ogol: 128 jogos casados (edição 73286 do ogol, 132 jogos)
- corrigido — African Stars x Orlando Pirates de Windhoek (2013-10-18): mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos (18/out e 2/jul), e o ogol dá este jogo com o mando ao contrário (mesma data e mesmo placar)
- corrigido — Orlando Pirates de Windhoek x African Stars (2014-05-06): os pontos dados (2-0, "later annulled") foram anulados; os 8 minutos que faltavam foram jogados em 2/jul (2-0), como a tabela conta
- data diferente no ogol — Black Africa x Civics: RSSSF 2014-03-26, ogol 2014-03-22; fica a da RSSSF
- data diferente no ogol — Ramblers de Windhoek x United Stars de Rundu: RSSSF 2014-05-31, ogol 2014-06-07; fica a da RSSSF
- data diferente no ogol — Black Africa x FC Ongos: RSSSF 2014-06-14, ogol 2014-06-07; fica a da RSSSF
- data diferente no ogol — African Stars x Blue Boys de Swakopmund: RSSSF 2014-06-14, ogol 2014-06-07; fica a da RSSSF
- data diferente no ogol — Eleven Arrows x Blue Waters: RSSSF 2014-06-14, ogol 2014-06-07; fica a da RSSSF
- data diferente no ogol — United Africa Tigers x Rundu Chiefs: RSSSF 2014-06-14, ogol 2014-06-07; fica a da RSSSF
- data diferente no ogol — Civics x Orlando Pirates de Windhoek: RSSSF 2014-06-14, ogol 2014-06-07; fica a da RSSSF
- data diferente no ogol — FC Ongos x Civics: RSSSF 2013-12-18, ogol 2013-12-07; fica a da RSSSF
- data diferente no ogol — FC Ongos x Blue Boys de Swakopmund: RSSSF 2014-02-22, ogol 2014-02-08; fica a da RSSSF
- data diferente no ogol — Blue Waters x Ramblers de Windhoek: RSSSF 2014-02-22, ogol 2014-02-08; fica a da RSSSF
- data diferente no ogol — United Africa Tigers x United Stars de Rundu: RSSSF 2014-02-22, ogol 2014-02-08; fica a da RSSSF
- data diferente no ogol — Civics x Eleven Arrows: RSSSF 2014-03-01, ogol 2014-02-08; fica a da RSSSF
- data diferente no ogol — Rundu Chiefs x Black Africa: RSSSF 2014-04-19, ogol 2014-02-08; fica a da RSSSF
- data diferente no ogol — Orlando Pirates de Windhoek x African Stars: RSSSF 2014-07-02, ogol 2014-02-08; fica a da RSSSF
- data diferente no ogol — Blue Boys de Swakopmund x Eleven Arrows: RSSSF 2014-05-10, ogol 2014-04-12; fica a da RSSSF
- data diferente no ogol — Black Africa x Blue Boys de Swakopmund: RSSSF 2014-06-08, ogol 2014-05-17; fica a da RSSSF
- abandonado/suspenso, sem valer — Orlando Pirates de Windhoek African Stars (2014-04-16): abandoned at 2-0 in 82' due to floodlight failure
- anulado — Orlando Pirates de Windhoek African Stars (2014-05-06): remaining 8'; African Stars dns; awarded 2-0; later annulled; jogo repetido (o primeiro foi suspenso)
- não jogado — Orlando Pirates de Windhoek African Stars (2014-06-17): remaining 8'; cancelled due to "ongoing consultations"

### 2014/15

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 9 jogos (Rebels de Windhoek x United Africa Tigers e Julinho Athletic x United Stars de Rundu em 1/nov, UNAM x Orlando Pirates de Windhoek em 8/nov, Civics x Julinho Athletic e Citizens de Windhoek x United Stars de Rundu em 16/nov, Benfica de Tsumeb x Mighty Gunners em 22/nov, Mighty Gunners x Benfica de Tsumeb em 14/mar e United Africa Tigers x Rebels de Windhoek e United Stars de Rundu x Julinho Athletic em 9/mai); fica o mando da RSSSF.
- Os 4 jogos de 1 a 3/mai (Black Africa x Citizens de Windhoek, UNAM x Civics, Black Africa x Civics e UNAM x Citizens de Windhoek): a RSSSF repete o mando do turno e o ogol dá o mando ao contrário; fica o do ogol (CORRIGE).
- O ogol repete 4 jogos do turno com dois ids (United Stars de Rundu x United Africa Tigers, Orlando Pirates de Windhoek x UNAM, Julinho Athletic x Civics e United Stars de Rundu x Citizens de Windhoek) e não tem 4 jogos do returno que a RSSSF traz (United Africa Tigers x United Stars de Rundu em 15/fev; Orlando Pirates de Windhoek x UNAM, Julinho Athletic x Civics e United Stars de Rundu x Citizens de Windhoek em 7 e 8/mar); a soma dos jogos da RSSSF fecha com a tabela final.
- ogol: 227 jogos casados (edição 87982 do ogol, 240 jogos)
- corrigido — Black Africa x Citizens de Windhoek (2015-05-01): mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos (10/dez e 1/mai), e o ogol dá este jogo com o mando ao contrário (mesma data e mesmo placar)
- corrigido — UNAM x Civics (2015-05-02): mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos (12/dez e 2/mai), e o ogol dá este jogo com o mando ao contrário (mesma data e mesmo placar)
- corrigido — Black Africa x Civics (2015-05-03): mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos (14/dez e 3/mai), e o ogol dá este jogo com o mando ao contrário (mesma data e mesmo placar)
- corrigido — UNAM x Citizens de Windhoek (2015-05-03): mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos (14/dez e 3/mai), e o ogol dá este jogo com o mando ao contrário (mesma data e mesmo placar)
- placar diferente no ogol — Civics x African Stars (2015-04-12): RSSSF 1-0, ogol 0-2; fica o da RSSSF
- abandonado/suspenso, sem valer — FC Ongos United Stars de Rundu (2014-12-06): abandoned at 4-1 in 65' due to heavy rain
- abandonado/suspenso, sem valer — Mighty Gunners Black Africa (2015-03-07): abandoned at 0-1 at half-time due to waterlogged pitch

### 2015/16

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 4 jogos (Citizens de Windhoek x UNAM em 19/nov; Civics x United Africa Tigers, United Stars de Rundu x Eleven Arrows e Orlando Pirates de Windhoek x African Stars em 31/jan); fica o mando da RSSSF.
- ogol: 236 jogos casados (edição 102294 do ogol, 240 jogos)

### 2017/18

- O ogol dá as datas de duas rodadas inteiras com 6 a 9 dias de diferença (22/out e 26/nov na RSSSF): fica a da RSSSF.
- ogol: 240 jogos casados (edição 125159 do ogol, 240 jogos)
- data diferente no ogol — Life Fighters x African Stars: RSSSF 2017-10-22, ogol 2017-10-28; fica a da RSSSF
- data diferente no ogol — Orlando Pirates de Windhoek x Civics: RSSSF 2017-10-22, ogol 2017-10-28; fica a da RSSSF
- data diferente no ogol — Chief Santos x Black Africa: RSSSF 2017-10-22, ogol 2017-10-28; fica a da RSSSF
- data diferente no ogol — Young Chiefs de Oshakati x Young African de Gobabis: RSSSF 2017-10-22, ogol 2017-10-28; fica a da RSSSF
- data diferente no ogol — Mighty Gunners x Eleven Arrows: RSSSF 2017-10-22, ogol 2017-10-28; fica a da RSSSF
- data diferente no ogol — Rundu Chiefs x Blue Waters: RSSSF 2017-10-22, ogol 2017-10-28; fica a da RSSSF
- data diferente no ogol — United Africa Tigers x UNAM: RSSSF 2017-10-22, ogol 2017-10-28; fica a da RSSSF
- data diferente no ogol — FC Ongos x Citizens de Windhoek: RSSSF 2017-10-22, ogol 2017-10-28; fica a da RSSSF
- data diferente no ogol — Blue Waters x FC Ongos: RSSSF 2017-11-26, ogol 2017-11-17; fica a da RSSSF
- data diferente no ogol — Eleven Arrows x United Africa Tigers: RSSSF 2017-11-26, ogol 2017-11-17; fica a da RSSSF
- data diferente no ogol — Chief Santos x Life Fighters: RSSSF 2017-11-26, ogol 2017-11-17; fica a da RSSSF
- data diferente no ogol — Young Chiefs de Oshakati x Orlando Pirates de Windhoek: RSSSF 2017-11-26, ogol 2017-11-17; fica a da RSSSF
- data diferente no ogol — Citizens de Windhoek x Rundu Chiefs: RSSSF 2017-11-26, ogol 2017-11-17; fica a da RSSSF
- data diferente no ogol — UNAM x Mighty Gunners: RSSSF 2017-11-26, ogol 2017-11-17; fica a da RSSSF
- data diferente no ogol — Young African de Gobabis x Civics: RSSSF 2017-11-26, ogol 2017-11-17; fica a da RSSSF
- data diferente no ogol — Black Africa x African Stars: RSSSF 2017-11-28, ogol 2017-11-17; fica a da RSSSF
- data diferente no ogol — Rundu Chiefs x Mighty Gunners: RSSSF 2018-01-27, ogol 2017-12-02; fica a da RSSSF
- data diferente no ogol — Orlando Pirates de Windhoek x UNAM: RSSSF 2017-12-06, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — African Stars x FC Ongos: RSSSF 2017-12-07, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — Civics x United Africa Tigers: RSSSF 2017-12-08, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — Life Fighters x Citizens de Windhoek: RSSSF 2017-12-09, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — Black Africa x Blue Waters: RSSSF 2017-12-09, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — Young African de Gobabis x Eleven Arrows: RSSSF 2017-12-09, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — Young Chiefs de Oshakati x Mighty Gunners: RSSSF 2017-12-09, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — Chief Santos x Rundu Chiefs: RSSSF 2018-02-03, ogol 2018-12-08; fica a da RSSSF
- data diferente no ogol — Life Fighters x UNAM: RSSSF 2017-12-10, ogol 2018-12-10; fica a da RSSSF
- data diferente no ogol — Orlando Pirates de Windhoek x Citizens de Windhoek: RSSSF 2017-12-10, ogol 2018-12-10; fica a da RSSSF
- data diferente no ogol — Black Africa x Eleven Arrows: RSSSF 2017-12-10, ogol 2018-12-10; fica a da RSSSF
- data diferente no ogol — Young African de Gobabis x Blue Waters: RSSSF 2017-12-10, ogol 2018-12-10; fica a da RSSSF
- data diferente no ogol — Chief Santos x Mighty Gunners: RSSSF 2017-12-10, ogol 2018-12-10; fica a da RSSSF
- data diferente no ogol — Civics x FC Ongos: RSSSF 2017-12-10, ogol 2018-12-10; fica a da RSSSF
- data diferente no ogol — African Stars x United Africa Tigers: RSSSF 2017-12-12, ogol 2018-12-10; fica a da RSSSF
- data diferente no ogol — Young Chiefs de Oshakati x Rundu Chiefs: RSSSF 2018-02-04, ogol 2018-12-10; fica a da RSSSF
- data diferente no ogol — United Africa Tigers x Orlando Pirates de Windhoek: RSSSF 2017-12-15, ogol 2018-12-16; fica a da RSSSF
- data diferente no ogol — FC Ongos x Life Fighters: RSSSF 2017-12-16, ogol 2018-12-16; fica a da RSSSF
- data diferente no ogol — Blue Waters x African Stars: RSSSF 2017-12-16, ogol 2018-12-16; fica a da RSSSF
- data diferente no ogol — Eleven Arrows x Civics: RSSSF 2017-12-16, ogol 2018-12-16; fica a da RSSSF
- data diferente no ogol — Mighty Gunners x Black Africa: RSSSF 2017-12-16, ogol 2018-12-16; fica a da RSSSF
- data diferente no ogol — Rundu Chiefs x Young African de Gobabis: RSSSF 2017-12-16, ogol 2018-12-16; fica a da RSSSF
- data diferente no ogol — Citizens de Windhoek x Young Chiefs de Oshakati: RSSSF 2017-12-16, ogol 2018-12-16; fica a da RSSSF
- data diferente no ogol — UNAM x Chief Santos: RSSSF 2017-12-16, ogol 2018-12-16; fica a da RSSSF
- data diferente no ogol — United Africa Tigers x Life Fighters: RSSSF 2017-12-17, ogol 2018-12-17; fica a da RSSSF
- data diferente no ogol — FC Ongos x Orlando Pirates de Windhoek: RSSSF 2017-12-17, ogol 2018-12-17; fica a da RSSSF
- data diferente no ogol — Blue Waters x Civics: RSSSF 2017-12-17, ogol 2018-12-17; fica a da RSSSF
- data diferente no ogol — Eleven Arrows x African Stars: RSSSF 2017-12-17, ogol 2018-12-17; fica a da RSSSF
- data diferente no ogol — Mighty Gunners x Young African de Gobabis: RSSSF 2017-12-17, ogol 2018-12-17; fica a da RSSSF
- data diferente no ogol — Rundu Chiefs x Black Africa: RSSSF 2017-12-17, ogol 2018-12-17; fica a da RSSSF
- data diferente no ogol — Citizens de Windhoek x Chief Santos: RSSSF 2017-12-17, ogol 2018-12-17; fica a da RSSSF
- data diferente no ogol — UNAM x Young Chiefs de Oshakati: RSSSF 2017-12-17, ogol 2018-12-17; fica a da RSSSF
- decidido fora de campo — United Africa Tigers Citizens de Windhoek (2017-10-21): awarded 0-3
- decidido fora de campo — United Africa Tigers UNAM (2017-10-22): awarded 0-3

### 2018/19

- O ogol chama o Okahandja United de "Liverpool Okahandja" (com o código do Liverpool): fica o nome da RSSSF e da Wikipédia; a identidade dos dois clubes fica para a revisão.
- o Young African foi expulso em 21/jan (escalou um jogador com documentos falsos na temporada anterior) e teve todos os resultados anulados: os jogos dele ficam de fora e vale a tabela oficial, com 15 clubes; ninguém caiu (não houve 2ª divisão e os 16 entraram na 2022/23)
- ogol: 210 jogos casados (edição 135670 do ogol, 210 jogos)
- 9 jogos do Young African de Gobabis fora do pacote: expulso em 21/jan, com todos os resultados anulados (escalou na temporada anterior um jogador com documentos falsos); vale a tabela oficial, com 15 clubes (decisão do Guilherme, 23/12/2026)
- abandonado/suspenso, sem valer — Young Brazilians Orlando Pirates de Windhoek (2019-02-09): abandoned at 1-0 in 2nd half

### 2022/23

- ogol: 240 jogos casados (edição 184196 do ogol, 240 jogos)
- abandonado/suspenso, sem valer — Civics Okahandja United (2023-01-21): abandoned at 1-1 in 50' due to inclement weather
- abandonado/suspenso, sem valer — Mighty Gunners Young African de Gobabis (2023-03-11): abandoned at 2-1 due to poor light
- decidido fora de campo — Orlando Pirates de Windhoek Life Fighters (2023-04-08): awarded 0-3, Orlando Pirates dns
- decidido fora de campo — Julinho Athletic Citizens de Windhoek (2023-04-30): awarded 3-0, Citizens dns

### 2023/24

- decidido fora de campo — Eeshoke Chula Chula Young Brazilians (2024-02-17): awarded 3-0, Young Brazilians dns

### 2024/25

- "Civics" (rodadas 1 a 7) e "Bucks Buccaneers" (da 8ª em diante) são o mesmo clube: "Orlando Pirates purchased the premier league status of Civics but initially played as Civics before being renamed Bucks Buccaneers after round 7"; o Civics de antes (que foi para a 2ª divisão) fica separado, como as franquias vendidas do zim-1. O Julinho Sporting passou a se chamar Julinho Athletic depois da 7ª rodada.
- ogol: 240 jogos casados (edição 209393 do ogol, 240 jogos)
- placar diferente no ogol — King Kauluma Palace x FC Ongos (2024-12-22): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- data diferente no ogol — King Kauluma Palace x United Africa Tigers: RSSSF 2025-03-08, ogol 2025-03-03; fica a da RSSSF
- abandonado/suspenso, sem valer — King Kauluma Palace United Africa Tigers (2024-12-21): abandoned at 1-0 in second half due to bad weather
- abandonado/suspenso, sem valer — Cuca Tops Mighty Gunners (2024-12-22): abandoned at 0-0 at half-time due to bad weather
- abandonado/suspenso, sem valer — Khomas NAMPOL Mighty Gunners (2025-02-09): abandoned at 0-0 in second half due to heavy rain
- abandonado/suspenso, sem valer — Young African de Gobabis Mighty Gunners (2025-04-05): abandoned at 1-0 due to poor light
- decidido fora de campo — King Kauluma Palace Bucks Buccaneers (2025-04-27): awarded 3-0; originally 0-0, Bucks fielded suspended player (Gerland Kaengurora)

### 2025/26

- abandonado/suspenso, sem valer — Okahandja United Young African de Gobabis (2025-11-23): abandoned at 1-0 in 53' due to fighting
- decidido fora de campo — Young African de Gobabis Rundu Chiefs (2025-11-30): awarded 3-0; originally 0-2; Rundu Chiefs fielded player without valid work permit
- decidido fora de campo — Julinho Athletic Eeshoke Chula Chula (2026-01-31): awarded 3-0; originally 2-3, Chula Chula fielded suspended player

