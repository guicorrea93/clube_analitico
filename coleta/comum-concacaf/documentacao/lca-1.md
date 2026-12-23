# Campeonato Santa-Lucense (`lca-1`) — documentação

Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/lca-1/pacote/`, do código `coleta/lca-1/` e do relatório `docs/coleta/lca-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 26, de 1997 a 2023; 5 sem jogos.
- **Jogos:** 536 (519 com placar); **gols:** 1699; **gols com autor:** 155 (9%); **cartões:** 0.
- **Clubes:** 52; **artilheiros:** 1 edições com artilheiro (1 linhas, com empates).
- **Classificação final:** 26 edições; **tabelas publicadas guardadas para conferência:** 109 linhas.
- **No banco:** sim; **último commit do pacote:** 56be6d25.
- **Observação da competição:** 1ª divisão de Santa Lúcia de 1997 a 2023, uma edição por título da lista de campeões da RSSSF (25 títulos; 2014 não houve) e o campeonato de 2020, abandonado sem campeão: Premier League, Gold Division, National Football Championship e SLFA First Division (2015: a President's Cup). Ficam de fora os campeões de 1980 a 1988, que a lista não sabe se eram nacionais, e a Semi-Professional League de 2024 em diante, das seleções dos distritos.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão de Santa Lúcia (lca-1), uma por título, como na lista de campeões da RSSSF (tabless/stluciachamp.html,
25 títulos de 1997 a 2023). Escopo aprovado pelo Guilherme em 16/12/2026 (opção A):

