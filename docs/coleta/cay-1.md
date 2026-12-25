# Campeonato Caimanês (liga nacional das Ilhas Cayman) — coleta de dados

Gerado por `python coleta/cay-1/importar.py`. Pacote em `data/coleta/cay-1/pacote/`.

**Edições:** 55, uma por título da liga nacional da CIFA, como a lista de campeões da RSSSF (`caymanchamp.html`, 55 títulos de 1970/71 a 2025/26; 1982/83 não houve liga). Escopo aprovado pelo Guilherme em 22/12/2026 (opção A): a 1ª divisão em todas as eras (Soccer League até 1985/86, Division One em 1987 e 1988, National League Division One até 2000/01, Foster Brothers/Foster's League de 2001/02 a 2007/08, CIFA Premier League desde 2008/09), com os playoffs de campeonato como fases; 1987, 1988 e 2022 são de um ano só, como na lista. Ficam de fora as copas, a 2ª divisão (Division 'B', National League Division Two e, de 2008/09 em diante, CIFA First Division/Division One), os playoffs de acesso e descenso com clubes da 2ª divisão, as ligas juniores, as de Cayman Brac, de Little Cayman e das comunidades, a CIFA Master League 2006 e a 2026/27, em andamento.

**Edições com parte dos jogos (34):** a fonte da RSSSF até 1997/98 é o jornal (Caymanian Weekly, Cayman Compass), com jogos sem placar, tabelas do meio do campeonato e às vezes só o topo da tabela final; a classificação dessas edições é a tabela mais completa da página, com o topo da tabela final ("Top Final Table") por cima quando a página o dá. 2000/01 e 2024/25 têm só a tabela final; 2002/03 só 14 jogos; 2011/12 tem a tabela final da RSSSF e os 84 jogos do ogol (CAY1-007, regra da D-78/D-139).

**Fonte:** RSSSF (`data/coleta/cay-1/rsssf/`). A ESPN não cobre a liga; o ogol (1970/71 a 2025/26) entra nos escudos e nos jogos de 2011/12 (`data/cache/ogol-cay-1/35022.json`). Artilheiros só onde a RSSSF e a Wikipédia en se conferem (D-75, CAY1-008).

**Clubes:** nomes e identidades no começo de `coleta/cay-1/clubes_cay.py` (Scholars International = Western Scholars; By-Rite Stars = Benfica; Hadsphaltic Eagles = Royal Eagles = Eagles United; Strikers FC = PC/SR/RC Strikers; Western Union FC = Money Express = WD United...).

**Pontos:** 2 por vitória até 1993/94 (1987 com 3); 3 de 1994/95 em diante; de 1997/98 a 1999/00 o empate ia aos pênaltis, com um ponto a mais para quem ganhava a disputa.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Classificação |
|---|---|---|---|---|---|---|---|
| 1970/71 | 9 | 72 (72) | 265 | 0 | 1 / 0 | By-Rite Stars | RSSSF (cayman71, Final Table) |
| 1971/72 | 11 | 80 (80) | 320 | 0 | 1 / 0 | By-Rite Stars | RSSSF (cayman72, Final Table) |
| 1972/73 | 9 | 58 (58) | 256 | 0 | 1 / 0 | Saprissa (Ilhas Cayman) | RSSSF (cayman73, Final Table) |
| 1973/74 | 10 | 90 (90) | 454 | 0 | 1 / 0 | By-Rite Stars | RSSSF (cayman74) |
| 1974/75 | 9 | 37 (37) | 163 | 0 | 0 / 0 | McAlpine | RSSSF (cayman75, Top Final Table: a posição; os números são de cayman75, Table (Nov 4)) |
| 1975/76 | 10 | 20 (20) | 118 | 0 | 0 / 0 | Barclays (Ilhas Cayman) | RSSSF (cayman76, Top Final Table: a posição; os números são de cayman76, Table (Mar 11)) |
| 1976/77 | 9 | 48 (48) | 274 | 0 | 0 / 0 | Cayman National Bank | RSSSF (cayman77, Final Standings: a posição; os números são de cayman77, Reported Table (Feb 22)) |
| 1977/78 | 12 | 54 (54) | 292 | 0 | 0 / 0 | Cayman National Bank | RSSSF (cayman78, Halfway Table (Feb 21)) |
| 1978/79 | 12 | 44 (44) | 201 | 0 | 0 / 0 | Woods United | RSSSF (cayman79, Top Final Table: a posição; os números são de cayman79, Table at split) |
| 1979/80 | 10 | 39 (39) | 179 | 0 | 0 / 0 | Cayman National Bank | RSSSF (cayman80, Top Final Table) |
| 1980/81 | 9 | 24 (24) | 89 | 0 | 0 / 0 | McAlpine | RSSSF (cayman81, Table (Nov 11)) |
| 1981/82 | 13 | 28 (28) | 105 | 0 | 0 / 0 | Scholars International | RSSSF (cayman82, Top Final Table: a posição; os números são de cayman82, Reported Table (Nov 25)) |
| 1983/84 | 17 | 25 (25) | 107 | 0 | 0 / 0 | Strikers FC (Ilhas Cayman) | RSSSF (cayman84, Top Final Table: a posição; os números são de cayman84, Reported Table (Feb 13)) |
| 1984/85 | 13 | 52 (52) | 220 | 0 | 0 / 0 | Scholars International | RSSSF (cayman85, Top Final Table: a posição; os números são de cayman85, Top Final Table) |
| 1985/86 | 14 | 71 (71) | 266 | 0 | 0 / 0 | Scholars International | RSSSF (cayman86, Reported Final Table) |
| 1987 | 7 | 29 (29) | 89 | 0 | 0 / 0 | Strikers FC (Ilhas Cayman) | RSSSF (cayman87, Final Table) |
| 1988 | 8 | 16 (16) | 56 | 0 | 2 / 0 | Ramoon's Rangers | RSSSF (cayman88, Final Tables + jogos da fase final) |
| 1988/89 | 9 | 38 (38) | 124 | 0 | 0 / 0 | Strikers FC (Ilhas Cayman) | RSSSF (cayman89, Top Final Table: a posição; os números são de cayman89, Reported Table (Feb 17)) |
| 1989/90 | 9 | 38 (38) | 104 | 0 | 0 / 0 | Scholars International | RSSSF (cayman90, Final Table: a posição; os números são de cayman90, Table (Jan 19)) |
| 1990/91 | 8 | 23 (23) | 63 | 0 | 0 / 0 | Cayman National Bank | RSSSF (cayman91, Top Final Table: a posição; os números são de cayman91, Reported Halfway Table (Dec 27)) |
| 1991/92 | 8 | 44 (44) | 134 | 0 | 0 / 0 | Strikers FC (Ilhas Cayman) | RSSSF (cayman92, Final Table) |
| 1992/93 | 8 | 55 (55) | 238 | 0 | 0 / 0 | Strikers FC (Ilhas Cayman) | RSSSF (cayman93, Table (Jan 25)) |
| 1993/94 | 7 | 27 (27) | 87 | 0 | 0 / 0 | Scholars International | RSSSF (cayman94, Top Final Table: a posição; os números são de cayman94, Halfway Table (Oct 20)) |
| 1994/95 | 8 | 50 (50) | 162 | 1 | 0 / 0 | FC International | RSSSF (cayman95, Final Table) |
| 1995/96 | 8 | 59 (59) | 304 | 0 | 0 / 0 | West Bay United | RSSSF (cayman96, Reported Table (Mar 5)) |
| 1996/97 | 8 | 40 (40) | 175 | 0 | 0 / 0 | George Town SC | RSSSF (cayman97, Table (Mar 17)) |
| 1997/98 | 8 | 42 (42) | 170 | 0 | 0 / 0 | Scholars International | RSSSF (cayman98, Final Table) |
| 1998/99 | 8 | 84 (84) | 302 | 0 | 0 / 0 | George Town SC | RSSSF (cayman99, Final Table) |
| 1999/00 | 8 | 32 (32) | 130 | 0 | 0 / 0 | Western Union FC | RSSSF (cayman00, Final Table) |
| 2000/01 | 8 | 1 (1) | 6 | 0 | 0 / 0 | Scholars International | RSSSF (cayman01, Final Table) |
| 2001/02 | 13 | 117 (117) | 400 | 3 | 2 / 0 | George Town SC | RSSSF (cayman02 + jogos da fase final) |
| 2002/03 | 11 | 14 (14) | 62 | 0 | 0 / 0 | Scholars International | RSSSF (cayman03, Tables (at Mar 24)) |
| 2003/04 | 11 | 61 (61) | 207 | 0 | 0 / 0 | Latinos FC | RSSSF (cayman04, Final Tables) |
| 2004/05 | 13 | 22 (22) | 56 | 0 | 0 / 0 | Western Union FC | RSSSF (cayman05, Tables) |
| 2005/06 | 13 | 69 (69) | 240 | 0 | 0 / 0 | Scholars International | RSSSF (cayman06, Final Tables) |
| 2006/07 | 14 | 103 (103) | 371 | 0 | 0 / 0 | Scholars International | RSSSF (cayman07, Tables (Apr 3)) |
| 2007/08 | 12 | 106 (106) | 243 | 85 | 0 / 0 | Scholars International | RSSSF (cayman08, Table (May 23 - reported table May 8 progressed with results since)) |
| 2008/09 | 8 | 84 (84) | 276 | 177 | 1 / 0 | Elite SC | RSSSF (cayman09) |
| 2009/10 | 8 | 85 (84) | 284 | 143 | 1 / 0 | Scholars International | RSSSF (cayman2010) |
| 2010/11 | 8 | 84 (84) | 314 | 0 | 1 / 0 | Elite SC | RSSSF (cayman2011) |
| 2011/12 | 8 | 84 (84) | 273 | 0 | 0 / 1 | Scholars International | RSSSF (cayman2012, Final Table) |
| 2012/13 | 8 | 84 (84) | 348 | 0 | 1 / 0 | Bodden Town FC | RSSSF (cayman2013) |
| 2013/14 | 8 | 84 (84) | 316 | 0 | 1 / 0 | Bodden Town FC | RSSSF (cayman2014) |
| 2014/15 | 8 | 84 (84) | 280 | 0 | 1 / 0 | Scholars International | RSSSF (cayman2015) |
| 2015/16 | 8 | 85 (84) | 269 | 0 | 1 / 0 | Scholars International | RSSSF (cayman2016) |
| 2016/17 | 8 | 84 (84) | 232 | 0 | 1 / 0 | Bodden Town FC | RSSSF (cayman2017) |
| 2017/18 | 14 | 91 (91) | 379 | 0 | 1 / 0 | Scholars International | RSSSF (cayman2018) |
| 2018/19 | 14 | 91 (91) | 434 | 0 | 0 / 1 | Scholars International | RSSSF (cayman2019) |
| 2019/20 | 12 | 66 (66) | 230 | 0 | 1 / 0 | Bodden Town FC | RSSSF (cayman2020) |
| 2020/21 | 10 | 90 (90) | 261 | 0 | 1 / 0 | Scholars International | RSSSF (cayman2021) |
| 2022 | 10 | 33 (33) | 95 | 0 | 0 / 0 | Scholars International | RSSSF (cayman2022, Final Table) |
| 2022/23 | 8 | 40 (40) | 140 | 0 | 0 / 0 | Scholars International | RSSSF (cayman2023, Final Table) |
| 2023/24 | 8 | 57 (56) | 252 | 0 | 1 / 0 | Scholars International | RSSSF (cayman2024) |
| 2024/25 | 11 | 0 (0) | 0 | 0 | 0 / 0 | Elite SC | RSSSF (cayman2025, Final Table) |
| 2025/26 | 12 | 132 (132) | 539 | 0 | 1 / 0 | Elite SC | RSSSF (cayman2026) |

## Conferência e correções, edição a edição

### 1970/71

- a 1ª temporada da liga da CIFA (fundada em agosto de 1970)
- o George Town Wanderers desistiu na 14ª rodada e todos os jogos dele foram anulados ("[annulled]"): ficam nos jogos, sem valer, e fora da classificação
- os dois empates Scotia x Police vêm sem placar ("drw"); a nota da página diz que somaram 4-4 e a tabela de confrontos dá "2?2" nos dois: entram como 2-2 (CORRIGE nos dois jogos lidos, uma linha por jogo), e a tabela fecha
- os 4-0 "probably awarded" (provavelmente pontos dados, a página não confirma) ficam como placar, como a tabela conta; a tabela de confrontos (que repete os jogos) sai da leitura
- Royal Eagles é o Hadsphaltic Eagles (o mesmo clube: Royal Eagles, Eagles United, Hadsphaltic Eagles)
- corrigido — Scotia x Police (Ilhas Cayman) (None): "drw" sem placar; 2-2 pela tabela de confrontos ("2?2") e pela nota (4-4 nos dois)
- corrigido — George Town Wanderers x The Braves (None): o George Town Wanderers desistiu e todos os jogos dele foram anulados ("awarded 0-4, Wanderers forfeited; annulled")
- corrigido — Police (Ilhas Cayman) x Scotia (None): "drw" sem placar; 2-2 pela tabela de confrontos ("2?2") e pela nota (4-4 nos dois)
- anulado — George Town Wanderers 11-0 Hadsphaltic Mets (s/d): annulled; data entre 17/10/1970 e 18/10/1970 (a página dá só o intervalo)
- decidido fora de campo — West Bay Lions Scotia (1970-10-24): awarded 0-4, Lions forfeited
- anulado — Hadsphaltic Eagles 1-3 George Town Wanderers (s/d): annulled; data entre 31/10/1970 e 01/11/1970 (a página dá só o intervalo)
- anulado — George Town Wanderers 3-1 Scotia (s/d): annulled; data entre 07/11/1970 e 08/11/1970 (a página dá só o intervalo)
- decidido fora de campo — West Bay Lions The Braves (s/d): awarded 4-0, The Braves forfeited; data entre 07/11/1970 e 08/11/1970 (a página dá só o intervalo)
- anulado — The Braves 0-2 George Town Wanderers (s/d): annulled; data entre 14/11/1970 e 15/11/1970 (a página dá só o intervalo)
- decidido fora de campo — Hadsphaltic Eagles Hadsphaltic Mets (s/d): awarded 0-4 after earlier 4-0 award was revoked
- anulado — West Bay United 2-4 George Town Wanderers (s/d): annulled; data entre 21/11/1970 e 22/11/1970 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Scotia Police (Ilhas Cayman) (1970-12-05): abandoned at 1-2
- anulado — George Town Wanderers 3-2 West Bay Lions (1970-12-05): annulled
- anulado — Police (Ilhas Cayman) 2-0 George Town Wanderers (s/d): annulled; data entre 12/12/1970 e 13/12/1970 (a página dá só o intervalo)
- anulado — George Town Wanderers 5-6 By-Rite Stars (s/d): annulled; data entre 19/12/1970 e 20/12/1970 (a página dá só o intervalo)
- anulado — Hadsphaltic Mets 2-2 George Town Wanderers (1971-01-03): annulled
- anulado — George Town Wanderers 8-0 Hadsphaltic Eagles (s/d): annulled; data entre 09/01/1971 e 10/01/1971 (a página dá só o intervalo)
- anulado — George Town Wanderers The Braves (s/d): awarded 0-4, Wanderers forfeited; annulled; data entre 23/01/1971 e 24/01/1971 (a página dá só o intervalo)
- decidido fora de campo — Hadsphaltic Mets Hadsphaltic Eagles (s/d): awarded 4-0 after earlier 0-4 award was revoked; data entre 23/01/1971 e 24/01/1971 (a página dá só o intervalo)
- não jogado — West Bay Lions George Town Wanderers (s/d): data entre 13/02/1971 e 14/02/1971 (a página dá só o intervalo)
- não jogado — George Town Wanderers Police (Ilhas Cayman) (s/d): data entre 20/02/1971 e 21/02/1971 (a página dá só o intervalo)
- não jogado — Scotia George Town Wanderers (s/d)
- não jogado — By-Rite Stars George Town Wanderers (s/d)

### 1971/72

- o The Braves e o West Bay United desistiram e os jogos deles foram anulados (ficam nos jogos, sem valer, e fora da classificação), como o "Extra Match" de 16/10; Royal Eagles virou Eagles United no fim de setembro
- anulado — West Bay United 4-3 Cable & Wireless (Ilhas Cayman) (s/d): annulled; data entre 04/09/1971 e 05/09/1971 (a página dá só o intervalo)
- anulado — Police (Ilhas Cayman) 1-0 West Bay United (1971-09-11): annulled
- anulado — Scotia 3-2 The Braves (1971-10-02): annulled
- anulado — The Braves 0-4 West Bay United (1971-10-09): annulled
- anulado — The Braves 0-4 Hadsphaltic Eagles (1971-10-16): annulled
- anulado — The Aliens 1-2 West Bay United (1971-10-30): annulled
- anulado — Police (Ilhas Cayman) 3-0 The Braves (1971-10-31): annulled
- anulado — The Braves 2-0 The Aliens (1971-11-06): annulled
- decidido fora de campo — Hadsphaltic Eagles Cable & Wireless (Ilhas Cayman) (1972-04-01): awarded 4-0

### 1972/73

- Lions x Juventus (o returno) nunca foi jogado e foi anulado: os dois ficam com 13 jogos, como na tabela; West Bay Lions jogou como Fiat Lions; o The Cosmos desistiu (sem jogos que contem); a "Division 'B'" da página é a 2ª divisão e fica de fora
- não jogado — Saprissa (Ilhas Cayman) The Cosmos (1972-09-03): Cosmos withdrew before start league
- não jogado — West Bay Lions Juventus (Ilhas Cayman) (1973-03-04): award of 4-0 later revoked; match refixtured for Apr 7
- não jogado — West Bay Lions Juventus (Ilhas Cayman) (1973-04-07): refixtured from Mar 4

### 1973/74

- dois clubes com dois times na liga: By-Rite Stars 'A' e 'B', Lions 'A' e 'B'; o 'A' é o próprio clube (By-Rite Stars, West Bay Lions) e o 'B' fica à parte (By-Rite Stars B, West Bay Lions B)
- a página corrige os gols da tabela publicada no jornal (Saprissa, Lions 'B', East End): fica a tabela da página, que fecha com os jogos
- decidido fora de campo — By-Rite Stars West Bay Lions B (1973-10-13): awarded 4-0, Lions B forfeited
- decidido fora de campo — Saprissa (Ilhas Cayman) Scotia (1974-03-16): awarded 4-0, Scotia forfeited
- decidido fora de campo — Juventus (Ilhas Cayman) By-Rite Stars B (1974-03-24): awarded 0-4, Juventus dns
- decidido fora de campo — Hadsphaltic Eagles West Bay Lions B (1973-12-22): awarded 0-4
- decidido fora de campo — West Bay Lions Hadsphaltic Eagles (1974-03-31): awarded 0-4, Lions A forfeited
- decidido fora de campo — By-Rite Stars B West Bay Lions (1974-04-06): awarded 4-0, Lions A forfeited
- decidido fora de campo — Scotia Saprissa (Ilhas Cayman) (1974-04-20): awarded 0-4, Scotia forfeited
- decidido fora de campo — West Bay Lions B Scotia (1974-03-30): awarded 4-0, Scotia forfeited
- decidido fora de campo — By-Rite Stars B Juventus (Ilhas Cayman) (s/d): awarded 4-0, Juventus forfeited
- decidido fora de campo — Juventus (Ilhas Cayman) Police (Ilhas Cayman) (1974-04-06): awarded 0-4, Juventus forfeited
- decidido fora de campo — West Bay Lions Saprissa (Ilhas Cayman) (s/d): awarded 0-4, Lions A forfeited

### 1974/75

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- By-Rite Stars jogou como Benfica (o mesmo clube)
- não jogado — West Bay Lions Juventus (Ilhas Cayman) (s/d): Juventus retired
- vitória do mandante sem placar conhecido — Police (Ilhas Cayman) Ajax (Ilhas Cayman) (s/d)
- vitória do mandante sem placar conhecido — West Bay Lions Saprissa (Ilhas Cayman) (1974-12-28)

### 1975/76

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- By-Rite Stars jogou como Benfica (o mesmo clube); o Ajax desistiu e os jogos que faltavam foram dados aos adversários
- decidido fora de campo — Barclays (Ilhas Cayman) Police (Ilhas Cayman) (s/d): Police dns; awarded 4-0; data entre 06/03/1976 e 07/03/1976 (a página dá só o intervalo)
- decidido fora de campo — Barclays (Ilhas Cayman) Panthers (s/d): Panthers dns; awarded 4-0

### 1976/77

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; a ordem final ("Final Standings", com os pontos de alguns) vai por cima
- vitória do mandante sem placar conhecido — West Indian FC Cayman National Bank (1977-03-20)

### 1977/78

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página
- vitória do visitante sem placar conhecido — NETFA C.I. High School (1977-10-17)
- abandonado/suspenso, sem valer — Cayman National Bank West Indian FC (1978-01-01): abandoned before half-time due to crowd trouble
- vitória do visitante sem placar conhecido — Innkeepers West Bay Lions (1978-02-18)
- abandonado/suspenso, sem valer — Pearls West Indian FC (1978-02-25): abandoned at 1-7 in first half
- não jogado — West Bay United Police (Ilhas Cayman) (1978-02-25): Police dns

### 1978/79

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- depois do 1º turno a liga se dividiu em duas metades de seis ("Division One", que disputou o título, e "Division Two"), com os pontos do 1º turno: aqui as duas são fases da edição ("Fase final" e "Grupo do rebaixamento"); Innkeepers jogou como Holiday Inn Strikers e Mariculture virou Cayman Turtle Farm
- Woods United (de Spot Bay, em Cayman Brac) campeão pela média de gols ("goal average"), empatado em pontos com o CNB
- decidido fora de campo — Scholars International Cable & Wireless Exiles (1979-02-17): awarded 4-0
- não jogado — Pearls Furtherland Farmers (1979-02-18): no referee
- decidido fora de campo — Leeds United (Ilhas Cayman) Cable & Wireless Exiles (s/d): awarded 4-0; data entre 24/02/1979 e 25/02/1979 (a página dá só o intervalo)
- decidido fora de campo — C.I. High School Cable & Wireless Exiles (1979-03-03): awarded 4-0
- decidido fora de campo — Pearls Cable & Wireless Exiles (s/d): awarded 4-0; data entre 10/03/1979 e 11/03/1979 (a página dá só o intervalo)
- decidido fora de campo — Furtherland Farmers Cable & Wireless Exiles (s/d): awarded 4-0

### 1979/80

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página (com os números dos três primeiros)
- o Woods United desistiu e os jogos que faltavam foram dados aos adversários (4-0)
- decidido fora de campo — Woods United Prudential (s/d): awarded 0-4; originally 1-1; data entre 02/02/1980 e 03/02/1980 (a página dá só o intervalo)
- decidido fora de campo — Scholars International Furtherland Farmers (1980-02-03): awarded 4-0; Farmers dns
- decidido fora de campo — Scholars International Woods United (1980-02-10): awarded 4-0; Woods dns
- não jogado — C.I. High School Police (Ilhas Cayman) (1980-02-16): referee dns
- decidido fora de campo — West Bay Dodgers Woods United (1980-02-17): awarded 4-0; Woods dns
- decidido fora de campo — Woods United Pearls (1980-03-01): awarded 0-4
- não jogado — C.I. High School Pearls (1980-03-09): referee dns
- decidido fora de campo — Scholars International Pearls (1980-03-22): awarded 4-0, Pearls dns
- decidido fora de campo — Scholars International Police (Ilhas Cayman) (s/d): awarded 4-0, Police dns; data entre 29/03/1980 e 30/03/1980 (a página dá só o intervalo)
- decidido fora de campo — Scholars International Prudential (1980-04-06): presumably awarded 4-0; abandoned at 1-0 after half-time, when a Prudential player refused to be substituted

### 1980/81

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (as tabelas da página são de outubro e novembro)
- não jogado — Scholars International West Bay Lions (1980-10-19): referees dns
- não jogado — McAlpine Kiwanis (1980-10-19): possibly no show Kiwanis
- não jogado — East End United West Bay Lions (1980-10-25): referees dns
- decidido fora de campo — Kiwanis Pearls (1980-10-25): awarded 0-4, Kiwanis dns
- não jogado — East End United West Bay Lions (1980-11-02): referees dns
- abandonado/suspenso, sem valer — Cayman National Bank Scholars International (1980-12-14): abandoned at 2-0; possibly for cup

### 1981/82

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- o Barclays Eagles e o NETFA foram expulsos no meio da temporada (os jogos deles valeram)
- abandonado/suspenso, sem valer — Barclays Eagles Scholars International (1981-11-29): abandoned due to protests Barclays

### 1983/84

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- "Bodden Town Nissan" é o Nissan United (presumido pelo patrocinador)
- decidido fora de campo — Roper's Rovers Police (Ilhas Cayman) (1984-01-06): abandoned at 53'; awarded 0-1
- abandonado/suspenso, sem valer — House of Dreads Innkeepers (s/d): abandoned at 2-3

### 1984/85

- fonte de jornal: a página tem 52 jogos e só o topo da tabela final ("Top Final Table": o campeão com a campanha, o 2º e o 3º só com a posição); a classificação fica só com esses três (os outros clubes não estão em tabela nenhuma da página)
- vitória do visitante sem placar conhecido — Ramoon's Rangers Scholars International (1985-01-05)

### 1985/86

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página ("Reported Final Table")
- abandonado/suspenso, sem valer — Scholars International East End United (s/d): abandoned due to light failure
- abandonado/suspenso, sem valer — Strikers FC (Ilhas Cayman) Cayprod (s/d): abandoned at 1-0 at half-time due to fading light
- abandonado/suspenso, sem valer — Innkeepers East End United (1986-03-12): abandoned at 1-0; Innkepers walked off;
- decidido fora de campo — McAlpine Traffic United (1986-04-09): awarded 4-0; Traffic United dns
- vitória do visitante sem placar conhecido — Sunset FC Innkeepers (1986-04-11)
- decidido fora de campo — Scholars International Celtic (Ilhas Cayman) (1986-04-17): awarded 4-0; Celtic dns
- decidido fora de campo — Nissan United Celtic (Ilhas Cayman) (1986-04-20): awarded 4-0; Celtic dns
- vitória do mandante sem placar conhecido — East End United Celtic (Ilhas Cayman) (1986-04-26)

### 1987

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final, com 3 pontos por vitória: SR Strikers 7-4-1, 25 pontos)
- nominalmente a temporada 1986/87, mas começou em janeiro de 1987: "1987", como na lista
- os desempates do 2º e do 5º lugar não foram jogados ("teams did not show"); Innkeepers jogou como DJ Lions
- vitória do mandante sem placar conhecido — Scholars International Innkeepers (1987-06-24)
- não jogado — Scholars International Ramoon's Rangers (1987-07-26): teams did not show
- não jogado — Cayman National Bank East End United (1987-07-26): teams did not show

