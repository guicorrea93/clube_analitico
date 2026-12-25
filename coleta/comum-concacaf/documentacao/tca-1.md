# Campeonato Turco-Caicense (`tca-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/tca-1/pacote/`, do código `coleta/tca-1/` e do relatório `docs/coleta/tca-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 27, de 1999 a 2025/26; 1 sem jogos.
- **Jogos:** 886 (855 com placar); **gols:** 4103; **gols com autor:** 21 (1%); **cartões:** 0.
- **Clubes:** 45; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 27 edições; **tabelas publicadas guardadas para conferência:** 195 linhas.
- **No banco:** ainda não; **último commit do pacote:** 970f7a5d7.
- **Observação da competição:** Liga de Turks e Caicos (a 1ª divisão, jogada em Providenciales: Western Union FL, MFL League e Super4s, WIV Provo Premier League e Provo Premier League) de 1999 a 2025/26, uma edição por título da lista de campeões da RSSSF (27 títulos; 2020/21 não teve campeonato). 2001 é a Micro Soccer League (jogos de menos de 30 minutos, com mata-mata) e 2002 o Men's Summer Tournament (grupos e mata-mata). De 2019/20 em diante Apertura, Clausura e a final da PPL, com um campeão por temporada. 2007/08 só com a tabela final.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Turks e Caicos (tca-1), uma por título, como na lista de campeões da RSSSF
(tablest/turkscaicoschamp.html). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): os 27 títulos da lista, de 1999 a
2025/26, cada um uma edição:

- 1999 a National Western Union Football League (a primeira liga); 2000 a liga de 4 clubes; 2001 a Micro Soccer League (jogos
  de menos de 30 minutos, fase de liga e mata-mata); 2002 o Men's Summer Tournament (2 grupos e mata-mata); 2002/03 a Western
  Union FL; 2003/04 a 2008/09 a liga (MFL League em 2004/05 e 2005/06); 2009/10 e 2010/11 a MFL Super4s; 2012 a 2014/15 a
  WIV Provo Premier League; 2016 em diante a Provo Premier League;
- 2014 e 2014/15, 2019 e 2019/20 são temporadas diferentes no mesmo ano civil (os rótulos da lista já as separam);
- de 2019/20 em diante Apertura, Clausura e a final da PPL (um campeão por temporada: os torneios são fases da edição);
  2019/20: o Clausura foi abandonado (covid-19) e o SWA Sharks declarado campeão como vencedor do Apertura;
