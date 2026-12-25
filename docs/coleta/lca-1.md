# Campeonato Santa-Lucense (1ª divisão de Santa Lúcia) — coleta de dados

Gerado por `python coleta/lca-1/importar.py`. Pacote em `data/coleta/lca-1/pacote/`.

**Edições:** 26, uma por título, como a lista de campeões da RSSSF (`stluciachamp.html`, 25 títulos de 1997 a 2023; 2014 não houve), e o campeonato de 2020, abandonado sem campeão. Escopo aprovado pelo Guilherme em 16/12/2026 (opção A): de cada página da temporada só o campeonato nacional de clubes (as copas, os torneios entre distritos, a 2ª divisão e as ligas regionais ficam de fora). Ficam de fora os campeões de 1980 a 1988 (a lista não sabe se eram títulos nacionais ou distritais) e a Semi-Professional League de 2024 em diante (seleções dos distritos).

**Edições sem jogos (5) e com parte dos jogos (16):** 1998, 2004/05, 2007/08, 2008 e 2009 só com o campeão; até 2017 as páginas têm só parte dos jogos (de 1997, 2001, 2006/07 e 2010 quase só as finais).

**Fonte:** RSSSF (`data/coleta/lca-1/rsssf/`). A ESPN não cobre a liga.

**Clubes:** nomes e identidades no começo de `coleta/lca-1/clubes_lca.py` (VSADC, GSYO, Northern United = Northern United All Stars; Platinum FC x FC Platinum de 2005/06).

**Pontos:** 3 por vitória; em 2000, 2003/04 e 2005/06 o empate com gols vale 2 pontos e o 0-0 vale 1 (em 1999 a RSSSF presume a mesma regra).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1997 | 4 | 2 (2) | 6 | 0 | 0 / 0 | Pioneers FC | lista de campeões da RSSSF (stluciachamp.html) |
| 1998 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Rovers United | lista de campeões da RSSSF (stluciachamp.html) |
| 1999 | 6 | 3 (3) | 13 | 0 | 0 / 0 | Roots Alley Ballers | RSSSF (stlucia99, tabela parcial) |
| 2000 | 12 | 10 (10) | 16 | 0 | 0 / 0 | Roots Alley Ballers | RSSSF (stlucia00) |
| 2001 | 5 | 5 (5) | 22 | 0 | 0 / 0 | VSADC | lista de campeões da RSSSF (stluciachamp.html) |
| 2002 | 2 | 1 (1) | 4 | 0 | 0 / 0 | VSADC | lista de campeões da RSSSF (stluciachamp.html) |
| 2003/04 | 12 | 24 (24) | 66 | 0 | 0 / 0 | Roots Alley Ballers | lista de campeões da RSSSF (stluciachamp.html) |
| 2004/05 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Northern United (Santa Lúcia) | lista de campeões da RSSSF (stluciachamp.html) |
| 2005/06 | 27 | 179 (179) | 557 | 4 | 0 / 0 | Canaries | RSSSF (stlucia05) |
| 2006/07 | 4 | 2 (2) | 5 | 3 | 0 / 0 | GSYO | lista de campeões da RSSSF (stluciachamp.html) |
| 2007/08 | 0 | 0 (0) | 0 | 0 | 0 / 0 | GSYO | lista de campeões da RSSSF (stluciachamp.html) |
| 2008 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Aux Lyons United | lista de campeões da RSSSF (stluciachamp.html) |
| 2009 | 0 | 0 (0) | 0 | 0 | 0 / 0 | Roots Alley Ballers | lista de campeões da RSSSF (stluciachamp.html) |
| 2010 | 6 | 6 (6) | 21 | 17 | 0 / 0 | Northern United (Santa Lúcia) | lista de campeões da RSSSF (stluciachamp.html) |
| 2011 | 8 | 38 (38) | 116 | 0 | 0 / 0 | VSADC | RSSSF (stlucia2012) |
| 2012 | 8 | 30 (30) | 99 | 0 | 0 / 0 | VSADC | lista de campeões da RSSSF (stluciachamp.html) |
| 2013 | 8 | 12 (12) | 23 | 0 | 0 / 0 | Big Players | RSSSF (stlucia2013) |
| 2015 | 8 | 8 (8) | 26 | 0 | 0 / 0 | Young Roots | RSSSF (stlucia2015, tabela parcial) |
| 2016 | 7 | 8 (8) | 21 | 0 | 0 / 0 | Survivals FC | RSSSF (stlucia2016) |
| 2017 | 4 | 2 (2) | 5 | 5 | 0 / 0 | Northern United (Santa Lúcia) | RSSSF (stlucia2017, tabela parcial) |
| 2018 | 8 | 28 (28) | 88 | 62 | 1 / 0 | Platinum FC | RSSSF (stlucia2018) |
| 2019 | 10 | 45 (45) | 127 | 0 | 1 / 0 | Platinum FC | RSSSF (stlucia2019) |
| 2020 | 10 | 8 (8) | 22 | 0 | 0 / 0 | None | RSSSF (stlucia2020) |
| 2021 | 9 | 36 (36) | 117 | 0 | 1 / 0 | Platinum FC | RSSSF (stlucia2021) |
| 2022 | 10 | 45 (45) | 204 | 55 | 1 / 0 | B1 FC | RSSSF (stlucia2022) |
| 2023 | 10 | 45 (45) | 141 | 9 | 1 / 0 | BAYS FC | RSSSF (stlucia2023) |