### 1988

- temporada curta (começou em janeiro de 1988): dois grupos de quatro e mata-mata com os dois primeiros de cada; Ramoon's Rangers campeão na final contra o Police (3-1 na prorrogação)

### 1988/89

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página
- o CNB está na tabela sem a campanha ("no record given") e fica fora da classificação; o McAlpine desistiu antes da temporada
- abandonado/suspenso, sem valer — Nissan United Cayman National Bank (s/d)

### 1989/90

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o quadrangular final ("Final Four") dá a ordem dos quatro primeiros, com os números da tabela da fase de liga (19/01)
- o empate Scholars x Strikers do quadrangular vem sem placar ("drw") e entra como empate sem placar conhecido (a tabela do quadrangular também não tem os gols dele: "missing goals match Apr 29"); o desempate do rebaixamento (Boca Juniors 3-2 Nissan United) é entre clubes da 1ª divisão e entra como fase
- Boca Juniors 7º e Nissan United 8º pelo desempate do rebaixamento ("Nissan and Boca (tied for seventh) play off against eighth place and relegation"; Boca 3-2, 06/06), com os números da tabela de 19/01 (CAY1-005)
- o Soweto United, 9º, caiu ("Soweto (ninth) relegated"); o Nissan United perdeu o desempate mas ficou na 1ª ("relegated but reprieved")
- empate sem placar conhecido — Scholars International Strikers FC (Ilhas Cayman) (1990-04-29)

