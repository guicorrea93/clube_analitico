# Segunda Divisão Taitiana (`tah-2`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/tah-2/pacote/`, do código `coleta/tah-2/` e do relatório `docs/coleta/tah-2.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 31, de 1965 a 2025/26; 7 sem jogos.
- **Jogos:** 1995 (1944 com placar); **gols:** 8715; **gols com autor:** 169 (2%); **cartões:** 0.
- **Clubes:** 48; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 28 edições; **tabelas publicadas guardadas para conferência:** 403 linhas.
- **No banco:** ainda não; **último commit do pacote:** 66d93b53.
- **Observação da competição:** 2ª divisão da ilha de Tahiti (Polinésia Francesa), abaixo da 1ª divisão, de 1965 a 2025/26, com muitos nomes: Première Division, Division 1, Division d'Excellence, Division 2, Ligue Vini e Ligue 2. Até 2004/05 quase só o campeão; jogos de 2005/06 a 2014/15 (RSSSF) e de 2017/18 a 2025/26 (FTF). Entram os playoffs mistos e as barragens com a 1ª divisão; o campeão é o 1º da 2ª divisão, mesmo quando é um time B sem direito ao acesso. Em 2026/27 a liga acabou: os clubes foram para a 1ª.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `importar.py`):

```
Segunda Divisão Taitiana (tah-2): a 2ª divisão da ilha de Tahiti, abaixo da 1ª divisão (tah-1), com acesso e queda.
Grava o pacote em data/coleta/tah-2/pacote/ e o relatório em docs/coleta/tah-2.md.

Escopo aprovado pelo Guilherme em 23/12/2026 (a recomendação da pesquisa de 22/12, coleta/comum-oceania/
pesquisa-fase3-2026-12-22.md, seção "Taiti", inclusive as decisões menores):
- só a 2ª divisão de Tahiti, de 1965 a 2025/26, numa parte só: 31 edições. Nomes: Première Division (até 1985),
  Division 1 (1999/00-2003/04), Division d'Excellence (2004/05-2006/07), Division 1 (2007/08), Division 2 (2008/09-2011/12),
  Ligue Vini (2012/13) e Ligue 2 (2013/14-2025/26). Em 2026/27 a liga acabou (os 5 clubes foram para a 1ª divisão);
- os anos só com o campeão ou o promovido entram como "só o campeão" (1965, 1968, 1985, 1999/00, 2001/02, 2002/03); as
  tabelas de 1969-1971 e 2015/16-2016/17; os jogos da RSSSF (2005/06-2014/15) e os da FTF (2017/18-2025/26, conferidos
  com as tabelas da RSSSF e da FTF);
- campeão = o 1º da tabela final da 2ª divisão (ou o campeão declarado), mesmo quando é um time B sem direito ao acesso
  (AS Tefana B em 2014/15, 2015/16, 2022/23 e 2024/25), com o promovido na observação; sem campeão, a D-31;
- os playoffs mistos com os últimos da 1ª divisão (2008/09, 2009/10 "Playin", 2011/12, a "Super Ligue Vini" de 2012/13,
  a fase 2 de 2013/14 e 2014/15) e as barragens com a 1ª divisão entram como fase final (os clubes da 1ª aparecem nelas;
  a tah-1 as deixou de fora de propósito);
- fora: Mooréa e as outras ilhas (Huahine, Raiatea, Nuku Hiva, Marquesas), a Deuxième Division / Division 3 e as copas
  da 2ª divisão (Coupe Excellence, Coupe Ligue 2);
- times B, 2 e reservas são clubes à parte, com o sufixo "B" (clubes_tah2.py); 2019/20 (covid): campeão o Excelsior,
  pela média de pontos da RSSSF, com os jogos com placar da FTF ("jogos incompletos"); 2017/18-2025/26: vale a FTF
  (fonte principal), conferida com a tabela da RSSSF.

Decisões do agente (onde a pesquisa não dizia; a opção mais conservadora):
- 2003/04 (só os dois promovidos, Central Sport e Vairao) e 2004/05 (só o líder do meio da temporada): sem campeão (D-31);
  2004/05 com o único jogo conhecido;
- 2011/12 (só a tabela do playoff misto): sem campeão (D-31), a tabela só em tabelas_publicadas;
- campeão dos anos com playoff misto: o 1º da fase da própria 2ª divisão (o playoff misto só decide o acesso);
  classificação: a ordem da fase regular, com a ordem do grupo do rebaixamento / play-down (e do play-in só da 2ª, em
  2020/21) para os clubes que jogaram essas fases;
- as barragens com a 3ª divisão (1969-1971, citadas na pesquisa, e a de 2016/17) entram também, como fase final;
- jogos dos clubes que desistiram no meio da liga (Teva FC 2018/19, Vaiete 2019/20, Mataiea B e Pirae B 2021/22, Pirae B
  2022/23): a FTF tem os placares, mas a FTF e a RSSSF os tiraram da tabela: "n/p" com o placar de campo na observação;
- 1965: a classificação traz o top-3 da RSSSF (sem números), como o 1968 da tah-1.

Uso: python coleta/tah-2/importar.py
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 19.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (12): 1965, 1968, 1969, 1970, 1971, 1985, 1999/00, 2001/02, 2002/03, 2003/04, 2004/05, 2011/12.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 3 | 4 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 2 | 11 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 1 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 9 | 743 | 89% | 0% | 100% | 0% | 0% | 0% | 6% | 0.0 |
| 2010s | 9 | 674 | 99% | 0% | 99% | 68% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 563 | 100% | 0% | 99% | 100% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1965 a 1968: sem a informação (só o campeão ou só a final)
- 1969: 7 clubes
- 1970 a 1971: 8 clubes
- 1985 a 2001/02: sem a informação (só o campeão ou só a final)
- 2002/03: 12 clubes
- 2003/04 a 2004/05: sem a informação (só o campeão ou só a final)
- 2005/06 a 2007/08: 12 clubes
- 2008/09 a 2009/10: 10 clubes
- 2011/12: sem a informação (só o campeão ou só a final)
- 2012/13: 8 clubes
- 2013/14 a 2015/16: 9 clubes
- 2016/17 a 2017/18: 8 clubes
- 2018/19: 9 clubes
- 2019/20: 8 clubes
- 2020/21: 13 clubes
- 2021/22: 12 clubes
- 2022/23: 11 clubes
- 2023/24: 9 clubes
- 2024/25: 7 clubes
- 2025/26: 5 clubes

**Pontos por vitória:**

- 1965 a 1968: não se aplica (mata-mata ou sem tabela)
- 1969 a 1971: 3
- 1985 a 2004/05: não se aplica (mata-mata ou sem tabela)
- 2005/06 a 2006/07: 4
- 2007/08: 3
- 2008/09 a 2025/26: 4

**Nome oficial:**

- 1965 a 1985: Première Division <ano>
- 1999/00 a 2003/04: Division 1 <ano>
- 2004/05 a 2006/07: Division d'Excellence <ano>
- 2007/08: Division 1 <ano>
- 2008/09 a 2011/12: Division 2 <ano>
- 2012/13: Ligue Vini <ano>
- 2013/14 a 2025/26: Ligue 2 <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1965 a 1968: só o campeão (sem jogos nem tabela)
- 1969: jogos incompletos: pontos corridos (7 clubes) + barragem com a 1ª divisão + barragem com a 3ª divisão; 3 pontos por vitória, 2 por empate e 1 por derrota
- 1970 a 1971: jogos incompletos: pontos corridos (8 clubes) + barragem com a 1ª divisão + barragem com a 3ª divisão; 3 pontos por vitória, 2 por empate e 1 por derrota
- 1985 a 1999/00: só o campeão (sem jogos nem tabela)
- 2001/02: jogos incompletos: só o campeão e o vice da liga + barragem com a 1ª divisão
- 2002/03: só o campeão (sem jogos nem tabela)
- 2003/04: sem jogos nem tabela
- 2004/05: jogos incompletos: pontos corridos (um jogo conhecido)
- 2005/06 a 2006/07: pontos corridos (12 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2007/08: pontos corridos (12 clubes); 3 pontos por vitória, 2 por empate e 1 por derrota
- 2008/09: fase regular (10 clubes) + playoff de acesso misto com a 1ª divisão (8 clubes) + grupo do rebaixamento (6 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2009/10: fase regular (10 clubes) + playoff de acesso misto com a 1ª divisão (8 clubes) + play-down (5 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2011/12: jogos incompletos: playoff de acesso misto com a 1ª divisão (7 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2012/13: jogos incompletos: fase regular (8 clubes) + playoff de acesso misto com a 1ª divisão (14 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2013/14: jogos incompletos: fase regular (9 clubes) + playoff de acesso misto com a 1ª divisão (13 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2014/15: fase regular (9 clubes) + playoff de acesso misto com a 1ª divisão (11 clubes); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2015/16: pontos corridos (9 clubes, três turnos) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2016/17: pontos corridos (8 clubes, três turnos) + barragem com a 3ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2017/18: pontos corridos (8 clubes, três turnos) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2018/19: pontos corridos (9 clubes, três turnos) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2019/20: jogos incompletos: pontos corridos (8 clubes, turno e returno); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2020/21: fase regular (13 clubes, turno único) + play-in (7 clubes) + play-down (6 clubes) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2021/22: pontos corridos (12 clubes, turno e returno); 4 pontos por vitória, 2 por empate e 1 por derrota
- 2022/23: pontos corridos (11 clubes, turno e returno) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2023/24: pontos corridos (9 clubes, turno e returno) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2024/25: pontos corridos (7 clubes, três turnos) + barragem com a 1ª divisão; 4 pontos por vitória, 2 por empate e 1 por derrota
- 2025/26: pontos corridos (5 clubes, quatro turnos); 4 pontos por vitória, 2 por empate e 1 por derrota

**Fases e grupos de cada edição com mais de uma fase:**

- 1969: Fase única (liga); Barragem com a Division d'Honneur (mata_mata, ida_volta); Barragem com a Deuxième Division (mata_mata, ida_volta)
- 1970: Fase única (liga); Barragem com a Division d'Honneur (mata_mata, ida_volta); Barragem com a Deuxième Division (mata_mata, ida_volta)
- 1971: Fase única (liga); Barragem com a Division d'Honneur (mata_mata, ida_volta); Barragem com a Deuxième Division (mata_mata, ida_volta)
- 2008/09: Fase regular (liga); Playoff de acesso (liga); Grupo do rebaixamento (liga)
- 2009/10: Fase regular (liga); Playoff de acesso (liga); Play-down (liga)
- 2012/13: Fase regular (liga); Playoff de acesso (liga)
- 2013/14: Fase regular (liga); Playoff de acesso (liga)
- 2014/15: Fase regular (liga); Playoff de acesso (liga)
- 2015/16: Fase única (liga); Barragem (mata_mata, jogo_unico)
- 2016/17: Fase única (liga); Barragem com a Deuxième Division (mata_mata, jogo_unico)
- 2017/18: Fase única (liga); Barragem (mata_mata, jogo_unico)
- 2018/19: Fase única (liga); Barragem (mata_mata, jogo_unico)
- 2020/21: Fase regular (liga); Play-in (liga); Play-down (liga); Barragem (mata_mata, jogo_unico)
- 2022/23: Fase única (liga); Barragem (mata_mata, jogo_unico)
- 2023/24: Fase única (liga); Barragem (mata_mata, jogo_unico)
- 2024/25: Fase única (liga); Barragem (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 20 edições
- FTF: 8 edições

**Observações das edições:**

- 1965: a RSSSF chama a Première Division de "second level" e dá só o top-3 ("1.Postes 2.Racing 3.Fei-Pi"), os três empatados em pontos; o Postes (AS PTT) campeão e promovido pelo goal average; o Racing tinha subido da Deuxième Division em 1964
- 1968: a RSSSF dá só o promovido: "Arue (full name: Tamarii Nahiti d'Arue)"; entra como campeão (escopo de 23/12)
- 1969: só a tabela final ("Reported Final Table") e as barragens; o Racing subiu; o Paea (AS Manu-Ura) perdeu a barragem com o Arue e os dois ficaram onde estavam; o Papeari perdeu a barragem com o Tautira (da Deuxième Division) e caiu; Papeari com 1 ponto a menos
- 1970: só a tabela final e as barragens; o Paea (AS Manu-Ura) subiu; o Vaiete ganhou a barragem com o Racing e subiu também; a volta da barragem com a Deuxième Division (Z'Alamort x Tautira) não tem resultado na RSSSF ("unk"; os dois ficaram onde estavam)
- 1971: só a tabela final e as barragens; Excelsior e A.S.P.T. (AS PTT) subiram; a Entente Tefana/CSA ganhou a barragem com o Paea (AS Manu-Ura, da 1ª divisão) e subiu; nas barragens com a Deuxième Division todos ficaram onde estavam
- 1985: a RSSSF dá só o campeão ("Champions 1985 ... Première Division: AS Juventus")
- 1999/00: a RSSSF dá só os promovidos: "Mataiea (champions of Division 1) and AS Central Sport (runners-up)"
- 2001/02: a RSSSF dá o campeão ("Jeunes Tahitiens (D1 champions)") e o vice ("Fei-Pi (2nd level runners-up)"); com a 1ª divisão reduzida a 10 clubes, o Fei-Pi jogou a barragem com o Matavai (último da 1ª), ganhou e subiu também
- 2002/03: a RSSSF dá só os 12 participantes (AS Punaruu, AS Excelsior, AS Aorai, AS Vaiete, AS Toanui, AS Tamarii Faa'a, AS Vairao, AS Matavai, AS Papenoo, AS Papara, AS Mataiea, AS Phénix Punaauia) e o promovido, o Tamarii Faa'a, que entra como campeão (escopo de 23/12; a Wikipédia também o dá)
- 2003/04: sem campeão (D-31): a RSSSF dá só os promovidos, "Central and Vairao", sem dizer quem foi o campeão (a Wikipédia dá "unknown")
- 2004/05: sem campeão (D-31): a RSSSF tem um jogo (11/03) e o "Top of Table" do meio da temporada (1. Taravao AC; 2-4. Olympique de Mahina, Aorai e Punaruu), sem a tabela final; "two clubs to be promoted" (a Wikipédia dá "unknown")
- 2007/08: pontuação 3-2-1 nesta temporada ("points system changed from 4-2-1 to 3-2-1")
- 2008/09: os 4 primeiros jogaram o playoff de acesso com os 4 últimos da 1ª divisão (bônus de 4, 2 e 1 ponto pela fase regular); o Vénus subiu; os outros 6 jogaram o grupo do rebaixamento somando a fase regular; o AS Papara não se inscreveu
- 2009/10: os 5 primeiros jogaram o "Playin" com os 3 últimos da 1ª divisão; Excelsior, Vairao e Central Sport subiram; os outros 5 jogaram o "Playdown"; bônus por obrigações com treinadores, árbitros e categorias de base
- 2011/12: sem campeão (D-31): a RSSSF tem só a tabela do playoff de acesso misto (o Olympic Mahina subiu), sem a tabela da 2ª divisão
- 2012/13: a 2ª divisão ("Ligue Vini") em turno único; depois os 8 jogaram a "Super Ligue Vini" com os 6 últimos da 1ª ("Ligue Mana"), que parou antes do fim (os jogos que faltavam ficaram sem resultado); ficaram na Ligue Mana de 2013/14 Pirae, Vénus e Olympic Mahina (da 1ª) e subiram Excelsior e Vairao; o Taravao AC, 1º da Ligue Vini, não subiu
- 2013/14: a fase 2, mista com os da 1ª divisão, só tem a tabela de 1º de maio na RSSSF; o Central Sport subiu; o Tamarii Punaruu não subiu porque a seleção sub-17 entrou na 1ª divisão
- 2014/15: o AS Tefana B, 1º, não tinha direito ao acesso; os 9 jogaram o playoff de acesso com o Vénus e o Excelsior, da 1ª; o Aorai subiu; "distribution of bonus points or point deductions not known" (o Tamarii Punaruu com 3 pontos)
- 2015/16: o AS Tefana B, 1º, não tinha direito ao acesso; o Arue subiu e o Olympic Mahina ganhou a barragem com o Taiarapu (que acabou ficando na 1ª, ampliada para 10 clubes); jogos da FTF (acrescentados em 23/12/2026), tabela da RSSSF (a FTF não tem os pontos de bônus: ela inverte o 2º e o 3º, e o 7º e o 8º)
- 2016/17: o Tamarii Punaruu e o Aorai subiram; o Papenoo, último, ganhou a barragem com o Central Sport B (3ª divisão); jogos da FTF (acrescentados em 23/12/2026; 4 W.O. com 3-0), tabela da RSSSF
- 2017/18: o Jeunes Tahitiens subiu; o Arue ganhou a barragem com o Aorai nos pênaltis e subiu também
- 2018/19: o Taravao AC subiu; o Olympic Mahina ganhou a barragem com o Arue e subiu também; o AS Teva FC desistiu
- 2019/20: temporada parada pela covid-19: a RSSSF fecha a tabela pela média de pontos por jogo (o Excelsior, com 3,50, campeão; o Arue também subiu, com a 1ª divisão ampliada para 12 clubes); o Vaiete desistiu; 2 jogo(s) da liga não disputado(s) (sem placar na fonte)
- 2020/21: turno único, depois o play-in (7 primeiros) e o play-down (6 últimos); o Tamarii Punaruu subiu e o Tamarii Temanava ganhou a barragem com o Manu-Ura e subiu também; o classement do play-down na FTF tem só 4 jogos por clube (vale a tabela da RSSSF, igual aos jogos)
- 2021/22: o Taiarapu e o Jeunes Tahitiens subiram; o Mataiea B e o Pirae B desistiram (os jogos deles saíram da tabela); o classement da FTF conta os W.O. sem os 3 gols; o Vaiete x Arue de 03/07 (2-2) está no calendário e no classement da FTF, mas a RSSSF diz "remaining match apparently declared void" e dá 21 jogos aos dois (vale a FTF)
- 2022/23: o AS Tefana B, 1º, não tinha direito ao acesso; o Papenoo subiu; o Manu-Ura perdeu a barragem com o Taiarapu; o Pirae B desistiu; os 3 jogos sem placar no calendário da FTF foram remarcados (estão de novo, com placar, na mesma rodada); o Arue x Manu-Ura que falta na RSSSF ("remaining match apparently declared void", 19 jogos aos dois) está na FTF (vale a FTF)
- 2023/24: o AS Mira (de Mooréa) subiu; o AS Tefana B, 2º, não tinha direito ao acesso; o Manu-Ura ganhou a barragem com o Jeunes Tahitiens e subiu também; a RSSSF tem os 72 jogos também (vale a FTF, fonte principal)
- 2024/25: o AS Tefana B, 1º, não tinha direito ao acesso; o Jeunes Tahitiens subiu; o Papenoo perdeu a barragem com o Taiarapu (só na FTF); o Taiarapu B desistiu antes de jogar
- 2025/26: a última edição: em 2026/27 a liga de Tahiti acabou e os 5 clubes foram admitidos na 1ª divisão (RSSSF, tahiti2027)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- AS Tefana B: 4
- AS Tamarii Punaruu: 3
- AS Arue: 2
- AS Excelsior: 2
- AS Jeunes Tahitiens: 2
- AS Aorai: 2
- AS Taravao AC: 2
- AS PTT: 1
- AS Racing: 1
- AS Manu-Ura: 1
- AS Juventus: 1
- AS Mataiea: 1
- AS Tamarii Faa'a: 1
- AS Vénus: 1
- AS Vaiete: 1
- AS Vairao: 1
- AS Taiarapu: 1
- AS Mira: 1
- Sem campeão: 2003/04, 2004/05, 2011/12

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1965 | AS PTT | AS Racing |
| 1968 | AS Arue | — |
| 1969 | AS Racing | AS Manu-Ura |
| 1970 | AS Manu-Ura | AS Vaiete |
| 1971 | AS Excelsior | AS PTT |
| 1985 | AS Juventus | — |
| 1999/00 | AS Mataiea | Central Sport |
| 2001/02 | AS Jeunes Tahitiens | AS Fei Pi |
| 2002/03 | AS Tamarii Faa'a | — |
| 2003/04 | — | — |
| 2004/05 | — | — |
| 2005/06 | AS Vénus | AS Vairao |
| 2006/07 | AS Aorai | AS Jeunes Tahitiens |
| 2007/08 | AS Vaiete | AS Excelsior |
| 2008/09 | AS Tamarii Punaruu | AS Aorai |
| 2009/10 | AS Vairao | Central Sport |
| 2011/12 | — | — |
| 2012/13 | AS Taravao AC | AS Excelsior |
| 2013/14 | AS Aorai | AS Arue |
| 2014/15 | AS Tefana B | AS Aorai |
| 2015/16 | AS Tefana B | AS Arue |
| 2016/17 | AS Tamarii Punaruu | AS Tefana B |
| 2017/18 | AS Jeunes Tahitiens | AS Arue |
| 2018/19 | AS Taravao AC | AS Olympic Mahina |
| 2019/20 | AS Excelsior | AS Arue |
| 2020/21 | AS Tamarii Punaruu | AS Tamarii Temanava |
| 2021/22 | AS Taiarapu | AS Tefana B |
| 2022/23 | AS Tefana B | AS Papenoo |
| 2023/24 | AS Mira | AS Tefana B |
| 2024/25 | AS Tefana B | AS Jeunes Tahitiens |
| 2025/26 | AS Arue | AS Excelsior |

**Rebaixados marcados na classificação:** 3 em 2 edições (só onde a tabela publicada marca a queda); quem mais caiu: Papeari (1), AS Vaiotaha (1), AS Hitiaa (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1969: Papeari -1
- 2007/08: AS Papara -2
- 2007/08: AS Vaiari Nui -1
- 2008/09: AS Vénus -1
- 2008/09: AS Arue -1
- 2008/09: AS Papenoo -7
- 2009/10: AS Vairao +2
- 2009/10: Central Sport +4
- 2009/10: AS Excelsior +4
- 2009/10: AS Aorai +2
- 2009/10: AS Roniu +2
- 2009/10: AS Olympic Mahina +8
- 2009/10: AS Papenoo +2
- 2009/10: AS Tamarii Punaruu +2
- 2009/10: AS Vaiari Nui +2
- 2012/13: AS Toanui -1
- 2014/15: AS Tamarii Punaruu -8
- 2015/16: AS Arue +6
- 2015/16: AS Olympic Mahina +4
- 2015/16: AS Jeunes Tahitiens +2
- 2015/16: AS Taravao AC +2
- 2015/16: AS Papenoo +2
- 2015/16: AS Tamarii Punaruu +10
- 2015/16: AS Excelsior +2
- 2016/17: AS Tamarii Punaruu +6
- 2016/17: AS Aorai +2
- 2016/17: AS Jeunes Tahitiens -2
- 2016/17: AS Excelsior +2
- 2016/17: AS Taiarapu B -1
- 2016/17: AS Vaiete -3
- 2016/17: AS Papenoo -6
- 2017/18: AS Jeunes Tahitiens +4
- 2017/18: AS Arue +2
- 2017/18: AS Olympic Mahina +2
- 2017/18: AS Papenoo +2
- 2017/18: AS Excelsior +2
- 2017/18: AS Vaiete -6
- 2018/19: AS Taravao AC -2
- 2018/19: AS Tefana B -1
- 2018/19: AS Excelsior -2
- 2018/19: AS Vaiete -4
- 2018/19: AS Papenoo -8
- 2018/19: AS Papara -3
- 2019/20: AS Papenoo -4
- 2020/21: AS Tamarii Punaruu +2
- 2020/21: AS Taiarapu -1
- 2020/21: AS Olympic Mahina B -1
- 2021/22: AS Arue -1
- 2021/22: AS Tamarii Punaruu B -1
- 2021/22: AS Vénus B -1
- 2021/22: AS Dragon B -1
- 2021/22: AS Vaiete -1
- 2022/23: AS Manu-Ura -1
- 2022/23: AS Arue -3
- 2022/23: AS Mataiea -1
- 2022/23: Central Sport B -2
- 2022/23: AS Dragon B -1
- 2022/23: AS Vénus B -2
- 2022/23: AS Hitiaa -1
- 2023/24: AS Mataiea -1
- 2023/24: AS Tamarii Punaruu B -1
- 2023/24: AS Arue -2
- 2023/24: AS Vénus B -1
- 2024/25: AS Tefana B -1
- 2024/25: AS Papenoo -1
- 2024/25: AS Vénus B -1
- 2024/25: AS Excelsior -1
- 2025/26: AS Tefana B -2
- 2025/26: AS Manu-Ura -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tah-2/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 2)

- **tahiti2024 · 396:** «16   9  5  4  51-21» → «16   9  3  4  51-21»: Excelsior com 9+5+4 = 18 jogos numa tabela de 16: a FTF dá 9 vitórias, 3 empates e 4 derrotas (46 pontos, a conta certa no 4-2-1)
- **tahiti2024 · 577:** «16   9  5  4  51-21» → «16   9  3  4  51-21»: a mesma tabela, repetida no fim da seção

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 5)

- **tahiti09 · 791:** ({'obs': ['placar em campo 4-0; vitória dada ao Vaiari Nui por 0-3 (o Vénus escalou um jogador irregular)']}, 'a nota "[awarded 0-3; originally 4-0, Vénus fielded ineligible player]" termina na linha de baixo')
- **tahiti09 · 792:** ({'obs': []}, 'a nota "fielded ineligible player" ao lado é o fim da nota do Vénus x Vaiari Nui, de cima')
- **tahiti09 · 795:** ({'gm': None, 'gv': None, 'esp': 'awd', 'vence': 'nenhum', 'gols_texto': '', 'gols_conta': (1, 0), 'obs': ['derrota para os dois clubes (o Arue escalou um jogador com menos de 16 anos); placar em campo 1-2']}, 'a RSSSF: "awarded 1-0 loss to Roniu and 0-1 loss to Arue (fielded player under 16); originally 1-2" e "2 more losses than wins due to award Roniu vs Arue in round 1"; a nota corre ao lado das duas linhas de baixo; a tabela conta o 1-0 nos gols')
- **tahiti09 · 797:** ({'obs': []}, 'a nota "originally 1-2]" ao lado é o fim da nota do Roniu x Arue, de cima')
- **tahiti2010 · 804:** ({'obs': []}, 'a nota "due to unplayable pitch]" ao lado é o fim da nota do Aorai x Jeunes Tahitiens (abandonado), de cima')

### Identidade dos clubes

Regras em `coleta/tah-2/clubes_tah2.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 2ª divisão de Tahiti (tah-2): os da tah-1 e da tah-copa com o mesmo nome (coleta/tah-copa/
clubes_copa.py, que já carrega coleta/tah-1/clubes_tah.py; os dois pelo caminho do arquivo, com importlib) e os que só
aparecem aqui (EXTRA), com cidade e ilha; também as grafias do calendário da FTF ("AS JT", "AS OL.MAHINA", "AS OM 2",
"AS TFC", "AS TAC", "AS EXCLESIOR").

