# Campeonato Bahamense (títulos nacionais das Bahamas) — coleta de dados

Gerado por `python coleta/bah-1/importar.py`. Pacote em `data/coleta/bah-1/pacote/`.

**Edições:** 27, uma por título nacional da lista de campeões da RSSSF (`bahamachamp.html`, 26 títulos de 1991/92 a 2025/26), e 2020, abandonado sem campeão. Escopo aprovado pelo Guilherme em 22/12/2026 (opção A). De 1991/92 a 2002/03 (11 títulos) o campeonato nacional era uma final entre o campeão da New Providence Football League (Nassau) e o da Grand Bahama Football League: a edição é só essa final, como a Coupe Vincent do Haiti. De 2008/09 em diante (15 títulos e 2020) a BFA Senior League, que nasceu em 2008 da fusão das duas ligas. As temporadas têm o rótulo da lista: "2011" é a temporada 2010/11 (página bahama2011) e "2013" o ano civil de 2013. Ficam de fora as 5 temporadas sem final nacional (2001/02, 2003/04, 2005, 2005/06 e 2007: a lista dá só o campeão da NPFL, entre colchetes), 2008 e 2021 (não houve), a Grand Bahama FL, a NPFL antiga, a liga de Abaco, as copas, as 2ªs divisões e 2026/27, em andamento.

**Edições sem jogos (6) e com parte dos jogos (3):** 1992/93, 1993/94, 1994/95, 1996/97, 1997/98 e 1998/99 só o campeão (sem página, ou a página não tem a final); 2009/10, 2015/16 e 2016/17 com parte dos jogos (a classificação é a tabela da página).