- 1997 a 2023: os títulos da lista; de cada página da temporada só o campeonato nacional de clubes (Premier League, Gold
  Division, Gold Cup, National Football Championship, SLFA First Division; 2005/06 a "Fruta and Wibdeco Football
  Competition"; 2015 a President's Cup, o título da lista). As copas, os torneios entre distritos, a 2ª divisão e as ligas
  regionais das mesmas páginas ficam de fora.
- 1998, 2004/05, 2007/08, 2008 e 2009: só o campeão (sem página, ou a página só diz o campeão). 2014 não houve.
- 2020: o campeonato abandonado (pandemia de covid-19), com os jogos da página e sem campeão.
- Fora os campeões de 1980 a 1988 (a lista não sabe se eram títulos nacionais ou distritais) e a Semi-Professional League
  de 2024 em diante (seleções dos distritos).
```

**Edições:** 26, uma por título, como a lista de campeões da RSSSF (`stluciachamp.html`, 25 títulos de 1997 a 2023; 2014 não houve), e o campeonato de 2020, abandonado sem campeão. Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página da temporada só o campeonato nacional de clubes (as copas, os torneios entre distritos, a 2ª divisão e as ligas regionais ficam de fora). Ficam de fora os campeões de 1980 a 1988 (a lista não sabe se eram títulos nacionais ou distritais) e a Semi-Professional League de 2024 em diante (seleções dos distritos).

**Clubes:** nomes e identidades no começo de `coleta/lca-1/clubes_lca.py` (VSADC, GSYO, Northern United = Northern United All Stars; Platinum FC x FC Platinum de 2005/06).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 5.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (21): 1997, 1998, 1999, 2000, 2001, 2002, 2003/04, 2004/05, 2005/06, 2006/07, 2007/08, 2008, 2009, 2010, 2011, 2012, 2013, 2015, 2016, 2017, 2020.
- **Edições com menos jogos que o esperado:** nenhuma.
- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 3 | 5 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 220 | 38% | 0% | 0% | 0% | 0% | 0% | 1% | 0.0 |
| 2010s | 9 | 177 | 97% | 0% | 78% | 0% | 0% | 0% | 16% | 0.0 |
| 2020s | 4 | 134 | 100% | 0% | 66% | 0% | 0% | 0% | 13% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1997: 4 clubes
- 1998: 0 clubes
- 1999: 6 clubes
- 2000: 12 clubes
- 2001: 5 clubes
- 2002: 2 clubes
- 2003/04: 12 clubes
- 2004/05: 0 clubes
- 2005/06: 27 clubes
- 2006/07: 4 clubes
- 2007/08 a 2009: 0 clubes
- 2010: 6 clubes
- 2011 a 2015: 8 clubes
- 2016: 7 clubes
- 2017: 4 clubes
- 2018: 8 clubes
- 2019 a 2020: 10 clubes
- 2021: 9 clubes
- 2022 a 2023: 10 clubes

**Pontos por vitória:**

- 1997 a 2023: 3

**Nome oficial:**

- 1997 a 2023: Campeonato de Santa Lúcia <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1997: jogos incompletos; mata-mata
- 1998: sem jogos (só a tabela final)
- 1999: jogos incompletos; pontos corridos
- 2000 a 2001: jogos incompletos; mata-mata
- 2002: jogos incompletos; 2 grupos
- 2003/04: jogos incompletos; pontos corridos
- 2004/05: sem jogos (só a tabela final)
- 2005/06: jogos incompletos; 2 grupos + mata-mata
- 2006/07: jogos incompletos; mata-mata
- 2007/08 a 2009: sem jogos (só a tabela final)
- 2010: jogos incompletos; pontos corridos + mata-mata
- 2011 a 2013: jogos incompletos; pontos corridos
- 2015: jogos incompletos; mata-mata
- 2016 a 2017: jogos incompletos; pontos corridos
- 2018 a 2019: pontos corridos
- 2020: jogos incompletos; pontos corridos
- 2021 a 2023: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 1997: Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2000: Quartas de final (mata_mata, ida_volta); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2001: Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005/06: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006/07: Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010: Primeira fase (liga); Semifinal (mata_mata, jogo_unico); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2015: Quartas de final (mata_mata, jogo_unico); Disputa do 5º ao 8º lugar (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 14 edições
- lista de campeões da RSSSF: 12 edições

**Observações das edições:**

- 1997: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 1998: só o campeão (lista da RSSSF, stluciachamp.html; outra fonte da lista dá o VSADC): a RSSSF não tem página desta temporada
- 1999: jogos incompletos: a página da RSSSF tem só parte dos jogos; pontuação: 3 por vitória; empate com gols: 2 pontos; 0-0: 1 ponto, presumido pela RSSSF ("it is assumed score draws gave 2 points to both teams") (a classificação é a tabela publicada)
- 2000: jogos incompletos: a página da RSSSF tem só parte dos jogos; pontuação: 3 por vitória; empate com gols: 2 pontos; 0-0: 1 ponto (RSSSF: "score draws yield 2 points") (a classificação é a tabela publicada)
- 2001: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2002: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2003/04: jogos incompletos: a página da RSSSF tem só parte dos jogos; pontuação: 3 por vitória; empate com gols: 2 pontos; 0-0: 1 ponto (RSSSF: "score draws yield 2 points")
- 2004/05: só o campeão (lista da RSSSF, stluciachamp.html: o título do Northern United é deduzido da participação dele na Copa dos Campeões da CONCACAF): a RSSSF não tem página desta temporada
- 2005/06: jogos incompletos: a página da RSSSF tem só parte dos jogos; pontuação: 3 por vitória; empate com gols: 2 pontos; 0-0: 1 ponto (RSSSF: "score draws yield 2 points") (a classificação é a tabela publicada)
- 2006/07: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2007/08: só o campeão: a página da RSSSF (stlucia08) só diz "Champions: GYSO"
- 2008: só o campeão: a página da RSSSF (stlucia08a) só diz "Champions: Aux Lyons United"
- 2009: só o campeão (lista da RSSSF, stluciachamp.html): a RSSSF não tem os jogos desta temporada
- 2010: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2011: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2012: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2013: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2015: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2016: rebaixados: Ciceron Seagulls e Rovers United (RSSSF: "Relegated: Ciceron Seagulls, Rovers United"); a página só tem os 3 primeiros da tabela final e a Wikipédia en diz que não se sabe quem ficou do 4º ao 8º, então os dois ficam sem posição; jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2017: jogos incompletos: a página da RSSSF tem só parte dos jogos
- 2018: artilheiro fora (D-75): a RSSSF dá 6 gols a Randolph Peltier (Northern United) e Lincoln Phillip (Big Players); a Wikipédia en dá 7 a Peltier e 6 a Phillip
- 2020: jogos incompletos: a página da RSSSF tem só parte dos jogos; campeonato abandonado (pandemia de covid-19), sem título (lista da RSSSF: "abandoned"); a classificação é a tabela da página no momento da parada

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Roots Alley Ballers: 4
- VSADC: 4
- Northern United (Santa Lúcia): 3
- Platinum FC: 3
- GSYO: 2
- Pioneers FC: 1
- Rovers United: 1
- Canaries: 1
- Aux Lyons United: 1
- Big Players: 1
- Young Roots: 1
- Survivals FC: 1
- B1 FC: 1
- BAYS FC: 1
- Sem campeão: 2020

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1997 | Pioneers FC | Roots Alley Ballers |
| 1998 | Rovers United | — |
| 1999 | Roots Alley Ballers | Square United |
| 2000 | Roots Alley Ballers | Square United |
| 2001 | VSADC | GSYO |
| 2002 | VSADC | — |
| 2003/04 | Roots Alley Ballers | — |
| 2004/05 | Northern United (Santa Lúcia) | — |
| 2005/06 | Canaries | Anse La Raye |
| 2006/07 | GSYO | Challengers |
| 2007/08 | GSYO | — |
| 2008 | Aux Lyons United | — |
| 2009 | Roots Alley Ballers | — |
| 2010 | Northern United (Santa Lúcia) | Big Players |
| 2011 | VSADC | Northern United (Santa Lúcia) |
| 2012 | VSADC | — |
| 2013 | Big Players | Northern United (Santa Lúcia) |
| 2015 | Young Roots | Big Players |
| 2016 | Survivals FC | Big Players |
| 2017 | Northern United (Santa Lúcia) | Platinum FC |
| 2018 | Platinum FC | VSADC |
| 2019 | Platinum FC | Uptown Rebels |
| 2020 | — | — |
| 2021 | Platinum FC | Monchy United |
| 2022 | B1 FC | Platinum FC |
| 2023 | BAYS FC | Monchy United |

**Rebaixados marcados na classificação:** 23 em 7 edições (só onde a tabela publicada marca a queda); quem mais caiu: Knights SC (2), Vieux Fort South (1), Gros Islet (1), Lancers (1), Square United (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2000: Roots Alley Ballers +1
- 2000: Square United +2
- 2000: VSADC +2
- 2000: DCYO +3
- 2000: Lancers +1
- 2000: Orion (Santa Lúcia) +1
- 2000: GSYO +1
- 2005/06: Canaries +1
- 2005/06: Anse La Raye +1
- 2005/06: Big Players +1
- 2005/06: VSADC +3
- 2005/06: Northern United (Santa Lúcia) +2
- 2005/06: GSYO +1
- 2005/06: Mabouya Valley +2
- 2005/06: Laborie +3
- 2005/06: Challengers +1
- 2005/06: Roseau Valley +4
- 2005/06: NYAH +4
- 2005/06: Vieux Fort South +3
- 2005/06: Pioneers FC +4
- 2005/06: Gros Islet +2
- 2005/06: Lancers +2
- 2005/06: Square United +4
- 2005/06: Roots Alley Ballers +2
- 2005/06: Mon Repos +2
- 2005/06: Faux a Chaux +3
- 2005/06: Micoud +1
- 2022: VSADC -14

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/lca-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 6)

- **stlucia00 · 36:** «1-0  l-w  Roots Alley Ballers (Vieux Fort)  [lt]» → «1-0  Roots Alley Ballers (Vieux Fort)  [1st leg]»: ida e volta numa linha só, a volta sem placar
- **stlucia00 · 38:** «drw  w-l  Orion (Gros Ilet)  [bt]» → «w-l  Orion (Gros Ilet)  [bt]»: ida e volta numa linha só, a ida empatada sem placar
- **stlucia05 · 358:** «canaries» → «Canaries»: nome em minúscula
- **stlucia2017 · 36:** «.Ti Rocher» → «3.Ti Rocher»: 3º lugar dividido sem número
- **stlucia2017 · 37:** «.VSADC» → «3.VSADC»: 3º lugar dividido sem número
- **stlucia2017 · 42:** «-.Survivals» → «[Survivals did not enter]»: clube que não jogou, na tabela

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 11)

- **2003/04 · stlucia03:74:** [descartado] repete o Orion 3-0 Pakis do "[Nov 29,30]" (linha 58), mesmo placar e mando (LCA1-005)
- **2003/04 · stlucia03:75:** [descartado] repete o Northern United 4-0 Nyabinghi do "[Nov 29,30]" (linha 57), mesmo placar e mando (LCA1-005)
- **2003/04 · stlucia03:76:** [obs = pode ser repetição do Pioneers 1-1 VSADC de 19/11/2003 ou de 03/12/2003 (a página dá o mesmo placar três vezes)] 1-1 sem data que pode repetir o de 19/11 ou o de 03/12 (LCA1-005): fica, com a nota
- **2011 · stlucia2012:45:** [data = 2011-07-09, obs = data: Wikipédia en (2011 Saint Lucia Gold Division, Round 4); a RSSSF dá a rodada em "Jul 9-10"] data da Wikipédia en (LCA1-011)
- **2011 · stlucia2012:46:** [data = 2011-07-09, obs = data: Wikipédia en (2011 Saint Lucia Gold Division, Round 4); a RSSSF dá a rodada em "Jul 9-10"] data da Wikipédia en (LCA1-011)
- **2011 · stlucia2012:47:** [data = 2011-07-10, obs = data: Wikipédia en (2011 Saint Lucia Gold Division, Round 4); a RSSSF dá a rodada em "Jul 9-10"] data da Wikipédia en (LCA1-011)
- **2011 · stlucia2012:48:** [data = 2011-07-10, obs = data: Wikipédia en (2011 Saint Lucia Gold Division, Round 4); a RSSSF dá a rodada em "Jul 9-10"] data da Wikipédia en (LCA1-011)
- **2016 · stlucia2016:43:** [wo_m, gm = None, gv = None] "n/p" com "[Ciceron dns]": o Ciceron Seagulls não apareceu, W.O. para o Platinum FC (LCA1-008)
- **2016 · stlucia2016:53:** [obs = a Wikipédia en (2016 SLFA First Division) diz que a temporada terminou em 08/12/2016; fica a data da RSSSF ("[Dec 14]") até uma 3ª fonte] data divergente na Wikipédia en (LCA1-012)
- **2016 · stlucia2016:54:** [obs = a Wikipédia en (2016 SLFA First Division) diz que a temporada terminou em 08/12/2016 e dá este jogo nesse dia ("Platinum 3-0 RV Juniors (8 Dec 2016)"); fica a data da RSSSF ("[Dec 14]") até uma 3ª fonte] data divergente na Wikipédia en (LCA1-012)
- **2002 · stlucia02:40:** [fase = Primeira fase] jogo do Group B da fase de grupos (LCA1-014)

### Tabelas da página que não são da edição (`TABELAS_FORA`, 6)

- **2003/04 · stlucia03:64:** tabela de 27/11/2003, do meio do campeonato (só os 4 primeiros): não é a classificação
- **2010 · stlucia2011:86:** tabela de 23/08/2010, com 6 das 14 rodadas: não é a classificação (os 4 primeiros foram às semifinais, e a página tem as semifinais, o 3º lugar e a final)
- **2011 · stlucia2012:66:** tabela depois da 6ª rodada: tabela do meio do campeonato (a página não tem a final): não é a classificação
- **2011 · stlucia2012:115:** tabela depois da 12ª rodada, com linhas sem os números: tabela do meio do campeonato (a página não tem a final): não é a classificação
- **2011 · stlucia2012:118:** tabela depois da 12ª rodada, com linhas sem os números: tabela do meio do campeonato (a página não tem a final): não é a classificação
- **2011 · stlucia2012:120:** tabela depois da 12ª rodada, com linhas sem os números: tabela do meio do campeonato (a página não tem a final): não é a classificação

### Divergências entre fontes já explicadas (`EXPLICACOES`, 15)

- **1997:** a página só tem a final e a disputa do 3º lugar
- **1999:** a página tem a tabela final só com os pontos (todos os clubes com 11 jogos) e três resultados
- **2000:** dos grupos só as tabelas; as quartas de final em ida e volta (duas na mesma linha): do DCYO x Roots Alley Ballers só a ida (1-0; a volta, que o Roots Alley Ballers ganhou, sem placar) e do Square United x Orion só a volta (vitória do Square United sem placar; a ida empatada sem placar); o vice é o perdedor da final
- **2000:** empate com gols: 2 pontos; 0-0: 1 ponto (a tabela dá "empates com gols/0-0")
- **2001:** a página só tem um jogo das quartas de final, as semifinais, o 3º lugar e a final
- **2002:** a página só tem os grupos (sem tabela), um jogo e o campeão
- **2003/04:** a página tem parte dos jogos e tabelas do meio do campeonato (só os primeiros); a "Final Round" de março (Police, VBCC, Ciceron, Bisee Lions, Spartans: a página não sabe se são da 1ª divisão) fica de fora
- **2005/06:** as duas zonas (Norte e Sul) com quase todos os jogos e as tabelas; das quartas de final a página não sabe os jogos; o vice é o perdedor da final (Anse La Raye); o torneio de classificação de abril fica de fora
- **2005/06:** empate com gols: 2 pontos; 0-0: 1 ponto
- **2006/07:** a página só tem a final e a disputa do 3º lugar
- **2010:** a página tem 2 jogos da fase de liga, a tabela de 23/08 (6 das 14 rodadas: fora da conferência), as semifinais, o 3º lugar e a final; a classificação vai pela fase alcançada (D-02): do 1º ao 4º pelo mata-mata e do 5º ao 8º os eliminados na 1ª fase, na ordem da tabela de 23/08 (D-134; Roots Alley Ballers e GSYO rebaixados pela página: "Relegated: Roots Alley Ballers FC, GSYO FC")
- **2011:** a página tem parte dos jogos (a maioria das 14 rodadas) e tabelas do meio do campeonato; a classificação é o campeão e o vice da última tabela ("Top of Table", com 13 jogos)
- **2015:** a President's Cup, o título da lista: das fases de zona a página só tem os participantes; do quadrangular final, as quartas de final e as semifinais (do 1º ao 4º e do 5º ao 8º lugar), sem a final; a classificação é a ordem final da página
- **2016:** a página tem parte dos jogos e só os 3 primeiros da tabela final (a Wikipédia en: "It is unknown who finished 4th through 8th"); rebaixados pela página: Ciceron Seagulls e Rovers United ("Relegated: Ciceron Seagulls, Rovers United"), sem posição: ficam na observação da edição (D-134; o Rovers United não tem jogo com placar, e a marca de rebaixado na lista da D-38 depende do painel)
- **2017:** a página tem 2 jogos e a tabela final só com a ordem (3º lugar dividido entre Ti Rocher e VSADC); o Survivals, campeão de 2016, não jogou

### Identidade dos clubes

Regras em `coleta/lca-1/clubes_lca.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da 1ª divisão de Santa Lúcia: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tabless/stluciachamp.html, em data/coleta/lca-1/rsssf/) e as páginas das temporadas (a cidade vem delas, entre parênteses
nas tabelas e na lista; sem cidade na página, fica vazia):
- VSADC = VSDAC (Vempers Sports Athletic Dramatic Club, Castries); GSYO = GYSO = Ghetto Stars YO = "Ghetto Stars" (1999) =
  Anse Chastanet GYSO (Ghetto Stars Youth Organization, Soufrière: "GSYO = Ghetto Stars Youth Organization", stlucia05);
  DCYO = DYCO (Dennery); Orion = Cimpex Orion (Gros Islet); Pioneers FC = FC Pioneers (Castries); Nyabinghi = Niabinghi
  (Marchand); Ciceron Seagulls = Seagulls; Roseau Valley Juniors = RV Junior(s); SLSO Monchy United = Monchy United; BAYS FC
  = BAYS (Bexon Active Youth Squad);