### 1990/91

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página (tabela da metade do campeonato, 27/12)
- vitória do visitante sem placar conhecido — Ramoon's Rangers Hadsphaltic Eagles (1990-10-13)
- vitória do visitante sem placar conhecido — Strikers FC (Ilhas Cayman) Boca Juniors (Ilhas Cayman) (1990-10-14)
- vitória do mandante sem placar conhecido — Strikers FC (Ilhas Cayman) Hadsphaltic Eagles (1990-11-24)
- vitória do mandante sem placar conhecido — Boca Juniors (Ilhas Cayman) Nissan United (1990-12-15)
- vitória do visitante sem placar conhecido — Yobbo Rangers Cayman National Bank (1991-03-26)

### 1991/92

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final)
- empate sem placar conhecido — Yobbo Rangers East End United (1991-12-08): 0-0?

### 1992/93

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela de 25/01, já com o campeão); o Boca Juniors desistiu
- abandonado/suspenso, sem valer — Yobbo Rangers Cayman National Bank (1992-11-21)
- decidido fora de campo — Boca Juniors (Ilhas Cayman) Strikers FC (Ilhas Cayman) (1992-11-22): awarded 0-4; abandoned at 0-1 in 45'
- abandonado/suspenso, sem valer — Yobbo Rangers Bodden Town FC (1993-01-16): abandoned at 1-1 in second half due to