- 2020/21 não teve campeonato; ficam de fora as copas (President's/Turks Head/PPL Cup, CMBS, Fidelity, FA Cup), o KPMG Provo
  7 Championship de 2001 e o 2026/27, em andamento.

A página de cada temporada traz o ano no título: o número no nome do arquivo não segue um padrão (turkscaicos2015 é 2014/15,
turkscaicos2021 é 2021/22, turkscaicos2023 é 2022/23).
```

**Edições:** 27, uma por título da lista de campeões da RSSSF (`turkscaicoschamp.html`, 27 títulos de 1999 a 2025/26; a lista não traz o vice). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): 1999 a National Western Union Football League, a primeira liga; 2000 a liga de 4 clubes; 2001 a Micro Soccer League (jogos de menos de 30 minutos; fase de liga e mata-mata, e o SWA Sharks campeão no mata-mata com mais derrotas que vitórias); 2002 o Men's Summer Tournament (2 grupos e mata-mata); 2002/03 a Western Union FL; 2003/04 a 2008/09 a liga (MFL League em 2004/05 e 2005/06); 2009/10 e 2010/11 a MFL Super4s; 2012 a 2014/15 a WIV Provo Premier League; de 2016 em diante a Provo Premier League. 2014 e 2014/15, 2019 e 2019/20 são temporadas diferentes no mesmo ano civil. De 2019/20 em diante Apertura, Clausura e a final da PPL ("PPL Final") são fases da temporada, com um campeão. 2020/21 não teve campeonato. Ficam de fora as copas (President's/Turks Head/PPL Cup, CMBS, Fidelity, FA Cup, a copa de 2000 e a de 2002/03), o KPMG Provo 7 Championship de 2001 e o 2026/27, em andamento.

**Clubes:** nomes e identidades no começo de `coleta/tca-1/clubes_tca.py` (Academy Eagles = AFC Academy = Academy = Academy Jaguars, como a lista, e o Academy Eagles júnior de 2018 a 2019/20 à parte; PWC Athletic = KPMG United; Teachers FC = Pedagogue FC; Provopool FC = ProvoPool Celtic...).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação) (VIN1-014, GRN1-022).

- **Edições em que todas as tabelas fecham com os jogos:** 23.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2002/03.
- **Edições sem tabela para conferir** (3): 2000, 2005/06, 2007/08.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições só com parte dos jogos** (a página não traz todos; 2): 2000, 2005/06.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): 2002/03 (31 de 30), 2003/04 (30 de 29), 2014 (43 de 42), 2014/15 (44 de 30), 2021/22 (61 de 60), 2022/23 (45 de 34).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1 | 12 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 11 | 290 | 94% | 0% | 55% | 0% | 0% | 0% | 0% | 0.0 |
| 2010s | 10 | 346 | 99% | 0% | 75% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 238 | 100% | 0% | 81% | 0% | 0% | 0% | 1% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1999 a 2000: 4 clubes
- 2001: 10 clubes
- 2002: 8 clubes
- 2002/03 a 2004/05: 5 clubes
- 2005/06 a 2006/07: 6 clubes
- 2007/08 a 2008/09: 5 clubes
- 2009/10 a 2010/11: 4 clubes
- 2012 a 2013: 5 clubes
- 2014: 7 clubes
- 2014/15: 6 clubes
- 2016 a 2017: 7 clubes
- 2018 a 2019: 6 clubes
- 2019/20: 7 clubes
- 2021/22: 6 clubes
- 2022/23 a 2023/24: 5 clubes
- 2024/25: 7 clubes
- 2025/26: 8 clubes

**Pontos por vitória:**

- 1999 a 2025/26: 3

**Nome oficial:**

- 1999: National Western Union Football League <ano>
- 2000: Campeonato Turco-Caicense <ano>
- 2001: Micro Soccer League <ano>
- 2002: Men's Summer Tournament <ano>
- 2002/03: Western Union Football League <ano>
- 2003/04: Campeonato Turco-Caicense <ano>
- 2004/05 a 2005/06: MFL League <ano>
- 2006/07 a 2008/09: Campeonato Turco-Caicense <ano>
- 2009/10 a 2010/11: MFL Super4s <ano>
- 2012 a 2014/15: WIV Provo Premier League <ano>
- 2016 a 2025/26: Provo Premier League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1999: pontos corridos
- 2000: jogos incompletos; pontos corridos
- 2001: pontos corridos + mata-mata
- 2002: 2 grupos + mata-mata
- 2002/03 a 2004/05: pontos corridos
- 2005/06: jogos incompletos; pontos corridos
- 2006/07: pontos corridos
- 2007/08: sem jogos (só a tabela final)
- 2008/09 a 2016: pontos corridos
- 2017: pontos corridos + mata-mata + pontos corridos + mata-mata
- 2018: pontos corridos
- 2019: pontos corridos + mata-mata
- 2019/20: pontos corridos
- 2021/22: pontos corridos + mata-mata
- 2022/23 a 2023/24: pontos corridos
- 2024/25 a 2025/26: pontos corridos + mata-mata

**Fases e grupos de cada edição com mais de uma fase:**

- 2001: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002: Primeira fase (grupos, 2 grupos); Disputa do 5º ao 8º lugar (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017: Primeira fase (liga); Grupo do 5º ao 7º lugar (liga); Disputa do 5º lugar (mata_mata, jogo_unico); Fase final (liga); Final (mata_mata, jogo_unico)
- 2019: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2019/20: Apertura (liga); Clausura (liga)
- 2021/22: Apertura (liga); Clausura (liga); Final (mata_mata, jogo_unico)
- 2022/23: Apertura (liga); Clausura (liga)
- 2023/24: Apertura (liga); Clausura (liga)
- 2024/25: Apertura (liga); Clausura (liga); Final (mata_mata, jogo_unico)
- 2025/26: Apertura (liga); Clausura (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 27 edições

**Observações das edições:**

- 2000: jogos incompletos: a página tem 9 dos 12 jogos (os outros 3 só com um placar provável entre colchetes) e avisa que a tabela final não fecha com os resultados conhecidos
- 2005/06: jogos incompletos: a página tem os jogos e a tabela até a 9ª rodada; os resultados das últimas rodadas não são conhecidos
- 2007/08: só a tabela final (a página da RSSSF não tem os jogos desta temporada)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Academy Eagles: 8
- SWA Sharks FC: 5
- Beaches FC: 3
- PWC Athletic: 3
- Cheshire Hall: 2
- Tropic All Stars: 1
- Masters: 1
- Caribbean All Stars FC: 1
- Cost Right FC: 1
- Digi FC: 1
- Provopool FC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1999 | Tropic All Stars | Fleches Rapides |
| 2000 | Masters | Beaches FC |
| 2001 | SWA Sharks FC | Projetech |
| 2002 | Beaches FC | Barefoot FC |
| 2002/03 | Caribbean All Stars FC | RMC Master Hammer FC |
| 2003/04 | PWC Athletic | Caribbean All Stars FC |
| 2004/05 | PWC Athletic | Caribbean All Stars FC |
| 2005/06 | Cost Right FC | Beaches FC |
| 2006/07 | Beaches FC | Provo Haitian Stars FC |
| 2007/08 | PWC Athletic | Beaches FC |
| 2008/09 | Digi FC | OHS Express |
| 2009/10 | Academy Eagles | Provopool FC |
| 2010/11 | Provopool FC | Academy Eagles |
| 2012 | Cheshire Hall | SWA Sharks FC |
| 2013 | Cheshire Hall | Rozo FC |
| 2014 | Academy Eagles | Cheshire Hall |
| 2014/15 | Academy Eagles | Beaches FC |
| 2016 | Academy Eagles | Full Physic FC |
| 2017 | Beaches FC | Academy Eagles |
| 2018 | Academy Eagles | Cheshire Hall |
| 2019 | Academy Eagles | Beaches FC |
| 2019/20 | SWA Sharks FC | Academy Eagles |
| 2021/22 | SWA Sharks FC | Blue Hills FC |
| 2022/23 | SWA Sharks FC | Academy Eagles |
| 2023/24 | Academy Eagles | SWA Sharks FC |
| 2024/25 | SWA Sharks FC | Academy Eagles |
| 2025/26 | Academy Eagles | SWA Sharks FC |

**Rebaixados marcados na classificação:** 0 em 0 edições (só onde a tabela publicada marca a queda).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2001: SWA Sharks FC +1
- 2002/03: RMC Master Hammer FC -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/tca-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 38)

- **turkscaicos99 · 34:** «[Nar 28]» → «[Mar 28]»: erro de digitação na data
- **turkscaicos01 · 43:** «17-   21   [*3,*9] [13- 5]» → «13- 5  21   [*3,*9]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 44:** «20-   17   [*1,*3] [16- 7]» → «16- 7  17   [*1,*3]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 46:** «12-   13   [*1,*3] [11- 8]» → «11- 8  13   [*1,*3]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 47:** «9-   13   [*3,*9] [ 6- 9]» → «6- 9  13   [*3,*9]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 50:** «5-    6   [*3]    [ 5-18]» → «5-18   6   [*3]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 51:** «1-    4   [*3]    [ 1-20]» → «1-20   4   [*3]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 126:** «17-   21   [*3,*9] [13- 5]» → «13- 5  21   [*3,*9]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 127:** «20-   17   [*1,*3] [16- 7]» → «16- 7  17   [*1,*3]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 129:** «12-   13   [*1,*3] [11- 8]» → «11- 8  13   [*1,*3]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 130:** «9-   13   [*3,*9] [ 6- 9]» → «6- 9  13   [*3,*9]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 133:** «5-    6   [*3]    [ 5-18]» → «5-18   6   [*3]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos01 · 134:** «1-    4   [*3]    [ 1-20]» → «1-20   4   [*3]»: a tabela não traz os gols sofridos de quem teve jogo sem placar ("goals against not listed"): ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **turkscaicos03 · 98:** «apparently» → «apparently annulled]»: nota que continua na linha de baixo
- **turkscaicos03 · 99:** «annulled]» → «»: nota que continua na linha de baixo
- **turkscaicos03 · 101:** «[Mar 3, replay]» → «[Mar 3]»: data do jogo repetido lida como nota do jogo de cima
- **turkscaicos2016 · 106:** «four fixtures were awarded 0-3 losses against them:» → «[date unknown]»: jogos sem data
- **turkscaicos2019 · 130:** «Round 1» → «Quarterfinals»: 1ª rodada do mata-mata (os vencedores vão às semifinais)
- **turkscaicos2020 · 65:** «Beaches walked off;» → «Beaches walked off; result stood]»: nota que continua na linha de baixo
- **turkscaicos2020 · 66:** «result stood]» → «»: nota que continua na linha de baixo
- **turkscaicos2021 · 200:** «Beaches could not» → «Beaches could not field a team]»: nota que continua na linha de baixo
- **turkscaicos2021 · 201:** «field a team]» → «»: nota que continua na linha de baixo
- **turkscaicos2021 · 227:** «Jeff Beljour 0-1, 2-4,» → «Jeff Beljour 0-1, Jeff Beljour 2-4,»: autores da final
- **turkscaicos2021 · 228:** «; half-time: 0-2, full-time: 2-2]» → «]»: autores da final
- **turkscaicos2023 · 67:** «earlier awarded 3-0,» → «earlier awarded 3-0, Blue Hills forfeited]»: nota que continua na linha de baixo
- **turkscaicos2023 · 68:** «Blue Hills forfeited]» → «»: nota que continua na linha de baixo
- **turkscaicos2023 · 55:** «earlier awarded 0-3,» → «earlier awarded 0-3, Blue Hills forfeited]»: nota que continua na linha de baixo
- **turkscaicos2023 · 56:** «Blue Hills forfeited]» → «»: nota que continua na linha de baixo
- **turkscaicos2023 · 62:** «earlier awarded 0-3,» → «earlier awarded 0-3, Blue Hills forfeited]»: nota que continua na linha de baixo
- **turkscaicos2023 · 63:** «Blue Hills forfeited]» → «»: nota que continua na linha de baixo
- **turkscaicos2017 · 126:** «Small World United showed» → «Small World United showed with insufficiently many players]»: nota que continua na linha de baixo
- **turkscaicos2017 · 127:** «with insufficiently many players]» → «»: nota que continua na linha de baixo
- **turkscaicos2018 · 90:** «Full Physic could not» → «Full Physic could not field a team]»: nota que continua na linha de baixo
- **turkscaicos2018 · 91:** «field a team]» → «»: nota que continua na linha de baixo
- **turkscaicos2019 · 140:** «Cheshire Hall could not» → «Cheshire Hall could not field a team]»: nota que continua na linha de baixo
- **turkscaicos2019 · 141:** «field a team]» → «»: nota que continua na linha de baixo
- **turkscaicos2026 · 155:** «Teachers could not» → «Teachers could not field a team]»: nota que continua na linha de baixo
- **turkscaicos2026 · 156:** «field a team]» → «»: nota que continua na linha de baixo

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 6)

- **2002 · turkscaicos02:60:** [decidido fora de campo, placar oficial 0-3, gm = None, gv = None] jogo dado fora de campo ("awarded"): 0-3 para o Catholic Church
- **2002 · turkscaicos02:72:** [decidido fora de campo, placar oficial 3-0, gm = None, gv = None] jogo dado fora de campo ("awarded"): 3-0 para o Beaches
- **2002 · turkscaicos02:93:** [decidido fora de campo, placar oficial 3-0, gm = None, gv = None] jogo dado fora de campo ("awarded"): 3-0 para o SWA Sharks ("Parrot Cay apparently withdrawn")
- **2022/23 · turkscaicos2023:55:** [anulado] o Blue Hills desistiu do Apertura e todos os jogos dele foram anulados ("withdrew; all results annulled"); antes, o jogo tinha sido dado ao adversário
- **2022/23 · turkscaicos2023:62:** [anulado] o Blue Hills desistiu do Apertura e todos os jogos dele foram anulados ("withdrew; all results annulled"); antes, o jogo tinha sido dado ao adversário
- **2022/23 · turkscaicos2023:67:** [anulado] o Blue Hills desistiu do Apertura e todos os jogos dele foram anulados ("withdrew; all results annulled"); antes, o jogo tinha sido dado ao adversário

### Divergências entre fontes já explicadas (`EXPLICACOES`, 39)

- **1999:** a primeira liga ("National Western Union Football League"); o Tropic All Stars era um time só de haitianos (a página)
- **2000:** a página tem 9 dos 12 jogos; os outros 3 (Beaches x Sans Complex, Masters x Beaches, Provo x Sans Complex) só com um placar provável entre colchetes ("[7-0?]", "[8-2?]", "[3-3?]"), que fica de fora; a própria página avisa que a tabela final não fecha com os resultados conhecidos ("final table cannot be made to fit"): a classificação é a tabela da página
- **2000:** a copa de 2000 ("Cup 2000", campeão Masters), no fim da página, fica de fora
- **2001:** a Micro Soccer League (jogos de menos de 30 minutos, "matches apparently last less than 30 minutes"): fase de liga e mata-mata dos 8 primeiros; o SWA Sharks foi campeão no mata-mata com mais derrotas que vitórias (a página); o KPMG Provo 7 Championship, no começo da página, fica de fora
- **2001:** os jogos da 3ª rodada vêm marcados como deduzidos ("[inferred]"), e 5 jogos só dizem quem venceu ("bt"/"lt"): entram como vitória sem placar
- **2001:** o empate sem placar "Allegro drw Atlas [0-3?]" (1ª rodada) fica de fora: a tabela da página tem um jogo e um empate a mais para os dois
- **2001:** a tabela não traz os gols sofridos de quem teve vitória sem placar ("goals against not listed") e conta nos gols pró os dessas vitórias: ficam os gols dos resultados conhecidos, que a página dá entre colchetes
- **2001:** Coxco e Allegro dividiram o 3º lugar ("both teams share third place", 0-0 na disputa): o Coxco fica em 3º pela fase de liga
- **2002:** o Men's Summer Tournament (2 grupos de 4 e mata-mata); a final (Beaches x Barefoot) foi abandonada em 2-2 aos 86' e o Beaches declarado campeão ("Beaches declared champions"); o Barefoot fica como vice
- **2002:** a disputa do 5º ao 8º lugar ("Semifinals places 5-8" e "Sixth Place Match") entra como fase; o Parrot Cay "apparently withdrawn"
- **2002/03:** a tabela tira do RMC Master Hammer os pontos e os gols do 9-0 sobre o SWA Sharks de 25/01/2003 ("points and goals not awarded to Master Hammer"), mas conta o jogo para o SWA Sharks: os gols pró do Master Hammer na tabela são 9 a menos que nos jogos, e os pontos dele ficam com o ajuste de -3 da tabela; fica o placar de campo
- **2002/03:** Caribbean All Stars x SWA Sharks de 01/02/2003 (2-0) foi anulado ("apparently annulled") e jogado de novo em 03/03 (1-0)
- **2002/03:** a copa ("Turks and Caicos Islands Cup 2002/03"), no fim da página, fica de fora
- **2003/04:** PWC Athletic (KPMG United) x Caribbean All Stars de 05/05/2004 foi abandonado e não conta na tabela
- **2003/04:** a Fidelity Cup, no fim da página, fica de fora
- **2004/05:** os dois últimos jogos (KPMG x Caribbean All Stars e Cost Right x Provopool) vêm sem placar: a página não sabe se foram jogados ("uncertain whether final two matches were played"); a tabela não os conta
- **2005/06:** os resultados das últimas rodadas não são conhecidos ("remaining results not known; Cost Right FC won league"): a classificação é a tabela da página, que fecha com os 25 jogos conhecidos
- **2005/06:** a FA Cup, no fim da página, fica de fora
- **2006/07:** PWC Athletic x Provo Haitian Stars (24/03/2007) vem sem placar e a tabela não o conta; dois jogos vêm como "awarded?" (3-0 contra o Cost Right): ficam como na página, que os conta como 3-0
- **2006/07:** a President's (League) Cup, no fim da página, fica de fora
- **2007/08:** a página tem só a tabela final
- **2008/09:** a President's Cup 2009, no fim da página, fica de fora
- **2009/10:** "AFC Academy" é o Academy Eagles (a lista de campeões) e "AFC National" é outro clube; a President's Cup, no fim da página, fica de fora
- **2014/15:** o Trailblazers se fundiu com o Flamingo (que não chegou a jogar) depois da 1ª rodada, no Mango Reef Trailblazers, que desistiu depois de mais um jogo: todos os resultados dele foram anulados e os jogos que faltavam não foram disputados; Cheshire Hall 7-1 SWA Sharks foi anulado (jogadores irregulares do Cheshire Hall) e jogado de novo (5-5)
- **2014/15:** as rodadas da página não seguem a ordem das datas ("the originally fixtured rounds have no chronological meaning anymore"): valem as datas
- **2016:** o Grand Turk United desistiu por volta de 19/05/2016 e os 4 jogos que faltavam foram dados aos adversários por 3-0, sem data na página
- **2017:** fase regular em turno único; os 4 primeiros jogaram uma liga ("Champions Playoff") e os 2 primeiros dela a final (Beaches 4-4 Academy, 7-6 nos pênaltis); os 3 últimos jogaram o "Plate Playoff" e a final dele (o 5º lugar)
- **2017:** Beaches x Academy do Champions Playoff não foi jogado ("not played due to irrelevance") e foi dado como 0-0, como a tabela conta
- **2018:** o time principal da Academy passou a se chamar Academy Jaguars (aqui Academy Eagles, como a lista de campeões) e o time júnior, novo na liga, Academy Eagles (aqui "Academy Eagles (2018)")
- **2019:** fase regular, 1ª rodada do playoff (3º x 6º e 4º x 5º), semifinais e final
- **2019/20:** Apertura, Clausura e um playoff entre os 2 primeiros de cada torneio; o Clausura foi suspenso depois de 2 rodadas e abandonado (covid-19), o playoff cancelado e o SWA Sharks declarado campeão como vencedor do Apertura ("declared champions as Apertura winners")
- **2019/20:** Beaches x Academy Jaguars (Apertura) foi abandonado em 3-4 aos 69' (o Beaches saiu de campo) e o placar ficou
- **2021/22:** a final da PPL (Blue Hills, vencedor do Apertura, x SWA Sharks, do Clausura) terminou 2-2 no tempo normal (0-2 no intervalo) e o SWA Sharks ganhou na prorrogação (4-2)
- **2022/23:** o Blue Hills desistiu no meio do Apertura e todos os jogos dele foram anulados: fica fora da edição; a tabela da página já não conta esses jogos
- **2022/23:** a final da PPL foi cancelada: o SWA Sharks ganhou o Apertura e o Clausura
- **2022/23:** Academy Eagles x Beaches (Clausura) não foi jogado ("not refixtured due to irrelevance")
- **2023/24:** a final da PPL foi cancelada: o Academy Eagles ganhou o Apertura e o Clausura; o Flamingo saiu antes do Clausura ("withdrew or excluded")
- **2024/25:** a final da PPL terminou 3-3 na prorrogação e o SWA Sharks ganhou nos pênaltis (5-4)
- **2012:** HAB FC x SWA Sharks FC e SWA Sharks FC x HAB FC, os dois em 7/4 e os dois W.O. do HAB, existem: a página marcou os dois jogos para o mesmo dia, em dois tempos de 45 minutos ("both matches ... were to be played at Apr 7 over one half of 45 minutes each"); ficam os dois, com a observação, e a exceção na trava do jogo em dobro (DOBROS_OK; TCA1-002)

### Identidade dos clubes

Regras em `coleta/tca-1/clubes_tca.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Turks e Caicos: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablest/turkscaicoschamp.html, em data/coleta/tca-1/rsssf/: a contagem de títulos diz quem inclui quem) e as notas das
páginas das temporadas (troca de nome, fusão, cidade). Todos os clubes são de Providenciales (ilhas Caicos), menos o Grand
Turk United (Cockburn Town, ilha Grand Turk):
- Academy Eagles = AFC Academy (2008/09 a 2014) = Academy (2014/15 a 2017) = Academy Jaguars (2018 a 2019/20: "the senior
  side of Academy were renamed Academy Jaguars") = Academy Eagles (de 2021/22 em diante), como a lista ("8 Academy Eagles
  (includes AFC Academy, Academy Jaguars)"); o time júnior que estreou em 2018 com o nome Academy Eagles ("their junior
  side, new entrants Academy Eagles") e jogou junto com o Jaguars em 2018, 2019 e 2019/20 é outro clube, "Academy Eagles
  (2018)"; o Academy Falcons (2019/20) e o AFC National (2009/10 e 2010/11) também são outros clubes (D-226, opção B, 24/12:
  fica como está; o nome do ogol "Academy Eagles" fica só no Academy Eagles, não no júnior: TCA1-001);