Decisões (escopo aprovado pelo Guilherme em 23/12/2026, com a recomendação da pesquisa de 22/12):
- times B, 2 e reservas são clubes à parte, com o sufixo "B" sempre (o "2" da FTF e da RSSSF dos anos 2020 e o "B" dos
  anos 2010 são o mesmo time reserva): "AS Tefana B" (o nome que a tah-copa já usa), "AS Taiarapu B", "AS Pirae B",
  "AS Vénus B", "Central Sport B", "AS Dragon B", "AS Excelsior B", "AS Manu-Ura B", "AS Mataiea B", "AS Olympic Mahina B",
  "AS Tamarii Punaruu B";
- no calendário da FTF de 2016/17, 2018/19 e 2019/20, "AS TEFANA" é o time B (a RSSSF escreve "AS Tefana B"; o AS Tefana
  jogava a 1ª divisão); em 2016/17 também "TAIARAPU FC" = AS Taiarapu B; em 2015/16 "AS PUEU" = AS Taravao AC (os mesmos
  números da RSSSF, 12-7-5, 83-35 e a punição de 2; manda os jogos no estádio de Pueu, como o "AS TAC" de 2018/19);
- "A.S.P.T." (1969-1971) = AS PTT: a própria RSSSF diz "A.S.P.T. aka A.S. Postes" (tahiti69, tahiti70, tahiti71), e a
  tah-copa já liga "Postes" ao AS PTT; o "Postes" de 1965 também. Achado para a tah-copa (não mexido): lá o "ASPT" de
  1969/70 ficou como clube à parte;
