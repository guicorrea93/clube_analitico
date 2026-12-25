# Campeonato Anguilano (`aia-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/aia-1/pacote/`, do código `coleta/aia-1/` e do relatório `docs/coleta/aia-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 27, de 1997/98 a 2026; 9 sem jogos.
- **Jogos:** 653 (652 com placar); **gols:** 2898; **gols com autor:** 12 (0%); **cartões:** 0.
- **Clubes:** 22; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 27 edições; **tabelas publicadas guardadas para conferência:** 128 linhas.
- **No banco:** ainda não; **último commit do pacote:** 56be6d253.
- **Observação da competição:** Liga nacional de Anguila (AFA; League, AFA League Competition, National Football League, Premier League e AFA Football League) de 1997/98 a 2026, uma edição por título da lista de campeões da RSSSF (26 títulos), e 2019, abandonada sem campeão. 1999/00 não foi disputada (furacão Lenny). Até 2011/12 quase só o campeão e o topo da tabela; de 2012/13 em diante os jogos das páginas da RSSSF.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Anguila (aia-1), uma por título, como na lista de campeões da RSSSF (tablesa/anguillachamp.html).
Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): a liga nacional da AFA de 1997/98 a 2026, os 26 títulos da lista, e
a temporada 2019, abandonada e sem campeão:

- o nome muda com o tempo: "League" (1998/99 a 2009/10), "AFA League Competition" (2001/02), "National Football League"
  (2010/11), "Premier League" (2011/12 e 2012/13), "AFA Football League" (2013/14 em diante);
- 1999/00 não foi disputada (furacão Lenny) e não há 2003/04 nem 2018/19 como título; a lista chama de "2018" e "2019" as
  temporadas que as páginas chamam de 2017/18 e 2018/19 (a liga foi de fevereiro a maio): aqui como a lista;
- 2021, abandonada pela covid-19, teve campeão declarado em fevereiro de 2022 (Roaring Lions): entra como título;
- em 2004 o título saiu de uma final única; em 2005/06 de uma final mata-mata depois da fase regular; em 2020 e 2022 do
  playoff depois da fase regular (os dois entram);
- ficam de fora as copas (Knock-Out Cup, President's Cup, Soccerama, Commissioner's Cup), a Digicel Champions League 2020, a
  AFL Champions League e a AFL Development League 2022 (pós-temporada), a Super Four 2026 (pós-temporada: o campeão é o 1º
  da tabela), o Preseason Tournament 2021 e o torneio de bairros Orlando Johnson.
