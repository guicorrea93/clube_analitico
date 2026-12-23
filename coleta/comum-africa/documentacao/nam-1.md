# Campeonato Namibiano (`nam-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/nam-1/pacote/`, do código `coleta/nam-1/` e do relatório `docs/coleta/nam-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 36, de 1985 a 2025/26; 11 sem jogos.
- **Jogos:** 4174 (4064 com placar); **gols:** 11204; **gols com autor:** 543 (5%); **cartões:** 0.
- **Clubes:** 54; **artilheiros:** 4 edições com artilheiro (4 linhas, com empates).
- **Classificação final:** 36 edições; **tabelas publicadas guardadas para conferência:** 446 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional da Namíbia (Namibia Premier League, Namibia Premiership) e, antes da independência, a NNSL (Namibia National Soccer League, a 1ª liga nacional do Sudoeste Africano), de 1985 a 2025/26, como a lista de campeões da RSSSF ("including NNSL"): 36 campeões. As ligas regionais de antes de 1985, 1997, 2016/17, 2019/20, 2021/22 (não disputados) e a liga de transição de 2021 ficam de fora.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Namíbia (nam-1): de 1985 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): a NNSL (Namibia National Soccer League, a 1ª liga nacional, de 1985 a 1990, ainda
no Sudoeste Africano) e a Premier League / Namibia Premiership desde a independência, como a contagem da lista da RSSSF
(tablesn/namichamp.html) "including NNSL (since 1985), 36": 36 edições, todas com campeão.
Decisões do Guilherme (23/12, opção A em todas):
- começa em 1985, com a NNSL (1985 a 1989) e a Premier League de 1990 na mesma liga (como a era da Rodésia no zim-1);
- as ligas regionais do Sudoeste Africano (Windhoek e Walvis Bay, 1961 a 1980) e o SWA Championship de 1977 ficam de
  fora, assim como a liga paralela de 1985 a 1989 (a Central Football League / ASA, dos clubes da SWAFA);
- a liga de transição de 2021 (a NPFL; a lista: "2020/21 not held [transitional league abandoned]") fica de fora;
- a temporada de jul/1997 a jul/1998 é a "1997/98" (o título da página nami98; a lista diz "1998");
- os anos com dados parciais entram com o campeão e o que houver: a tabela parcial (1985, 1987), só a ordem (1989), só
  o campeão (1990: as tabelas dos grupos de 11/jul e nenhum dado do playoff do título), o campeão e a lista dos
  participantes (1995, 1996);
- 2018/19: os jogos do Young African (expulso, resultados anulados) ficam de fora; vale a tabela oficial, com 15 clubes.
Ficam de fora também 1997, 2016/17, 2019/20 e 2021/22 (não disputados), a 2026/27 (em andamento), os play-offs de acesso
e rebaixamento (1990, 1991, 1992, 2013/14), as copas e a 2ª divisão.