- "Paea" (1969-1971) = AS Manu-Ura ("A.S. Manu Ura de Paea", como na tah-1 e na tah-copa);
- "Hitia'a" / "AS HITIA'A FC" = AS Hitiaa (o da tah-copa); "Vaiarii Nui" = AS Vaiari Nui (tah-copa);
- "AS Toanui" (2012/13) e "Central Sport B" (2016/17, barragem com a 3ª divisão) só aparecem aqui.

Uso: clube(nome, ano) -> nome de exibição (ou None). ano = ano de início da temporada.
```

## 8. O que não deu para coletar

- **Edições sem jogos** (7): 1965, 1968, 1985, 1999/00, 2002/03, 2003/04, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1960s, 1970s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 1970s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 2ª divisão de Tahiti, 1965-2025/26 (31 edições), com os playoffs mistos e as barragens como fase final; o campeão é o 1º mesmo sendo time B sem acesso.
- 2003/04, 2004/05 e 2011/12 sem campeão (D-31); em 2021/22 e 2022/23 a RSSSF anula um jogo que a FTF conta (vale a FTF).
- A fase 2 de 2013/14 só tem a tabela parcial, e a Super Ligue Vini de 2012/13 parou antes do fim; faltam os autores dos gols da FTF.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tah-2.md`):