```

**Edições:** 27, uma por título da liga nacional, como a lista de campeões da RSSSF (`anguillachamp.html`, 26 títulos de 1997/98 a 2026, sem o vice), e 2019, abandonada sem campeão ("apparently abandoned"). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): 1999/00 não foi disputada (furacão Lenny); a lista chama de "2018" e "2019" as temporadas que as páginas chamam de 2017/18 e 2018/19 (a liga foi de fevereiro a maio): aqui como a lista; 2021, abandonada pela covid-19, teve o Roaring Lions declarado campeão em fevereiro de 2022; em 2004 o título saiu de uma final única, em 2005/06 de uma final mata-mata e em 2020 e 2022 do playoff depois da fase regular (os dois entram). Ficam de fora as copas (Knock-Out Cup, President's Cup, Soccerama, Commissioner's Cup), a Digicel Champions League 2020, a AFL Champions League e a AFL Development League 2022, a Super Four 2026 (pós-temporada: o campeão é o 1º da tabela), o Preseason Tournament 2021 e o torneio de bairros Orlando Johnson.

**Clubes:** nomes e identidades no começo de `coleta/aia-1/clubes_aia.py` (Attackers = Sunset Attackers = Sunset Homes Attackers; Enforcers = Police FC; Spartans International e ALHCS Spartans são dois clubes; ALHCS Spartans Int'l, de 2017/18 em diante, é a continuação do ALHCS...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 11.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (16): 1997/98, 1998/99, 2000/01, 2001/02, 2002/03, 2004, 2005/06, 2006/07, 2007/08, 2008/09, 2009/10, 2010/11, 2011/12, 2013/14, 2016/17, 2019.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 8): 2004, 2005/06, 2006/07, 2007/08, 2008/09, 2009/10, 2016/17, 2019.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2024 (73 de 72).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 2 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 9 | 36 | 75% | 0% | 36% | 0% | 0% | 0% | 6% | 0.0 |
| 2010s | 9 | 135 | 97% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 482 | 100% | 0% | 83% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1997/98: 0 clubes
- 1998/99: 7 clubes
- 2000/01 a 2001/02: 5 clubes
- 2002/03: 0 clubes
- 2004: 2 clubes
- 2005/06 a 2006/07: 7 clubes
- 2007/08: 6 clubes
- 2008/09 a 2011/12: 7 clubes
- 2012/13 a 2013/14: 6 clubes
- 2014/15: 7 clubes
- 2015/16: 5 clubes
- 2016/17: 9 clubes
- 2018: 8 clubes
- 2019: 9 clubes
- 2020: 10 clubes
- 2021 a 2022: 11 clubes
- 2023 a 2024: 9 clubes
- 2025 a 2026: 10 clubes

**Pontos por vitória:**

- 1997/98 a 1998/99: 3
- 2000/01: 5
- 2001/02 a 2026: 3

**Nome oficial:**

- 1997/98 a 2026: Campeonato Anguilano <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1997/98: só o campeão
- 1998/99: só o campeão e o vice
- 2000/01 a 2001/02: sem jogos (só a tabela final)
- 2002/03: só o campeão
- 2004: jogos incompletos; final única (o resto da temporada não é conhecido)
- 2005/06: jogos incompletos; pontos corridos + final (mata-mata)
- 2006/07 a 2009/10: jogos incompletos; pontos corridos
- 2010/11: sem jogos (só a tabela final)
- 2011/12: só o campeão
- 2012/13: pontos corridos
- 2013/14: só o campeão
- 2014/15 a 2015/16: pontos corridos
- 2016/17: jogos incompletos; pontos corridos
- 2018: pontos corridos
- 2019: jogos incompletos; pontos corridos (abandonado)
- 2020: pontos corridos + mata-mata
- 2021: pontos corridos
- 2022: pontos corridos + mata-mata
- 2023 a 2026: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2020: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Disputa do 5º lugar (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 21 edições
- lista de campeões da RSSSF: 6 edições

**Observações das edições:**

- 1997/98: só o campeão (lista da RSSSF, anguillachamp.html): a RSSSF não tem os jogos desta temporada
- 1998/99: a página da RSSSF tem só a tabela de pouco depois da metade do campeonato e a ordem final, sem os números; pontuação: 3 por vitória, 2 pelo empate com gols e 1 pelo empate sem gols (a página) (a classificação é a tabela publicada)
- 2000/01: a página da RSSSF tem só a tabela final, sem os jogos; pontuação: 5 por vitória e 3 pelo empate ("5-3-0 point system", a página) (a classificação é a tabela publicada)
- 2001/02: a página da RSSSF tem só a tabela final, sem os jogos
- 2002/03: só o campeão (lista da RSSSF, anguillachamp.html): a página da temporada traz só a Soccerama 2002, um torneio de um dia, que fica de fora
- 2004: jogos incompletos: a página da RSSSF tem só a final da temporada ("Season Final"), que decidiu o título
- 2005/06: jogos incompletos: a página da RSSSF tem só os 2 primeiros da fase regular e a final mata-mata que decidiu o título ("Knock-Out Final (for championship)")
- 2006/07: jogos incompletos: a página da RSSSF tem a tabela de 19/02/2007 e só os jogos das rodadas 8 a 11
- 2007/08: jogos incompletos: a página da RSSSF tem só 14 jogos (a tabela deles) e os 3 primeiros da tabela final
- 2008/09: jogos incompletos: a página da RSSSF tem só 7 jogos e os 3 primeiros da tabela final, com os pontos
- 2009/10: jogos incompletos: a página da RSSSF tem só 2 jogos e os 3 primeiros da tabela final
- 2010/11: o campeão e o topo da tabela final (os 3 primeiros, com os pontos; página da RSSSF anguilla2011): a RSSSF não tem os jogos desta temporada
- 2011/12: só o campeão (lista da RSSSF, anguillachamp.html): a página da temporada tem só parte do calendário, sem nenhum placar
- 2013/14: só o campeão (lista da RSSSF, anguillachamp.html): a página da temporada tem só os participantes
- 2016/17: jogos incompletos: a página da RSSSF tem só as 4 primeiras rodadas (a tabela delas); o campeão vem só declarado
- 2019: jogos incompletos: a página da RSSSF tem só o calendário de umas rodadas, sem nenhum placar (campeonato abandonado); campeonato abandonado (lista da RSSSF: "apparently abandoned"), sem título; a WFR dá o Kicks United como campeão, mas nenhuma fonte local confirma (a lista)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Roaring Lions: 11
- Attackers (Anguila): 5
- Kicks United: 5
- Spartans International: 2
- Doc's United: 2
- Salsa Ballers: 1
- Sem campeão: 2019

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1997/98 | Spartans International | — |
| 1998/99 | Attackers (Anguila) | Spartans International |
| 2000/01 | Roaring Lions | Attackers (Anguila) |
| 2001/02 | Roaring Lions | Spartans International |
| 2002/03 | Roaring Lions | — |
| 2004 | Spartans International | Cool Runnings |
| 2005/06 | Roaring Lions | Attackers (Anguila) |
| 2006/07 | Kicks United | Attackers (Anguila) |
| 2007/08 | Attackers (Anguila) | Kicks United |
| 2008/09 | Attackers (Anguila) | Kicks United |
| 2009/10 | Roaring Lions | Kicks United |
| 2010/11 | Kicks United | Roaring Lions |
| 2011/12 | Kicks United | — |
| 2012/13 | Attackers (Anguila) | Roaring Lions |
| 2013/14 | Roaring Lions | — |
| 2014/15 | Kicks United | Roaring Lions |
| 2015/16 | Salsa Ballers | Diamond FC |
| 2016/17 | Roaring Lions | — |
| 2018 | Kicks United | Roaring Lions |
| 2019 | — | — |
| 2020 | Roaring Lions | Doc's United |
| 2021 | Roaring Lions | Kicks United |
| 2022 | Roaring Lions | Attackers (Anguila) |
| 2023 | Doc's United | Roaring Lions |
| 2024 | Doc's United | Roaring Lions |
| 2025 | Roaring Lions | Attackers (Anguila) |
| 2026 | Attackers (Anguila) | Roaring Lions |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2000/01: Caribbean All Stars -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/aia-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 12)

- **anguilla08 · 15:** «Doc's United  FC» → «Doc's United FC»: dois espaços no meio do nome
- **anguilla09 · 27:** «Final Round [Mar 22]» → «Last Round [Mar 22]»: a última rodada da liga, com o título de fase final
- **anguilla07 · 22:** «-.Jam Boys(?)        6  0  0  6  GD -29  0» → «7.Jam Boys(?)        6  0  0  6  0  [withdrew]»: a linha do clube que desistiu, só com o saldo ("GD -29")
- **anguilla07 · 59:** «-.Jam Boys(?)        6  0  0  6  GD -29  0» → «7.Jam Boys(?)        6  0  0  6  0  [withdrew]»: a linha do clube que desistiu, só com o saldo ("GD -29")
- **anguilla2021 · 24:** «Table at abandonment:» → «Table (final, season abandoned):»: a tabela da parada é a final
- **anguilla2021 · 169:** «Table at abandonment:» → «Table (final, season abandoned):»: a tabela da parada é a final
- **anguilla2022 · 127:** «[abandoned at 0-11 at half-time;» → «[abandoned at 0-11 at half-time; result apparently stood]»: nota quebrada em duas linhas
- **anguilla2022 · 128:** «result apparently stood]» → «»: nota quebrada em duas linhas
- **anguilla2022 · 142:** «[abandoned at 11-0 in 72';» → «[abandoned at 11-0 in 72', result apparently stood]»: nota quebrada em duas linhas
- **anguilla2022 · 143:** «result apparently stood]» → «»: nota quebrada em duas linhas
- **anguilla2026 · 24:** «18  13  4  3  64-16  41» → «18  13  2  3  64-16  41»: erro de digitação: 13 vitórias e 41 pontos em 18 jogos são 2 empates, como nos jogos
- **anguilla2026 · 234:** «18  13  4  3  64-16  41» → «18  13  2  3  64-16  41»: erro de digitação: 13 vitórias e 41 pontos em 18 jogos são 2 empates, como nos jogos

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2019 · anguilla2019:22:** tabela toda zerada de um campeonato abandonado sem nenhum placar na página (os números não são conhecidos: a WFR dá até um campeão)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 57)

- **1997/98:** a 1ª temporada da lista da RSSSF; não há página da temporada
- **1998/99:** a página: 3 pontos por vitória, 2 pelo empate com gols e 1 pelo 0-0 ("score draws 2 points, no score draws 1 point")
- **1998/99:** a classificação é a ordem final da página ("Final Table"), sem os números: o A.L.H.C.S. Spartans, sem posição, empatado com o Roaring Lions em pontos e saldo, fica em 4º; o J.T. Stars desistiu ("dropped out"); a tabela de pouco depois da metade (6 ou 7 jogos por clube) fica fora
- **1998/99:** o "Coca Cola Spartans International" é o Spartans International; o A.L.H.C.S. Spartans (o time da escola Albena Lake-Hodge) é outro clube (clubes_aia.py)
- **2000/01:** "5-3-0 point system" (a página): 5 pontos por vitória e 3 pelo empate
- **2000/01:** o Caribbean All Stars tem 7 pontos na tabela, e a própria página duvida ("[8 points?]"): 1 vitória e 1 empate dão 8 (o ajuste de -1 na classificação)
- **2004:** o título saiu da final da temporada ("Season Final", 05/12/2004, The Valley): Spartans International 1-0 Cool Runnings FC; o resto da temporada não está na página
- **2005/06:** o título saiu da final mata-mata depois da fase regular ("Knock-Out Final (for championship)", 09/04/2006): Roaring Lions 1-0 Attackers; na fase regular o Roaring Lions foi 1º e o Spartans International 2º ("Top Final Ranking Regular Season"), sem os números
- **2005/06:** participantes (7, a página): Spartans International, Roaring Lions, Kicks United, Jam Boyz, Full Monty, Attackers e Anguilla U-20 (a seleção sub-20); a classificação tem só o campeão e o vice da final
- **2005/06:** a Soccerama, no fim da página, fica de fora
- **2006/07:** a classificação é a tabela da página de 19/02/2007 (11 jogos por clube); os jogos conhecidos são só os das rodadas 8 a 11; Roaring Lions x Spartan (marcado para 25/02, sem placar) fica de fora
- **2006/07:** o 7º clube ("Jam Boys(?)", "probably Jam Boyz") desistiu depois de 6 derrotas: a linha dele dá só o saldo ("GD -29") e entra sem os gols
- **2006/07:** o Knock-Out Tournament, no fim da página, fica de fora
- **2007/08:** a página tem 14 jogos e a tabela deles ("based on known results") e, à parte, o topo da tabela final (Attackers, Kicks United, Roaring Lions): a classificação é esse topo, e os outros 3 clubes entram depois, na ordem da tabela dos jogos conhecidos (que fecha com os 14 jogos)
- **2007/08:** 2 jogos com a data em dúvida na página ("[Nov 7?]", "[Nov 24?]") ficam sem data
- **2007/08:** o artilheiro (Addi John, do Attackers) vem sem o número de gols e fica de fora; a Knock-out Competition fica de fora
- **2008/09:** a página tem 7 jogos e o topo da tabela final com os pontos (Attackers 31, Kicks United 30, Spartan FC 21); "Final Round [Mar 22]" é a última rodada da liga, não uma fase final
- **2008/09:** depois da 1ª rodada os jogos vêm só com a data: ficam sem rodada; um jogo com a data em dúvida ("[Dec 6?]") fica sem data
- **2008/09:** "Cup Winners 2008/09: Attackers FC" é a copa e fica de fora
- **2009/10:** a página tem 2 jogos (14/02/2010, com os autores dos gols) e o topo da tabela final (Roaring Lions, Kicks United, Attackers); os outros participantes (Doc's United, Strikers, Salsa Ballers e Spartan FC) não têm posição na página
- **2009/10:** a Knock-out Cup e o torneio de bairros Orlando Johnson ficam de fora
- **2010/11:** participantes (7, a página): Roaring Lions, Attackers, Doc's United, Spartans FC, Strikers, Salsa Ballers e Kicks United; só os 3 primeiros têm posição
- **2010/11:** a página dá o artilheiro ("Topscorer": Glenville Allen, do Kicks United, 14 gols), mas é uma fonte só e ele fica fora do artilheiros.csv (D-75; revisão de 24/12, AIA1-002)
- **2010/11:** a Soccerama 2010 e a final da Knock-out (Kicks United venceu o Roaring Lions, sem placar) ficam de fora
- **2011/12:** participantes (7, a página): Spartans International, Attackers, Doc's United, Salsa Ballers, Strikers, Kicks United e Roaring Lions; a página tem só os jogos do Attackers nas 6 primeiras rodadas, sem placar
- **2012/13:** a tabela final aparece duas vezes na página (no começo e no fim): conta uma vez
- **2012/13:** as copas (Knockout Championship, President's Cup, Soccerama) ficam de fora
- **2013/14:** participantes (6, a página): ALHCS Spartan, Attackers, Doc's United, Kicks United, Roaring Lions e Salsa Ballers
- **2014/15:** as rodadas vêm fora de ordem na página (a 3ª antes da 2ª; Roaring Lions x Diamond, da 2ª, e Salsa Ballers x Kicks United, da 13ª, em 14/12/2014): ficam as datas da página
- **2014/15:** Kicks United, Roaring Lions e Attackers empatam com 27 pontos: campeão o Kicks United, 1º da tabela e da lista
- **2015/16:** o Kicks United (campeão de 2014/15) e o Roaring Lions desistiram antes do campeonato (a página)
- **2015/16:** a AFA Knockout Cup, no fim da página, fica de fora
- **2016/17:** a página tem só as 4 primeiras rodadas (16 jogos) e a tabela delas, que fecha com os jogos; o campeão (Roaring Lions, 1º dessa tabela) vem só declarado ("Champions: Roaring Lions FC"): a classificação é essa tabela, sem vice (o 2º depois de 4 rodadas não é o vice)
- **2016/17:** o "Police" é o Enforcers (renomeado em 2017/18)
- **2018:** a lista chama de "2018" a temporada que a página chama de 2017/18 (a liga foi de fevereiro a maio de 2018)
- **2018:** Doc's United x ALHCS Spartans Int'l ("unk", placar desconhecido) fica de fora: a tabela dá 6 jogos aos dois
- **2018:** o Police FC passou a se chamar Enforcers FC ("Police FC were renamed Enforcers FC")
- **2018:** o "ALHCS Spartan Int'l" perde o apóstrofo na leitura (o leitor comum descartava o jogo): é o ALHCS Spartans
- **2018:** 4 jogos sem data na página ("[dates?]", "[Apr 22?]"); a Presidents Cup 2017 fica de fora
- **2019:** a lista: "apparently abandoned", e a WFR dá o Kicks United como campeão, sem confirmação de fonte local; sem campeão
- **2019:** a página tem só o calendário de umas rodadas, sem nenhum placar, e a tabela toda zerada: a classificação são os 9 participantes, na ordem da página, sem números (a tabela zerada fica fora: os jogos podem ter sido jogados)
- **2019:** a lista chama de "2019" a temporada que a página chama de 2018/19; a Presidents Cup 2018 fica de fora
- **2020:** o título saiu do playoff (semifinais, disputa do 3º lugar e final): Roaring Lions 3-0 Doc's United na final
- **2020:** a tabela da fase regular aparece duas vezes na página: conta uma vez
- **2020:** a Soccerama, a League Commissioner's Cup, a Digicel Champions League (os 5 primeiros, depois da liga) e o Knockout Tournament ficam de fora; o AFA Development Team (time da federação) jogou só esta temporada
- **2021:** temporada abandonada pela covid-19 depois da 11ª rodada (a 4ª e uns jogos das rodadas 3, 5 e 6 não foram jogados) e playoff cancelado; o Roaring Lions foi declarado campeão em fevereiro de 2022 (a página): a classificação é a tabela da parada ("Table at abandonment"), que fecha com os 46 jogos (os clubes têm de 6 a 10 jogos)
- **2021:** o Preseason Tournament, no fim da página, fica de fora
- **2022:** o título saiu do playoff (quartas, disputa do 5º lugar, semifinais, disputa do 3º lugar e final): Roaring Lions 1-1 Attackers na final, 5-3 nos pênaltis; o Doc's United, 1º da fase regular, perdeu a semifinal nos pênaltis
- **2022:** o Salsa Ballers não foi às quartas nem à disputa do 5º lugar (W.O.); o Kicks United, que venceu esta, fica em 5º
- **2022:** Eagle Claw 0-11 Attackers e Attackers 11-0 West End Predators foram abandonados e o placar valeu ("result apparently stood"), como a tabela conta
- **2022:** a AFL Champions League e a AFL Development League (depois da liga) e a President's Cup ficam de fora
- **2023:** a tabela da metade ("Halfway Table") fica fora da conferência; a final aparece duas vezes na página
- **2024:** Eagle Claw x Uprising de 03/05/2024 foi abandonado ("abd", sem placar) e jogado de novo em 10/07 (Eagle Claw 2-10 Uprising): fica a repetição, como a tabela conta
- **2024:** a página não divide os jogos em rodadas
- **2025:** a tabela da metade ("Halfway Table") fica fora da conferência; a final aparece duas vezes na página
- **2026:** a linha do Attackers na tabela tem 13 vitórias, 4 empates e 3 derrotas (20 jogos) em 18 jogos: os 41 pontos e os jogos da página dão 2 empates (corrigido)
- **2026:** a Super Four (vencida pelo Roaring Lions) é pós-temporada e fica de fora: o campeão é o Attackers, 1º da tabela (a lista); a President's Cup fica de fora

### Identidade dos clubes

Regras em `coleta/aia-1/clubes_aia.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Anguila: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesa/anguillachamp.html, em data/coleta/aia-1/rsssf/) e as notas das páginas das temporadas (anguillaAA.html e
anguillaAAAA.html). Os nomes de patrocinador saem ("Coca Cola", "Sunset", "Sunset Homes"):
- Spartans International (The Valley; campeão em 1997/98 e 2004) = Coca Cola Spartans International (1998/99) = Spartan
  International (2005/06) = Spartan FC = Spartans FC (2006/07 a 2010/11) = Spartans International FC; e A.L.H.C.S. Spartans (o
  time da escola Albena Lake-Hodge Comprehensive School, "ALHCS = Albena Lake-Hodge Comprehensive School") são dois clubes:
  jogam juntos em 1998/99 a 2001/02, 2006/07, 2007/08 e 2008/09;