- PWC Athletic = KPMG United FC (2002 a 2005/06; a lista: "PWC Athletic (includes KPMG United FC)"; "KPMS United" é erro de
  digitação de 2002/03);
- SWA Sharks FC = Sharks FC = Sharks (SWA = Simon Wood Associates, o patrocinador: a nota de 2010/11);
- Provopool FC = ProvoPool Celtic (2003/04 a 2005/06; "Celtic" sozinho nas páginas) = ProvoPool FC; em 2009/10 se fundiu com
  o OHS Express ("Provopool merged with OHS Express into Provopool"): o OHS Express (2008/09) fica à parte;
- Teachers FC = Pedagogue FC ("Pedagogue FC renamed Teachers FC", 2013); o Teachers Young Strikers ("Teachers YS",
  2024/25 em diante) é outro clube;
- Trailblazers FC = Mango Reef Trailblazers (2014/15, a fusão com o Flamingo, com os jogos anulados: "MR Trailblazers");
  o Flamingo de 2019 em diante fica como "Flamingo FC" (o Flamingo de 2014/15 só aparece em jogos não disputados);
- Caribbean All Stars FC ("C. All Stars"), Tropic All Stars (1999) e Provo Haitian Stars FC (2006/07) ficam separados: a
  lista conta o título de cada um à parte e só diz que o Tropic e o Caribbean "may have been the same club";
