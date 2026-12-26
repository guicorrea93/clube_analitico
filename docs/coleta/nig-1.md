# Campeonato Nigerino (1ª divisão) — coleta de dados

Gerado por `python coleta/nig-1/importar.py`. Pacote em `data/coleta/nig-1/pacote/`.

**Edições:** 56, de 1966 a 2025/26, como a lista de campeões da RSSSF (`nigerchamp.html`, "Championships (55; since independence)"): 55 com campeão e 2019/20 sem campeão ("abandoned and annulled on May 5; no champions declared"). Temporadas como a lista: ano civil de 1966 a 1996, 1997/98, ano civil de 1999 a 2004, 2004/05 a 2006/07 em duas metades, ano civil em 2008, 2009 e 2010, duas metades de 2010/11 em diante (as sobreposições "2004" e "2004/05", "2010" e "2010/11" são reais). Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12.

**Decisões do Guilherme (23/12, opção A em todas):** a era colonial (1952/53 a 1955/56) fica de fora; 2019/20 entra sem campeão, com os jogos e a tabela da interrupção; o Secteur 6 e o Secteur 7 são o Olympic FC e o Sahel SC, com o nome da época; o AS-FNIS é o AS GNN (troca de nome em 2010); o rótulo de 1988 é "1988" (a página diz "1987/88"); os anos com dados parciais entram com o que a página tem.