- Northern United = Northern United All Stars = Super J Northern United (Gros Islet): a lista de campeões dá os dois nomes
  (2004/05 e 2017 Northern United, 2010 Northern United All Stars) e as tabelas põem os dois na mesma cidade;
- Elite Challengers (Soufrière, 2005/06) = Challengers (Soufrière): o nome do patrocinador, no ano em que o Challengers não
  aparece com o próprio nome (a revisão confirma);
- separados: Platinum FC (Vieux Fort North, campeão de 2018, 2019 e 2021) e o "FC Platinum" de 2005/06, da zona Norte (o
  Platinum da liga de Babonneau, na mesma página: "FC Platinum (Babonneau)"); NYAH (Castries) e Nyabinghi (Marchand); Roseau
  Valley (2005/06, o time do distrito) e Roseau Valley Juniors; Mabouya Valley (2005/06) e os clubes do vale (Rovers United,
  Aux Lyons United, Survivals FC);
- 2005/06: os times com nome de distrito ou bairro (Gros Islet, Anse La Raye, Roseau Valley, South Castries, Mabouya Valley,
  Laborie, Micoud, Mon Repos, Vieux Fort South, Vieux Fort North, Desruisseaux, Canaries) entram com o nome da página;
- homônimo de clube do banco leva o país: Northern United, Police, Juventus e Orion (Santa Lúcia; "Orion" = "Orión" da crc-1
  pela chave sem acento, D-35, LCA1-004);