### 1993/94

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página; o topo da tabela final ("Top Final Table") vai por cima, na ordem da página (tabela da metade do campeonato, 20/10)
- o West Bay United 9-0 Soweto United de 21/09, listado também na 1ª divisão, é da 2ª (está na "Division Two", na mesma data, e os dois não estão nas tabelas da 1ª): fica de fora
- corrigido — West Bay United x Soweto United (1993-09-21): jogo da 2ª divisão ("National League Division Two", 21/09, o mesmo placar): West Bay United e Soweto United não estão nas tabelas da 1ª

### 1994/95

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final; a partir daqui 3 pontos por vitória)

### 1995/96

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página ("Reported Table" de 05/03, com saldo total +1)

### 1996/97

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (tabela de 17/03); o Strikers e o Yobbo Rangers se fundiram no George Town SC antes da temporada
- vitória do mandante sem placar conhecido — Bodden Town FC FC International (1996-12-03)

### 1997/98

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final)
- o empate ia aos pênaltis, com um ponto a mais para quem ganhava (a tabela dá "2/0" nos empates: aqui a soma)

### 1998/99

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (faltam 4 jogos e há placares que não fecham com a tabela final)
- o empate ia aos pênaltis, com um ponto a mais para quem ganhava
- empate sem placar conhecido — Bodden Town FC Sunset FC (1998-11-04): Bodden Town on pen
- empate sem placar conhecido — FC International Scholars International (s/d): FC International on pen
- empate sem placar conhecido — Soweto United Naya Sporting (1998-12-16): Soweto on pen
- vitória do mandante sem placar conhecido — Scholars International Sunset FC (s/d)
- vitória do visitante sem placar conhecido — Soweto United Bodden Town FC (s/d)
- empate sem placar conhecido — Soweto United Scholars International (s/d): Soweto on pen
- vitória do mandante sem placar conhecido — George Town SC Naya Sporting (s/d)
- vitória do visitante sem placar conhecido — Soweto United Sunset FC (s/d)
- vitória do visitante sem placar conhecido — FC International Bodden Town FC (s/d)
- vitória do visitante sem placar conhecido — Naya Sporting George Town SC (1999-01-23)
- vitória do visitante sem placar conhecido — Soweto United Sunset FC (1999-01-24)