## Conferência e correções, edição a edição

### 1997

- a página só tem a final e a disputa do 3º lugar

### 1998

- só o campeão (lista da RSSSF, stluciachamp.html; outra fonte da lista dá o VSADC): a RSSSF não tem página desta temporada

### 1999

- a página tem a tabela final só com os pontos (todos os clubes com 11 jogos) e três resultados

### 2000

- dos grupos só as tabelas; as quartas de final em ida e volta (duas na mesma linha): do DCYO x Roots Alley Ballers só a ida (1-0; a volta, que o Roots Alley Ballers ganhou, sem placar); do Square United x Orion a ida "drw" (empate sem placar conhecido, à mão) e a volta (vitória do Square United sem placar, mando do Orion presumido); o vice é o perdedor da final
- empate com gols: 2 pontos; 0-0: 1 ponto (a tabela dá "empates com gols/0-0")
- vitória do visitante sem placar conhecido — Orion (Santa Lúcia) Square United (s/d): ida e volta numa linha só; mando da volta presumido
- vitória do visitante sem placar conhecido — Northern United (Santa Lúcia) Square United (s/d)
- vitória do mandante sem placar conhecido — Roots Alley Ballers Nyabinghi (s/d)

### 2001

- a página só tem um jogo das quartas de final, as semifinais, o 3º lugar e a final

### 2002

- a página só tem os grupos (sem tabela), um jogo e o campeão
- corrigido — Northern United (Santa Lúcia) x Challengers (2002-08-25): jogo do Group B da fase de grupos (LCA1-014)

### 2003/04

- a página tem parte dos jogos e tabelas do meio do campeonato (só os primeiros); a "Final Round" de março (Police, VBCC, Ciceron, Bisee Lions, Spartans: a página não sabe se são da 1ª divisão) fica de fora
- corrigido — Orion (Santa Lúcia) x Pakis (s/d): repete o Orion 3-0 Pakis do "[Nov 29,30]" (linha 58), mesmo placar e mando (LCA1-005)
- corrigido — Northern United (Santa Lúcia) x Nyabinghi (s/d): repete o Northern United 4-0 Nyabinghi do "[Nov 29,30]" (linha 57), mesmo placar e mando (LCA1-005)
- corrigido — VSADC x Pioneers FC (s/d): 1-1 sem data que pode repetir o de 19/11 ou o de 03/12 (LCA1-005): fica, com a nota
- tabela stlucia03:64 fora da conferência: tabela de 27/11/2003, do meio do campeonato (só os 4 primeiros): não é a classificação
- vitória do mandante sem placar conhecido — GSYO VSADC (s/d)
- vitória do mandante sem placar conhecido — Roots Alley Ballers Nyabinghi (s/d)