- ALHCS Spartans = A.LH.C.S. Spartans = A.L.H.C.S. FC = ALHCS FC = ALCHS Spartans (erro de digitação) = ALHCS Spartan FC
  (2012/13 a 2016/17) = ALHCS Spartans Int'l FC (de 2017/18 em diante: a linha da tabela toma o lugar do ALHCS Spartan FC; a
  página não diz se houve fusão com o Spartans International, que não aparece depois de 2011/12, e por isso fica a
  continuação do ALHCS, sem ligar ao campeão de 1997/98 e 2004); de 2012/13 em diante "Spartans", "Spartan Int'l",
  "Spartans Int'l" e "Spartan International" sozinhos (jogos de 2019, 2021 a 2026) são ele;
- Attackers (The Valley-North) = Sunset Attackers = Sunset Homes Attackers FC = Attackers FC (patrocínio);
- Enforcers = Police FC = Police (2017/18: "Police FC were renamed Enforcers FC"; "Police Enforcers" num jogo da copa);
- Uprising = Up Rising; Roaring Lions (Stoney Ground; "Stony Ground" em 2006/07); Kicks United = Kicks U.; Caribbean All
  Stars = Caribbean Allstars; Jam Boyz = Jam Boys(?) (2006/07: "probably Jam Boyz"); Strikers FC = FC Strikers = Strikers;