### 1999/00

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final da fase regular)
- o quadrangular final ("Playoff Stage") tem só o último jogo (Western Union 0-0 Scholars, Western Union nos pênaltis); o empate ia aos pênaltis, com um ponto a mais para quem ganhava

### 2000/01

- a página tem só a tabela final e um jogo (Scholars 4-2 Bodden Town)

### 2001/02

- o East End FC desistiu depois de 15 jogos e todos os jogos dele foram anulados: ficam nos jogos, sem valer, e fora da classificação (a campanha dele fica fora da conferência)
- nas semifinais os pontos foram dados ao Future (o Scholars usou jogador irregular) e o Scholars não foi ao desempate ("Semifinal Playoff", dado ao Future); George Town SC campeão na final
- tabela cayman02:24 fora da conferência: campanha do East End FC até desistir ("record"): os jogos dele foram anulados
- tabela cayman02:276 fora da conferência: campanha do East End FC até desistir ("record"): os jogos dele foram anulados
- anulado — East End United 1-1 FC International (s/d): annulled; data entre 08/09/2001 e 09/09/2001 (a página dá só o intervalo)
- anulado — Naya Sporting 10-1 East End United (s/d): annulled; data entre 15/09/2001 e 16/09/2001 (a página dá só o intervalo)
- anulado — East End United 0-4 Scholars International (s/d): annulled; data entre 22/09/2001 e 23/09/2001 (a página dá só o intervalo)
- anulado — East End United 1-6 Latinos FC (s/d): annulled; data entre 29/09/2001 e 30/09/2001 (a página dá só o intervalo)
- anulado — East End United 1-10 Bodden Town FC (s/d): annulled; data entre 06/10/2001 e 07/10/2001 (a página dá só o intervalo)
- anulado — North Side SC 4-2 East End United (s/d): annulled; data entre 13/10/2001 e 14/10/2001 (a página dá só o intervalo)
- anulado — East End United 1-4 Academy SC (s/d): annulled
- anulado — East End United 0-4 Western Union FC (s/d): annulled; data entre 10/11/2001 e 11/11/2001 (a página dá só o intervalo)
- anulado — East End United 3-6 Future SC (s/d): annulled; novembro de 2001 (a página dá só o mês)
- anulado — Bodden Town FC 6-3 East End United (s/d): annulled; data entre 08/12/2001 e 09/12/2001 (a página dá só o intervalo)
- anulado — East End United 0-4 Roma United (s/d): annulled
- anulado — East End United 0-18 George Town SC (s/d): annulled
- anulado — East End United 0-10 North Side SC (s/d): annulled
- anulado — East End United 1-5 Sunset FC (2002-01-26): annulled
- anulado — FC International 4-0 East End United (s/d): annulled; data entre 09/02/2002 e 10/02/2002 (a página dá só o intervalo)
- decidido fora de campo — Scholars International Future SC (2002-04-13): awarded 0-2, originally 2-1 but
- decidido fora de campo — Future SC Scholars International (2002-04-17): awarded 2-0, Scholars dns