- cidades sem a página da temporada (LCA1-015): 1987 All Starz e Allez (Anse La Raye), B1 FC (Marchand), T-Valley FC (Bois
  Dinde Jacmel) e Fire Strikers (Desruisseaux) pela lista de fundações da RSSSF (stluciafound.html); GMC United (Gros Islet) e
  Knights SC (Vieux Fort) pela stlucia2019 (Second Division); Victory Eagles SC (Vieux Fort) pela Wikipédia en (List of
  football clubs in Saint Lucia). El Niños FC, Juventus e Ti Rocher ficam sem cidade (nenhuma fonte).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
```

## 8. O que não deu para coletar

- **Edições sem jogos (5) e com parte dos jogos (16):** 1998, 2004/05, 2007/08, 2008 e 2009 só com o campeão; até 2017 as páginas têm só parte dos jogos (de 1997, 2001, 2006/07 e 2010 quase só as finais).
- **Edições sem jogos** (5): 1998, 2004/05, 2007/08, 2008, 2009.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1998, 2004/05, 2007/08, 2008 e 2009 só com o campeão; até 2017 as páginas têm só parte dos jogos (1997, 2001, 2006/07 e 2010 quase só o mata-mata; 2003/04, 2011, 2012 e 2016 sem a tabela final completa). Fonte que resolveria: a SLFA (St. Lucia Football Association) ou a imprensa local (The Voice, St. Lucia Star).
- 2000, 2003/04 e 2005/06: empate com gols vale 2 pontos e 0-0 vale 1 (ajuste de pontos). 2020: abandonado, sem campeão.
- Identidades: Northern United = Northern United All Stars; Elite Challengers (2005/06) = Challengers; Platinum FC (Vieux Fort North, pela RSSSF; o ogol diz "FC Platinum Babonneau") separado do FC Platinum de 2005/06 (Babonneau).
- Ficam de fora os campeões de 1980 a 1988 (a lista não sabe se eram nacionais) e a Semi-Professional League de 2024 em diante (seleções dos distritos). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-lca-1/).

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/lca-1.md`):

