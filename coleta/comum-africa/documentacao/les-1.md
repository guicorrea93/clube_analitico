# Campeonato Lesotiano (`les-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/les-1/pacote/`, do código `coleta/les-1/` e do relatório `docs/coleta/les-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 56, de 1970 a 2025/26; 30 sem jogos.
- **Jogos:** 3667 (3636 com placar); **gols:** 8237; **gols com autor:** 3 (0%); **cartões:** 0.
- **Clubes:** 55; **artilheiros:** 4 edições com artilheiro (4 linhas, com empates).
- **Classificação final:** 56 edições; **tabelas publicadas guardadas para conferência:** 385 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional do Lesoto (National Premier League, Castle, Buddie e Lesotho Premier League) de 1970 a 2025/26, como a lista de campeões da RSSSF: 56 campeões. O título de 1969 (não oficial) e a era colonial (só copas) ficam de fora. Até 1999 e em 2000 o ano civil; 1997/98 e, de 2000/01 em diante, as duas metades (a 2021/22 foi de dez/2020 a mai/2022).

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Lesoto (les-1): de 1970 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): a liga nacional
(National Premier League, Castle Premier League, Buddie Premier League, Lesotho Premier League) desde 1970, como a lista
da RSSSF (tablesl/lesochamp.html, "Number of Titles (56)"): 56 edições, todas com campeão. Decisões do Guilherme:
- 1969 (Matlama, "not considered official") fica de fora; a era colonial só tem copas;
- rótulos como as páginas da RSSSF: ano civil de 1970 a 1997, "1997/98" (a página leso98 diz "League 1997/98"), ano civil
  em 1999 e 2000, duas metades de 2000/01 a 2019/20, "2021/22" para a temporada de dez/2020 a mai/2022 (a página
  leso2021, "Lesotho 2020-22"; ano_inicio 2020, ano_fim 2022) e duas metades de 2022/23 a 2025/26;
- 1999: a "Independence Cup [Oct 1999] (Championship Playoff)" entra como fase final (decide o título), com os jogos
  parciais da liga;
- tabelas parciais (os grupos de 2000, 2001/02 em 18/03, 2004/05, 2005/06 em 02/05) não viram classificação final:
  entram o campeão e os jogos que houver ("jogos incompletos"), e a tabela vai como tabela publicada;