- times de pouco tempo, sem ligação conhecida: Dolphins e J.T. Stars (1998/99), Full Monty (2005/06 e 2006/07), Cool
  Runnings FC (2004), AFA Development Team (2020), West End Predators, Eagle Claw, East Enders;
- homônimo de clube do banco leva o país: Attackers (Anguila) (há um Attackers em Antígua e Barbuda).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (8) e com parte dos jogos (8):** 1997/98, 2002/03, 2011/12 e 2013/14 só o campeão; 1998/99, 2000/01 e 2001/02 só a tabela (1998/99 só a ordem final); 2010/11 o topo da tabela; 2004, 2005/06 (as finais que decidiram o título), 2006/07 a 2009/10 e 2016/17 com parte dos jogos; 2019 sem nenhum placar.
- **Edições sem jogos** (9): 1997/98, 1998/99, 2000/01, 2001/02, 2002/03, 2010/11, 2011/12, 2013/14, 2019.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1997/98, 2002/03, 2011/12 e 2013/14 só com o campeão; 1998/99, 2000/01 e 2001/02 só com a tabela (1998/99 só a ordem final); 2010/11 só o topo da tabela; 2004, 2005/06, 2006/07 a 2009/10 e 2016/17 com parte dos jogos; 2019 abandonada sem nenhum placar. Fonte que resolveria: a AFA (Anguilla Football Association), o anguillasports.com ou The Anguillian da época.
- Identidade a confirmar: o ALHCS Spartans Int'l (2017/18 em diante) ficou como continuação do ALHCS Spartans (o time da escola Albena Lake-Hodge), separado do Spartans International campeão de 1997/98 e 2004. Se houve fusão, ligar os dois em clubes_aia.py (regras 'spartan').
- Consertos e escolhas explicados no relatório: a linha do Attackers em 2026 (13-4-3 em 18 jogos, corrigida para 13-2-3); os 7 pontos do Caribbean All Stars em 2000/01 (a página duvida, "[8 points?]"); a tabela da parada de 2021 como final; 2016/17 sem vice (a tabela é de 4 rodadas).
- Fora: as copas (Knock-Out, President's Cup, Soccerama, Commissioner's Cup), a Digicel Champions League 2020, a AFL Champions League e a Development League 2022, a Super Four 2026, o Preseason Tournament 2021 e o torneio Orlando Johnson. A ESPN não cobre a liga e o ogol não a tem (sem escudos pelo ogol).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/aia-1.md`):

- AIA1-001 (baixa) A pontuação da edição — 1998/99; 2000/01: aia-1 recado: "2000/01 5-3-0"; "1998/99 3-2-1 (empate com gols 2, 0-0 1)". A smn-1 e a glp-1 já têm as colunas pontos_empate e pontos_derrota | SUGESTÃO: pontos_empate 3 em 2000/01 (2 em 1998/99, com a nota do 0-0); font
- AIA1-002 (baixa) D artilheiros — 2010/11: D-75: artilheiro só com duas fontes que se conferem; a Wikipédia en não dá o número de 2010/11 | SUGESTÃO: tirar até haver 2ª fonte (ou nota "uma fonte"); fonte: https://www.rsssf.org/tablesa/anguilla2011.html ; mexer em

## 10. Arquivos e comandos

Código em `coleta/aia-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Anguila para data/coleta/aia-1/rsssf/: a lista de campeões |
| `clubes_aia.py` | Identidade dos clubes da 1ª divisão de Anguila: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Anguila (aia-1), uma por título, como na lista de campeões da RSSSF (tablesa/anguillachamp.html). |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Anguila, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Anguila e grava o pacote em data/coleta/aia-1/pacote/ e o relatório em docs/coleta/aia-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Anguila nas páginas da RSSSF (data/coleta/aia-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Anguila não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/aia-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`.
- Pacote: `data/coleta/aia-1/pacote/`; relatório: `docs/coleta/aia-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/aia-1/baixar_rsssf.py
python coleta/aia-1/importar.py
python coleta/aia-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py aia-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