### 2004/05

- só o campeão (lista da RSSSF, stluciachamp.html: o título do Northern United é deduzido da participação dele na Copa dos Campeões da CONCACAF): a RSSSF não tem página desta temporada

### 2005/06

- as duas zonas (Norte e Sul) com quase todos os jogos e as tabelas; das quartas de final a página não sabe os jogos; o vice é o perdedor da final (Anse La Raye); o torneio de classificação de abril fica de fora
- empate com gols: 2 pontos; 0-0: 1 ponto
- corrigido — GSYO x Roots Alley Ballers (2005-11-19): o resto da data da página, que o leitor não guarda
- anulado — Anse La Raye 1-6 Northern United (Santa Lúcia) (2005-08-14): annulled?
- decidido fora de campo — VSADC South Castries (2005-09-17): awarded 3-0, South Castries dns
- anulado — Roots Alley Ballers 2-4 Rovers United (2005-08-14): annulled?
- anulado — Roots Alley Ballers 0-0 GSYO (2005-08-27): annulled and replayed Nov 19?
- decidido fora de campo — Desruisseaux Vieux Fort North (2005-09-15): not played, awarded 0-3
- não jogado — Mon Repos GSYO (2005-09-17)
- decidido fora de campo — Canaries Desruisseaux (2005-09-18): not played, awarded 3-0
- não jogado — Vieux Fort South Roots Alley Ballers (2005-09-18)
- não jogado — Canaries Pakis (2005-10-05)
- decidido fora de campo — Challengers Desruisseaux (s/d): awarded 3-0
- decidido fora de campo — Pakis Desruisseaux (s/d): awarded 3-0
- decidido fora de campo — Laborie Desruisseaux (s/d): awarded 3-0
- decidido fora de campo — Square United Desruisseaux (s/d): awarded 3-0
- decidido fora de campo — Rovers United Desruisseaux (s/d): awarded 3-0
- decidido fora de campo — Vieux Fort South Desruisseaux (s/d): awarded 3-0
- decidido fora de campo — Desruisseaux Micoud (s/d): awarded 0-3
- decidido fora de campo — Desruisseaux Roots Alley Ballers (s/d): awarded 0-3
- decidido fora de campo — Desruisseaux Mabouya Valley (2005-11-06): awarded 0-3

### 2006/07

- a página só tem a final e a disputa do 3º lugar

### 2007/08

- só o campeão: a página da RSSSF (stlucia08) só diz "Champions: GYSO"

### 2008

- só o campeão: a página da RSSSF (stlucia08a) só diz "Champions: Aux Lyons United"

### 2009

- só o campeão (lista da RSSSF, stluciachamp.html): a RSSSF não tem os jogos desta temporada

### 2010

- a página tem 2 jogos da fase de liga, a tabela de 23/08 (6 das 14 rodadas: fora da conferência), as semifinais, o 3º lugar e a final; a classificação vai pela fase alcançada (D-02): do 1º ao 4º pelo mata-mata e do 5º ao 8º os eliminados na 1ª fase, na ordem da tabela de 23/08 (D-134; Roots Alley Ballers e GSYO rebaixados pela página: "Relegated: Roots Alley Ballers FC, GSYO FC")
- tabela stlucia2011:86 fora da conferência: tabela de 23/08/2010, com 6 das 14 rodadas: não é a classificação (os 4 primeiros foram às semifinais, e a página tem as semifinais, o 3º lugar e a final)

### 2011