- 2004/05: o Likhopo (as "other reports" com o LCS seriam o Imperial Top 8, copa);
- 2019/20 (abandonada pela Covid-19): o Bantu, campeão declarado, e os 129 jogos até a parada;
- 2017/18: o Sundawana, expulso depois de 5 jogos com os resultados anulados, fica fora (a página já não os traz);
- play-offs de acesso e rebaixamento e as copas (Top 4, Top 8, Independence Cup, Soccer Spectacular) ficam de fora;
- LPF = RLDF = LDF, LPS = LCS e Maseru United = Maseru Brothers são um clube só em cada caso (clubes_les.py).
A 2026/27 (em andamento) fica de fora.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (leso88 ... leso99, leso00 ... leso09, leso2010 ...
leso2026; leso2022 não existe: a 2021/22 é a leso2021). trechos: [(página, linha inicial, linha final)]; linha inicial
0: logo depois do título da liga ("Lesotho Premier League", o último dos 40 primeiros); linha final None: a copa, a
2ª divisão ou o play-off (FIM_PADRAO e ler_rsssf.FIM_SEMPRE). O ogol ("Campeonato do Lesoto") tem os jogos de 2017/18 em
diante: 2ª fonte (data e placar), casado em outras_fontes.
```

**Edições:** 56, de 1970 a 2025/26, como a lista de campeões da RSSSF (`lesochamp.html`, "Number of Titles (56)"): todas com campeão. Rótulos como as páginas da RSSSF: ano civil de 1970 a 1997, 1997/98 (a página "League 1997/98"; a lista diz 1998), ano civil em 1999 e 2000, duas metades de 2000/01 a 2019/20, 2021/22 (a temporada de dez/2020 a mai/2022, "Lesotho 2020-22") e duas metades de 2022/23 a 2025/26. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1970 a 1987, em 1990, 1991 e de 1994 a 1997/98 só o campeão; 1988, 1989, 1992, 1993 e 2011/12 só a tabela final; de 1999 a 2006/07 parte dos jogos; a temporada inteira de 2007/08 em diante); ogol (Campeonato do Lesoto: os jogos de 2017/18 a 2025/26, para conferir data e placar); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão, a de artilheiros e as tabelas dos artigos de temporada en e fr, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas; nomes genéricos levam a cidade. Regras em `coleta/les-1/clubes_les.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 16.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2009/10.
- **Edições sem tabela para conferir** (39): 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1997/98, 1999, 2000, 2000/01, 2001/02, 2002/03, 2003/04, 2004/05, 2005/06, 2006/07, 2011/12.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 10 | 66 | 83% | 0% | 18% | 0% | 0% | 0% | 2% | 0.0 |
| 2000s | 11 | 881 | 100% | 0% | 87% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 1513 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 1207 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1970 a 1987: 1 clubes
- 1988 a 1989: 14 clubes
- 1990 a 1991: 1 clubes
- 1992: 14 clubes
- 1993: 16 clubes
- 1994 a 1997/98: 1 clubes
- 1999 a 2000: 12 clubes
- 2000/01: 4 clubes
- 2001/02: 16 clubes
- 2002/03: 5 clubes
- 2003/04: 1 clubes
- 2004/05 a 2009/10: 16 clubes
- 2010/11: 14 clubes
- 2011/12 a 2012/13: 12 clubes
- 2013/14 a 2016/17: 14 clubes
- 2017/18: 13 clubes
- 2018/19 a 2019/20: 14 clubes
- 2021/22 a 2025/26: 16 clubes

**Pontos por vitória:**

- 1970 a 1993: 2
- 1994 a 2025/26: 3

**Nome oficial:**

- 1970 a 1997/98: National Premier League
- 1999 a 2002/03: Castle Premier League
- 2003/04 a 2008/09: Buddie Premier League
- 2009/10 a 2025/26: Lesotho Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1970 a 1987: sem jogos (só o campeão)
- 1988 a 1989: sem jogos (só a tabela final)
- 1990 a 1991: sem jogos (só o campeão)
- 1992 a 1993: sem jogos (só a tabela final)
- 1994 a 1997/98: sem jogos (só o campeão)
- 1999 a 2006/07: jogos incompletos (só os resultados que a página traz)
- 2007/08 a 2010/11: pontos corridos
- 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1999: Primeira fase (liga); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 29 edições
- RSSSF: 27 edições

**Observações das edições:**