**Fonte:** RSSSF (`data/coleta/bah-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/bah-1/clubes_bah.py` (Bears FC = IM Bears = Beck's Bears = Tropigas; United FC = JS Johnson United = Britam United; University of the Bahamas FC = College of the Bahamas = UB Mingoes; Lyford Cay FC = Westside SC-Renegades; Western Warriors SC = Western Warriors Titans...).

**Pontos:** 3 por vitória.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1991/92 | 2 | 1 (1) | 8 | 0 | 0 / 0 | United FC | calculada (fase alcançada, pontos, saldo, gols pró) |
| 1992/93 | 0 | 0 (0) | 0 | 0 | 0 / 0 | United FC | lista de campeões da RSSSF (bahamachamp.html) |
| 1993/94 | 0 | 0 (0) | 0 | 0 | 0 / 0 | United FC | lista de campeões da RSSSF (bahamachamp.html) |
| 1994/95 | 0 | 0 (0) | 0 | 0 | 0 / 0 | United FC | lista de campeões da RSSSF (bahamachamp.html) |
| 1995/96 | 2 | 1 (1) | 3 | 0 | 0 / 0 | Freeport RFC | calculada (fase alcançada, pontos, saldo, gols pró) |
| 1996/97 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cavalier FC | lista de campeões da RSSSF (bahamachamp.html) |
| 1997/98 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cavalier FC | lista de campeões da RSSSF (bahamachamp.html) |
| 1998/99 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Cavalier FC | lista de campeões da RSSSF (bahamachamp.html) |
| 1999/00 | 2 | 1 (1) | 3 | 0 | 0 / 0 | Abacom United | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2000/01 | 2 | 1 (1) | 3 | 3 | 0 / 0 | Cavalier FC | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2002/03 | 2 | 1 (1) | 3 | 0 | 0 / 0 | Bears FC | calculada (fase alcançada, pontos, saldo, gols pró) |
| 2008/09 | 7 | 42 (42) | 186 | 106 | 1 / 0 | Bears FC | RSSSF (bahama09) |
| 2009/10 | 9 | 48 (48) | 147 | 0 | 0 / 0 | Bears FC | RSSSF (bahama2010) |
| 2011 | 7 | 42 (42) | 200 | 13 | 1 / 0 | Bears FC | RSSSF (bahama2011) |
| 2011/12 | 8 | 56 (56) | 214 | 0 | 1 / 0 | Bears FC | RSSSF (bahama2012) |
| 2013 | 10 | 35 (35) | 142 | 0 | 1 / 0 | Bears FC | RSSSF (bahama2013) |
| 2013/14 | 11 | 96 (101) | 454 | 0 | 0 / 1 | Lyford Cay FC | RSSSF (bahama2014) |
| 2014/15 | 13 | 36 (36) | 166 | 0 | 2 / 0 | Western Warriors SC | RSSSF (bahama2015) |
| 2015/16 | 8 | 6 (6) | 31 | 0 | 0 / 0 | Bears FC | RSSSF (bahama2016) |
| 2016/17 | 10 | 25 (25) | 62 | 0 | 0 / 0 | Western Warriors SC | RSSSF (bahama2017: a ordem das tabelas das duas divisões da fase final; números de todos os jogos que a página tem) |
| 2017/18 | 11 | 49 (49) | 224 | 0 | 1 / 0 | University of the Bahamas FC | RSSSF (bahama2018) |
| 2018/19 | 11 | 84 (84) | 369 | 0 | 2 / 0 | Dynamos FC | RSSSF (bahama2019 + jogos da fase final) |
| 2020 | 10 | 27 (27) | 124 | 0 | 0 / 0 | None | RSSSF (bahama2020) |
| 2022/23 | 10 | 90 (90) | 453 | 0 | 1 / 0 | Western Warriors SC | RSSSF (bahama2023) |
| 2023/24 | 11 | 110 (110) | 605 | 0 | 1 / 0 | Western Warriors SC | RSSSF (bahama2024) |
| 2024/25 | 12 | 96 (96) | 431 | 0 | 3 / 0 | Western Warriors SC | RSSSF (bahama2025: a ordem das tabelas das duas divisões da fase final; números de todos os jogos) |
| 2025/26 | 9 | 72 (64) | 296 | 0 | 1 / 0 | University of the Bahamas FC | RSSSF (bahama2026) |

## Conferência e correções, edição a edição

### 1991/92

- o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a edição é só essa final; as duas ligas, que a página também traz, ficam de fora (a página chama a final de "Second annual BFA Bahama Cup National Championship": a 1ª edição, 1990/91, não está na lista da RSSSF)
- JS Johnson United é o United FC (a fonte da página é a história do United FC; clubes_bah.py)

### 1992/93

- JS Johnson United é o United FC (clubes_bah.py)
- só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada (a página bahama93 tem só 4 jogos da liga de New Providence)

### 1993/94

- Britam United é o United FC (a lista: "Britam United now apparently known as United FC")
- só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada

### 1994/95

- Britam United é o United FC (a lista: "Britam United now apparently known as United FC")
- só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada

### 1995/96

- o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a edição é só essa final; as duas ligas, que a página também traz, ficam de fora (sem data)
- o campeão jogou como Pub on the Mall Red Dogs, de Freeport (o Freeport RFC, o único clube de Grand Bahama campeão nacional: a lista)

### 1996/97

- só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada

### 1997/98

- só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada

### 1998/99

- só o campeão (lista da RSSSF, bahamachamp.html): a RSSSF não tem a final desta temporada (a página bahama99 tem só 2 jogos da liga de New Providence e o topo da tabela dela)

### 1999/00

- o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a edição é só essa final; as duas ligas, que a página também traz, ficam de fora
- a página dá a final como "[Oct 22]", sem o ano: aqui 22/10/2000, porque é a final dos campeões de 1999/2000 (em outubro de 1999 a liga de New Providence nem tinha começado)
- o Abacom United é de Marsh Harbour (ilha de Abaco), mas jogava a liga de Grand Bahama

### 2000/01

- o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a edição é só essa final; as duas ligas, que a página também traz, ficam de fora (a final foi para a prorrogação)

### 2002/03

- o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a edição é só essa final; as duas ligas, que a página também traz, ficam de fora (2-1 com gol de ouro na prorrogação: "asdet")

### 2008/09

- a 1ª temporada da BFA Senior League, a liga nacional que nasceu da fusão das ligas de New Providence e de Grand Bahama ("formerly New Providence Football League"); a liga juvenil de Grand Bahama, no fim da página, fica de fora

### 2009/10

- a página tem 48 dos 72 jogos: em 13 diz só quem venceu ("bt"/"lt", às vezes com os placares possíveis), 23 vêm sem resultado ("-") e United x Cavalier é empate sem placar ("drw", "3-3 or 4-4"), que entra como empate sem gols conhecidos; a classificação é a tabela final da página
- o Sharks FC desistiu depois do jogo com o IM Bears e os jogos que faltavam foram dados aos adversários ("all their remaining matches were awarded 0-3 against them")
- vitória do mandante sem placar conhecido — Sharks FC FC Nassau (2010-01-03)
- vitória do mandante sem placar conhecido — Lyford Cay FC Baha Juniors FC (2010-01-03)
- vitória do visitante sem placar conhecido — FC Nassau Dynamos FC (2010-01-06)
- vitória do mandante sem placar conhecido — Baha Juniors FC Cavalier FC (2010-01-10)
- vitória do visitante sem placar conhecido — University of the Bahamas FC Sharks FC (2010-01-10)
- vitória do visitante sem placar conhecido — United FC Lyford Cay FC (2010-01-13)
- empate sem placar conhecido — United FC Cavalier FC (2010-01-17): 3-3 or 4-4
- vitória do mandante sem placar conhecido — Dynamos FC University of the Bahamas FC (2010-01-17)
- vitória do mandante sem placar conhecido — Sharks FC Baha Juniors FC (2010-01-27)
- vitória do visitante sem placar conhecido — Baha Juniors FC Dynamos FC (2010-02-03)
- vitória do mandante sem placar conhecido — FC Nassau Baha Juniors FC (2010-02-14)
- vitória do visitante sem placar conhecido — Sharks FC Bears FC (2010-02-14)
- decidido fora de campo — Cavalier FC Sharks FC (2010-02-28): awarded 3-0
- vitória do mandante sem placar conhecido — Bears FC FC Nassau (2010-02-28)
- vitória do visitante sem placar conhecido — Dynamos FC Bears FC (2010-03-14)
- decidido fora de campo — Sharks FC Lyford Cay FC (2010-03-14): awarded 0-3
- decidido fora de campo — Sharks FC United FC (s/d): awarded 0-3
- decidido fora de campo — Sharks FC Dynamos FC (s/d): awarded 0-3
- decidido fora de campo — FC Nassau Sharks FC (s/d): awarded 3-0
- decidido fora de campo — Sharks FC University of the Bahamas FC (s/d): awarded 0-3
- decidido fora de campo — Baha Juniors FC Sharks FC (s/d): awarded 3-0
- decidido fora de campo — United FC Sharks FC (s/d): awarded 3-0
- decidido fora de campo — Bears FC Sharks FC (s/d): awarded 3-0

### 2011

- a lista e a página chamam de "2011" a temporada 2010/11 (página bahama2011)
- o Sharks FC desistiu antes de jogar ("Sharks FC withdrew")

### 2011/12

- decidido fora de campo — VBS FC Baha Juniors FC (2012-05-27): awarded 0-3

### 2013

- a temporada foi só no 1º semestre de 2013, com 7 rodadas em vez de 9 ("due to time constraints")
- VBS x Boca não foi jogado e foi dado como empate 0-0 ("not played; awarded 0-0"), como a tabela conta
- decidido fora de campo — Dynamos FC Cavalier FC (2013-03-31): awarded 0-3
- decidido fora de campo — VBS FC Boca FC (Bahamas) (2013-03-31): not played; awarded 0-0
- decidido fora de campo — United FC University of the Bahamas FC (2013-04-07): awarded 0-3, forfeit United
- decidido fora de campo — Bears FC United FC (2013-04-21): awarded 3-0, forfeit United
- decidido fora de campo — University of the Bahamas FC VBS FC (2013-04-21): awarded 3-0, forfeit VBS

### 2013/14

- dois clubes chamados Lyford Cay: o Lyford Cay FC (Dragons) e a reserva, "Lyford Cay" (Warriors), aqui Lyford Cay Warriors
- a tabela de 23/03/2014 fecha com os jogos até lá; a tabela final (101 jogos) não fecha: depois de 23/03 a página não tem todos os jogos (dois "unk", BahaMar x Dynamos e Lyford Cay x Dynamos, e uns 4 que faltam) e o jogo abandonado COB x Lyford Cay FC (falta de luz, aos 76') não tem o destino na página; a classificação é a tabela final, na ordem dela ("teams ranked on points per match ratio": os jogos que faltavam não foram jogados)
- o Super Stars FC foi excluído por indisciplina, sem campanha na tabela
- tabela publicada x jogos — bahama2014:20: Lyford Cay FC tabela [19, 16, 1, 2, 71, 16] jogos [17, 14, 1, 2, 63, 14] — a diferença vem de University of the Bahamas FC x Lyford Cay FC (2013-11-17), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — bahama2014:20: United FC tabela [18, 13, 2, 3, 36, 14] jogos [19, 14, 2, 3, 37, 14] — sobram 1 jogo(s) do clube na página
- tabela publicada x jogos — bahama2014:20: Bears FC tabela [19, 13, 3, 3, 58, 36] jogos [19, 12, 3, 4, 58, 38] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bahama2014:20: Future Stars (Bahamas) tabela [20, 11, 2, 7, 58, 48] jogos [18, 10, 2, 6, 52, 43] — a diferença vem de Cavalier FC x Future Stars (Bahamas) (2013-12-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — bahama2014:20: Cavalier FC tabela [17, 7, 2, 8, 31, 43] jogos [16, 7, 2, 7, 34, 42] — a diferença vem de Cavalier FC x Future Stars (Bahamas) (2013-12-01), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — bahama2014:20: Boca FC (Bahamas) tabela [18, 7, 2, 9, 39, 49] jogos [17, 6, 2, 9, 39, 49] — a diferença vem de University of the Bahamas FC x Boca FC (Bahamas) (2014-03-19), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — bahama2014:20: BahaMar tabela [20, 8, 1, 11, 45, 40] jogos [15, 5, 0, 10, 35, 31] — faltam 5 jogo(s) do clube na página
- tabela publicada x jogos — bahama2014:20: Dynamos FC tabela [17, 7, 0, 10, 41, 56] jogos [17, 5, 1, 11, 43, 65] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — bahama2014:20: University of the Bahamas FC tabela [17, 5, 2, 10, 33, 34] jogos [19, 7, 2, 10, 40, 36] — a diferença vem de University of the Bahamas FC x Lyford Cay FC (2013-11-17), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — bahama2014:20: Baha Juniors FC tabela [18, 5, 0, 13, 36, 50] jogos [17, 6, 0, 11, 37, 47] — faltam 1 jogo(s) do clube na página
- tabela publicada x jogos — bahama2014:20: Lyford Cay Warriors tabela [19, 1, 1, 17, 16, 78] jogos [16, 1, 1, 14, 16, 75] — a diferença vem de Lyford Cay FC x Lyford Cay Warriors (2014-04-09), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- abandonado/suspenso, sem valer — University of the Bahamas FC Lyford Cay FC (2013-11-17): abandoned in 76' due to light failure
- decidido fora de campo — Cavalier FC Future Stars (Bahamas) (2013-12-01): awarded 3-0, Future Stars dns
- decidido fora de campo — University of the Bahamas FC Boca FC (Bahamas) (2014-03-19): awarded 3-0, Boca dns
- vitória do mandante sem placar conhecido — Lyford Cay FC Lyford Cay Warriors (2014-04-09)

### 2014/15

- a fase de grupos está completa; os playoffs não têm jogos na página ("results not available") e o Western Warriors foi noticiado campeão em 27/04/2015: a classificação junta os dois grupos por pontos, com o campeão no topo e sem vice
- a última rodada do grupo A tem os resultados deduzidos pela página ("results inferred")

### 2015/16

- a página tem só 6 jogos ("Known Results") e a tabela final noticiada ("Reported Final Table", que soma saldo -5): a classificação é essa tabela

### 2016/17

- a página avisa que a federação não publicou nada consistente ("unable to report with any sort of consistency"): a 1ª fase tem os jogos (em 2 só quem venceu; o empate sem placar COB x Baha Juniors, "drw", entra como empate sem gols conhecidos) e tabelas noticiadas com gols errados; a 2ª fase (Championship Division e Shield Division) tem só 5 jogos (um deles o empate sem placar Dynamos x Bears, "drw", que também entra) e as tabelas de 9/02/2017, que a página diz matematicamente impossíveis; o Western Warriors foi noticiado campeão em 26/03/2017
- a classificação é a ordem das tabelas de 9/02 da 2ª fase (Championship, depois Shield, que a página numera do 6º ao 10º), com o campeão no topo e sem vice; os números são os dos jogos que a página tem
- vitória do visitante sem placar conhecido — Breezes Eagles Bears FC (2017-01-08)
- vitória do visitante sem placar conhecido — United FC Dynamos FC (2017-01-08)
- empate sem placar conhecido — University of the Bahamas FC Baha Juniors FC (2016-12-11)
- vitória do mandante sem placar conhecido — Western Warriors SC Bears FC (2017-02-05)
- empate sem placar conhecido — Dynamos FC Bears FC (s/d): jogado até 09/02/2017 (a página: "[until Feb 9]")
- vitória do mandante sem placar conhecido — United FC Lyford Cay FC (s/d)
- vitória do mandante sem placar conhecido — Dynamos FC Lyford Cay FC (s/d)

### 2017/18

- o Kickers FC desistiu e os jogos dele foram anulados ("withdrew; results annulled"): fica fora da classificação
- o College of the Bahamas FC passou a se chamar University of the Bahamas FC, e o Lyford Cay FC, Westside SC-Renegades FC (a página)
- anulado — Western Warriors SC 10-1 Kickers FC (2017-10-29): annulled
- anulado — United FC 8-0 Kickers FC (2017-11-05): annulled
- anulado — Kickers FC 0-14 Lyford Cay FC (2017-11-12): annulled
- anulado — Kickers FC 1-13 Future Stars (Bahamas) (2017-12-06): annulled

### 2018/19

- duas divisões na fase regular (Oceanic e Atlantic), em que cada clube joga duas vezes com os da sua e uma com os da outra; depois semifinais, disputa do 3º lugar e final
- o Western Warriors ("Titans") e o Baha Juniors ("Blue") jogaram junto com as reservas, Western Warriors Gladiators e Baha Juniors Yellow, que aqui são outros clubes

### 2020

- o Bahamas First Stars desistiu antes de jogar; 3 jogos da 6ª rodada ficaram sem data ("tba") e não foram jogados antes da parada

### 2022/23

- o Seventeen FC é o Inter Nassau FC U-17 (2023/24: "Seventeen FC were renamed Inter Nassau FC U-17")
- decidido fora de campo — Dynamos FC Cavalier FC (2022-11-27): awarded 3-0, Cavalier forfeited
- decidido fora de campo — Baha Juniors FC United FC (2023-04-23): awarded 0-3, Baha Juniors forfeited
- decidido fora de campo — Bears FC Future Stars (Bahamas) (2023-04-25): awarded 3-0, Future Stars forfeited
- decidido fora de campo — University of the Bahamas FC Inter Nassau FC U-17 (2023-04-26): awarded 3-0, Seventeen forfeited

### 2023/24

- decidido fora de campo — Cavalier FC Inter Nassau FC U-17 (2023-10-29): awarded 3-0, originally 1-5
- decidido fora de campo — United FC Dynamos FC (2023-10-29): awarded 0-3
- decidido fora de campo — Western Warriors SC Future Stars (Bahamas) (2024-01-14): awarded 3-0
- decidido fora de campo — United FC Inter Nassau FC U-17 (2024-02-04): awarded 3-0; abandoned at 0-0, Inter U-17 walked off
- decidido fora de campo — Inter Nassau FC BLS Future Stars (Bahamas) (2024-02-25): awarded 3-0, Future Stars forfeited
- decidido fora de campo — Western Warriors SC Inter Nassau FC U-17 (2024-03-13): awarded 3-0, Inter U-17 forfeited
- decidido fora de campo — Inter Nassau FC U-17 Future Stars (Bahamas) (2024-04-17): awarded 0-3, Inter U-17 forfeited
- decidido fora de campo — Cavalier FC United FC (2024-04-21): awarded 3-0, United forfeited
- decidido fora de campo — United FC Western Warriors SC (2024-04-28): awarded 0-3, United forfeited
- decidido fora de campo — Inter Nassau FC U-17 United FC (2024-05-01): awarded 3-0, United forfeited
- decidido fora de campo — Cavalier FC Western Warriors SC (2024-05-19): awarded 0-3, Cavalier forfeited
- decidido fora de campo — United FC Baha Juniors FC (2024-05-19): awarded 0-3, United forfeited

### 2024/25

- a fase final em duas divisões, sem pontos levados da fase regular: a Division 1 (os 6 primeiros) decide o título e a Division 2 (os 6 últimos) a ordem do 7º ao 12º; a classificação é a ordem das duas tabelas, com os números da fase regular e da fase final somados
- o Western Warriors SC passou a se chamar Western Warriors Titans com a entrada da reserva, o Western Warriors Gladiators (outro clube)
- decidido fora de campo — Lyford Cay FC Western Warriors Gladiators (2024-10-27): awarded 0-3, originally 2-0
- decidido fora de campo — United FC Cavalier FC (2024-11-06): awarded 0-3
- decidido fora de campo — Baha Juniors FC Future Stars (Bahamas) (2024-12-08): awarded 0-3
- decidido fora de campo — Lyford Cay FC Inter Nassau FC U-17 (2025-03-30): awarded 3-0
- decidido fora de campo — Dynamos FC Inter Nassau FC U-17 (2025-04-13): awarded 3-0
- decidido fora de campo — Inter Nassau FC U-17 Western Warriors SC (2025-05-09): awarded 0-3
- decidido fora de campo — Inter Nassau FC BLS Future Stars (Bahamas) (2025-03-26): awarded 0-3
- decidido fora de campo — Bears FC Cavalier FC (2025-04-09): awarded 0-3

### 2025/26

- o Baha Juniors saiu depois da 16ª rodada: os jogos dele das rodadas 1 a 9 valeram e os das rodadas 10 a 16, anulados; os que faltavam não foram jogados ("n/p"); fica em 9º, sem posição na página, com a campanha das rodadas 1 a 9
- corrigido — Lyford Cay FC x Baha Juniors FC (2026-02-15): W.O. anulado com os jogos do Baha Juniors das rodadas 10 a 16 ("annulled; had been awarded 3-0")
- corrigido — Baha Juniors FC x Western Warriors SC (2026-02-22): W.O. anulado com os jogos do Baha Juniors das rodadas 10 a 16 ("annulled; had been awarded 0-3")
- anulado — Future Stars (Bahamas) 3-2 Baha Juniors FC (2026-01-25): annulled
- decidido fora de campo — Cavalier FC Dynamos FC (2026-02-15): awarded 0-3, Cavalier forfeited
- anulado — Lyford Cay FC Baha Juniors FC (2026-02-15): annulled; had been awarded 3-0, Baha Juniors forfeited
- anulado — Baha Juniors FC Western Warriors SC (2026-02-22): annulled; had been awarded 0-3, Baha Juniors forfeited
- anulado — University of the Bahamas FC 6-0 Baha Juniors FC (2026-03-01): annulled
- anulado — Baha Juniors FC 4-0 Cavalier FC (2026-03-08): annulled
- não jogado — Baha Juniors FC United FC (2026-03-15)
- não jogado — Dynamos FC Baha Juniors FC (2026-03-22)
- decidido fora de campo — United FC Future Stars (Bahamas) (2026-04-12): awarded 3-0, Future Stars forfeited
- não jogado — Baha Juniors FC Inter Nassau FC BLS (2026-04-19)

