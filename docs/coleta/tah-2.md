# Coleta: Segunda Divisão Taitiana (`tah-2`)

Gerado por `python coleta/tah-2/importar.py`. Pacote em `data/coleta/tah-2/pacote/`.

## Resumo

- 31 edições (1965 a 2025/26), 24 com jogos; 1995 jogos, 8715 gols, 4580 com autor; 48 clubes.
- Escopo aprovado pelo Guilherme em 23/12/2026 (docstring de `coleta/tah-2/importar.py`): só a 2ª divisão de Tahiti; playoffs mistos e barragens com a 1ª divisão como fase final; campeão = o 1º da 2ª divisão, mesmo time B sem direito ao acesso; Mooréa e as outras ilhas fora.
- Pontuação: 3-2-1 (vitória, empate, derrota) em 1969-1971 e 2007/08; 4-2-1 nos outros anos com tabela. A classificação traz os pontos oficiais; `ajuste_pontos` = bônus e punições.

## Fontes

- **RSSSF** (`data/coleta/tah-2/rsssf/`, cópias das páginas da tah-1 e a tahiti65 baixada na pesquisa): tabelas e jogos da 2ª divisão no fim de cada página de temporada; as barragens e os playoffs mistos na seção da 1ª divisão.
- **FTF** (`data/coleta/tah-2/ftf/`, `baixar_ftf.py`; `ftf.py` lê): o calendário oficial de 2015/16 a 2025/26 (data, estádio, placar, W.O.), o play-in, o play-down e as barragens; o "Classement" da FTF é a tabela oficial (de 2017/18 em diante). Os autores dos gols (com o minuto) vêm da página de cada jogo da FTF (`ftf_jogos.py`, cache em `data/cache/ftf-tah/`, resumo em `ftf/gols_*.json`), quando a cronologia fecha com o placar e com o resumo dos autores da página (revisão de 25/12/2026); uma grafia só por jogador nas três ligas do Taiti (a da RSSSF, sem olhar acento, hífen e espaço) e o gol da ficha desativada da FTF ("Ne Pas Utilisé") sem autor (revisão de 29/12/2026, RC5-383 e RC5-384).
- **Wikipédia** (`data/coleta/tah-2/wikipedia/liga.wiki`, "Tahiti Ligue 2"): só para conferir; a lista de campeões mistura os de Mooréa (Temanava, Tiare Tahiti) com os de Tahiti.

## Decisões

Do escopo (aprovado pelo Guilherme em 23/12/2026, a recomendação da pesquisa):