- 1989: a tabela da página tem jogos a menos (25) do RLDF, do Maseru Utd. Brothers, do Maseru Swallows e do Liphakoe
- 1993: a página diz "odd number of draws (mistake apparently with Bantu)": a tabela tem um empate a mais (ou a menos) em alguma linha
- 1994: a página da RSSSF (leso94) só traz o campeão ("Champions: Royal Lesotho Defence Force (Maseru)")
- 1997: a página da RSSSF (leso97) só traz o play-off de acesso da B Division (Arsenal 5-0 Sea Point Killers), que fica de fora; da 1ª divisão, só o campeão da lista
- 1997/98: a página da RSSSF (leso98, "League 1997/98"; a lista diz 1998) só traz uma rodada adiada sem placares (28/02) e o campeão: "RLDF (Maseru) won championship (unbeaten, only conceded 2 draws against Lioli)"; rebaixado o Majantja
- 1999: a liga (12 clubes, abril a setembro de 1999) só tem parte dos jogos e duas tabelas só com os pontos; o título saiu do "Championship Playoff" de outubro (a "Independence Cup", um grupo dos 4 primeiros, decisão do Guilherme: entra como fase final), que o LDF venceu; rebaixado o Lioli. O play-off de acesso (NUL Rovers x Balefe) fica de fora
- 2000: dois grupos de 6 e a final (LPS 3-1 LDF, 22/10): a página só traz as tabelas dos grupos (o A em 10/07, o B em 11/09, incompleto) e a final; as tabelas não viram classificação (decisão do Guilherme)
- 2000/01: a página só traz uns 15 jogos e o topo da tabela final ("1. Lesotho Defence Force ... 30 ... 75 points", "2. Lesotho Prisons Service's (LPS) 30 ... 61", 3. Linare, 4. Matlama); rebaixados o Manonyane e o NUL Rovers
- 2001/02: a página só traz a tabela de 18/03 (de 17 a 23 jogos de 30) e uns 11 jogos; campeão o LPS; a tabela não vira classificação (decisão do Guilherme)
- 2002/03: a página só traz uns 18 jogos e o topo da tabela final (Matlama, LDF, LPS, Lioli e Linare); rebaixados o Bantu e o Maradona Juniors
- 2003/04: a página só traz uns 15 jogos e o campeão ("Lesotho Defence Force apparently won championship")
- 2004/05: a página só traz 10 jogos e uma tabela parcial só com os pontos (o Matlama em 1º; o Likhopo, campeão, em 5º com jogos a menos); "Champions: Likhopo (other reports list LCS, this may refer to the Imperial Top 8)": fica o Likhopo (decisão do Guilherme); rebaixados o Bantu United e o Qalo
- 2005/06: a página só traz parte dos jogos (muitos sem placar) e a tabela de 02/05 (de 25 a 30 jogos de 30), que não vira classificação (decisão do Guilherme); campeão o Likhopo; rebaixados o Lifefo e o School Boys
- 2006/07: a página traz a tabela final de 16 clubes, mas só uns 44 dos 240 jogos: a tabela é a classificação
- 2011/12: a página da RSSSF (leso2012) só traz a tabela final
- 2012/13: faltam 3 jogos ("remaining 3 matches apparently not played due to irrelevance"): a tabela final é a da página
- 2017/18: o Sundawana foi expulso depois de 5 jogos, com os resultados anulados: fica fora (a tabela da página e a do ogol já não o contam; decisão do Guilherme)
- 2019/20: temporada parada em 16/03 pela Covid-19 e abandonada em 16/07 ("Bantu declared champions, no clubs relegated"), com 129 jogos: a tabela da interrupção é a final, com o Bantu campeão declarado (decisão do Guilherme)
- 2021/22: uma temporada só, de 12/12/2020 a 08/05/2022, parada de julho a novembro de 2021 pela Covid-19 (a página "Lesotho 2020-22"; a lista da RSSSF diz 2021-22, a Wikipédia en e o ogol 2020/21)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Matlama: 11
- Lesotho Defence Force: 10
- Lioli: 7
- Lesotho Correctional Services: 6
- Bantu de Mafeteng: 5
- Maseru Brothers: 3
- Linare: 3
- Arsenal de Maseru: 3
- Majantja: 2
- Likhopo: 2
- Police de Maseru: 1
- Maseru FC: 1
- Roma Rovers: 1
- Lijabatho: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1970 | Maseru Brothers | — |
| 1971 | Majantja | — |
| 1972 | Police de Maseru | — |
| 1973 | Linare | — |
| 1974 | Matlama | — |
| 1975 | Maseru FC | — |
| 1976 | Maseru Brothers | — |
| 1977 | Matlama | — |
| 1978 | Matlama | — |
| 1979 | Linare | — |
| 1980 | Linare | — |
| 1981 | Maseru Brothers | — |
| 1982 | Matlama | — |
| 1983 | Lesotho Defence Force | — |
| 1984 | Lesotho Defence Force | — |
| 1985 | Lioli | — |
| 1986 | Matlama | — |
| 1987 | Lesotho Defence Force | — |
| 1988 | Matlama | Arsenal de Maseru |
| 1989 | Arsenal de Maseru | Matlama |
| 1990 | Lesotho Defence Force | — |
| 1991 | Arsenal de Maseru | — |
| 1992 | Matlama | Arsenal de Maseru |
| 1993 | Arsenal de Maseru | Linare |
| 1994 | Lesotho Defence Force | — |
| 1995 | Majantja | — |
| 1996 | Roma Rovers | — |
| 1997 | Lesotho Defence Force | — |
| 1997/98 | Lesotho Defence Force | — |
| 1999 | Lesotho Defence Force | Linare |
| 2000 | Lesotho Correctional Services | Lesotho Defence Force |
| 2000/01 | Lesotho Defence Force | Lesotho Correctional Services |
| 2001/02 | Lesotho Correctional Services | — |
| 2002/03 | Matlama | Lesotho Defence Force |
| 2003/04 | Lesotho Defence Force | — |
| 2004/05 | Likhopo | — |
| 2005/06 | Likhopo | — |
| 2006/07 | Lesotho Correctional Services | Matlama |
| 2007/08 | Lesotho Correctional Services | Lesotho Defence Force |
| 2008/09 | Lioli | Lesotho Defence Force |
| 2009/10 | Matlama | Lioli |
| 2010/11 | Lesotho Correctional Services | Lesotho Defence Force |
| 2011/12 | Lesotho Correctional Services | Lesotho Defence Force |
| 2012/13 | Lioli | Bantu de Mafeteng |
| 2013/14 | Bantu de Mafeteng | Lioli |
| 2014/15 | Lioli | Bantu de Mafeteng |
| 2015/16 | Lioli | Matlama |
| 2016/17 | Bantu de Mafeteng | Lioli |
| 2017/18 | Bantu de Mafeteng | Lioli |
| 2018/19 | Matlama | Bantu de Mafeteng |
| 2019/20 | Bantu de Mafeteng | Matlama |
| 2021/22 | Matlama | Lesotho Defence Force |
| 2022/23 | Bantu de Mafeteng | Linare |
| 2023/24 | Lioli | Matlama |
| 2024/25 | Lioli | Matlama |
| 2025/26 | Lijabatho | Lifofane |