### 2002/03

- a página não tem a tabela final: só a 23ª semana, as tabelas das zonas em 24/03 e o mata-mata; a classificação vai pela fase alcançada e, dentro dela, pelas tabelas das zonas

### 2003/04

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (as tabelas finais das zonas); a classificação vai pela fase alcançada (semifinais e final)

### 2004/05

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (as tabelas das zonas; temporada adiada pelo furacão Ivan); a classificação vai pela fase alcançada; Western Union campeão nos pênaltis

### 2005/06

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (as tabelas finais das zonas); a classificação vai pela fase alcançada
- os três jogos de 05/02 listados depois da final ficam de fora: a página diz que não são da liga
- Western Union jogou como Money Express
- corrigido — Future SC x North Side SC (2006-02-05): jogo depois da final que a página diz não ser da liga
- corrigido — Bodden Town FC x Sunset FC (2006-02-05): jogo depois da final que a página diz não ser da liga
- corrigido — Scholars International x Roma United (2006-02-05): jogo depois da final que a página diz não ser da liga
- vitória do visitante sem placar conhecido — Roma United Scholars International (2006-05-14)

### 2006/07

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (as tabelas das zonas em 03/04); a classificação vai pela fase alcançada
- o WD United (ex-Money Express, ex-Western Union) foi expulso em 16/03 e todos os jogos dele foram anulados: fica fora da classificação; as tabelas de 26/02 (ainda com ele) ficam de fora
- Scholars campeão na final, 2-2 e 6-5 nos pênaltis
- corrigido — Bodden Town FC x Western Union FC (None): o WD United foi expulso em 16/03 e todos os jogos dele foram anulados ("w/o ... [annulled]")
- corrigido — FC International x Western Union FC (2006-12-09): o WD United foi expulso em 16/03 e todos os jogos dele foram anulados ("all their results were annulled"); a página não marca este
- tabela cayman07:153 fora da conferência: tabela da zona leste em 26/02, do meio da temporada (vale a de 03/04)
- tabela cayman07:163 fora da conferência: tabela da zona oeste em 26/02, do meio da temporada e ainda com o WD United, expulso em 16/03 (vale a de 03/04)
- anulado — Bodden Town FC Western Union FC (s/d): annulled
- anulado — Scholars International 1-1 Western Union FC (2006-10-08): annulled
- anulado — Future SC 2-2 Western Union FC (2006-10-28): annulled
- anulado — George Town SC 1-1 Western Union FC (s/d): annulled
- anulado — North Side SC 1-1 Western Union FC (s/d): annulled
- anulado — Western Union FC 4-2 Academy SC (s/d): annulled; data entre 18/11/2006 e 19/11/2006 (a página dá só o intervalo)
- anulado — Latinos FC 2-0 Western Union FC (s/d): annulled; data entre 25/11/2006 e 26/11/2006 (a página dá só o intervalo)
- anulado — Tigers FC 3-3 Western Union FC (2006-12-02): annulled
- anulado — FC International 1-6 Western Union FC (2006-12-09)
- anulado — Elite SC 0-2 Western Union FC (2007-01-21): annulled
- anulado — Western Union FC 3-5 East End United (2007-02-25): annulled
- não jogado — Western Union FC Sunset FC (2007-03-10): WD United dns
- não jogado — FC International Western Union FC (2007-03-31)