- TAH2-001 (alta) B acesso — 1970-2024/25 (17 casos): Todos estão na tah-1 da temporada seguinte (revisao/TAH2/acesso_sem_marca.txt), e a observação de cada edição diz que subiram. Wikipédia fr (temporadas da Ligue 1, 'Promu de Division 2'): Aorai 2015/16, Arue e Olympic Ma
- TAH2-002 (media) E identidade (tah-1, tah-copa) — 2020/21-2025/26: RSSSF tahiti2021: '[*] AS Taravao AC were renamed AS Pueu'. Wikipédia en 2020-21 Tahiti Ligue 1: 'Taravao AC changed name to AS Pueu'. Wikipédia fr 2020-2021: 'AS Taravao AC est renommé AS Pueu'. A regra da tah-2 está ce

## 10. Arquivos e comandos

Código em `coleta/tah-2/`:

| Arquivo | O que faz |
|---|---|
| `baixar_ftf.py` | Baixa do site da FTF (tps.ftf.pf, aberto sem login) o calendário da 2ª divisão de Tahiti ("Ligue 2"), de 2015/16 a |
| `baixar_rsssf.py` | Páginas da RSSSF da 2ª divisão de Tahiti (tah-2) em data/coleta/tah-2/rsssf/: as páginas de temporada da tah-1 |
| `clubes_tah2.py` | Identidade dos clubes da 2ª divisão de Tahiti (tah-2): os da tah-1 e da tah-copa com o mesmo nome (coleta/tah-copa/ |
| `explicacoes.py` | Correções e explicações da 2ª divisão de Tahiti (tah-2), cada uma com o motivo. |
| `ftf.py` | Leitor do calendário da FTF (tps.ftf.pf, aberto sem login) da 2ª divisão de Tahiti (tah-2), nas páginas guardadas em |
| `importar.py` | Segunda Divisão Taitiana (tah-2): a 2ª divisão da ilha de Tahiti, abaixo da 1ª divisão (tah-1), com acesso e queda. |

- Fontes baixadas: `data/coleta/tah-2/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`.
- Pacote: `data/coleta/tah-2/pacote/`; relatório: `docs/coleta/tah-2.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tah-2/baixar_ftf.py
python coleta/tah-2/baixar_rsssf.py
python coleta/tah-2/importar.py
python coleta/tah-2/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py tah-2 <scratchpad>
python coleta/comum-oceania/documentar.py
```