**Rebaixados marcados na classificação:** 40 em 20 edições (só onde a tabela publicada marca a queda); quem mais caiu: Majantja (3), Butha-Buthe Warriors (2), Likila United (2), Maseru Naughty Boys (2), Nyenye Rovers (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1993: Bantu de Mafeteng -1
- 2008/09: Joy de Hlotse -3
- 2009/10: Roma Rovers -3
- 2016/17: Lesotho Defence Force -3
- 2016/17: Matlama -3
- 2017/18: Linare -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/les-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 11)

- **leso99 · 14:** «Round  Apr 17,18» → «Round [Apr 17,18]»: a data da rodada sem colchetes não era lida
- **leso99 · 21:** «Round Jun 12,13» → «Round [Jun 12,13]»: a data da rodada sem colchetes não era lida
- **leso99 · 149:** «Independence Cup [Oct 1999]» → «Championship Playoff [Oct ?]»: o título "Independence Cup [Oct 1999]" é o "Championship Playoff" (a linha de baixo), que decide o título
- **leso99 · 150:** «(Championship Playoff)» → «»: a linha repete o nome da fase (já no título de cima)
- **leso99 · 158:** «Majara Masupha-2» → «Majara Masupha (2)»: os dois gols do Majara Masupha ("-2") no formato do leitor
- **leso01 · 37:** «[first loss for leaders LPS]» → «»: nota ("first loss for leaders LPS") lida como autor do gol
- **leso2013 · 153:** «[tba]» → «»: nota ("tba", a data a anunciar) lida como autor do gol
- **leso2013 · 189:** «[tba]» → «»: nota ("tba", a data a anunciar) lida como autor do gol
- **leso2013 · 211:** «[tba]» → «»: nota ("tba", a data a anunciar) lida como autor do gol
- **leso09 · 23:** «30  12  8  9  40-32» → «30  12  9  9  40-32»: a linha do Joy soma 29 jogos (12-8-9); os jogos da página e os pontos (42, com os 3 tirados) dão 12-9-9 (a Wikipédia fr copia o 12-8-9)
- **leso09 · 421:** «30  12  8  9  40-32» → «30  12  9  9  40-32»: a linha do Joy soma 29 jogos (12-8-9); os jogos da página e os pontos (42, com os 3 tirados) dão 12-9-9 (a Wikipédia fr copia o 12-8-9)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 7)