- a página tem parte dos jogos (a maioria das 14 rodadas) e tabelas do meio do campeonato; a classificação é o campeão e o vice da última tabela ("Top of Table", com 13 jogos)
- corrigido — Northern United (Santa Lúcia) x Pakis (2011-07-09): data da Wikipédia en (LCA1-011)
- corrigido — VSADC x Challengers (2011-07-09): data da Wikipédia en (LCA1-011)
- corrigido — Big Players x Square United (2011-07-10): data da Wikipédia en (LCA1-011)
- corrigido — Lancers x Rovers United (2011-07-10): data da Wikipédia en (LCA1-011)
- tabela stlucia2012:66 fora da conferência: tabela depois da 6ª rodada: tabela do meio do campeonato (a página não tem a final): não é a classificação
- tabela stlucia2012:115 fora da conferência: tabela depois da 12ª rodada, com linhas sem os números: tabela do meio do campeonato (a página não tem a final): não é a classificação
- tabela stlucia2012:118 fora da conferência: tabela depois da 12ª rodada, com linhas sem os números: tabela do meio do campeonato (a página não tem a final): não é a classificação
- tabela stlucia2012:120 fora da conferência: tabela depois da 12ª rodada, com linhas sem os números: tabela do meio do campeonato (a página não tem a final): não é a classificação
- vitória do mandante sem placar conhecido — Pakis Big Players (2011-09-11)
- vitória do mandante sem placar conhecido — Northern United (Santa Lúcia) Square United (2011-10-02)
- vitória do mandante sem placar conhecido — VSADC Square United (2011-10-08)

### 2012

- não jogado — Aux Lyons United Pakis (2012-09-22)
- não jogado — Square United Big Players (2012-09-22)

### 2013

- sem ocorrências

### 2015

- a President's Cup, o título da lista: das fases de zona a página só tem os participantes; do quadrangular final, as quartas de final e as semifinais (do 1º ao 4º e do 5º ao 8º lugar), sem a final; a classificação é a ordem final da página

### 2016

- a página tem parte dos jogos e só os 3 primeiros da tabela final (a Wikipédia en: "It is unknown who finished 4th through 8th"); rebaixados pela página: Ciceron Seagulls e Rovers United ("Relegated: Ciceron Seagulls, Rovers United"), sem posição: entram rebaixados no fim da classificação, sem números (D-134, D-38; LCA1-001; o Rovers United não tem jogo com placar)
- rebaixados: Ciceron Seagulls e Rovers United (RSSSF: "Relegated: Ciceron Seagulls, Rovers United"); a página só tem os 3 primeiros da tabela final e a Wikipédia en diz que não se sabe quem ficou do 4º ao 8º, então os dois ficam sem posição
- corrigido — Platinum FC x Ciceron Seagulls (2016-11-13): "n/p" com "[Ciceron dns]": o Ciceron Seagulls não apareceu, W.O. para o Platinum FC (LCA1-008)
- corrigido — Survivals FC x Young Roots (2016-12-14): data divergente na Wikipédia en (LCA1-012)
- corrigido — Platinum FC x Roseau Valley Juniors (2016-12-14): data divergente na Wikipédia en (LCA1-012)
- W.O./pontos para o mandante — Platinum FC Ciceron Seagulls (2016-11-13): Ciceron dns

### 2017

- a página tem 2 jogos e a tabela final só com a ordem (3º lugar dividido entre Ti Rocher e VSADC); o Survivals, campeão de 2016, não jogou

### 2018

- artilheiro fora (D-75): a RSSSF dá 6 gols a Randolph Peltier (Northern United) e Lincoln Phillip (Big Players); a Wikipédia en dá 7 a Peltier e 6 a Phillip

### 2019

- sem ocorrências

### 2020

- sem ocorrências

### 2021

- sem ocorrências

### 2022

- sem ocorrências

### 2023

- decidido fora de campo — Northern United (Santa Lúcia) Victory Eagles SC (2023-11-26): awarded 0-3
- decidido fora de campo — BAYS FC B1 FC (2023-10-24): awarded 0-3
- decidido fora de campo — Monchy United Northern United (Santa Lúcia) (2023-11-18): awarded 3-0