- só a 2ª divisão da ilha de Tahiti, de 1965 a 2025/26, numa parte só (alternativa A); Mooréa, Huahine, Raiatea, Nuku Hiva e as Marquesas fora, como na tah-1; a Deuxième Division / Division 3 e as copas da 2ª divisão fora
- anos só com o campeão ou o promovido entram como "só o campeão": 1965, 1968 (o promovido Arue), 1985, 1999/00, 2001/02 e 2002/03 (o promovido Tamarii Faa'a)
- campeão = o 1º da tabela final, mesmo time B sem direito ao acesso (AS Tefana B em 2014/15, 2015/16, 2022/23 e 2024/25), com o promovido na observação
- playoffs mistos (2008/09, 2009/10, 2011/12, 2012/13, 2013/14, 2014/15) e barragens com a 1ª divisão como fase final
- times B e 2 como um clube à parte com o sufixo "B" ("AS Tefana B", o nome da tah-copa)
- 2019/20: campeão o Excelsior, pela média de pontos da RSSSF (a tabela que vale nessa temporada); os jogos com placar da FTF; "jogos incompletos"
- 2017/18 a 2025/26: a FTF é a fonte principal (jogos e o classement), conferida com a tabela da RSSSF; em 2023/24, a única com os jogos nas duas, vale a FTF

Do agente (onde a pesquisa não dizia; a opção mais conservadora):

- 2003/04 (só os dois promovidos, Central Sport e Vairao) e 2004/05 (só o líder do meio da temporada): sem campeão (D-31); 2011/12 (só a tabela do playoff misto): sem campeão
- nos anos com playoff misto, o campeão é o 1º da fase da própria 2ª divisão; a classificação segue a fase regular, com a ordem do grupo do rebaixamento / play-down (e do play-in, só da 2ª, em 2020/21) para quem jogou essas fases; os clubes da 1ª divisão não entram na classificação
- as barragens com a 3ª divisão (1969-1971 e 2016/17) entram também, como fase final
- jogos dos clubes que desistiram (Teva FC 2018/19, Vaiete 2019/20, Mataiea B e Pirae B 2021/22, Pirae B 2022/23): "n/p", com o placar de campo na observação (a FTF e a RSSSF os tiraram da tabela)
- 2021/22: o Arue x Dragon B de 08/04 (1-2), jogado de novo em 07/05 (4-3), fica "n/p"; o Vaiete x Arue de 03/07 (2-2) vale (está no classement da FTF; a RSSSF o dá como anulado); o classement da FTF conta os W.O. sem os 3 gols
- 2022/23: o Arue x Manu-Ura que a RSSSF dá como anulado vale (FTF)
- 1965: a classificação traz o top-3 da RSSSF sem números (como o 1968 da tah-1); 1999/00 e 2001/02: campeão e vice
- "A.S.P.T." (1969-1971) = AS PTT (a RSSSF: "A.S.P.T. aka A.S. Postes"); "Paea" (1969-1971) = AS Manu-Ura
- W.O. da FTF ("(FORF)"): "awd" com o placar dado (3-0)
- rodada com intervalo de datas ("Round 14 [Feb 15-17]", 2007/08): os jogos ficam sem data, com o intervalo na observação

## Correções

- `tahiti2024`, linha 396: "16   9  5  4  51-21" -> "16   9  3  4  51-21": Excelsior com 9+5+4 = 18 jogos numa tabela de 16: a FTF dá 9 vitórias, 3 empates e 4 derrotas (46 pontos, a conta certa no 4-2-1).
- `tahiti2024`, linha 577: "16   9  5  4  51-21" -> "16   9  3  4  51-21": a mesma tabela, repetida no fim da seção.
- `tahiti09 / 791`: a nota "[awarded 0-3; originally 4-0, Vénus fielded ineligible player]" termina na linha de baixo.
- `tahiti09 / 792`: a nota "fielded ineligible player" ao lado é o fim da nota do Vénus x Vaiari Nui, de cima.
- `tahiti09 / 795`: a RSSSF: "awarded 1-0 loss to Roniu and 0-1 loss to Arue (fielded player under 16); originally 1-2" e "2 more losses than wins due to award Roniu vs Arue in round 1"; a nota corre ao lado das duas linhas de baixo; a tabela conta o 1-0 nos gols.
- `tahiti09 / 797`: a nota "originally 1-2]" ao lado é o fim da nota do Roniu x Arue, de cima.
- `tahiti2010 / 804`: a nota "due to unplayable pitch]" ao lado é o fim da nota do Aorai x Jeunes Tahitiens (abandonado), de cima.
- `2021-2022_ligue_2 / 13045`: a FTF lista o Arue x Dragon B da 5ª rodada do returno duas vezes (08/04, 1-2, e 07/05, 4-3); o classement da FTF e a tabela da RSSSF contam só o de 07/05.
- `2021-2022_ligue_2 / 13308`: só a nota: o placar da FTF fica (fonte principal).

## Edição a edição

| Temporada | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Observação |
|---|---|---|---|---|---|---|---|---|
| 1965 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | AS PTT | AS Racing | a RSSSF chama a Première Division de "second level" e dá só o top-3 ("1.Postes 2.Racing 3.Fei-Pi"), os três empatados em pontos; o Postes (AS PTT) campeão e promovido pelo goal average; o Racing tinha subido da Deuxième Division em 1964 |
| 1968 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | AS Arue | - | a RSSSF dá só o promovido: "Arue (full name: Tamarii Nahiti d'Arue)"; entra como campeão (escopo de 23/12) |
| 1969 | jogos incompletos: pontos corridos (7 clubes) + barragem com a 1ª divisão + barragem com a 3ª divisão; 3 pontos por vitória, 2 por empate e 1 por derrota | 4 | 4 | 13 | 0 | AS Racing | AS Manu-Ura | só a tabela final ("Reported Final Table") e as barragens; o Racing subiu; o Paea (AS Manu-Ura) perdeu a barragem com o Arue e os dois ficaram onde estavam; o Papeari perdeu a barragem com o Tautira (da Deuxième Division) e caiu; Papeari com 1 ponto a menos |
| 1970 | jogos incompletos: pontos corridos (8 clubes) + barragem com a 1ª divisão + barragem com a 3ª divisão; 3 pontos por vitória, 2 por empate e 1 por derrota | 3 | 3 | 15 | 0 | AS Manu-Ura | AS Vaiete | só a tabela final e as barragens; o Paea (AS Manu-Ura) subiu; o Vaiete ganhou a barragem com o Racing e subiu também; a volta da barragem com a Deuxième Division (Z'Alamort x Tautira) não tem resultado na RSSSF ("unk"; os dois ficaram onde estavam) |
| 1971 | jogos incompletos: pontos corridos (8 clubes) + barragem com a 1ª divisão + barragem com a 3ª divisão; 3 pontos por vitória, 2 por empate e 1 por derrota | 8 | 8 | 39 | 0 | AS Excelsior | AS PTT | só a tabela final e as barragens; Excelsior e A.S.P.T. (AS PTT) subiram; a Entente Tefana/CSA ganhou a barragem com o Paea (AS Manu-Ura, da 1ª divisão) e subiu; nas barragens com a Deuxième Division todos ficaram onde estavam |
| 1985 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | AS Juventus | - | a RSSSF dá só o campeão ("Champions 1985 ... Première Division: AS Juventus") |
| 1999/00 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | AS Mataiea | Central Sport | a RSSSF dá só os promovidos: "Mataiea (champions of Division 1) and AS Central Sport (runners-up)" |
| 2001/02 | jogos incompletos: só o campeão e o vice da liga + barragem com a 1ª divisão | 1 | 1 | 6 | 0 | AS Jeunes Tahitiens | AS Fei Pi | a RSSSF dá o campeão ("Jeunes Tahitiens (D1 champions)") e o vice ("Fei-Pi (2nd level runners-up)"); com a 1ª divisão reduzida a 10 clubes, o Fei-Pi jogou a barragem com o Matavai (último da 1ª), ganhou e subiu também |
| 2002/03 | só o campeão (sem jogos nem tabela) | 0 | 0 | 0 | 0 | AS Tamarii Faa'a | - | a RSSSF dá só os 12 participantes (AS Punaruu, AS Excelsior, AS Aorai, AS Vaiete, AS Toanui, AS Tamarii Faa'a, AS Vairao, AS Matavai, AS Papenoo, AS Papara, AS Mataiea, AS Phénix Punaauia) e o promovido, o Tamarii Faa'a, que entra como campeão (escopo de 23/12; a Wikipédia também o dá) |
| 2003/04 | sem jogos nem tabela | 0 | 0 | 0 | 0 | - | - | sem campeão (D-31): a RSSSF dá só os promovidos, "Central and Vairao", sem dizer quem foi o campeão (a Wikipédia dá "unknown") |
| 2004/05 | jogos incompletos: pontos corridos (um jogo conhecido) | 1 | 1 | 2 | 0 | - | - | sem campeão (D-31): a RSSSF tem um jogo (11/03) e o "Top of Table" do meio da temporada (1. Taravao AC; 2-4. Olympique de Mahina, Aorai e Punaruu), sem a tabela final; "two clubs to be promoted" (a Wikipédia dá "unknown") |
| 2005/06 | pontos corridos (12 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota | 132 | 132 | 497 | 0 | AS Vénus | AS Vairao |  |
| 2006/07 | pontos corridos (12 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota | 131 | 131 | 507 | 0 | AS Aorai | AS Jeunes Tahitiens |  |
| 2007/08 | pontos corridos (12 clubes); 3 pontos por vitória, 2 por empate e 1 por derrota | 132 | 132 | 578 | 0 | AS Vaiete | AS Excelsior | pontuação 3-2-1 nesta temporada ("points system changed from 4-2-1 to 3-2-1") |
| 2008/09 | fase regular (10 clubes) + playoff de acesso misto com a 1ª divisão (8 clubes) + grupo do rebaixamento (6 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota | 177 | 177 | 568 | 169 | AS Tamarii Punaruu | AS Aorai | os 4 primeiros jogaram o playoff de acesso com os 4 últimos da 1ª divisão (bônus de 4, 2 e 1 ponto pela fase regular); o Vénus subiu; os outros 6 jogaram o grupo do rebaixamento somando a fase regular; o AS Papara não se inscreveu |
| 2009/10 | fase regular (10 clubes) + playoff de acesso misto com a 1ª divisão (8 clubes) + play-down (5 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota | 169 | 169 | 565 | 0 | AS Vairao | Central Sport | os 5 primeiros jogaram o "Playin" com os 3 últimos da 1ª divisão; Excelsior, Vairao e Central Sport subiram; os outros 5 jogaram o "Playdown"; bônus por obrigações com treinadores, árbitros e categorias de base |
| 2011/12 | jogos incompletos: playoff de acesso misto com a 1ª divisão (7 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota | 0 | 0 | 0 | 0 | - | - | sem campeão (D-31): a RSSSF tem só a tabela do playoff de acesso misto (o Olympic Mahina subiu), sem a tabela da 2ª divisão |
| 2012/13 | jogos incompletos: fase regular (8 clubes) + playoff de acesso misto com a 1ª divisão (14 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota | 89 | 89 | 462 | 0 | AS Taravao AC | AS Excelsior | a 2ª divisão ("Ligue Vini") em turno único; depois os 8 jogaram a "Super Ligue Vini" com os 6 últimos da 1ª ("Ligue Mana"), que parou antes do fim (os jogos que faltavam ficaram sem resultado); ficaram na Ligue Mana de 2013/14 Pirae, Vénus e Olympic Mahina (da 1ª) e subiram Excelsior e Vairao; o Taravao AC, 1º da Ligue Vini, não subiu |
| 2013/14 | jogos incompletos: fase regular (9 clubes) + playoff de acesso misto com a 1ª divisão (13 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota | 36 | 36 | 123 | 0 | AS Aorai | AS Arue | a fase 2, mista com os da 1ª divisão, só tem a tabela de 1º de maio na RSSSF; o Central Sport subiu; o Tamarii Punaruu não subiu porque a seleção sub-17 entrou na 1ª divisão |
| 2014/15 | fase regular (9 clubes) + playoff de acesso misto com a 1ª divisão (11 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota | 91 | 91 | 381 | 0 | AS Tefana B | AS Aorai | o AS Tefana B, 1º, não tinha direito ao acesso; os 9 jogaram o playoff de acesso com o Vénus e o Excelsior, da 1ª; o Aorai subiu; "distribution of bonus points or point deductions not known" (o Tamarii Punaruu com 3 pontos) |
| 2015/16 | pontos corridos (9 clubes, três turnos) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota | 109 | 109 | 492 | 450 | AS Tefana B | AS Arue | o AS Tefana B, 1º, não tinha direito ao acesso; o Arue subiu e o Olympic Mahina ganhou a barragem com o Taiarapu (que acabou ficando na 1ª, ampliada para 10 clubes); jogos da FTF (acrescentados em 23/12/2026), tabela da RSSSF (a FTF não tem os pontos de bônus: ela inverte o 2º e o 3º, e o 7º e o 8º) |
| 2016/17 | pontos corridos (8 clubes, três turnos) + barragem com a 3ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota | 85 | 85 | 376 | 332 | AS Tamarii Punaruu | AS Tefana B | o Tamarii Punaruu e o Aorai subiram; o Papenoo, último, ganhou a barragem com o Central Sport B (3ª divisão); jogos da FTF (acrescentados em 23/12/2026; 4 W.O. com 3-0), tabela da RSSSF |
| 2017/18 | pontos corridos (8 clubes, três turnos) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota | 85 | 85 | 402 | 371 | AS Jeunes Tahitiens | AS Arue | o Jeunes Tahitiens subiu; o Arue ganhou a barragem com o Aorai nos pênaltis e subiu também |
| 2018/19 | pontos corridos (9 clubes, três turnos) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota | 121 | 121 | 571 | 493 | AS Taravao AC | AS Olympic Mahina | o Taravao AC subiu; o Olympic Mahina ganhou a barragem com o Arue e subiu também; o AS Teva FC desistiu |
| 2019/20 | jogos incompletos: pontos corridos (8 clubes, turno e returno); 4 pontos por vitória, 2 por empate e 1 por derrota | 58 | 58 | 266 | 248 | AS Excelsior | AS Arue | temporada parada pela covid-19: a RSSSF fecha a tabela pela média de pontos por jogo (o Excelsior, com 3,50, campeão; o Arue também subiu, com a 1ª divisão ampliada para 12 clubes); o Vaiete desistiu |
| 2020/21 | fase regular (13 clubes, turno único) + play-in (7 clubes) + play-down (6 clubes) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota | 115 | 115 | 747 | 694 | AS Tamarii Punaruu | AS Tamarii Temanava | turno único, depois o play-in (7 primeiros) e o play-down (6 últimos); o Tamarii Punaruu subiu e o Tamarii Temanava ganhou a barragem com o Manu-Ura e subiu também; o classement do play-down na FTF tem só 4 jogos por clube (vale a tabela da RSSSF, igual aos jogos) |
| 2021/22 | pontos corridos (12 clubes, turno e returno); 4 pontos por vitória, 2 por empate e 1 por derrota | 157 | 157 | 647 | 584 | AS Taiarapu | AS Tefana B | o Taiarapu e o Jeunes Tahitiens subiram; o Mataiea B e o Pirae B desistiram (os jogos deles saíram da tabela); o classement da FTF conta os W.O. sem os 3 gols; o Vaiete x Arue de 03/07 (2-2) está no calendário e no classement da FTF, mas a RSSSF diz "remaining match apparently declared void" e dá 21 jogos aos dois (vale a FTF) |
| 2022/23 | pontos corridos (11 clubes, turno e returno) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota | 114 | 114 | 545 | 473 | AS Tefana B | AS Papenoo | o AS Tefana B, 1º, não tinha direito ao acesso; o Papenoo subiu; o Manu-Ura perdeu a barragem com o Taiarapu; o Pirae B desistiu; os 3 jogos sem placar no calendário da FTF foram remarcados (estão de novo, com placar, na mesma rodada); o Arue x Manu-Ura que falta na RSSSF ("remaining match apparently declared void", 19 jogos aos dois) está na FTF (vale a FTF) |
| 2023/24 | pontos corridos (9 clubes, turno e returno) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota | 73 | 73 | 425 | 331 | AS Mira | AS Tefana B | o AS Mira (de Mooréa) subiu; o AS Tefana B, 2º, não tinha direito ao acesso; o Manu-Ura ganhou a barragem com o Jeunes Tahitiens e subiu também; a RSSSF tem os 72 jogos também (vale a FTF, fonte principal) |
| 2024/25 | pontos corridos (7 clubes, três turnos) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota | 64 | 64 | 304 | 268 | AS Tefana B | AS Jeunes Tahitiens | o AS Tefana B, 1º, não tinha direito ao acesso; o Jeunes Tahitiens subiu; o Papenoo perdeu a barragem com o Taiarapu (só na FTF); o Taiarapu B desistiu antes de jogar |
| 2025/26 | pontos corridos (5 clubes, quatro turnos); 4 pontos por vitória, 2 por empate e 1 por derrota | 40 | 40 | 184 | 167 | AS Arue | AS Excelsior | a última edição: em 2026/27 a liga de Tahiti acabou e os 5 clubes foram admitidos na 1ª divisão (RSSSF, tahiti2027) |

## Conferência com as tabelas

- a tabela que vale (a da RSSSF até 2016/17; a da FTF de 2017/18 em diante, salvo 2019/20 e o play-down de 2020/21, pela RSSSF) fecha com os jogos em todas as fases com jogos.

## A outra tabela publicada (só para registro)

- 2020/21, play-down, AS Papenoo: FTF (2020-2021_ligue_2_play_down) dá [4, 4, 0, 0, 17, 3], os jogos somam [5, 5, 0, 0, 20, 3].
- 2020/21, play-down, AS Excelsior B: FTF (2020-2021_ligue_2_play_down) dá [4, 2, 1, 1, 13, 11], os jogos somam [5, 2, 1, 2, 14, 16].
- 2020/21, play-down, AS Manu-Ura B: FTF (2020-2021_ligue_2_play_down) dá [4, 1, 2, 1, 9, 9], os jogos somam [5, 1, 2, 2, 9, 12].
- 2020/21, play-down, AS Mataiea B: FTF (2020-2021_ligue_2_play_down) dá [4, 1, 1, 2, 9, 12], os jogos somam [5, 2, 1, 2, 12, 12].
- 2020/21, play-down, AS Olympic Mahina B: FTF (2020-2021_ligue_2_play_down) dá [4, 1, 0, 3, 8, 16], os jogos somam [5, 1, 0, 4, 8, 19].
- 2020/21, play-down, Central Sport B: FTF (2020-2021_ligue_2_play_down) dá [4, 1, 0, 3, 6, 11], os jogos somam [5, 2, 0, 3, 11, 12].
- 2021/22, fase única, AS Arue: RSSSF (tahiti2022, linha 334) dá [21, 12, 4, 5, 45, 29], os jogos somam [22, 12, 5, 5, 47, 31].
- 2021/22, fase única, AS Vaiete: RSSSF (tahiti2022, linha 334) dá [21, 8, 1, 12, 38, 65], os jogos somam [22, 8, 2, 12, 40, 67].
- 2022/23, fase única, AS Manu-Ura: RSSSF (tahiti2023, linha 389) dá [19, 12, 4, 3, 60, 21], os jogos somam [20, 12, 5, 3, 60, 21].
- 2022/23, fase única, AS Arue: RSSSF (tahiti2023, linha 389) dá [19, 12, 5, 2, 53, 17], os jogos somam [20, 12, 6, 2, 53, 17].

Explicação: 2020/21, o classement do play-down na FTF parou na 4ª rodada; 2021/22, a RSSSF anula o Vaiete x Arue de 03/07 ("remaining match apparently declared void"), que a FTF conta; 2022/23, a RSSSF anula um Arue x Manu-Ura que a FTF conta.

## RSSSF x FTF, jogo a jogo (2023/24, a única temporada com os jogos nas duas)

- 2023/24: data: AS Vénus B x AS Arue: FTF 2024-03-28, RSSSF 2024-02-28 (rsssf:tahiti2024:509)
- 2023/24: só na RSSSF: AS Mira 2-2 AS Vénus B (2024-04-20; rsssf:tahiti2024:557)
- 2023/24: só na FTF: AS Mira 2-2 AS Excelsior (2024-04-20; ftf:2023-2024/ligue_2:17272)

## Jogos sem resultado na fonte (fora do pacote)

- 2019/20: AS Tefana B x AS Vaiete (J1 PHASE 1, 27/09; FTF, jogo 9752: sem placar no calendário; jogo do AS Vaiete, que desistiu)
- 2019/20: AS Taiarapu x AS Excelsior (J6 PHASE 2, 05/03; FTF, jogo 10359: sem placar no calendário; não disputado)
- 2019/20: AS Papara x AS Excelsior (J7 PHASE 2, 18/03; FTF, jogo 10361: sem placar no calendário; não disputado)
- 2021/22: AS Taiarapu x AS Pirae B (J6 ALLER, 12/12; FTF, jogo 12373: sem placar no calendário; jogo do AS Pirae B, que desistiu)
- 2021/22: AS Pirae B x AS Olympic Mahina B (J7 ALLER, 18/12; FTF, jogo 12598: sem placar no calendário; jogo do AS Pirae B, que desistiu)
- 2021/22: AS Tefana B x AS Pirae B (J8 ALLER, 14/01; FTF, jogo 12604: sem placar no calendário; jogo do AS Pirae B, que desistiu)
- 2022/23: AS Pirae B x AS Vénus B (J2, 25/11; FTF, jogo 13782: sem placar no calendário; jogo do AS Pirae B, que desistiu)
- 2022/23: AS Arue x Central Sport B (J2, 29/11; FTF, jogo 13779: sem placar no calendário; remarcado: o mesmo jogo está de novo na rodada, com placar)
- 2022/23: AS Vénus B x AS Manu-Ura (J10, 03/02; FTF, jogo 13944: sem placar no calendário; remarcado: o mesmo jogo está de novo na rodada, com placar)
- 2022/23: AS Hitiaa x AS Mataiea (J4 RETOUR, 15/04; FTF, jogo 14697: sem placar no calendário; remarcado: o mesmo jogo está de novo na rodada, com placar)

## O que não deu para coletar

- 1948-1964, 1966-1967, 1972-1984, 1986-1998/99, 2000/01 e 2010/11: nenhuma fonte.
- Jogos de 1965-1985, 1999/00-2004/05 e 2011/12 (só campeão, promovidos ou a tabela); a fase 2 de 2013/14 só com a tabela de 1º de maio; a Super Ligue Vini de 2012/13 parou antes do fim.
- Autores dos gols dos jogos em que a cronologia da FTF não fecha com o placar (ou a página deu erro); hora, público e cartões.