- Masters (2000) e RMC Master Hammer FC (2002/03) ficam separados (nenhuma fonte liga os dois);
- Provo FC (1999 a 2002), Provopool FC e Provo United SC (2024/25) são clubes diferentes;
- Fleches Rapides de North-Side (1999); Catholic Church FC ("Cath Church", "Cat Church"); Pogue Mahone ("Pogoe Mahone" na
  tabela de 2001); Police FC (2001 a 2003/04);
- homônimo de clube do banco leva o país: Police FC (Turks e Caicos).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (1) e com parte dos jogos (2):** 2007/08 só com a tabela final; 2000 (9 dos 12 jogos) e 2005/06 (até a 9ª rodada) com parte dos jogos.
- **Edições sem jogos** (1): 2007/08.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 2000 com 9 dos 12 jogos (os outros 3 só com um placar provável) e uma tabela que a própria página diz que não fecha; 2005/06 só até a 9ª rodada; 2007/08 só a tabela final; em 2001, 5 jogos só com o vencedor e um empate sem placar. Fonte que resolveria: a TCIFA (Turks and Caicos Islands Football Association) ou os jornais da época (Turks and Caicos Weekly News, Turks and Caicos Sun).
- Identidades: a lista da RSSSF soma AFC Academy, Academy e Academy Jaguars no Academy Eagles de hoje; o Academy Eagles júnior de 2018 a 2019/20 fica à parte ("Academy Eagles (2018)"), e o nome do ogol "Academy Eagles" fica só no Academy Eagles (D-226 B, 24/12: como está). Tropic All Stars, Caribbean All Stars e Provo Haitian Stars ficaram separados, e também Masters e RMC Master Hammer.
- Tabela da página que não fecha com os jogos, explicada no relatório: 2002/03 (o 9-0 do Master Hammer tirado da tabela de um lado só). A 2001 fecha desde 24/12: o "drw" Allegro x Atlas entra como empate sem placar conhecido. 2012: os dois HAB x SWA Sharks de 07/04 ficam, com a observação da página (DOBROS_OK).
- A ESPN não cobre a liga; o ogol tem 1998/99 a 2025/26 (pelo menu da edição 2026/27), baixado só para os escudos (data/cache/ogol-tca-1/): sem 2ª fonte dos jogos.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/tca-1.md`):

- TCA1-001 (media) E clubes (identidade e nome do ogol) — 2018 a 2025/26: ogol: em 2018 e 2019 há dois clubes, "AFC Academy" (id 62325, o campeão de 2010 a 2019) e "Academy Eagles" (id 224537, novo em 2018); de 2021/22 em diante só o 224537 joga. A RSSSF conta junto ("8 Academy Eagles (include
- TCA1-002 (baixa) C jogos (jogo em dobro) — 2012: turkscaicos2012: "both matches between HAB and SWA Sharks FC were to be played at Apr 7 over one half of 45 minutes each ... HAB could not field a team and forfeited both fixtures": os dois jogos existem | SUGESTÃO: mant
- TCA1-003 (baixa) E escudos (nome do ogol) — 2012; 2017: ogol 2012 (48642): "Hab" e "Pedagogue" têm 7 jogos cada, iguais aos do HAB FC e do Teachers FC (Pedagogue FC na página); ogol 2017 (103586): "Small World" tem 6 jogos, 4 casados com o Small World United FC, mesmas datas 

## 10. Arquivos e comandos

Código em `coleta/tca-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Turks e Caicos para data/coleta/tca-1/rsssf/: a lista de campeões |
| `clubes_tca.py` | Identidade dos clubes da 1ª divisão de Turks e Caicos: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Turks e Caicos (tca-1), uma por título, como na lista de campeões da RSSSF |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Turks e Caicos, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Turks e Caicos e grava o pacote em data/coleta/tca-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Turks e Caicos nas páginas da RSSSF (data/coleta/tca-1/rsssf/) com o leitor |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Antígua e Barbuda não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/tca-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-tca-1/`.
- Pacote: `data/coleta/tca-1/pacote/`; relatório: `docs/coleta/tca-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/tca-1/baixar_rsssf.py
python coleta/tca-1/importar.py
python coleta/tca-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py tca-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