Temporadas: ano civil de 1985 a 1996; 1997/98; 1999 e 2000 de ano civil; duas metades de 2001/02 em diante (não houve
2000/01).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (nami85 ... nami99, nami00 ... nami09, nami2010 ...
nami2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da liga ("NNSL Super
league", "Premier League", ""Tafel Lager" Premier League", "Namibia Premier League", "Namibia Premiership"); linha
final None: a copa ou outra competição (FIM_PADRAO / FIM_SEMPRE). O ogol ("Liga Namibiana") tem os jogos de 2012/13 a
2024/25 (sem 2016/17, 2023/24 e 2025/26): 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 36, de 1985 a 2025/26, como a lista de campeões da RSSSF (`namichamp.html`, "Number of Titles (including NNSL (since 1985), 36)"): todas com campeão, 6 da NNSL (1985 a 1990, antes da independência) e 30 desde 1991. Temporadas: ano civil de 1985 a 1996, 1997/98, 1999 e 2000 de ano civil, duas metades de 2001/02 em diante. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1985 a 1996 só a tabela final, a tabela parcial, a ordem ou o campeão e os participantes, com 2 jogos em 1985 e o playoff do título de 1994; parte dos jogos de 1997/98 a 2004/05; a temporada inteira de 2005/06 em diante, menos 2011/12, só com a tabela); ogol (Liga Namibiana: os jogos de 2012/13 a 2024/25, sem 2016/17 e 2023/24, para conferir data e placar); Wikipédia (as listas de campeões do en e do fr, 2ª fonte do campeão; o vice de 2022/23 em diante; a lista de artilheiros do en; as tabelas dos artigos de temporada em inglês ou em francês, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF; os que mudaram de nome são um só, pelas notas das páginas; a franquia vendida (Bucks Buccaneers) é outro clube; nomes genéricos ou repetidos em outro país levam a cidade. Regras em `coleta/nam-1/clubes_nam.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1991, 3 de 1992 em diante). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 16.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (20): 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997/98, 1999, 2000, 2001/02, 2002/03, 2003/04, 2004/05, 2011/12.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1980s | 5 | 2 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 9 | 256 | 98% | 0% | 32% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 1616 | 100% | 0% | 88% | 0% | 0% | 0% | 10% | 0.0 |
| 2010s | 8 | 1333 | 100% | 0% | 93% | 0% | 0% | 0% | 2% | 0.0 |
| 2020s | 4 | 967 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1985: 8 clubes
- 1986: 10 clubes
- 1987: 7 clubes
- 1988 a 1989: 16 clubes
- 1990: 1 clubes
- 1991: 16 clubes
- 1992: 14 clubes
- 1993: 12 clubes
- 1994: 15 clubes
- 1995: 12 clubes
- 1996: 15 clubes
- 1997/98 a 1999: 12 clubes
- 2000: 14 clubes
- 2001/02: 9 clubes
- 2002/03 a 2004/05: 16 clubes
- 2005/06 a 2013/14: 12 clubes
- 2014/15 a 2017/18: 16 clubes
- 2018/19: 15 clubes
- 2022/23 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1985 a 1991: 2
- 1992 a 2025/26: 3

**Nome oficial:**

- 1985 a 1989: NNSL Super League
- 1990 a 2018/19: Premier League
- 2022/23 a 2025/26: Namibia Premiership

**Formato** (fases na ordem, do edicoes.csv):

- 1985: jogos incompletos (só os 2 jogos da última rodada)
- 1986: sem jogos (só a tabela final)
- 1987: sem jogos (só a classificação incompleta)
- 1988: sem jogos (só a tabela final)
- 1989: sem jogos (só a classificação incompleta)
- 1990: sem jogos (só o campeão)
- 1991 a 1993: sem jogos (só a tabela final)
- 1994: jogos incompletos (só os 4 jogos do playoff do título)
- 1995 a 1996: sem jogos (só a classificação incompleta)
- 1997/98: jogos incompletos (131 dos 132 jogos com resultado; 4 sem placar)
- 1999: jogos incompletos (119 dos 132 jogos)
- 2000: jogos incompletos (168 dos 182 jogos)
- 2001/02: jogos incompletos (200 dos 240 jogos)
- 2002/03: jogos incompletos (164 dos 240 jogos com resultado; 23 sem placar)
- 2003/04: jogos incompletos (185 dos 240 jogos com resultado; 35 sem placar)
- 2004/05: jogos incompletos (232 dos 240 jogos com resultado; 24 sem placar)
- 2005/06 a 2010/11: pontos corridos
- 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1994: Jogos de classificação (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 35 edições
- lista de campeões da RSSSF: 1 edições

**Observações das edições:**

- 1985: a página só traz os 2 jogos da última rodada (20/out) e a tabela final parcial: os jogos e os pontos dos 4 primeiros e só a ordem do 5º ao 8º (Black Africa, Orlando Pirates e Benfica empatados em 5º)
- 1986: a página só traz a tabela final ("Reported Final Table"), sem os jogos
- 1987: a página só traz a tabela final parcial ("Top Final Table": do 1º ao 5º e os dois últimos) e uma tabela de 20/nov ("Reported Table (Nov 20)", com 20 a 26 jogos por clube), sem os jogos; o Sorrento Bucs e o Hungry Lions não caíram (a liga passou a 16 clubes em 1988)
- 1988: a página só traz a tabela final ("Reported Final Table"), sem os jogos; ela mesma avisa que a tabela tem "arithmetically absurd records for various clubs" (3 vitórias a mais que derrotas, saldo total +41)
- 1989: a página só traz a ordem final dos 16 clubes, sem números
- 1990: a página só traz as tabelas dos três grupos em 11/jul ("Reported Tables (Jul 11)", antes do fim da fase de grupos) e diz do playoff do título "no data available"; o campeão (Orlando Pirates) vem da página e da lista; o play-off de rebaixamento do começo de 1991 fica de fora
- 1991: a página só traz a tabela de 3/out ("Reported Table (Oct 3)", com o campeão), sem os jogos; o Nampol caiu direto e o Sorento Bucs no play-off de rebaixamento (fora do pacote), em que o Civics ficou
- 1992: a página só traz a tabela final, sem os jogos; o Black Africa e o Tigers ganharam o play-off de rebaixamento (fora do pacote) e ficaram
- 1993: a página só traz a tabela final ("Reported Final Table"), sem os jogos; ela mesma avisa que os pontos do Young Ones e do Ramblers não fecham com as vitórias e os empates; o Eleven Arrows jogou como "Black Arrows"; os dois últimos não caíram (a liga passou a 15 clubes)
- 1994: a página só traz as tabelas finais dos três grupos (sem os jogos) e os 4 jogos do playoff do título; a final (0-0) foi dada ao African Stars porque o goleiro do Liverpool se recusou a continuar na disputa de pênaltis, com 2-0 para o Stars; o Eleven Arrows jogou como "Black Arrows"
- 1995: a página só traz o campeão (Black Africa), o 3º (Civics) e os outros participantes conhecidos, sem posição ("further participants not known")
- 1996: a página só traz o campeão (Blue Waters), o 4º (Civics), os rebaixados (Namib Woestyn e Benfica) e os outros participantes, sem posição
- 1997/98: a tabela final é a "oficial", que a própria página diz estar errada (um gol pró a mais que contra; o saldo do Blue Waters não fecha com nenhum arranjo dos jogos)
- 1999: a página avisa que a tabela final tem "some obvious discrepancies with the given results"
- 2000: a página avisa que a tabela final "does not fit reported results"
- 2001/02: a classificação é o "Final Ranking" da página: os pontos do 1º ao 3º, o 4º (Ramblers) sem números, a campanha do Black Africa (sem a posição; 38 pontos) e os 4 rebaixados (13º a 16º, sem a ordem); a tabela da página não tem as rodadas 12 a 15
- 2011/12: a página só traz a tabela final, sem os jogos
- 2013/14: o play-off de acesso e rebaixamento (em Tsumeb) fica de fora; o African Stars foi expulso em 25/jul e readmitido em 27/ago
- 2018/19: o Young African foi expulso em 21/jan (escalou um jogador com documentos falsos na temporada anterior) e teve todos os resultados anulados: os jogos dele ficam de fora e vale a tabela oficial, com 15 clubes; ninguém caiu (não houve 2ª divisão e os 16 entraram na 2022/23)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Black Africa: 10
- African Stars: 9
- Blue Waters: 4
- Civics: 3
- United Africa Tigers: 2
- Orlando Pirates de Windhoek: 2
- Chief Santos: 2
- Chelsea de Grootfontein: 1
- Eleven Arrows: 1
- Ramblers de Windhoek: 1
- Liverpool de Okahandja: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1985 | United Africa Tigers | Blue Waters |
| 1986 | Chelsea de Grootfontein | United Africa Tigers |
| 1987 | Black Africa | Chief Santos |
| 1988 | Blue Waters | Benfica de Tsumeb |
| 1989 | Black Africa | Explorer XI |
| 1990 | Orlando Pirates de Windhoek | — |
| 1991 | Eleven Arrows | African Stars |
| 1992 | Ramblers de Windhoek | Young Ones de Windhoek |
| 1993 | Chief Santos | Black Africa |
| 1994 | African Stars | Liverpool de Okahandja |
| 1995 | Black Africa | — |
| 1996 | Blue Waters | — |
| 1997/98 | Black Africa | Civics |
| 1999 | Black Africa | Life Fighters |
| 2000 | Blue Waters | Black Africa |
| 2001/02 | Liverpool de Okahandja | Blue Waters |
| 2002/03 | Chief Santos | Civics |
| 2003/04 | Blue Waters | Civics |
| 2004/05 | Civics | Blue Waters |
| 2005/06 | Civics | Ramblers de Windhoek |
| 2006/07 | Civics | Oshakati City |
| 2007/08 | Orlando Pirates de Windhoek | Civics |
| 2008/09 | African Stars | Civics |
| 2009/10 | African Stars | Orlando Pirates de Windhoek |
| 2010/11 | Black Africa | Ramblers de Windhoek |
| 2011/12 | Black Africa | Civics |
| 2012/13 | Black Africa | African Stars |
| 2013/14 | Black Africa | African Stars |
| 2014/15 | African Stars | Black Africa |
| 2015/16 | United Africa Tigers | Black Africa |
| 2017/18 | African Stars | Black Africa |
| 2018/19 | Black Africa | African Stars |
| 2022/23 | African Stars | Blue Waters |
| 2023/24 | African Stars | FC Ongos |
| 2024/25 | African Stars | Young African de Gobabis |
| 2025/26 | African Stars | Eeshoke Chula Chula |

**Rebaixados marcados na classificação:** 56 em 21 edições (só onde a tabela publicada marca a queda); quem mais caiu: Golden Bees (3), Benfica de Tsumeb (3), United Stars de Rundu (3), Touch & Go (3), Life Fighters (3).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1988: Orlando Pirates de Windhoek +2
- 1988: Life Fighters +1
- 1991: Civics +1
- 1993: Young Ones de Windhoek -1
- 1993: Ramblers de Windhoek -1
- 2000: Eleven Arrows -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nam-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 9)

- **nami04 · 100:** «1-0 or 2-1  Life Fighters» → «w-l  Life Fighters  [bt; 1-0 or 2-1]»: a página dá dois placares possíveis ("1-0 or 2-1"): fica só o resultado, sem placar
- **nami04 · 101:** «3-1 or 2-0  Ramblers» → «w-l  Ramblers  [bt; 3-1 or 2-0]»: a página dá dois placares possíveis ("3-1 or 2-0"): fica só o resultado, sem placar
- **nami04 · 102:** «0-0 or 1-1  Ramblers» → «drw  Ramblers  [0-0 or 1-1]»: a página dá dois placares possíveis ("0-0 or 1-1"): fica só o resultado, sem placar
- **nami04 · 103:** «3-2 or 2-1  African Stars» → «w-l  African Stars  [bt; 3-2 or 2-1]»: a página dá dois placares possíveis ("3-2 or 2-1"): fica só o resultado, sem placar
- **nami09 · 27:** «22  2  7 14  15-39» → «22  2  6 14  15-39»: a linha diz 7 empates (2+7+14 = 23 jogos); a soma dos jogos da página e os 12 pontos dão 6
- **nami09 · 289:** «22  2  7 14  15-39» → «22  2  6 14  15-39»: a linha diz 7 empates (2+7+14 = 23 jogos); a soma dos jogos da página e os 12 pontos dão 6
- **nami98 · 238:** «Missing Matches» → «[dates unknown]»: os "Missing Matches" não têm data (herdavam a de 28/jun)
- **nami98 · 247:** «Rollers v Chief Santos         [away win]» → «Rollers  l-w  Chief Santos  [lt; away win]»: a página dá só o vencedor ("away win")
- **nami98 · 248:** «Liverpool v Blue Waters        [home win]» → «Liverpool  w-l  Blue Waters  [bt; home win]»: a página dá só o vencedor ("home win")

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 8)

- **2013/14 · nami2014:48:** [inverte = True] mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos (18/out e 2/jul), e o ogol dá este jogo com o mando ao contrário (mesma data e mesmo placar)
- **2014/15 · nami2015:361:** [inverte = True] mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos (10/dez e 1/mai), e o ogol dá este jogo com o mando ao contrário (mesma data e mesmo placar)
- **2014/15 · nami2015:364:** [inverte = True] mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos (12/dez e 2/mai), e o ogol dá este jogo com o mando ao contrário (mesma data e mesmo placar)
- **2014/15 · nami2015:372:** [inverte = True] mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos (14/dez e 3/mai), e o ogol dá este jogo com o mando ao contrário (mesma data e mesmo placar)
- **2014/15 · nami2015:375:** [inverte = True] mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos (14/dez e 3/mai), e o ogol dá este jogo com o mando ao contrário (mesma data e mesmo placar)
- **1994 · nami94:62:** [nota = match finished 0-0; abandoned at 2-0 in the penalty shoot-out (the Liverpool keeper refused to continue); awarded to African Stars] a nota de baixo da página: 0-0 no tempo normal e a final dada ao African Stars
- **1997/98 · nami98:242:** [descartado] linha que repete o jogo abandonado de 25/abr ("see Apr 25")
- **2013/14 · nami2014:191:** [anulado] os pontos dados (2-0, "later annulled") foram anulados; os 8 minutos que faltavam foram jogados em 2/jul (2-0), como a tabela conta

### Divergências entre fontes já explicadas (`EXPLICACOES`, 29)

- **1985:** A RSSSF dá a ordem do 5º ao 8º com Black Africa, Orlando Pirates e Benfica empatados (" 5.Black Africa / .Orlando Pirates / .Benfica / 8.Eleven Arrows"): os três ficam em 5º.
- **1990:** A lista de campeões da RSSSF e a Wikipédia en ("Previous champions") dão o Orlando Pirates; a Wikipédia fr começa a lista em 1991.
- **1994:** Final do playoff do título: 0-0 no tempo normal; na disputa de pênaltis, com 2-0 para o African Stars, o goleiro do Liverpool se recusou a continuar e a final foi dada ao Stars (ver CORRIGE). O 3º lugar (Ramblers 3-2 Tigers) e a final dão as quatro primeiras posições (ORDEM_FINAL); os outros vêm pela posição no grupo e pelos pontos.
- **1994:** A Wikipédia pt (sem fontes, desatualizada) dá o Black Africa campeão; a RSSSF, a Wikipédia en e a fr dão o African Stars: fica a RSSSF.
- **1996:** "Explorers Eleven Arrows" (só na lista de participantes) fica como o Eleven Arrows (o Explorer XI não aparece depois de 1990); a conferir.
- **2001/02:** A RSSSF dá 15 confrontos com o mesmo mando nos dois turnos (United Africa Tigers x Civics, African Stars x Touch & Go, Life Fighters x Young Ones de Windhoek, Hotflames x Touch & Go, Civics x Bee Bob Brothers, United Africa Tigers x Orlando Pirates de Windhoek, Liverpool de Okahandja x Orlando Pirates de Windhoek, Civics x Touch & Go, Ramblers de Windhoek x Black Africa, Ramblers de Windhoek x Hotflames, Liverpool de Okahandja x United Stars de Rundu, Liverpool de Okahandja x Touch & Go, African Stars x Ramblers de Windhoek, Blue Waters x Bee Bob Brothers e Life Fighters x United Stars de Rundu); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- **2001/02:** O "Final Ranking" traz o Black Africa depois de uma linha em branco, sem a posição (30 jogos, 38 pontos): fica logo depois do 4º, com a observação; os 4 rebaixados vêm como "13. / . / . / ." e ficam todos em 13º.
- **2003/04:** A RSSSF dá 11 confrontos com o mesmo mando nos dois turnos (Blue Waters x United Africa Tigers, Friends de Rehoboth x Oshakati City, Orlando Pirates de Windhoek x Benfica de Tsumeb, Blue Waters x Friends de Rehoboth, Eleven Arrows x Friends de Rehoboth, Life Fighters x African Stars, Liverpool de Okahandja x Oshakati City, Civics x African Stars, United Africa Tigers x Liverpool de Okahandja, My Dae Chiefs x Black Africa e Civics x Eleven Arrows); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- **2003/04:** Rodadas 5 e 6: a página dá dois placares possíveis em 4 jogos ("1-0 or 2-1"): entram só com o resultado (CONSERTA_TEXTO).
- **2003/04:** O Liverpool e o SK Windhoek se juntaram em 17/mai ("Liverpool merged with Sport Klub Windhoek"); o "Liverpool/SKW" do fim da temporada fica como o Liverpool de Okahandja.
- **1997/98:** A RSSSF dá 11 confrontos com o mesmo mando nos dois turnos (Liverpool de Okahandja x Blue Waters, Chief Santos x Young Ones de Windhoek, Blue Waters x African Stars, Blue Waters x Young Ones de Windhoek, Oshakati City x Civics, Chief Santos x Civics, Orlando Pirates de Windhoek x Young Ones de Windhoek, African Stars x Orlando Pirates de Windhoek, Oshakati City x Liverpool de Okahandja, Orlando Pirates de Windhoek x Desert Rollers e Desert Rollers x Liverpool de Okahandja); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- **1997/98:** Os "Missing Matches" do fim da página ficam sem data (CONSERTA_TEXTO); a linha que repete o Blue Waters x Chief Santos abandonado de 25/abr sai (CORRIGE); "Rollers v Chief Santos [away win]" e "Liverpool v Blue Waters [home win]" (4/jul) entram só com o vencedor.
- **1999:** A RSSSF dá 1 confronto com o mesmo mando nos dois turnos (Orlando Pirates de Windhoek x Life Fighters, em 14/jun e 1/nov); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- **2002/03:** A RSSSF dá 4 confrontos com o mesmo mando nos dois turnos (Blue Waters x Eleven Arrows, Civics x United Africa Tigers, Liverpool de Okahandja x Friends de Rehoboth e Liverpool de Okahandja x Life Fighters); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- **2002/03:** "Liverpool lost 0-3 at home (to Ramblers?)" fica de fora: a página não tem certeza do adversário.
- **2004/05:** A RSSSF dá 3 confrontos com o mesmo mando nos dois turnos (Ramblers de Windhoek x Civics, Ramblers de Windhoek x Benfica de Tsumeb e Ramblers de Windhoek x Chief Santos); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- **2004/05:** O 11º (Golden Bees) foi ao play-off de acesso e rebaixamento e do 12º ao 16º a um play-off a mais ("Qualifying Playoff"), os dois fora do pacote: os seis caíram (SITUACAO_FIXA); o Friends ganhou o "Qualifying Playoff" e perdeu o play-off.
- **2005/06:** A RSSSF dá 1 confronto com o mesmo mando nos dois turnos (Ramblers de Windhoek x United Africa Tigers, em 12/nov e 27/mai); sem 2ª fonte para dizer qual dos dois tem o mando trocado, fica como a página.
- **2012/13:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 3 jogos (Black Africa x African Stars, Civics x Orlando Pirates de Windhoek e FC Ongos, que a RSSSF chama de Tura Magic, x SK Windhoek); fica o mando da RSSSF.
- **2013/14:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 4 jogos (African Stars x Ramblers de Windhoek, United Africa Tigers x African Stars, Black Africa x Ramblers de Windhoek e African Stars x United Africa Tigers; nos 4 o ogol também dá outra data, de 1 a 10 dias de diferença); fica o mando da RSSSF.
- **2013/14:** Orlando Pirates de Windhoek x African Stars da rodada 1: a RSSSF dá o mesmo mando da rodada 12 e o ogol o mando ao contrário; fica o do ogol (CORRIGE).
- **2013/14:** O 11º (Rundu Chiefs) perdeu o play-off de acesso e rebaixamento (fora do pacote) e caiu (SITUACAO_FIXA). O Ramblers vendeu a franquia à Universidade da Namíbia (o UNAM de 2014/15): ficam clubes separados.
- **2014/15:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 9 jogos (Rebels de Windhoek x United Africa Tigers e Julinho Athletic x United Stars de Rundu em 1/nov, UNAM x Orlando Pirates de Windhoek em 8/nov, Civics x Julinho Athletic e Citizens de Windhoek x United Stars de Rundu em 16/nov, Benfica de Tsumeb x Mighty Gunners em 22/nov, Mighty Gunners x Benfica de Tsumeb em 14/mar e United Africa Tigers x Rebels de Windhoek e United Stars de Rundu x Julinho Athletic em 9/mai); fica o mando da RSSSF.
- **2014/15:** Os 4 jogos de 1 a 3/mai (Black Africa x Citizens de Windhoek, UNAM x Civics, Black Africa x Civics e UNAM x Citizens de Windhoek): a RSSSF repete o mando do turno e o ogol dá o mando ao contrário; fica o do ogol (CORRIGE).
- **2014/15:** O ogol repete 4 jogos do turno com dois ids (United Stars de Rundu x United Africa Tigers, Orlando Pirates de Windhoek x UNAM, Julinho Athletic x Civics e United Stars de Rundu x Citizens de Windhoek) e não tem 4 jogos do returno que a RSSSF traz (United Africa Tigers x United Stars de Rundu em 15/fev; Orlando Pirates de Windhoek x UNAM, Julinho Athletic x Civics e United Stars de Rundu x Citizens de Windhoek em 7 e 8/mar); a soma dos jogos da RSSSF fecha com a tabela final.
- **2015/16:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 4 jogos (Citizens de Windhoek x UNAM em 19/nov; Civics x United Africa Tigers, United Stars de Rundu x Eleven Arrows e Orlando Pirates de Windhoek x African Stars em 31/jan); fica o mando da RSSSF.
- **2017/18:** O ogol dá as datas de duas rodadas inteiras com 6 a 9 dias de diferença (22/out e 26/nov na RSSSF): fica a da RSSSF.
- **2018/19:** O ogol chama o Okahandja United de "Liverpool Okahandja" (com o código do Liverpool): fica o nome da RSSSF e da Wikipédia; a identidade dos dois clubes fica para a revisão.
- **2024/25:** "Civics" (rodadas 1 a 7) e "Bucks Buccaneers" (da 8ª em diante) são o mesmo clube: "Orlando Pirates purchased the premier league status of Civics but initially played as Civics before being renamed Bucks Buccaneers after round 7"; o Civics de antes (que foi para a 2ª divisão) fica separado, como as franquias vendidas do zim-1. O Julinho Sporting passou a se chamar Julinho Athletic depois da 7ª rodada.

### Identidade dos clubes

Regras em `coleta/nam-1/clubes_nam.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Namíbia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF; nomes genéricos ou repetidos em outro país levam a cidade
  ("Orlando Pirates de Windhoek", o da África do Sul é o "Orlando Pirates"; "Liverpool de Okahandja", "Chelsea de
  Grootfontein", "Benfica de Tsumeb", "Young Ones de Windhoek", "Young African de Gobabis", "Ramblers de Windhoek");
  sem cidade na página, o país: "Challengers (Namíbia)" (o lca-1 tem um "Challengers").
- Patrocínios que a RSSSF põe no nome ficam no mesmo clube: "MS Chief Santos" (Marathon Sugar), "Nashua Young Ones",
  "Namsea Orlando Pirates", "Tunacor Blue Waters", "HS Blue Waters", "OFC Life Fighters", "Fire Life Fighters", "NDF
  Hotflames", "Pupkewitz UNAM".
- Os que mudaram de nome são um só, pelas notas das páginas: United Africa Tigers = Tigers = Mukorob Pelagic Tigers =
  Pepsi Tigers = MP Tigers = B & S Tigers ("[*] new name for Mukorob Pelagic Tigers", 1999; a Wikipédia en: "United
  Africa Tigers"); Eleven Arrows = Black Arrows de 1993 e 1994 ("Eleven Arrows apparently played as Black Arrows");
  FC Ongos = Tura Magic ("Tura Magic were renamed FC Ongos", 2023/24); Julinho Athletic = Julinho Sporting ("Julinho
  Sporting FC were renamed Julinho Athletic FC after round 7", 2024/25); King Kauluma Palace = KK Palace; Eeshoke Chula
  Chula = Chula Chula; Liverpool de Okahandja = "Liverpool/SKW" de 2003/04 ("on May 17 Liverpool merged with Sport Klub
  Windhoek"; o SK Windhoek de 1990, 1991 e de 2006/07 em diante fica separado).
- Separados (franquia vendida, como no zim-1): o Bucks Buccaneers de 2024/25 em diante e o Civics ("Orlando Pirates
  purchased the premier league status of Civics but initially played as Civics before being renamed Bucks Buccaneers
  after round 7"; o Civics foi para a 2ª divisão). O "Civics" de 2024/25 (rodadas 1 a 7) é o Bucks Buccaneers. O
  Nampol dos anos 1990 e o Khomas NAMPOL de 2023/24 em diante também ficam separados (sem nota que os ligue).
- "Explorers Eleven Arrows" (só na lista de participantes de 1996) fica com o Eleven Arrows (o Explorer XI não aparece
  depois de 1990); pendência para a revisão.
- Nomes curtos da página de 1997/98 ("Pirates", "Stars", "Rollers", "Fighters", "Santos") e grafias com erro ("Yong
  Ones", "Life Lighters", "Tough & Go", "Oshakati C.") vão para o clube certo.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** as ligas regionais e o SWA Championship (1961 a 1980), a Central Football League (1985 a 1989), 1997, 2016/17, 2019/20 e 2021/22 (não disputados), a liga de transição de 2021, a 2026/27 (em andamento), os play-offs de acesso e rebaixamento (1990, 1991, 1992, 2013/14), as copas e a 2ª divisão.
- **Edições sem jogos** (11): 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1995, 1996, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1985 a 1996 pela página de cada temporada da RSSSF: só a tabela final em 1986, 1988, 1991, 1992 e 1993 (1988, 1991 e 1993 com linhas que a própria página marca como inconsistentes); a classificação incompleta em 1985 (os pontos dos 4 primeiros, com 2 jogos), 1987 ("Top Final Table") e 1989 (só a ordem); 1990 só com o campeão (as tabelas dos grupos são de 11/jul e o playoff do título não tem dados); 1994 com as tabelas dos grupos e os 4 jogos do playoff; 1995 e 1996 só com o campeão e os participantes, sem posição. Fonte que resolveria: o arquivo da Namibia Football Association, The Namibian, New Era ou Republikein.
- Decisões do Guilherme (23/12, opção A em todas): começa em 1985 com a NNSL; fora as ligas regionais do Sudoeste Africano e o SWA Championship (1961 a 1980), a Central Football League (1985 a 1989) e a liga de transição de 2021; a temporada de jul/1997 a jul/1998 é a "1997/98" (a lista diz "1998"); os anos parciais entram com o que houver; 2018/19 sem os jogos do Young African (expulso), com a tabela oficial de 15 clubes. Fora também 1997, 2016/17, 2019/20, 2021/22 (não disputados) e os play-offs de acesso e rebaixamento (1990, 1991, 1992, 2004/05, 2013/14).
- 1997/98 a 2004/05 com parte dos jogos (de 119 a 232 por temporada; em 2002/03, 2003/04 e 2004/05 muitos só com o vencedor) e 2001/02 com a classificação do "Final Ranking" (o Black Africa sem posição, os 4 rebaixados empatados em 13º); confrontos com o mesmo mando nos dois turnos, sem 2ª fonte, em 1997/98 (11), 1999 (1), 2001/02 (15), 2002/03 (4), 2003/04 (11), 2004/05 (3) e 2005/06 (1). As 16 tabelas de 2005/06 a 2025/26 fecham com a soma dos jogos (2008/09 com a linha do Chief Santos corrigida pela soma; 2013/14 com o 2-0 anulado; 5 mandos de 2013/14 e 2014/15 trocados pelo ogol).
- Artilheiros com duas fontes em 4 anos (2004/05 a 2007/08; COD1-009): 2001/02 e 2003/04 divergem (RSSSF 27 e 29, Wikipédia 29 e 30), a RSSSF não dá artilheiro nos outros anos e os de 2022/23 em diante só estão na Wikipédia; 1987 (Dawid Snewe, 37) só na RSSSF. Autores dos gols em 543 de 11.204 gols (2003/04, 2007/08, 2009/10 e 2010/11); cartões, nenhum.
- Identidade a conferir: United Africa Tigers = Tigers = Mukorob Pelagic Tigers = Pepsi Tigers = MP Tigers = B & S Tigers; Eleven Arrows = Black Arrows (1993 e 1994) e o "Explorers Eleven Arrows" da lista de 1996; FC Ongos = Tura Magic; Julinho Athletic = Julinho Sporting; Liverpool de Okahandja = "Liverpool/SKW" (2003/04; o SK Windhoek de 2005/06 em diante separado); Bucks Buccaneers separado do Civics ("Orlando Pirates purchased the premier league status of Civics", 2024/25); Ramblers x UNAM (franquia vendida em 2014); Nampol x Khomas NAMPOL. O ogol chama o Okahandja United de 2018/19 de "Liverpool Okahandja", troca o mando em 20 jogos de 2012/13 a 2015/16 e repete 4 jogos de 2014/15.

## 10. Arquivos e comandos

Código em `coleta/nam-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato da Namíbia no ogol ("Liga Namibiana", id 2090) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato da Namíbia para data/coleta/nam-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Namíbia e os de cada temporada que eles ligam, para |
| `clubes_nam.py` | Identidade dos clubes da Namíbia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato da Namíbia: nomes reconhecidos e soma dos jogos x tabelas publicadas pela |
| `edicoes.py` | Edições do campeonato nacional da Namíbia (nam-1): de 1985 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato da Namíbia, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato da Namíbia e grava o pacote em data/coleta/nam-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato da Namíbia: trechos das páginas da RSSSF (data/coleta/nam-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (2ª fonte do campeonato da Namíbia; a ESPN não tem a liga namibiana). |
| `ver.py` | Ajuda da conferência do campeonato da Namíbia: mostra os jogos entre dois clubes numa edição, com a linha da |
| `wiki_tabelas.py` | Wikipédia do campeonato da Namíbia (data/coleta/nam-1/wikipedia/): |

- Fontes baixadas: `data/coleta/nam-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-nam-1/`.
- Pacote: `data/coleta/nam-1/pacote/`; relatório: `docs/coleta/nam-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/nam-1/baixar_ogol.py
python coleta/nam-1/baixar_rsssf.py
python coleta/nam-1/baixar_wikipedia.py
python coleta/nam-1/importar.py
python coleta/nam-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py nam-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