### 2007/08

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela de 23/05, a de 08/05 completada pela página com os jogos seguintes)
- não jogado — Scholars International Cayman Athletic SC (2007-11-04)
- vitória do mandante sem placar conhecido — East End United Roma United (2007-11-04)
- não jogado — Academy SC Cayman Athletic SC (2007-11-07)
- vitória do mandante sem placar conhecido — Scholars International Tigers FC (2007-11-25)
- vitória do mandante sem placar conhecido — Scholars International Roma United (2007-11-28)
- anulado — Roma United 1-0 Future SC (2007-12-01): apparently annulled and replayed Feb 17
- empate sem placar conhecido — Roma United Latinos FC (2007-12-05): inferred
- empate sem placar conhecido — Tigers FC Latinos FC (2008-01-09): inferred
- empate sem placar conhecido — East End United Tigers FC (2008-01-12): inferred
- vitória do visitante sem placar conhecido — Bodden Town FC Latinos FC (2008-02-20)
- vitória do mandante sem placar conhecido — Roma United Academy SC (2008-02-20)
- vitória do mandante sem placar conhecido — Future SC Tigers FC (2008-03-08)
- vitória do visitante sem placar conhecido — Future SC George Town SC (2008-04-02)
- vitória do mandante sem placar conhecido — Scholars International Bodden Town FC (2008-04-02)
- vitória do visitante sem placar conhecido — Sunset FC Roma United (2008-04-22)
- empate sem placar conhecido — East End United Bodden Town FC (2008-04-22)
- vitória do mandante sem placar conhecido — Latinos FC Tigers FC (2008-04-23)
- vitória do visitante sem placar conhecido — Elite SC Future SC (2008-04-26)
- empate sem placar conhecido — Bodden Town FC Roma United (2008-04-27)
- vitória do mandante sem placar conhecido — Latinos FC East End United (2008-04-27)
- vitória do mandante sem placar conhecido — Scholars International Future SC (2008-04-29)
- vitória do mandante sem placar conhecido — George Town SC Tigers FC (2008-04-29)
- vitória do visitante sem placar conhecido — East End United Sunset FC (2008-04-30)
- vitória do visitante sem placar conhecido — Roma United Elite SC (2008-04-30)
- vitória do visitante sem placar conhecido — East End United Scholars International (2008-05-04)
- vitória do visitante sem placar conhecido — Latinos FC Sunset FC (2008-05-04)
- vitória do mandante sem placar conhecido — Tigers FC East End United (2008-05-07)
- empate sem placar conhecido — Roma United George Town SC (2008-05-07)

### 2008/09

- sem ocorrências

### 2009/10

- Elite x Roma foi abandonado (briga) e jogado de novo (1-0): fica o 2º jogo
- decidido fora de campo — Tigers FC Scholars International (2009-11-08): awarded 0-3; originally 2-2
- abandonado/suspenso, sem valer — Elite SC Roma United (2009-12-20): abandoned in 82' due to fracas between players of both teams
- decidido fora de campo — Tigers FC Bodden Town FC (2010-01-17): awarded 0-3; originally 4-0;
- decidido fora de campo — Scholars International Tigers FC (2010-01-31): awarded 3-0; originally 2-1;

### 2010/11

- decidido fora de campo — Tigers FC Scholars International (2010-10-10): awarded 0-3; originally 3-0

### 2011/12