- LCA1-001 (alta) B rebaixados — 2010; 2016: RSSSF stlucia2011 (2010), linha 92 do HTML: "Relegated: Roots Alley Ballers FC, GSYO FC"; RSSSF stlucia2016, linha 53: "Relegated: Ciceron Seagulls, Rovers United". Os 4 não jogam a edição seguinte (2011: os 8 da stlucia
- LCA1-002 (media) D artilheiros — 2021; 2018: 2021: RSSSF stlucia2021, linha 116: "Topscorer: 7 Sherwin Simon (Northern United)"; Wikipédia en (SLFA First Division, Top goalscorers): 2021 Sherwin Simon, Northern United, 7: duas fontes que se conferem (D-75). 2018: R
- LCA1-003 (media) D artilheiros — 2017: a página stlucia2017 tem só 2 jogos da temporada (RV Junior 1-4 Ti Rocher, 04/11; Northern United 0-0 Platinum, 21/11); os 3 gols são de um jogo só. A regra do importar.py conta quando 95% dos gols têm autor, mas não olh
- LCA1-004 (media) E clubes — 2000; 2001; 2003/04: no banco já existe "Orión" (CRC, crc-1); pela chave sem acento e caixa (D-35) os dois nomes são o mesmo, e o painel junta clubes pelo nome (caso "Nautico") | SUGESTÃO: "Orion (Santa Lúcia)", como Northern United, Police 
- LCA1-005 (media) C jogos — 2003/04: RSSSF stlucia03: o bloco "[Dec ?]" (linhas 69-79) repete placar e mando de jogos já listados em "[Nov 29,30]" (linhas 55-56) e o 1-1 de Pioneers x VSADC aparece em 19/11, 03/12 e no "[Dec ?]". Turno e returno não repetem
- LCA1-006 (media) E clubes — 2005/06 | 2015-2023: as fontes discordam. Pelo de Vieux Fort: lista de campeões da RSSSF ("Platinum FC (Vieux Fort North)"), RSSSF 2015 (Platinum FC na Southern Zone), Wikipédia en (Platinum FC "based in Vieux Fort", Philip Marcellin Grounds
- LCA1-007 (baixa) C jogos — 2000; 2003/04; 2011: RSSSF stlucia00 (linhas 36, 40, 41), stlucia03 (36, 77), stlucia2012 (92, 120, 133): bt/lt = venceu/perdeu, placar não conhecido, não W.O. É o CIV1-014/CGO1-021 herdado | SUGESTÃO: um código próprio de "vitória sem placa
- LCA1-008 (baixa) C jogos — 2016: RSSSF stlucia2016, linha 34: "Platinum FC n/p Ciceron Seagulls [Ciceron dns]": o Ciceron não apareceu, W.O. para o Platinum (como o GUY1-004) | SUGESTÃO: W.O. a favor do Platinum FC, sem placar; fonte: https://www.rsssf.
- LCA1-009 (baixa) B classificação (texto) — 2000; 2005/06; 2003/04; 1999: RSSSF stlucia00/stlucia05: "score draws yield 2 points" (empate com gols), não pênaltis; stlucia99 linha 28: "it is assumed score draws gave 2 points" | SUGESTÃO: observação "empate com gols vale 2 pontos e 0-0 vale 1 (o
- LCA1-010 (baixa) C jogos (rodada) — 2011; 2016: RSSSF stlucia2012 linha 90 ("Round ? [Sep 11]") e stlucia2016 linhas 27-45 ("Round 2 [Oct 26]" sem jogos, depois só datas) | SUGESTÃO: rodada vazia nesses jogos; fonte: https://www.rsssf.org/tabless/stlucia2012.html ; ht
- LCA1-011 (baixa) C datas — 2011: RSSSF stlucia2012 linha 36: "Round 4 [Jul 9-10]"; a Wikipédia en (2011 Saint Lucia Gold Division, Round 4) separa: 9 July Northern United 5-2 Pakis e VSADC 2-1 Challengers; 10 July Big Players 1-1 Square United e Lancers
- LCA1-012 (baixa) C datas — 2016: RSSSF stlucia2016 linha 43 "[Dec 14]"; a Wikipédia en (2016 SLFA First Division) diz que a temporada "concluded on 8 December 2016" e dá "Platinum 3-0 RV Juniors (8 Dec 2016)"; a nota da SLFA do campeão é de 08/12/2016 (
- LCA1-013 (baixa) B classificação — 2017: RSSSF stlucia2017 linhas 29-30: " .Ti Rocher" e " .VSADC" (3º lugar dividido, como a própria coleta escreveu no CONSERTA_TEXTO); o Young Roots está abaixo da linha de corte (linha 33) e não joga a 2018 (os 8 da stlucia20
- LCA1-014 (baixa) B fases — 2002: RSSSF stlucia02 linhas 12-38: "Qualifying Rounds", Group A e Group B ("top-2 qualify for league stage"); Northern United e Challengers são do Group B | SUGESTÃO: fase "Primeira fase", grupo "Grupo B"; fonte: https://www.
- LCA1-015 (baixa) E clubes (cidade) — vários: RSSSF stluciafound: 1987 All Stars (Anse-la-Raye), Allez (Anse-la-Raye), B1 FC (Marchand), T-Valley FC (Bois Dinde Jacmel), Fire Strikers (Desruisseaux); RSSSF stlucia2019 linhas 349-350: GMC United (Gros Islet), Knights

## 10. Arquivos e comandos

Código em `coleta/lca-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado (copiado de coleta/jam-1/autores.py em 15/12/2026, com |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da 1ª divisão de Santa Lúcia para data/coleta/lca-1/rsssf/: a lista de campeões |
| `clubes_lca.py` | Identidade dos clubes da 1ª divisão de Santa Lúcia: cada grafia -> nome de exibição único no mundo. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições da 1ª divisão de Santa Lúcia (lca-1), uma por título, como na lista de campeões da RSSSF (tabless/stluciachamp.html, |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão de Santa Lúcia, edição a edição (entram no relatório). |
| `faltam.py` | Ajuda da conferência: na fase de pontos corridos de uma edição, os confrontos (mandante x visitante) que aparecem um número de |
| `importar.py` | Junta as fontes da 1ª divisão de Santa Lúcia e grava o pacote em data/coleta/lca-1/pacote/ e o relatório em docs/coleta/lca-1.md. |
| `ler_rsssf.py` | Lê os jogos de cada edição da 1ª divisão de Santa Lúcia nas páginas da RSSSF (data/coleta/lca-1/rsssf/) com o leitor comum |
| `outras_fontes.py` | Casa os jogos da RSSSF com outras fontes (copiado de coleta/hon-1/). Em Santa Lúcia não há 2ª fonte dos jogos: a ESPN não |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |

- Fontes baixadas: `data/coleta/lca-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-concacaf/`, do ogol em `data/cache/ogol-lca-1/`.
- Pacote: `data/coleta/lca-1/pacote/`; relatório: `docs/coleta/lca-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/lca-1/baixar_rsssf.py
python coleta/lca-1/importar.py
python coleta/lca-1/conferir.py [-v temporada]   # divergências
python coleta/comum-concacaf/testar_carga.py lca-1 <scratchpad>
python coleta/comum-concacaf/documentar.py
```