**Fora do pacote:** a era colonial, 1960 a 1965 (nada conhecido), 1972, 1979 e 1995 ("no competition"), 2002 (cancelado por falta de dinheiro), 2026/27 (em andamento), a Coupe Nationale, a Super Coupe, as copas da liga de Niamey de 2001, a 2ª divisão, as ligas regionais e a repescagem com a 2ª divisão.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1988 a 1999 só a tabela, a ordem dos primeiros ou a final; jogos de 2001 em diante, incompletos até 2012/13); ogol (Campeonato do Níger: os jogos de 2016/17 a 2022/23, menos 2019/20, para conferir data e placar); Wikipédia (a lista de campeões do artigo en, 2ª fonte do campeão, e o palmarès do fr; as tabelas dos artigos de temporada de 2015/16 a 2018/19, 3ª fonte); a FENIFOOT (2ª fonte de 2025/26, a tabela e os jogos) e a RFI (2ª fonte do topo de 2010/11 e o intervalo da 30ª rodada), da pesquisa de pendências de fonte de 25/12/2026.

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas da lista de títulos (o nome da época vai no `nomes_fonte` como `epoca:`); Olympic FC = Secteur 6, Sahel SC = Secteur 7 e AS GNN = AS FNIS confirmados na pesquisa de 25/12/2026 (a RFI também dá AS GNN = AS FNIS). Regras em `coleta/nig-1/clubes_nig.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3-2-1 (vitória, empate, derrota) em 1991, 1992, 2001 e na 1ª fase de 2003, como as páginas dizem). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympic FC | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympic FC | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympic FC | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympic FC | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympic FC | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS FAN | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sahel SC | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sahel SC | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS FAN | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympic FC | sem jogos (só o campeão) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympic FC | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympic FC | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Niamey | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Niamey | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Niamey | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Jangorzo FC | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Espoir FC | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Zumunta AC | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sahel SC | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sahel SC | sem jogos (só o campeão) |
| 1988 | 1 | 4 (4) | 9 | 0 | 0 / 0 | Zumunta AC | jogos incompletos (só a 11ª rodada) |
| 1989 | 4 | 0 (0) | 0 | 0 | 0 / 0 | Olympic FC | sem jogos (só a classificação incompleta) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sahel SC | sem jogos (só o campeão) |
| 1991 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Sahel SC | sem jogos (só a classificação incompleta) |
| 1992 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Sahel SC | sem jogos (só a classificação incompleta) |
| 1993 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Zumunta AC | sem jogos (só a tabela final) |
| 1994 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Sahel SC | sem jogos (só a classificação incompleta) |
| 1996 | 2 | 1 (1) | 5 | 0 | 0 / 0 | Sahel SC | jogos incompletos (só a final) |
| 1997/98 | 4 | 2 (2) | 10 | 0 | 0 / 0 | Olympic FC | jogos incompletos (só a rodada final do playoff) |
| 1999 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Olympic FC | sem jogos (só a classificação incompleta) |
| 2000 | 1 | 0 (0) | 0 | 0 | 0 / 0 | JS Ténéré | sem jogos (só o campeão) |
| 2001 | 12 | 55 (55) | 112 | 0 | 0 / 0 | JS Ténéré | jogos incompletos (só os resultados que a página traz) |
| 2003 | 20 | 195 (195) | 496 | 0 | 3 / 0 | Sahel SC | 2 grupos + fase final |
| 2004 | 16 | 130 (130) | 275 | 0 | 4 / 0 | Sahel SC | 2 grupos + jogos de classificação + fase final + mata-mata |
| 2004/05 | 14 | 84 (84) | 221 | 0 | 2 / 0 | AS GNN | 2 grupos |
| 2005/06 | 6 | 15 (15) | 42 | 0 | 1 / 0 | AS GNN | jogos incompletos (só a fase final) |
| 2006/07 | 12 | 29 (29) | 64 | 0 | 0 / 0 | Sahel SC | jogos incompletos (só os resultados que a página traz) |
| 2008 | 20 | 114 (114) | 239 | 0 | 6 / 0 | AS Police de Niamey | 4 grupos + grupos do título e do rebaixamento |
| 2009 | 20 | 122 (122) | 295 | 0 | 5 / 0 | Sahel SC | jogos incompletos (faltam cinco rodadas da fase final) |
| 2010 | 20 | 30 (30) | 73 | 0 | 1 / 0 | AS FAN | jogos incompletos (só os resultados que a página traz) |
| 2010/11 | 16 | 192 (192) | 416 | 0 | 0 / 0 | AS GNN | jogos incompletos (faltam as rodadas 21 a 26) |
| 2011/12 | 14 | 177 (177) | 320 | 0 | 1 / 0 | Olympic FC | pontos corridos |
| 2012/13 | 14 | 71 (71) | 151 | 0 | 0 / 0 | AS Douanes de Niamey | jogos incompletos (só os resultados que a página traz) |
| 2013/14 | 14 | 182 (182) | 375 | 0 | 1 / 0 | AS GNN | pontos corridos |
| 2014/15 | 14 | 182 (182) | 395 | 0 | 1 / 0 | AS Douanes de Niamey | pontos corridos |
| 2015/16 | 14 | 182 (182) | 425 | 0 | 1 / 0 | AS FAN | pontos corridos |
| 2016/17 | 14 | 182 (182) | 396 | 0 | 1 / 0 | AS FAN | pontos corridos |
| 2017/18 | 16 | 240 (240) | 537 | 0 | 1 / 0 | AS SONIDEP | pontos corridos |
| 2018/19 | 14 | 182 (182) | 384 | 0 | 1 / 0 | AS SONIDEP | pontos corridos |
| 2019/20 | 14 | 138 (138) | 287 | 0 | 1 / 0 | — | temporada não terminada |
| 2020/21 | 14 | 182 (182) | 382 | 0 | 1 / 0 | US Gendarmerie Nationale | pontos corridos |
| 2021/22 | 14 | 182 (182) | 363 | 0 | 1 / 0 | ASN Nigelec | pontos corridos |
| 2022/23 | 14 | 182 (182) | 319 | 0 | 1 / 0 | AS GNN | pontos corridos |
| 2023/24 | 17 | 273 (273) | 541 | 0 | 1 / 0 | AS GNN | pontos corridos |
| 2024/25 | 16 | 240 (240) | 488 | 0 | 1 / 0 | AS FAN | pontos corridos |
| 2025/26 | 16 | 240 (240) | 532 | 0 | 1 / 0 | ASN Nigelec | pontos corridos |

## Conferência e correções, edição a edição

### 1966

- a RSSSF só traz o campeão (não há página da temporada)

### 1967

- a RSSSF só traz o campeão (não há página da temporada)

### 1968

- a RSSSF só traz o campeão (não há página da temporada)

### 1969

- a RSSSF só traz o campeão (não há página da temporada)

### 1970

- a RSSSF só traz o campeão (não há página da temporada)

### 1971

- a RSSSF só traz o campeão (não há página da temporada)

### 1973

- a RSSSF só traz o campeão (não há página da temporada)

### 1974

- a RSSSF só traz o campeão (não há página da temporada)

### 1975

- a RSSSF só traz o campeão (não há página da temporada)

### 1976

- a RSSSF só traz o campeão (não há página da temporada)

### 1977

- a RSSSF só traz o campeão (não há página da temporada)

### 1978

- a RSSSF só traz o campeão (não há página da temporada)

### 1980

- a RSSSF só traz o campeão (não há página da temporada)

### 1981

- a RSSSF só traz o campeão (não há página da temporada)

### 1982

- a RSSSF só traz o campeão (não há página da temporada)

### 1983

- a RSSSF só traz o campeão (não há página da temporada)

### 1984

- a RSSSF só traz o campeão (não há página da temporada)

### 1985

- a RSSSF só traz o campeão (não há página da temporada)

### 1986

- a RSSSF só traz o campeão (não há página da temporada)

### 1987

- a RSSSF só traz o campeão (não há página da temporada)

### 1988

- jogos incompletos (só a 11ª rodada)
- a página só traz a tabela depois da 10ª rodada (só jogos e pontos: Abzin 16, Zumunta e Espoir 15, Nassara e Olympic 14, Sahel 12, Rahama 11, Fadelco 9, Akokana 8, Liberté 7, Niya e Lada 6, Ader 5, Yadio 2) e os jogos da 11ª rodada; o jogo Rahama x Niya fica de fora (o placar da página, "2-ß", não se lê); campeão: Zumunta (a lista e a página)

### 1989

- a página só traz a tabela do playoff final (4 clubes, só jogos e pontos) e a nota "one point too many; possibly one club received a bonus point for its performance in the regular season"

### 1990

- a RSSSF só traz o campeão (não há página da temporada)

### 1991

- a página só traz a tabela final; ela mesma põe em dúvida três pontuações (Sahel "47 (46?)", Zumunta "44 (45?)", Espoir "30 (31?)"; as contas 3-2-1 dão os números entre parênteses); o Alkali Nassara foi desclassificado ("disqualified", sem números)

### 1992

- a página só traz a tabela final com os jogos e os pontos

### 1993

- 2 pontos por vitória no playoff: confirmado (pesquisa de 25/12/2026; a tabela do playoff só fecha assim: Zumunta 9 vitórias e 18 pontos, Olympic 8 e 16, Sahel 7 e 14).
- a página só traz a tabela do playoff final (6 clubes) e os participantes da 1ª fase, sem jogos nem números (Jangorzo, Liberté, Dan Baskoré, Espoir, Akokana e Baguezam ficaram nos grupos); no playoff, o Ader perdeu um jogo e o Aigle dois por W.O. ("counted as (goalless) wins for their opponents")

### 1994

- a página só traz os três primeiros da fase final (Sahel, Olympic e Zumunta), sem números

### 1996

- A página traz um autor só do jogo ("3-2 89' Douramane Yacouba"): o gol da vitória; os outros não.
- jogos incompletos (só a final)
- a página só traz a final (Sahel SC 3-2 JS Ténéré)

### 1997/98

- jogos incompletos (só a rodada final do playoff)
- a página só traz os dois jogos da rodada final do playoff (29/09, em Niamey) e a ordem dos quatro primeiros (Olympique, JS Ténéré, Sahel e ASFAN), sem números

### 1999

- a página só traz a tabela da Super Division (6 clubes) com os pontos

### 2000

- a página só traz o campeão e a descrição das fases (1ª fase em dois grupos até 24/07; a Super Division de seis clubes em turno único a partir de 15/09: Olympic, Sahel, Urana, JS Ténéré, AS FAN e US Gendarmerie), sem jogos nem tabelas; rebaixados: Zumunta e Aigle d'Agadez

### 2001

- jogos incompletos (só os resultados que a página traz)
- os cinco clubes da liga de Niamey (Olympique, Sahel, AS FAN, AS FNIS e Liberté) boicotaram o campeonato em protesto contra o rebaixamento do Zumunta; só o Liberté voltou, e a 1ª fase ficou com 12 clubes; a US Gendarmerie abandonou em 07/05 (W.O. nos jogos seguintes); as tabelas dos grupos só têm jogos e pontos ("group B is 5 points short, due to forfaits Gendarmerie"); a Super League (Zinder, 18 a 28/08) é a fase final
- W.O./pontos para o mandante — JS Ténéré Espoir FC (s/d): bt
- W.O./pontos para o mandante — Liberté FC US Gendarmerie Nationale (s/d): forfait Gendarmerie
- W.O./pontos para o mandante — Dan Baskoré AS CBK (s/d): bt
- W.O./pontos para o visitante — US Gendarmerie Nationale Alkali Nassara (2001-06-03): forfait Gendarmerie
- W.O./pontos para o mandante — Dan Baskoré US Gendarmerie Nationale (2001-06-10): forfait Gendarmerie
- W.O./pontos para o mandante — Urana FC US Gendarmerie Nationale (2001-06-17): forfait Gendarmerie
- W.O./pontos para o mandante — Alkali Nassara Urana FC (2001-08-22): bt; by 1 goal
- W.O./pontos para o mandante — Jangorzo FC Akokana FC (2001-08-22): bt
- W.O./pontos para o mandante — JS Ténéré Dan Baskoré (2001-08-22): bt; by 1 goal

### 2003

- Os gols de três jogos dados fora de campo (USGN x JST, "originally 1-1"; Jangorzo x Olympic, "originally 2-2"; Jangorzo x Nassara, "originally 3-1") ficam de fora, como nas tabelas ("w/o goals of various matches"): a vitória entra sem placar.
- 1ª fase em dois grupos de dez (os três primeiros de cada para a fase final, a "Super Division", em Niamey; os dois últimos rebaixados; os 8ºs para uma repescagem que a página não traz); as tabelas não contam os gols de alguns jogos ("w/o goals of various matches"); 3-2-1 na 1ª fase e 3-1-0 na fase final; vários clubes perderam 1 ponto por W.O. ou jogador irregular (o [-1] das tabelas)
- corrigido — Sahel SC x Entente FC (2003-05-18): vitória dada ao Entente ("awarded to Entente for fraud with player license by Sahel"; abandonado com 8-0 para o Sahel quando o Entente saiu de campo); a tabela conta a vitória do Entente, sem gols
- corrigido — Olympic FC x AS CBK (2003-06-07): abandonado com 2-0 quando o AS CBK saiu de campo; o placar valeu (a tabela conta a vitória do Olympic e os 2 gols contra o AS CBK)
- W.O./pontos para o mandante — US Gendarmerie Nationale Urana FC (2003-02-15): Urana dns; Urana 1 point deducted; data entre 15/02/2003 e 16/02/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — US Gendarmerie Nationale JS Ténéré (2003-02-22): awarded to USGN; originally 1-1; JST 1 point deducted; data entre 22/02/2003 e 23/02/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Jangorzo FC Olympic FC (2003-02-22): awarded to Jangorzo; originally 2-2; Olympic 1 point deducted; data entre 22/02/2003 e 23/02/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — Alkali Nassara National Dendi (2003-02-26): bt
- W.O./pontos para o mandante — Jangorzo FC Alkali Nassara (2003-03-01): awarded to Jangorzo; originally 3-1; data entre 01/03/2003 e 02/03/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — National Dendi Aigle d'Agadez (2003-03-01): bt Nassara 1 point deducted]; data entre 01/03/2003 e 02/03/2003 (a página dá só o intervalo)
- decidido fora de campo — Liberté FC Dan Gourmou FC (2003-03-16): awarded 0-1; originally 4-2, Liberté fielded ineligible player and have 1 point deducted
- W.O./pontos para o visitante — Gourama FC Akokana FC (2003-03-30): awarded; Gourama dns and 1 point deducted
- W.O./pontos para o visitante — Sahel SC Entente FC (2003-05-18): abandoned at 8-0 when Entente withdrew; awarded to Entente by Sahel
- decidido fora de campo — AS FAN 7-0 Gourama FC (2003-06-01): abandoned at 7-0 when Gourama withdrew; result stood, Gourama 1 point deducted
- W.O./pontos para o mandante — Olympic FC National Dendi (s/d): bt
- W.O./pontos para o visitante — AS CBK JS Ténéré (2003-06-15): AS CBK dns; AS CBK 1 point deducted
- W.O./pontos para o mandante — AS GNN Gourama FC (2003-06-17): Gourama dns; Gourama 1 point deducted; data entre 17/06/2003 e 18/06/2003 (a página dá só o intervalo)
- W.O./pontos para o visitante — Gourama FC Dan Baskoré (2003-08-17): Gourama dns; Gourama 1 point deducted
- W.O./pontos para o mandante — Aigle d'Agadez AS CBK (2003-08-16): AS CBK dns; AS CBK 1 point deducted
- W.O./pontos para o mandante — Akokana FC Zumunta AC (2003-09-03): Zumunta forfait
- W.O./pontos para o visitante — Zumunta AC JS Ténéré (2003-09-06): Zumunta forfait

### 2004

- 1ª fase em dois grupos de oito; no grupo A, o Olympic, a JS Ténéré e o Entente foram desclassificados ("forfeiting more than three times"; os jogos deles foram anulados) e o Alkali Nassara ficou em último no grupo B pelo regulamento (art. 66); a Super Division em dois grupos de cinco, semifinais, 3º lugar (Urana 1-0 Akokana) e final (Sahel SC 4-0 AS-FNIS)
- jogos do Olympic FC anulados: desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- jogos do JS Ténéré anulados: desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- jogos do Entente FC anulados: desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Olympic FC 10-0 Entente FC (2004-12-27): annulled; data entre 27/12/2004 e 28/12/2004 (a página dá só o intervalo); desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — JS Ténéré 1-1 AS FAN (2004-12-27): annulled; data entre 27/12/2004 e 28/12/2004 (a página dá só o intervalo); desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- decidido fora de campo — AS GNN AS Douanes de Niamey (2004-12-27): awarded 3-0; Douanes forfait; data entre 27/12/2004 e 28/12/2004 (a página dá só o intervalo)
- decidido fora de campo — AS Police de Niamey Sahel SC (2004-12-27): awarded 0-3; originally 0-0, Police fielded ineligible player; data entre 27/12/2004 e 28/12/2004 (a página dá só o intervalo)
- anulado — Entente FC 0-8 JS Ténéré (2004-01-04): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Akokana FC 2-2 Olympic FC (2004-01-04): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — JS Ténéré 3-0 AS Douanes de Niamey (2004-01-11): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Espoir FC 3-0 Entente FC (2004-01-11): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Olympic FC 0-0 AS FAN (2004-01-11): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — AS Douanes de Niamey 0-2 Olympic FC (2004-01-18): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Entente FC 0-4 AS GNN (2004-01-18): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Akokana FC 2-2 JS Ténéré (2004-01-18): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Espoir FC 0-0 JS Ténéré (2004-01-24): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Entente FC 0-4 AS FAN (2004-01-24): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Olympic FC AS GNN (2004-01-24): annulled; 0-3 awarded; police and ambulance dns; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — AS Douanes de Niamey 1-0 Entente FC (2004-02-07): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — JS Ténéré 1-1 Olympic FC (2004-02-08): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- decidido fora de campo — Dan Gourmou FC AS Police de Niamey (2004-02-07): awarded 0-3; originally 1-1, Dan Gourmou fielded ineligible player
- anulado — JS Ténéré 0-2 AS GNN (2004-02-14): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Olympic FC 0-0 Espoir FC (2004-02-15): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Akokana FC 2-0 Entente FC (2004-02-15): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- decidido fora de campo — AS Douanes de Niamey AS FAN (2004-02-29): awarded 3-0; originally 1-2, ASFAN fielded [annulled; Olympic forfait
- anulado — AS GNN 1-0 JS Ténéré (2004-02-29): annulled]                ineligible player; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Entente FC 1-1 Akokana FC (2004-02-29): annulled; temporarily award of 3-0 revoked; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Entente FC 1-1 AS Douanes de Niamey (2004-03-07): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — JS Ténéré Espoir FC (2004-03-14): annulled; 0-3 awarded; originally 2-1, JST; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — AS FAN 1-0 Entente FC (2004-03-14): annulled]        fielded ineligible player; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — AS GNN 0-1 Olympic FC (2004-03-14): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Olympic FC 1-1 AS Douanes de Niamey (2004-03-28): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — AS GNN Entente FC (2004-03-28): annulled; 3-0 awarded; Entente forfait; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — JS Ténéré 0-0 Akokana FC (2004-03-28): annulled; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — Entente FC Espoir FC (2004-04-04): annulled; 0-3 awarded; Entente dns; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — AS FAN Olympic FC (2004-04-04): annulled; 3-0 awarded; Olympic dns; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- anulado — JS Ténéré Entente FC (2004-04-11): annulled; both teams forfait and each lose 0-3; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele; desclassificado na 1ª fase por W.O. em mais de três jogos; a tabela do grupo A não conta os jogos dele
- decidido fora de campo — AS Police de Niamey Alkali Nassara (2004-04-11): awarded 3-0; Nassara dns
- decidido fora de campo — Jangorzo FC Sahel SC (s/d): awarded 0-3; Jangorzo dns
- decidido fora de campo — Zumunta AC Jangorzo FC (2004-05-09): awarded 3-0; Jangorzo dns
- decidido fora de campo — Alkali Nassara Dan Gourmou FC (2004-05-09): awarded 0-3; Nassara forfait
- decidido fora de campo — Urana FC Akokana FC (2004-05-24): awarded 0-3; originally 2-2, Urana fielded ineligible player

### 2004/05

- a fase final ("Superdivision", os três primeiros de cada grupo) não tem jogos nem tabela na página: só o campeão (AS-FNIS); a classificação dos outros clubes é a da 1ª fase
- decidido fora de campo — Zumunta AC Urana FC (2005-03-20): awarded 0-3; Zumunta forfait

### 2005/06

- jogos incompletos (só a fase final)
- a 1ª fase (dois grupos de sete) não tem jogos nem tabelas na página; ela diz que a JS Ténéré, que ganhou em campo, perdeu fora de campo os jogos com AS Police, Espoir, Jangorzo e Zumunta e caiu com o Alkali Nassara (os dois protestaram); a repescagem com a 2ª divisão (Entente x AS Madaoua, 06/09) fica de fora; a classificação é a da fase final (6 clubes)

### 2006/07

- Classificação com as posições da página (a tabela depois da 28ª rodada pula posições: "..." no lugar do Espoir, do AS Police, do Zumunta, do Jangorzo e do Akokana): AS GNN 8º, AS Douanes 10º, Olympic 11º, Entente 13º, US Gendarmerie 14º, Dan Baskoré 15º e ASAF 16º; Sahel 1º, Espoir 2º (a nota da página) e Urana, AS FAN e Malbaza do 3º ao 5º.
- ASAF: "16. ASAF Zinder 27 ?? Relegated": os 27 são os jogos; os pontos a página não sabe ("??").
- jogos incompletos (só os resultados que a página traz)
- a página só traz parte das rodadas (2, 3, 4, 7, 8 e de 10 a 14 sem informação; de 16 a 30, um ou dois jogos) e tabelas do meio da temporada; a classificação é a da tabela depois da 28ª rodada (de 30; só 11 dos 16 clubes), com o Espoir em 2º pela nota da página ("Espoir FC (Zinder) finished second behind Sahel SC"; ele não aparece no topo dessa tabela)
- tabela niger07:89 fora da conferência: tabela com só os jogos que a página conhece, depois da 9ª rodada: não é a final
- decidido fora de campo — Dan Baskoré Jangorzo FC (2007-05-06): awarded 0-3; originally 1-0

### 2008

- 1ª fase em quatro grupos de cinco (os dois primeiros para a Super Ligue de oito; os quintos para uma repescagem entre eles); as tabelas dos grupos não contam os gols de um ou outro jogo
- W.O./pontos para o mandante — Sahel SC AS Police de Niamey (2008-05-21): bt
- W.O./pontos para o mandante — AS GNN Soniantcha FC (2008-05-21): bt
- W.O./pontos para o visitante — Lada FC Jangorzo FC (2008-06-04): lt; data incerta
- decidido fora de campo — Urana FC Dan Gourmou FC (2008-04-06): awarded 0-3; originally 1-0
- decidido fora de campo — Urana FC Malbaza FC (2008-05-10): awarded 3-0; originally 0-0; Malbaza fielded ineligible player; data entre 10/05/2008 e 11/05/2008 (a página dá só o intervalo)
- decidido fora de campo — Sahel SC Espoir FC (2008-08-10): awarded 3-0; originally 1-1, Espoir fielded ineligible player
- decidido fora de campo — AS Police de Niamey Sahel SC (2008-08-15): awarded 3-0; originally 0-4, Sahel fielded ineligible player

### 2009

- jogos incompletos (faltam cinco rodadas da fase final)
- 1ª fase em quatro grupos de cinco (completa); da fase final ("Super Huit", turno e returno de oito) a página não traz as rodadas 8, 9, 11, 12 e 13, e a tabela final vem sem os gols; os quintos jogaram uma repescagem (Espoir e Kandadji caíram)
- tabela niger09:363 fora da conferência: tabela da fase final depois da 7ª rodada (de 14): não é a final
- W.O./pontos para o visitante — Espoir FC ASAF (s/d): lt; ASAF won, possibly awarded
- decidido fora de campo — Espoir FC Niima FC (2009-04-19): awarded 3-0, originally 1-1
- decidido fora de campo — Malbaza FC Akokana FC (2009-04-19): awarded 3-0, originally 0-1
- decidido fora de campo — Malbaza FC Entente FC (2009-04-29): awarded 0-3, originally 1-0; data incerta
- decidido fora de campo — ASAF Niima FC (2009-05-05): awarded 3-0, forfait Niima; data incerta
- decidido fora de campo — AS FAN Urana FC (2009-06-10): awarded 3-0; originally 1-1; data entre 10/06/2009 e 11/06/2009 (a página dá só o intervalo)
- W.O./pontos para o mandante — Akokana FC AS Douanes de Niamey (2009-06-21): bt; by 3 goals?; data incerta
- W.O./pontos para o mandante — Jangorzo FC AS FAN (2009-06-21): bt; data incerta
- W.O./pontos para o visitante — AS Madaoua AS GNN (2009-06-28): lt; data incerta

### 2010

- jogos incompletos (só os resultados que a página traz)
- 1ª fase em dois grupos de dez (Grupo A: Niamey-Agadez-Tahoua; Grupo B: Niamey-Diffa), com só as rodadas 1, 2 e 15 e alguns jogos adiados na página; o topo das tabelas finais dos grupos (os três primeiros) e o Carré d'As completo; a classificação dos outros clubes é a das tabelas depois da 15ª rodada; o Askia foi excluído ("apparently excluded")
- tabela niger2010:50 fora da conferência: tabela do grupo A depois da 2ª rodada: não é a final
- tabela niger2010:78 fora da conferência: tabela do grupo A depois da 15ª rodada (de 18): não é a final (fica na classificação)
- tabela niger2010:120 fora da conferência: tabela do grupo B depois da 2ª rodada: não é a final
- tabela niger2010:145 fora da conferência: tabela do grupo B depois da 15ª rodada (de 18): não é a final (fica na classificação)
- decidido fora de campo — Alkali Nassara ASAF (2010-01-16): awarded 3-0; originally 0-1, ASAF used ineligible player; data entre 16/01/2010 e 17/01/2010 (a página dá só o intervalo)
- decidido fora de campo — AS Douanes de Niamey Dan Kassawa FC (2010-06-12): data entre 12/06/2010 e 13/06/2010 (a página dá só o intervalo)
- decidido fora de campo — US Gendarmerie Nationale Niima FC (2010-06-12): data entre 12/06/2010 e 13/06/2010 (a página dá só o intervalo)
- decidido fora de campo — Sahel SC Dan Kassawa FC (2010-08-17): awarded 3-0; originally 1-1

### 2010/11

- 2ª fonte do topo da tabela: a RFI de 25/07/2011 ("ASGNN est sacré champion du Niger", arquivada no web.archive.org): AS GNN 62 pontos, Dan Kassawa 53, AS FAN 48, como a RSSSF.
- A rodada 30 (sem data na página) fica sem data, com a nota "data entre 23/07/2011 e 24/07/2011" (a RFI: "disputée les 23 et 24 juillet"; D-228). Jangorzo x Alkali Nassara: o Soccerway arquivado dá 5-1; fica o 1-1 da RSSSF.
- jogos incompletos (faltam as rodadas 21 a 26)
- a página não traz as rodadas 21 a 26 (só a tabela depois da 20ª rodada, que fica de fora); o Malbaza saiu depois de 14 jogos ("all remaining matches awarded 0-3 losses"); a tabela final põe em dúvida os gols de cinco clubes ("[35-22?]")
- tabela niger2011:307 fora da conferência: tabela depois da 20ª rodada (de 30): não é a final
- decidido fora de campo — Malbaza FC Sahel SC (s/d): dates (early Mar)?; awarded 0-3
- decidido fora de campo — Malbaza FC Ader FC (2011-04-15): awarded 0-3; data entre 15/04/2011 e 17/04/2011 (a página dá só o intervalo)
- decidido fora de campo — Jangorzo FC Malbaza FC (2011-04-22): awarded 3-0; data entre 22/04/2011 e 24/04/2011 (a página dá só o intervalo)
- W.O./pontos para o visitante — US Gendarmerie Nationale AS Douanes de Niamey (2011-04-22): placar em campo 1-1; win awarded to Douanes; goal records not affected; data entre 22/04/2011 e 24/04/2011 (a página dá só o intervalo)
- decidido fora de campo — Malbaza FC Racing FC de Boukoki (2011-04-28): awarded 0-3; data entre 28/04/2011 e 30/04/2011 (a página dá só o intervalo)
- W.O./pontos para o mandante — ASN Nigelec AS FAN (2011-04-28): placar em campo 0-2; win awarded to NIGELEC; goal records not affected; data entre 28/04/2011 e 30/04/2011 (a página dá só o intervalo)
- W.O./pontos para o visitante — Urana FC Alkali Nassara (2011-05-05): placar em campo 1-0; win awarded to Alkali; goal records not affected; data entre 05/05/2011 e 07/05/2011 (a página dá só o intervalo)
- decidido fora de campo — Malbaza FC AS GNN (2011-05-05): awarded 0-3; data entre 05/05/2011 e 07/05/2011 (a página dá só o intervalo)
- decidido fora de campo — Sahel SC Malbaza FC (2011-05-12): awarded 3-0; data entre 12/05/2011 e 14/05/2011 (a página dá só o intervalo)
- decidido fora de campo — ASN Nigelec Malbaza FC (2011-07-03): awarded 3-0
- decidido fora de campo — Malbaza FC Olympic FC (2011-07-10): awarded 0-3
- decidido fora de campo — Malbaza FC AS Douanes de Niamey (2011-07-16): awarded 0-3
- decidido fora de campo — AS Police de Niamey Malbaza FC (s/d): awarded 3-0

### 2011/12

- sem ocorrências

### 2012/13

- jogos incompletos (só os resultados que a página traz)
- a página só traz parte das rodadas (muitas com "-" ou "no infos.") e a tabela final só com o campeão (AS Douanes, 26 jogos, 54 pontos); a classificação dos outros clubes é a da "Reported Table" depois da 24ª rodada (de 26)
- tabela niger2013:202 fora da conferência: tabela do meio da temporada (17 a 19 jogos): não é a final
- tabela niger2013:231 fora da conferência: "Reported Table" depois da 24ª rodada (de 26): não é a final (fica na classificação)
- tabela niger2013:270 fora da conferência: a tabela final só traz o campeão (fica na classificação)
- decidido fora de campo — Akokana FC ASN Nigelec (2012-12-15): awarded 3-0; originally 1-1; AS NIGELEC fielded ineligible player
- decidido fora de campo — Urana FC ASN Nigelec (2012-12-18): awarded 0-3; originally 3-0; Urana FC fielded ineligible player
- W.O./pontos para o visitante — Dan Kassawa FC AS Douanes de Niamey (2013-01-23): lt
- W.O./pontos para o visitante — Zumunta AC AS GNN (2013-02-11): lt

### 2013/14

- Artilheiro: nenhum. O Moctar Yacouba da RSSSF não tem 2ª fonte independente (a Wikipédia fr parece copiar a RSSSF; COD1-009).
- decidido fora de campo — Zumunta AC Sahel SC (2014-06-01): awarded 0-3; originally 0-0; Zumunta fielded ineligible player
- decidido fora de campo — Alkali Nassara Kandadji Sport (2014-06-22): awarded 0-3, Nassara dns
- decidido fora de campo — Alkali Nassara Sahel SC (2014-06-26): awarded 0-3, Nassara dns

### 2014/15

- decidido fora de campo — Dan Kassawa FC Olympic FC (2014-12-27): awarded 3-0, Olympic dns
- decidido fora de campo — AS Police de Niamey Sahel SC (2015-03-29): awarded 0-3, originally 1-1

### 2015/16

- corrigido — Olympic FC x AS Police de Niamey (2016-08-01): o mesmo jogo (Olympic FC 1-1 AS Police) aparece de novo em 01/08, depois do de 29/07, na mesma rodada; a tabela conta um só (fica o de 29/07)
- decidido fora de campo — AS Police de Niamey Olympic FC (2015-12-25): awarded 0-3; no police
- decidido fora de campo — ASN Nigelec Dan Kassawa FC (2015-12-27): awarded 3-0; Dan Kassawa dns
- decidido fora de campo — Tagour Provincial Club Urana FC (2015-12-28): awarded 0-3; Tagour Club dns
- decidido fora de campo — AS GNN Espoir FC (2016-02-07): awarded 3-0; Espoir dns
- decidido fora de campo — Urana FC Dan Kassawa FC (2016-02-10): awarded 3-0; Dan Kassawa FC dns
- decidido fora de campo — AS SONIDEP US Gendarmerie Nationale (2016-03-19): awarded 0-3; originally 0-2
- decidido fora de campo — ASN Nigelec AS Douanes de Niamey (2016-06-29): awarded 0-3
- decidido fora de campo — Sahel SC Urana FC (2016-06-20): awarded 0-3, originally 4-0
- decidido fora de campo — ASN Nigelec Sahel SC (2016-07-02): awarded 0-3, originally 2-0
- decidido fora de campo — Dan Kassawa FC ASN Nigelec (2016-07-30): awarded 0-3

### 2016/17

- O ogol dá outra data em 17 jogos (9 com até 9 dias de diferença; 1 com 26 dias; 7 com o ano errado, dezembro de 2017 no lugar de 2016); fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo placar).
- ogol: 182 jogos casados (edição 125455 do ogol, 182 jogos)
- data diferente no ogol — Olympic FC x Urana FC: RSSSF 2016-12-14, ogol 2016-12-18; fica a da RSSSF
- data diferente no ogol — ASN Nigelec x Akokana FC: RSSSF 2016-12-14, ogol 2016-12-18; fica a da RSSSF
- data diferente no ogol — Olympic FC x US Gendarmerie Nationale: RSSSF 2017-01-29, ogol 2017-01-25; fica a da RSSSF
- data diferente no ogol — ASN Nigelec x AS FAN: RSSSF 2017-01-29, ogol 2017-01-25; fica a da RSSSF
- data diferente no ogol — Jangorzo FC x AS SONIDEP: RSSSF 2017-02-14, ogol 2017-02-10; fica a da RSSSF
- data diferente no ogol — AS Douanes de Niamey x AS FAN: RSSSF 2017-02-23, ogol 2017-02-17; fica a da RSSSF
- data diferente no ogol — Olympic FC x Sahel SC: RSSSF 2017-05-21, ogol 2017-05-17; fica a da RSSSF
- data diferente no ogol — AS GNN x ASN Nigelec: RSSSF 2017-05-22, ogol 2017-05-17; fica a da RSSSF
- data diferente no ogol — AS SONIDEP x AS Police de Niamey: RSSSF 2017-05-23, ogol 2017-05-17; fica a da RSSSF
- data diferente no ogol — AS FAN x Urana FC: RSSSF 2017-03-08, ogol 2017-02-10; fica a da RSSSF
- data diferente no ogol — Urana FC x Racing FC de Boukoki: RSSSF 2016-12-28, ogol 2017-12-28; fica a da RSSSF
- data diferente no ogol — Akokana FC x Tagour Provincial Club: RSSSF 2016-12-28, ogol 2017-12-28; fica a da RSSSF
- data diferente no ogol — US Gendarmerie Nationale x Jangorzo FC: RSSSF 2016-12-30, ogol 2017-12-28; fica a da RSSSF
- data diferente no ogol — AS GNN x AS Douanes de Niamey: RSSSF 2016-12-31, ogol 2017-12-28; fica a da RSSSF
- data diferente no ogol — Sahel SC x AS Police de Niamey: RSSSF 2016-12-31, ogol 2017-12-28; fica a da RSSSF
- data diferente no ogol — Olympic FC x ASN Nigelec: RSSSF 2017-01-01, ogol 2017-12-28; fica a da RSSSF
- data diferente no ogol — AS SONIDEP x AS FAN: RSSSF 2017-01-01, ogol 2017-12-28; fica a da RSSSF
- decidido fora de campo — Sahel SC AS Police de Niamey (2016-12-31): awarded 3-0; originally 0-2, Police fielded ineligible player

### 2017/18

- O ogol dá outra data em 35 jogos (22 com até 9 dias de diferença; 13 com 17 a 37 dias, a do ogol mais cedo); fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo placar).
- ogol: 240 jogos casados (edição 130006 do ogol, 240 jogos)
- data diferente no ogol — AS GNN x Olympic FC: RSSSF 2018-02-11, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — ASN Nigelec x US Gendarmerie Nationale: RSSSF 2018-02-11, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — Entente FC x AS Police de Niamey: RSSSF 2018-02-11, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — Espoir FC x Urana FC: RSSSF 2018-02-11, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — Jangorzo FC x AS Douanes de Niamey: RSSSF 2018-02-11, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — JS Tahoua FC x Akokana FC: RSSSF 2018-02-11, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — AS SONIDEP x AS GNN: RSSSF 2018-02-28, ogol 2018-02-22; fica a da RSSSF
- data diferente no ogol — AS SONIDEP x JS Tahoua FC: RSSSF 2018-03-17, ogol 2018-03-12; fica a da RSSSF
- data diferente no ogol — ASN Nigelec x Racing FC de Boukoki: RSSSF 2018-03-28, ogol 2018-03-24; fica a da RSSSF
- data diferente no ogol — AS SONIDEP x Jangorzo FC: RSSSF 2018-03-29, ogol 2018-03-24; fica a da RSSSF
- data diferente no ogol — AS Douanes de Niamey x Sahel SC: RSSSF 2018-03-29, ogol 2018-03-24; fica a da RSSSF
- data diferente no ogol — AS FAN x US Gendarmerie Nationale: RSSSF 2018-03-30, ogol 2018-03-24; fica a da RSSSF
- data diferente no ogol — US Gendarmerie Nationale x Akokana FC: RSSSF 2018-03-25, ogol 2018-03-31; fica a da RSSSF
- data diferente no ogol — AS Douanes de Niamey x Urana FC: RSSSF 2018-03-25, ogol 2018-03-31; fica a da RSSSF
- data diferente no ogol — Olympic FC x AS GNN: RSSSF 2018-05-06, ogol 2018-05-02; fica a da RSSSF
- data diferente no ogol — Racing FC de Boukoki x AS FAN: RSSSF 2018-05-06, ogol 2018-05-02; fica a da RSSSF
- data diferente no ogol — Akokana FC x US Gendarmerie Nationale: RSSSF 2018-07-12, ogol 2018-07-08; fica a da RSSSF
- data diferente no ogol — AS Police de Niamey x Olympic FC: RSSSF 2018-07-14, ogol 2018-07-08; fica a da RSSSF
- data diferente no ogol — AS GNN x Jangorzo FC: RSSSF 2018-07-16, ogol 2018-07-08; fica a da RSSSF
- data diferente no ogol — AS FAN x Sahel SC: RSSSF 2018-07-16, ogol 2018-07-08; fica a da RSSSF
- data diferente no ogol — Entente FC x ASN Nigelec: RSSSF 2018-07-16, ogol 2018-07-08; fica a da RSSSF
- data diferente no ogol — Urana FC x US Gendarmerie Nationale: RSSSF 2018-07-15, ogol 2018-07-20; fica a da RSSSF
- data diferente no ogol — JS Tahoua FC x Sahel SC: RSSSF 2018-02-25, ogol 2018-01-19; fica a da RSSSF
- data diferente no ogol — Sahel SC x Olympic FC: RSSSF 2018-02-28, ogol 2018-01-26; fica a da RSSSF
- data diferente no ogol — AS FAN x AS SONIDEP: RSSSF 2018-02-25, ogol 2018-02-02; fica a da RSSSF
- data diferente no ogol — Racing FC de Boukoki x Sahel SC: RSSSF 2018-03-03, ogol 2018-02-02; fica a da RSSSF
- data diferente no ogol — Olympic FC x AS FAN: RSSSF 2018-03-03, ogol 2018-02-09; fica a da RSSSF
- data diferente no ogol — Sahel SC x AS Police de Niamey: RSSSF 2018-03-07, ogol 2018-02-09; fica a da RSSSF
- data diferente no ogol — AS FAN x Racing FC de Boukoki: RSSSF 2018-03-07, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — AS SONIDEP x Sahel SC: RSSSF 2018-03-10, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — Sahel SC x ASN Nigelec: RSSSF 2018-03-23, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — Jangorzo FC x AS FAN: RSSSF 2018-03-26, ogol 2018-02-18; fica a da RSSSF
- data diferente no ogol — AS FAN x JS Tahoua FC: RSSSF 2018-03-21, ogol 2018-02-22; fica a da RSSSF
- data diferente no ogol — Sahel SC x Espoir FC: RSSSF 2018-03-21, ogol 2018-02-22; fica a da RSSSF
- data diferente no ogol — ASN Nigelec x Sahel SC: RSSSF 2018-07-13, ogol 2018-07-02; fica a da RSSSF
- decidido fora de campo — Jangorzo FC Espoir FC (2018-04-18): awarded 0-3, originally 2-0

### 2018/19

- O ogol dá outra data em 22 jogos (21 com até 9 dias de diferença); fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo placar).
- ogol: 182 jogos casados (edição 135671 do ogol, 182 jogos)
- data diferente no ogol — AS FAN x AS GNN: RSSSF 2019-01-04, ogol 2018-12-31; fica a da RSSSF
- data diferente no ogol — Sahel SC x AS Douanes de Niamey: RSSSF 2019-01-05, ogol 2018-12-31; fica a da RSSSF
- data diferente no ogol — ASN Nigelec x Urana FC: RSSSF 2019-01-06, ogol 2018-12-31; fica a da RSSSF
- data diferente no ogol — US Gendarmerie Nationale x AS SONIDEP: RSSSF 2019-01-06, ogol 2018-12-31; fica a da RSSSF
- data diferente no ogol — AS Police de Niamey x Espoir FC: RSSSF 2019-01-07, ogol 2018-12-31; fica a da RSSSF
- data diferente no ogol — JS Tahoua FC x AS Police de Niamey: RSSSF 2019-01-12, ogol 2019-01-08; fica a da RSSSF
- data diferente no ogol — AS GNN x Jangorzo FC: RSSSF 2019-01-12, ogol 2019-01-08; fica a da RSSSF
- data diferente no ogol — US Gendarmerie Nationale x AS FAN: RSSSF 2019-01-12, ogol 2019-01-08; fica a da RSSSF
- data diferente no ogol — AS Douanes de Niamey x AS SONIDEP: RSSSF 2019-01-13, ogol 2019-01-08; fica a da RSSSF
- data diferente no ogol — AS Police de Niamey x US Gendarmerie Nationale: RSSSF 2019-01-23, ogol 2019-01-17; fica a da RSSSF
- data diferente no ogol — Espoir FC x AS FAN: RSSSF 2019-03-01, ogol 2019-03-10; fica a da RSSSF
- data diferente no ogol — ASN Nigelec x Sahel SC: RSSSF 2019-03-01, ogol 2019-03-10; fica a da RSSSF
- data diferente no ogol — US Gendarmerie Nationale x JS Tahoua FC: RSSSF 2019-03-01, ogol 2019-03-10; fica a da RSSSF
- data diferente no ogol — AS Douanes de Niamey x Akokana FC: RSSSF 2019-03-01, ogol 2019-03-10; fica a da RSSSF
- data diferente no ogol — Jangorzo FC x Urana FC: RSSSF 2019-03-01, ogol 2019-03-10; fica a da RSSSF
- data diferente no ogol — Racing FC de Boukoki x AS SONIDEP: RSSSF 2019-03-01, ogol 2019-03-10; fica a da RSSSF
- data diferente no ogol — AS GNN x AS Police de Niamey: RSSSF 2019-03-01, ogol 2019-03-10; fica a da RSSSF
- data diferente no ogol — Sahel SC x Jangorzo FC: RSSSF 2019-03-27, ogol 2019-03-31; fica a da RSSSF
- data diferente no ogol — AS Police de Niamey x Akokana FC: RSSSF 2019-04-28, ogol 2019-04-24; fica a da RSSSF
- data diferente no ogol — Sahel SC x Urana FC: RSSSF 2019-04-28, ogol 2019-04-24; fica a da RSSSF
- data diferente no ogol — Espoir FC x AS GNN: RSSSF 2019-04-28, ogol 2019-04-24; fica a da RSSSF
- data diferente no ogol — Urana FC x Akokana FC: RSSSF 2019-01-23, ogol 2018-12-28; fica a da RSSSF
- decidido fora de campo — Espoir FC AS FAN (2019-03-01): awarded 1-0; originally 0-2; data entre 01/03/2019 e 03/03/2019 (a página dá só o intervalo)
- decidido fora de campo — Racing FC de Boukoki US Gendarmerie Nationale (2019-03-08): awarded 0-1; originally 1-0; data entre 08/03/2019 e 11/03/2019 (a página dá só o intervalo)

### 2019/20

- temporada abandonada e anulada pela Covid-19 (parada em 17/03/2020; "abandoned and annulled on May 5; no champions declared, no promotion or relegation")
- decidido fora de campo — AS Douanes de Niamey Sahel SC (2019-11-09): awarded 0-1; originally 2-1
- decidido fora de campo — Urana FC Jangorzo FC (2020-02-05): awarded 1-0, originally 1-1

### 2020/21

- O ogol dá outra data em 4 jogos (a 1ª rodada em 07/09/2020, que a RSSSF dá em 07/12/2020); fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo placar).
- Nos jogos com a vitória dada fora de campo e os gols do campo mantidos ("awarded as win to ...; goal records unchanged"), o ogol registra um placar com a vitória do clube que ganhou os pontos (seis jogos: Jangorzo x Espoir, JS Ader x Espoir, Nigelec x Sahel, SONIDEP x Gendarmerie, Nigelec x Jangorzo e Urana x AS GNN); fica o placar do campo, que as tabelas da RSSSF contam nos gols.
- ogol: 182 jogos casados (edição 164756 do ogol, 182 jogos)
- placar diferente no ogol — Jangorzo FC x Espoir FC (2021-02-27): RSSSF 1-2, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — JS Ader x Espoir FC (2021-03-06): RSSSF 1-1, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — ASN Nigelec x Sahel SC (2021-04-06): RSSSF 1-1, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — AS SONIDEP x US Gendarmerie Nationale (2021-04-11): RSSSF 2-2, ogol 2-3; fica o da RSSSF
- placar diferente no ogol — ASN Nigelec x Jangorzo FC (2021-05-21): RSSSF 1-1, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Urana FC x AS GNN (2021-05-30): RSSSF 0-0, ogol 1-0; fica o da RSSSF
- data diferente no ogol — AS Douanes de Niamey x Urana FC: RSSSF 2020-12-07, ogol 2020-09-07; fica a da RSSSF
- data diferente no ogol — ASN Nigelec x JS Ader: RSSSF 2020-12-07, ogol 2020-09-07; fica a da RSSSF
- data diferente no ogol — AS Police de Niamey x Jangorzo FC: RSSSF 2020-12-07, ogol 2020-09-07; fica a da RSSSF
- data diferente no ogol — AS FAN x Espoir FC: RSSSF 2020-12-07, ogol 2020-09-07; fica a da RSSSF
- W.O./pontos para o mandante — Jangorzo FC 1-2 Espoir FC (2021-02-27): awarded as win to Jangorzo; goal records remained unchanged
- W.O./pontos para o visitante — JS Ader 1-1 Espoir FC (2021-03-06): awarded as win to Espoir; goal records remained unchanged
- W.O./pontos para o mandante — ASN Nigelec 1-1 Sahel SC (2021-04-06): awarded as win to Nigelec; goal records remained unchanged
- W.O./pontos para o visitante — AS SONIDEP 2-2 US Gendarmerie Nationale (2021-04-11): awarded as win to Gendarmerie; goal records remained unchanged
- decidido fora de campo — US Gendarmerie Nationale Racing FC de Boukoki (2021-05-20): awarded 1-0; match abandoned, Racing walked off
- W.O./pontos para o mandante — ASN Nigelec 1-1 Jangorzo FC (2021-05-21): awarded as win to NIGELEC; goal records remained unchanged
- W.O./pontos para o mandante — Urana FC 0-0 AS GNN (2021-05-30): awarded as win to Urana; goal records remained unchanged

### 2021/22

- Nos jogos com a vitória dada fora de campo e os gols do campo mantidos ("awarded as win to ...; goal records unchanged"), o ogol registra um placar com a vitória do clube que ganhou os pontos (Racing x Gendarmerie, 1-0 no ogol); fica o placar do campo, que as tabelas da RSSSF contam nos gols.
- ogol: 182 jogos casados (edição 166140 do ogol, 182 jogos)
- placar diferente no ogol — Racing FC de Boukoki x US Gendarmerie Nationale (2021-12-24): RSSSF 0-0, ogol 1-0; fica o da RSSSF
- decidido fora de campo — AS Douanes de Niamey AS SONIDEP (2021-10-15): awarded 3-0, SONIDEP forfeited
- decidido fora de campo — AS Police de Niamey Racing FC de Boukoki (2021-10-18): awarded 3-0, Racing forfeited
- W.O./pontos para o mandante — Racing FC de Boukoki 0-0 US Gendarmerie Nationale (2021-12-24): awarded as win to Racing; goal records remained unchanged

### 2022/23

- O ogol dá outra data em 7 jogos (com o ano errado: janeiro e fevereiro de 2022 no lugar de 2023); fica a da RSSSF (os jogos casam pelo par de clubes, pelo mando e pelo placar).
- ogol: 182 jogos casados (edição 184255 do ogol, 182 jogos)
- data diferente no ogol — Jangorzo FC x Liberté FC: RSSSF 2023-01-12, ogol 2022-01-12; fica a da RSSSF
- data diferente no ogol — Jangorzo FC x AS GNN: RSSSF 2023-01-15, ogol 2022-01-15; fica a da RSSSF
- data diferente no ogol — ASN Nigelec x Jangorzo FC: RSSSF 2023-02-15, ogol 2022-02-15; fica a da RSSSF
- data diferente no ogol — Akokana FC x AS Douanes de Niamey: RSSSF 2023-02-15, ogol 2022-02-15; fica a da RSSSF
- data diferente no ogol — Urana FC x US Gendarmerie Nationale: RSSSF 2023-02-15, ogol 2022-02-15; fica a da RSSSF
- data diferente no ogol — Akokana FC x US Gendarmerie Nationale: RSSSF 2023-02-18, ogol 2022-02-18; fica a da RSSSF
- data diferente no ogol — Urana FC x AS Douanes de Niamey: RSSSF 2023-02-18, ogol 2022-02-18; fica a da RSSSF
- W.O./pontos para o visitante — ASN Nigelec 1-1 AS GNN (2023-02-21): awarded as win to AS GNN, but with goal records unchanged
- W.O./pontos para o visitante — JS Tahoua FC 2-1 Akokana FC (2023-03-12): awarded as win to Akokana, but with goal records unchanged
- W.O./pontos para o visitante — Jangorzo FC 1-1 Sahel SC (2023-03-12): awarded as win to Sahel, but with goal records unchanged
- W.O./pontos para o visitante — JS Tahoua FC 0-0 AS GNN (2023-05-03): awarded as win to GNN, but with goal records unchanged

### 2023/24

- Artilheiro: nenhum. Adebayor (AS GNN) é o artilheiro nas fontes, mas elas divergem nos gols (22 e 29).
- decidido fora de campo — Tagour Provincial Club Zumunta AC (2023-11-19): awarded 0-3, Tagour forfeited
- W.O./pontos para o visitante — ASN Nigelec Zumunta AC (2024-05-15): awarded 0-0 to Zumunta, match not played
- abandonado/suspenso, sem valer — Espoir FC AS Renaissance (2024-05-29): abandoned at 0-0 in 58' due to heavy rain

### 2024/25

- Artilheiro: nenhum. Addae (AS FAN) é o artilheiro nas fontes, mas elas divergem nos gols (15 e 18).
- corrigido — Jangorzo FC x Olympic FC (2024-11-09): vitória dada ao Olympic; o 1-0 do Jangorzo em campo fica nos gols ("original scoreline of 1-0 to Jangorzo not changed in goal records")
- W.O./pontos para o visitante — Jangorzo FC Olympic FC (2024-11-09): awarded win to Olympic; original scoreline of 1-0 to Jangorzo not changed in goal records
- decidido fora de campo — AS Police de Niamey Jangorzo FC (2025-01-03): awarded 3-0; abandoned at 1-0 due to attack on referee by coach Jangorzo
- W.O./pontos para o visitante — Espoir FC AS Police de Niamey (2025-04-22): awarded 0-0 win to Police; abandoned due to crowd trouble

### 2025/26

- 2ª fonte: a FENIFOOT (fenifoot.football, Super Ligue): a tabela final igual nas 16 linhas e 196 dos 199 jogos com placar iguais. Sahel SC x US Gendarmerie (4ª rodada): FENIFOOT 0-1; fica o 0-2 da RSSSF, que fecha a tabela.
- Artilheiro: nenhum. Osman Ibrahim (17 gols) só na Wikipédia.
- W.O./pontos para o visitante — Urana FC 0-0 Sahel SC (2025-11-15): awarded win to Sahel; originally 0-0, goal records unchanged
- W.O./pontos para o mandante — Sahel SC 0-0 AS UAM (2025-11-23): awarded win to Sahel; originally 0-0, goal records unchanged