- a página tem só a tabela final (nenhum jogo da 1ª divisão): os 84 jogos vêm do ogol (CAY1-007, regra da D-78/D-139) e a tabela da RSSSF é a classificação; ela diverge dos jogos nos gols de três clubes (abaixo)
- a classificação é a tabela final da página (cayman2012), que não tem os jogos; os 84 jogos (8 clubes, 3 turnos, de 18/09/2011 a 09/05/2012) vêm do ogol, com a data do ogol (nas outras temporadas ele dá o mesmo dia da RSSSF ou o seguinte) (regra da D-78/D-139); a soma deles dá a tabela em vitórias, empates, derrotas e pontos nos 8 clubes e nos gols em 5: Elite SC (49-16 na tabela, 52-19 nos jogos), Bodden Town FC (56-28 x 55-29) e Future SC (14-50 x 18-52) diferem; fica a tabela da RSSSF
- tabela publicada x jogos — cayman2012:22: Elite SC tabela [21, 13, 7, 1, 49, 16] jogos [21, 13, 7, 1, 52, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — cayman2012:22: Bodden Town FC tabela [21, 13, 3, 5, 56, 28] jogos [21, 13, 3, 5, 55, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)
- tabela publicada x jogos — cayman2012:22: Future SC tabela [21, 1, 5, 15, 14, 50] jogos [21, 1, 5, 15, 18, 52] — mesmo número de jogos; placar diferente em algum jogo do clube (a página não diz qual)

### 2012/13

- sem ocorrências

### 2013/14

- sem ocorrências

### 2014/15

- decidido fora de campo — Bodden Town FC Sunset FC (2015-02-28): awarded 0-3, Bodden Town fielded ineligible player
- decidido fora de campo — Bodden Town FC Cayman Brac FC (2015-05-02): awarded 3-0, Cayman Brac forfeited

### 2015/16

- Scholars x Sunset foi abandonado (chuva) e jogado de novo (4-0): fica o 2º jogo
- abandonado/suspenso, sem valer — Scholars International Sunset FC (2015-11-15): abandoned due to torrential rain
- decidido fora de campo — Academy SC Bodden Town FC (2016-04-17): awarded 3-0; Bodden Town players attacked referee

### 2016/17

- decidido fora de campo — Elite SC Cayman Athletic SC (2017-01-15): awarded 3-0; abandoned at 2-0 in 35' after technical director

### 2017/18

- a 1ª e a 2ª divisão juntas num turno único de 14 clubes (13 jogos cada)
- decidido fora de campo — Roma United Bodden Town FC (2018-04-08): awarded 3-0, Bodden Town forfeited

### 2018/19

- Tigers x North Side (04/11/2018) foi abandonado depois de uma briga (10 expulsos) e a derrota por 0-3 foi dada aos dois ("awarded a 0-3 loss against both"): o jogo fica sem vencedor e a tabela da página, que conta a derrota para os dois, é a classificação (por isso a tabela diverge em um jogo para os dois clubes)
- tabela publicada x jogos — cayman2019:24: North Side SC tabela [13, 2, 1, 10, 16, 45] jogos [12, 2, 1, 9, 16, 42] — a diferença vem de Tigers FC x North Side SC (2018-11-04), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- tabela publicada x jogos — cayman2019:24: Tigers FC tabela [13, 1, 1, 11, 9, 66] jogos [12, 1, 1, 10, 9, 63] — a diferença vem de Tigers FC x North Side SC (2018-11-04), decidido fora de campo ou abandonado: a tabela conta esse jogo de outro jeito (gols do campo, sem gols ou sem o jogo)
- corrigido — Tigers FC x North Side SC (2018-11-04): derrota por 0-3 dada aos dois clubes ("awarded a 0-3 loss against both"; a briga com 10 expulsões): sem vencedor; a tabela conta a derrota para os dois
- decidido fora de campo — Tigers FC North Side SC (2018-11-04): awarded a 0-3 loss against both; match abandoned after
- decidido fora de campo — Scholars International North Side SC (2018-11-11): awarded 3-0, North Side forfeited
- decidido fora de campo — Alliance FC Bodden Town FC (2019-02-16): awarded 0-3, Alliance forfeited
- decidido fora de campo — Scholars International Tigers FC (2019-02-16): awarded 3-0, Tigers forfeited
- decidido fora de campo — Future SC East End United (2019-03-16): awarded 3-0, East End forfeited
- decidido fora de campo — Latinos FC Bodden Town FC (2019-03-17): awarded 0-3, Latinos forfeited

### 2019/20

- parou em março pela covid-19 e terminou em agosto de 2020 (a 11ª rodada)
- decidido fora de campo — Future SC Alliance FC (2020-08-15): awarded 3-0, Alliance forfeited

### 2020/21

- decidido fora de campo — Bodden Town FC East End United (2021-02-14): awarded 3-0, East End forfeited

### 2022

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final)
- "2022" no lugar da 2021/22, como na lista (temporada de janeiro a maio)
- não jogado — Latinos FC Bodden Town FC (2022-01-16): Latinos dns
- não jogado — Alliance FC Scholars International (2022-01-16): Alliance dns
- não jogado — George Town SC Future SC (2022-01-16): George Town dns
- não jogado — Academy SC Alliance FC (s/d): Alliance dns; data entre 22/01/2022 e 23/01/2022 (a página dá só o intervalo)
- não jogado — Sunset FC Latinos FC (s/d): Latinos dns; data entre 22/01/2022 e 23/01/2022 (a página dá só o intervalo)

### 2022/23

- fonte de jornal (Caymanian Weekly e Cayman Compass): a página tem parte dos jogos (alguns sem placar, " - ") e tabelas de outros momentos; a classificação é a tabela mais completa da página (a tabela final)
- vitória do visitante sem placar conhecido — Roma United Scholars International (2023-02-05)
- vitória do mandante sem placar conhecido — Scholars International Academy SC (2023-02-12)

### 2023/24

- Elite x Academy foi abandonado no intervalo (tiroteio) e jogado de novo (2-1): fica o 2º jogo
- abandonado/suspenso, sem valer — Elite SC Academy SC (2024-02-25): abandoned at half-time after shooting incident

### 2024/25

- a página tem só a tabela final (nenhum jogo); o Alliance desistiu no meio da temporada e o Cayman Brac e o Roma United, da 2ª divisão, foram chamados para a 1ª

### 2025/26

- campeão o Elite SC, um ponto à frente do Academy
- decidido fora de campo — Scholars International Bodden Town FC (2025-10-04): awarded 0-3, Scholars forfeited
- decidido fora de campo — Academy SC Future SC (2025-12-14): awarded 3-0
- decidido fora de campo — Academy SC Cayman Brac FC (2026-03-15): awarded 3-0
- decidido fora de campo — Academy SC Latinos FC (2026-04-19): awarded 3-0
- decidido fora de campo — Cayman Athletic SC Cayman Brac FC (2026-05-17): awarded 3-0