- **1999 · leso99:114:** [descartado] a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 (mesmos clubes e placar): fica um
- **1999 · leso99:115:** [descartado] a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 (mesmos clubes e placar): fica um
- **1999 · leso99:116:** [descartado] a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 (mesmos clubes e placar): fica um
- **1999 · leso99:117:** [descartado] a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 (mesmos clubes e placar): fica um
- **1999 · leso99:118:** [descartado] a rodada de 9 e 10/08 repete o jogo da de 7 e 8/08 (mesmos clubes e placar): fica um
- **2000/01 · leso01:50:** [oficial = (0, 3)] abandonado com 1-1 aos 87'; a liga deu os pontos e três gols ao Lerotholi ("Matlama FC forfeit three (3) points and three goals to Lerotholi FC")
- **2025/26 · leso2026:205:** [oficial = None] o jogo foi 6-1 ("both clubs and the league reported the result as 6-1"); a liga pôs 5-1 na classificação dela, mas a tabela da RSSSF conta o 6-1

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2005/06 · leso06:185:** tabela de 28/11 (de 11 a 14 jogos de 30): não é a da página no fim (a de 02/05)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 14)

- **1999:** Duas linhas da página ficam de fora: "Leribe 1-1 Linare" (7 e 8/08; Leribe é a cidade do Linare, o adversário não é conhecido) e os cinco jogos repetidos da rodada de 9 e 10/08 (ver CORRIGE).
- **2006/07:** A linha "Teyateyaneng 1-2 Lioli" (10/03) fica de fora: Teyateyaneng é a cidade do Lioli, o adversário não é conhecido.
- **2009/10:** Roma Rovers: a tabela tem 24 gols pró e os jogos 27: "Rovers had 3 points and 3 goals deducted due to crowd trouble in round 20" (a Wikipédia fr também tem 24). Os jogos ficam com o placar de campo.
- **2017/18:** O ogol dá outra data em 23 jogos (em 12 de janeiro e fevereiro, o ano de 2017 no lugar de 2018; nos outros, a data marcada antes do adiamento): casados pelo par de clubes e o placar (o único jogo do par com esse placar); fica a data da RSSSF.
- **2018/19:** O ogol dá outra data em 14 jogos (a data marcada antes do adiamento): casados pelo par de clubes e o placar (o único jogo do par com esse placar); fica a data da RSSSF.
- **2019/20:** O ogol dá outra data em 2 jogos (o ano de 2019 no lugar de 2020): casados pelo par de clubes e o placar (o único jogo do par com esse placar); fica a data da RSSSF.
- **2021/22:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Bantu de Mafeteng x Lioli, 10/06/2021); fica o mando da RSSSF.
- **2022/23:** O ogol dá outra data em 4 jogos (o ano de 2022 no lugar de 2023, 11/01): casados pelo par de clubes e o placar (o único jogo do par com esse placar); fica a data da RSSSF.
- **2023/24:** O ogol chama o ACE Maseru de "Arsenal Maseru" e o Limkokwing University de "Likila United" (com os códigos desses clubes); os 240 jogos batem em data e placar (clubes_les.py).
- **2023/24:** LCS x CCX (20/01/2024): 4-0 na RSSSF, 3-0 no ogol; a tabela da página fecha com o 4-0.
- **2024/25:** O ogol chama o ACE Maseru de "Arsenal Maseru" (com o código do Arsenal).
- **2024/25:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 2 jogos (Bantu de Mafeteng x Liphakoe, nos dois turnos); fica o mando da RSSSF.
- **2024/25:** Mzamane x Lioli e Liphakoe x LDF (07/05/2025): 0-1 e 0-2 na RSSSF, 0-2 e 0-1 no ogol; a tabela da página fecha com os placares da RSSSF.
- **2025/26:** O ogol tem 0-0 em quatro jogos das rodadas 27 e 28 (Manonyane x Limkokwing, Members x Lifofane, Lijabatho x LCS e Majantja x Manonyane) em que a RSSSF dá outros placares, e a tabela da página fecha com os da RSSSF; não tem placar em quatro jogos de maio de 2026 e repete o Lioli 2-0 Lijabatho em 21/09/2025 (o jogo é de 22/10).

### Identidade dos clubes

Regras em `coleta/les-1/clubes_les.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Lesoto: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Matlama", "Lioli", "Bantu de Mafeteng").
- Um clube só em cada caso, pela lista de títulos da RSSSF (lesochamp.html) e pelas notas das páginas (decisão do
  Guilherme, 23/12, opção A):
  Lesotho Defence Force = LDF = RLDF = LPF ("Lesotho Defence Forces [LDF; formerly Royal Lesotho Defence Forces, Lesotho
  Paramilitary Forces]"; "LDF = (Royal) Lesotho Defence Force", 2001/02); Lesotho Correctional Services = LCS = LPS
  ("Lesotho Correctional Services [LCS; includes Lesotho Prisons Service]"; "LCS (Maseru) [aka LPS]", 2004/05);
  Maseru Brothers = Maseru United = "Maseru Utd. Brothers" ("Maseru Brothers [includes Maseru United]").
- Trocas de nome das notas das páginas: Sundawana = Mpharane Celtics ("Mpharane Celtics were renamed Sundawana",
  2014/15); Likila United = Qalo FC ("Qalo FC were renamed Likila United", 2014/15).
- Juntados sem nota explícita (a revisão confere): Lesotho Mounted Police Service = LMPS (Maseru) = RLMP (1988 a 1993;
  o "Royal" saiu, como no RLDF = LDF); Roma Rovers = NUL Rovers = Rovers (Roma) = Maseru Rovers (1988 a 1993; a RSSSF
  escreve "Rovers (Roma, Maseru)", e em 1999 o "NUL Rovers (Roma)" da tabela é o "Roma Rovers" de um jogo); Mazenod
  Swallows = Swallows = Maseru Swallows (1988 e 1989; "Swallows (Mazenod, Maseru)" e "Swallows FC Maseru"); Butha-Buthe
  Warriors = BB Warriors = Botha Bothe Warriors; Mphatlalatsane (Maseru até 2008/09, Leribe de 2009/10 em diante);
  Maseru Naughty Boys = Naughty Boys (2022/23 e 2023/24).
- Separados: o LMPS de Mafeteng (2006/07, "LMPS (Mafeteng)", "Mafeteng LMPS") e o de Maseru; o Police (Maseru), campeão
  de 1972, e o LMPS (a lista da RSSSF conta o Police à parte; a Wikipédia en liga o "Police FC" ao LMPS); o Maseru FC
  (1975) e o Maseru Brothers.
- Nomes genéricos levam a cidade ("Arsenal de Maseru", "Bantu de Mafeteng", "Roaring Lions de Maputsoe", "Joy de
  Hlotse", "Galaxy de Hlotse", "School Boys de Maseru", "Ambassadors de Maseru") ou o país, quando a cidade não é
  conhecida ("Chelsea (Lesoto)"): Arsenal, Chelsea, Roaring Lions, Naughty Boys, Bantu Rovers e Galaxy já existem em
  outros pacotes.
- Nomes do ogol: "LDF FC", "LCS", "LMPS FC", "Bantu FC", "Kick4life FC", "Sky Battalion FC"; o "Arsenal Maseru" de
  2023/24 e 2024/25 é o ACE Maseru da RSSSF, e o "Likila United" de 2023/24 é o Limkokwing University (os jogos batem).
- Grafias que não são clube: "Leribe" (1999, "Leribe 1-1 Linare") e "Teyateyaneng" (2006/07, "Teyateyaneng 1-2 Lioli"),
  a cidade no lugar do adversário (EXATOS: os jogos ficam de fora).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1969, a era colonial (só copas: a Basutoland Football Cup, desde 1932), a 2026/27 (em andamento), as copas (Independence Cup, Top 4, Top 8, Soccer Spectacular, Four Rivers Trading Trophy), os play-offs de acesso e rebaixamento e a 2ª divisão (A-Division).
- **Edições sem jogos** (30): 1970, 1971, 1972, 1973, 1974, 1975, 1976, 1977, 1978, 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1997/98, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1970 a 1987, 1990, 1991 e 1994 a 1997/98 só com o campeão da lista da RSSSF; 1988, 1989, 1992, 1993 e 2011/12 só com a tabela final; de 1999 a 2006/07 só parte dos jogos (de 1 a 66 por temporada), com a classificação só do campeão (2001/02, 2003/04, 2004/05, 2005/06) ou do topo (1999, 2000, 2000/01, 2002/03). Fonte que resolveria: o arquivo da Lesotho Football Association (LeFA) ou a imprensa de Maseru (Lesotho Times, Public Eye).
- Decisões do Guilherme (23/12, opção A em todas): 1969 ("not considered official") e a era colonial fora; rótulos como as páginas (1997/98, duas metades de 2000/01 em diante, 2021/22 para dez/2020 a mai/2022); 1999 com o Championship Playoff como fase final; tabelas parciais não viram classificação; 2004/05 com o Likhopo; 2019/20 com o Bantu campeão declarado; 2017/18 sem o Sundawana; play-offs de acesso e copas fora.
- 2009/10 com a divergência do Roma Rovers (3 gols tirados pela liga, explicada); 1993 com a linha do Bantu que não fecha ("mistake apparently with Bantu"); 2008/09 com a linha do Joy consertada pelos jogos (12-9-9); 2025/26 com o 6-1 do Lijabatho (a liga contou 5-1; a tabela da RSSSF conta 6-1).
- Artilheiros com duas fontes em 4 anos (COD1-009: 2000/01, 2005/06, 2014/15 e 2021/22; os de 2018/19 e de 2022/23 a 2025/26 só na Wikipédia); autores dos gols só num jogo (1999); cartões, nenhum.
- Identidade a conferir: LMPS = RLMP (1988 a 1993); Roma Rovers = NUL Rovers = Maseru Rovers; Mazenod Swallows = Maseru Swallows; Mphatlalatsane de Maseru e de Leribe; o Police (Maseru), campeão de 1972, separado do LMPS (a Wikipédia en liga um ao outro); o ACE Maseru, que o ogol chama de "Arsenal Maseru" com o código do Arsenal (2023/24 e 2024/25). O ogol erra o ano de várias datas (2017/18 a 2022/23) e troca o mando em 3 jogos.

## 10. Arquivos e comandos

Código em `coleta/les-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato do Lesoto no ogol ("Campeonato do Lesoto", competição 3292) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Lesoto para data/coleta/les-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga do Lesoto, em inglês ("Lesotho Premier League"), em |
| `clubes_les.py` | Identidade dos clubes do Lesoto: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato do Lesoto: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Lesoto (les-1): de 1970 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional do Lesoto, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Lesoto e grava o pacote em data/coleta/les-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato do Lesoto: trechos das páginas da RSSSF (data/coleta/les-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py, sem a ESPN, que não tem a liga do Lesoto). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/les-1/wikipedia/en_<temporada>.txt, 2015/16 em |

- Fontes baixadas: `data/coleta/les-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-les-1/`.
- Pacote: `data/coleta/les-1/pacote/`; relatório: `docs/coleta/les-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/les-1/baixar_ogol.py
python coleta/les-1/baixar_rsssf.py
python coleta/les-1/baixar_wikipedia.py
python coleta/les-1/importar.py
python coleta/les-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py les-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

