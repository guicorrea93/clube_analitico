# Campeonato Liberiano (1ª divisão) — coleta de dados

Gerado por `python coleta/lbr-1/importar.py`. Pacote em `data/coleta/lbr-1/pacote/`.

**Edições:** 55, de 1963 a 2025/26, como a lista de campeões da RSSSF (`liberchamp.html`, "Number of (Known) Titles (52)"): 52 com campeão e 3 sem (1969, "competition apparently annulled"; 2003, "abandoned due to civil war"; 2019/20, "abandoned", pela Covid-19). Temporadas: ano civil até 2009 (o "1999" é a página 1998/99 e o "2000/01" a página 1999/2000), 2010/11, 2012, 2013 (o turno único do 1º semestre), 2013/14, 2015, 2016, 2016/17, 2018, 2019 e duas metades de 2019/20 em diante. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12.

**Decisões do Guilherme (23/12, opção A em todas):** 1956-62 (campeões "not known") fica de fora e a liga começa em 1963; 1997 e 1999 com o campeão da lista da RSSSF (LPRC Oilers e Invincible Eleven; a Wikipédia dá o contrário); os rótulos da lista ("1999", "2000/01", "2013"); 1969 entra sem campeão, com os 2 jogos; as edições só com o campeão entram, com a tabela ou a classificação incompleta da página quando ela existe; 2025/26 sem os jogos do Jubilee FC (incluído pela CAS e excluído depois da 24ª rodada, com os resultados anulados); a RSSSF é a base dos jogos e o ogol confere.

**Fora do pacote:** 1956-62, os anos sem competição (1968, 1970, 1971, 1975, 1977, 1982 e 1990), a 2026/27 (em andamento), as copas (FA Cup, Knockout, Petro Trade Cup, Orange Cup), a supercopa, os torneios (County Meet, President's Cup) e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: até 2000/01 só tabelas, classificações incompletas, participantes ou o campeão; de 2002 a 2013 parte dos jogos; a temporada inteira de 2013/14 em diante); ogol (Liga Libéria: os jogos de 2013/14 a 2024/25, sem 2015, 2016 e 2019/20, para conferir data e placar e completar o placar dos jogos que a RSSSF dá só com o vencedor); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; a lista de artilheiros; as tabelas dos artigos de temporada, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas. Regras em `coleta/lbr-1/clubes_lbr.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos) ou, sem ela, a classificação incompleta da página (os participantes sem posição vêm na ordem da página). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar, ou com o do ogol quando ele tem o mesmo vencedor; empate sem placar ("drw") entra sem placar, com o resultado especial "emp".

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1963 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só o campeão) |
| 1964 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só o campeão) |
| 1965 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só o campeão) |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só o campeão) |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Barrolle | sem jogos (só o campeão) |
| 1969 | 2 | 2 (2) | 6 | 0 | 0 / 0 | — | temporada não terminada (jogos incompletos (só os 2 jogos que a página traz)) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Barrolle | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Barrolle | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Barrolle | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Joseph Warriors | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Joseph Warriors | sem jogos (só o campeão) |
| 1979 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Saint Joseph Warriors | sem jogos (só a classificação incompleta) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só o campeão) |
| 1984 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só a classificação incompleta) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só o campeão) |
| 1986 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Barrolle | sem jogos (só a classificação incompleta) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Barrolle | sem jogos (só o campeão) |
| 1989 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Barrolle | sem jogos (só a classificação incompleta) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | LPRC Oilers | sem jogos (só o campeão) |
| 1992 | 14 | 0 (0) | 0 | 0 | 0 / 0 | LPRC Oilers | sem jogos (só a tabela final) |
| 1993 | 15 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Barrolle | sem jogos (só a tabela final) |
| 1994 | 15 | 0 (0) | 0 | 0 | 0 / 0 | NPA Anchors | sem jogos (só a classificação incompleta) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Barrolle | sem jogos (só o campeão) |
| 1996 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Junior Professional | sem jogos (só a classificação incompleta) |
| 1997 | 1 | 0 (0) | 0 | 0 | 0 / 0 | LPRC Oilers | sem jogos (só o campeão) |
| 1998 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só o campeão) |
| 1999 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Invincible Eleven | sem jogos (só a classificação incompleta) |
| 2000/01 | 18 | 2 (2) | 1 | 0 | 0 / 0 | Mighty Barrolle | jogos incompletos (só 2 jogos da fase final) |
| 2002 | 16 | 64 (64) | 159 | 0 | 0 / 0 | LPRC Oilers | jogos incompletos (só os resultados que a página traz) |
| 2003 | 8 | 12 (12) | 32 | 0 | 0 / 0 | — | temporada não terminada (jogos incompletos (só os resultados que a página traz)) |
| 2004 | 7 | 28 (28) | 49 | 0 | 0 / 0 | Mighty Barrolle | jogos incompletos (só os resultados que a página traz) |
| 2005 | 8 | 49 (49) | 71 | 0 | 0 / 0 | LPRC Oilers | jogos incompletos (só os resultados que a página traz) |
| 2006 | 9 | 41 (41) | 93 | 5 | 0 / 0 | Mighty Barrolle | jogos incompletos (só os resultados que a página traz) |
| 2007 | 12 | 102 (102) | 191 | 116 | 0 / 0 | Invincible Eleven | jogos incompletos (só os resultados que a página traz) |
| 2008 | 10 | 29 (29) | 52 | 32 | 0 / 0 | Monrovia Black Star | jogos incompletos (só os resultados que a página traz) |
| 2009 | 18 | 206 (206) | 465 | 160 | 0 / 0 | Mighty Barrolle | jogos incompletos (só os resultados que a página traz) |
| 2010/11 | 20 | 51 (51) | 109 | 8 | 0 / 0 | LISCR FC | jogos incompletos (só os resultados que a página traz) |
| 2012 | 16 | 0 (0) | 0 | 0 | 0 / 0 | LISCR FC | sem jogos (só a classificação incompleta) |
| 2013 | 12 | 53 (53) | 98 | 0 | 0 / 0 | Barrack Young Controllers | jogos incompletos (só os resultados que a página traz) |
| 2013/14 | 12 | 132 (132) | 308 | 0 | 1 / 0 | Barrack Young Controllers | pontos corridos |
| 2015 | 12 | 48 (48) | 127 | 0 | 0 / 0 | Nimba United | jogos incompletos (só os resultados que a página traz) |
| 2016 | 11 | 91 (91) | 222 | 17 | 0 / 0 | Barrack Young Controllers | jogos incompletos (só os resultados que a página traz) |
| 2016/17 | 12 | 132 (132) | 297 | 0 | 1 / 0 | LISCR FC | pontos corridos |
| 2018 | 10 | 41 (41) | 96 | 70 | 2 / 0 | Barrack Young Controllers | 2 grupos + final |
| 2019 | 12 | 132 (132) | 355 | 0 | 1 / 0 | LPRC Oilers | pontos corridos |
| 2019/20 | 12 | 78 (78) | 187 | 0 | 1 / 0 | — | temporada não terminada |
| 2020/21 | 12 | 132 (132) | 352 | 0 | 1 / 0 | LPRC Oilers | pontos corridos |
| 2021/22 | 12 | 137 (137) | 365 | 0 | 1 / 1 | Watanga FC | pontos corridos + desempate + grupo do rebaixamento |
| 2022/23 | 14 | 185 (185) | 557 | 0 | 1 / 0 | LISCR FC | pontos corridos |
| 2023/24 | 14 | 184 (184) | 559 | 0 | 1 / 0 | Watanga FC | pontos corridos |
| 2024/25 | 14 | 183 (183) | 562 | 0 | 1 / 0 | FC Fassell | pontos corridos |
| 2025/26 | 14 | 182 (182) | 492 | 0 | 1 / 0 | Watanga FC | pontos corridos |

## Conferência e correções, edição a edição

### 1963

- sem ocorrências

### 1964

- sem ocorrências

### 1965

- sem ocorrências

### 1966

- sem ocorrências

### 1967

- sem ocorrências

### 1969

- competição anulada (a lista da RSSSF: "competition apparently annulled")
- jogos incompletos (só os 2 jogos que a página traz)
- a página só traz dois jogos entre o Bame e o St Joseph Warriors (a fonte é o antigo site liberiansoccer.com), sem tabela
- sem classificação: competição anulada, só com dois jogos e sem tabela

### 1972

- sem ocorrências

### 1973

- sem ocorrências

### 1974

- sem ocorrências

### 1976

- sem ocorrências

### 1978

- sem ocorrências

### 1979

- a página só traz os dois primeiros (St Joseph Warriors e Mighty Barrolle), sem números

### 1980

- sem ocorrências

### 1981

- sem ocorrências

### 1983

- sem ocorrências

### 1984

- a página só traz os 8 participantes e o campeão (Invincible Eleven)

### 1985

- sem ocorrências

### 1986

- a página só traz os 12 participantes, os dois primeiros com jogos e pontos (Mighty Barrolle 22 34, Invincible Eleven 22 33) e o último (Roosters, rebaixado)

### 1987

- sem ocorrências

### 1988

- sem ocorrências

### 1989

- a página só traz a tabela final com os jogos e os pontos (sem vitórias, empates e gols); a nota da página: "2 points less than expected if all teams played 15 matches"

### 1991

- sem ocorrências

### 1992

- a página só traz as tabelas dos quatro grupos e da fase final (o Young Eagles e o Sparrow desistiram na 1ª fase), sem jogos

### 1993

- a página só traz a tabela final, sem jogos

### 1994

- a página só traz o campeão (NPA Anchors) e os outros 14 participantes

### 1995

- sem ocorrências

### 1996

- a página só traz os três primeiros (Junior Professional, Mighty Barrolle e Invincible Eleven)

### 1997

- campeão diferente na Wikipédia: Invincible Eleven (RSSSF: LPRC Oilers)

### 1998

- sem ocorrências

### 1999

- a página ("Liberia 1998/99") só traz os 9 participantes, o campeão (Invincible Eleven) e os dois rebaixados (Young Eagles e St Joseph Warriors); a liber00 marca o LPRC Oilers como "champions 98/99", mas a lista e a própria página dão o Invincible Eleven
- campeão diferente na Wikipédia: LPRC Oilers (RSSSF: Invincible Eleven)

### 2000/01

- jogos incompletos (só 2 jogos da fase final)
- a página se chama "Liberia 1999/2000" e a fase final "Championship Playoff 2000/01"; a lista da RSSSF chama a edição de 2000/01; só as tabelas dos dois grupos ("Reported Table") e a da fase final, e dois jogos

### 2002

- Na tabela do grupo 1, a linha do Young Survivors está errada na página ("11  0  3  8  5-18  8  [3?]"; "record Young Survivors erroneous"): fica como a página traz, com os 8 pontos.
- jogos incompletos (só os resultados que a página traz)
- a fase final ("Big 8") só tem a tabela depois da 5ª rodada (de 7) e o topo da tabela final (LPRC Oilers 15 pts, LISCR 14, MC Breweries 12, Mighty Barrolle 9 e o Invincible Eleven em 5º)
- abandonado/suspenso, sem valer — NPA Anchors Bassa Defenders (2002-08-07): 1-2, abd at 84' after the generator went out of fuel
- decidido fora de campo — Defence Invaders LISCR FC (2002-08-18): awarded 0-2; Defense Invaders dns
- W.O./pontos para o visitante — LISCR FC Mark Professionals (2002-10-26): lt
- W.O./pontos para o visitante — Mighty Barrolle LISCR FC (2002-11-01): lt

### 2003

- temporada abandonada em setembro de 2003 pela guerra civil ("league abandoned in September 2003")
- jogos incompletos (só os resultados que a página traz)
- a página só traz as três primeiras rodadas (e a tabela depois delas)

### 2004

- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — Mighty Barrolle Alliance FC (Libéria) (s/d): bt
- W.O./pontos para o visitante — LPRC Oilers Mighty Barrolle (s/d): lt
- W.O./pontos para o visitante — Alliance FC (Libéria) Invincible Eleven (s/d): lt
- W.O./pontos para o visitante — Invincible Eleven LPRC Oilers (s/d): awarded to LPRC Oilers; IE forfeit
- W.O./pontos para o mandante — Invincible Eleven Mighty Barrolle (2004-05-30): awarded to IE; abandoned at 0-0
- W.O./pontos para o mandante — Mighty Barrolle Shoes FC (2004-06-12): bt

### 2005

- jogos incompletos (só os resultados que a página traz)
- a tabela final da página não tem os gols
- W.O./pontos para o visitante — Alliance FC (Libéria) LISCR FC (s/d): lt
- W.O./pontos para o visitante — Alliance FC (Libéria) LPRC Oilers (2005-04-03): lt
- W.O./pontos para o visitante — Invincible Eleven MC Breweries (2005-04-17): lt
- W.O./pontos para o mandante — Alliance FC (Libéria) Invincible Eleven (2005-07-05): bt
- W.O./pontos para o mandante — LPRC Oilers Alliance FC (Libéria) (2005-07-08): bt
- W.O./pontos para o mandante — MC Breweries Alliance FC (Libéria) (s/d): bt
- W.O./pontos para o mandante — NPA Anchors LISCR FC (s/d): bt
- W.O./pontos para o visitante — Alliance FC (Libéria) NPA Anchors (2005-08-28): lt
- W.O./pontos para o mandante — Invincible Eleven Roots FC (s/d): bt
- W.O./pontos para o visitante — LISCR FC Mighty Barrolle (s/d): lt

### 2006

- jogos incompletos (só os resultados que a página traz)
- abandonado/suspenso, sem valer — Roots FC Watanga FC (2006-04-30): 1-1; called off after 70 minutes due to poor visibility
- não jogado — Mighty Barrolle NPA Anchors (2006-08-13): rained off
- não jogado — Monrovia Black Star Mark Professionals (2006-08-26): Mark Pro dns; to replay
- decidido fora de campo — Monrovia Black Star Mark Professionals (2006-09-29): awarded 3-0; Mark Pro dns

### 2007

- jogos incompletos (só os resultados que a página traz)
- a página só traz o topo da tabela final (Invincible Eleven 38 pts, Monrovia Black Star 37, LPRC Oilers 37 e, com "?", MC Breweries e Gedi & Sons); os outros pela tabela da RSSSF com os resultados conhecidos e inferidos (12 de setembro)
- decidido fora de campo — Mighty Blue Angels Mark Professionals (2007-05-06): awarded 2-0 (3-0?), Mark Pro dns
- W.O./pontos para o mandante — MC Breweries Mark Professionals (s/d): bt; inferred
- W.O./pontos para o mandante — MC Breweries Roots FC (s/d): bt; inferred
- W.O./pontos para o visitante — Mark Professionals LPRC Oilers (2007-08-01): lt
- W.O./pontos para o mandante — Mighty Barrolle Roots FC (2007-08-01): bt
- W.O./pontos para o visitante — Invincible Eleven Mighty Blue Angels (2007-08-04): lt
- W.O./pontos para o mandante — Mighty Barrolle MC Breweries (2007-10-07): bt

### 2008

- jogos incompletos (só os resultados que a página traz)
- turno único com 16 inscritos, mas só uns 9 jogaram (o resto desistiu ou se recusou a jogar, em conflito com a federação); a página só traz o topo da tabela final (Monrovia Black Star 27 pts, Invincible Eleven 23)
- corrigido — FC AK Liberia x NPA Anchors (2008-07-20): W.O. (NPA Anchors dns); a nota do alto da página: "walkovers awarded 2-0 wins"
- corrigido — Mighty Blue Angels x Devereux FC (2008-08-08): W.O. (Devereux FC dns); a nota do alto da página: "walkovers awarded 2-0 wins"
- decidido fora de campo — FC AK Liberia NPA Anchors (2008-07-20): NPA dns
- não jogado — Invincible Eleven Mighty Blue Angels (2008-07-20): MBA dns
- decidido fora de campo — Mighty Blue Angels Devereux FC (2008-08-08): Devereaux dns

### 2009

- jogos incompletos (só os resultados que a página traz)
- corrigido — Jubilee FC x Gedi & Sons (2009-07-17): decidido fora de campo sem placar ("awd", "PYC Jubilee dns"): vitória do Gedi & Sons, sem placar conhecido
- corrigido — Barrack Young Controllers x FC AK Liberia (2009-08-30): decidido fora de campo sem placar ("awd", "FC AK Liberia dns"): vitória do Barrack Young Controllers, sem placar conhecido
- corrigido — Mighty Barrolle x Invincible Eleven (2009-10-15): decidido fora de campo sem placar ("awd", "Invincible Eleven dns"): vitória do Mighty Barrolle, sem placar conhecido
- decidido fora de campo — LPRC Oilers Devereux FC (2009-04-11): awarded 2-0, Devereux dns
- W.O./pontos para o visitante — Jubilee FC Gedi & Sons (2009-07-17): PYC Jubilee dns
- W.O./pontos para o mandante — Barrack Young Controllers FC AK Liberia (2009-08-30): FC AK Liberia dns
- W.O./pontos para o mandante — Mighty Barrolle Invincible Eleven (2009-10-15): Invincible dns

### 2010/11

- jogos incompletos (só os resultados que a página traz)
- turno único com 20 clubes; a página só traz uma tabela de 22 de fevereiro (depois de umas 9 rodadas), o topo em 19 de março e o campeão (LISCR)
- a classificação é só o campeão: as tabelas da página são do meio da temporada
- W.O./pontos para o visitante — Monrovia Black Star LISCR FC (2011-02-19): lt

### 2012

- a página só traz a tabela final, sem os gols e sem jogos

### 2013

- jogos incompletos (só os resultados que a página traz)
- turno único de 12 clubes no 1º semestre de 2013 (a Wikipédia chama de 2012–13); a última rodada (a 11ª) não tem resultados e a tabela da página é a de antes dela

### 2013/14

- ogol: 132 jogos casados (edição 79189 do ogol, 132 jogos)
- data diferente no ogol em 106 jogos (mais de 3 dias; fica a da RSSSF), por exemplo: NPA Anchors x Barrack Young Controllers: RSSSF 2013-10-30, ogol 2013-11-03; Keitrace FC x Mighty Blue Angels: RSSSF 2013-10-30, ogol 2013-11-03; LISCR FC x Jubilee FC: RSSSF 2013-10-30, ogol 2013-11-03; MC Breweries x Watanga FC: RSSSF 2013-10-30, ogol 2013-11-03
- decidido fora de campo — Mighty Blue Angels Jubilee FC (2014-03-17): awarded 0-3; abandoned at 0-1

### 2015

- jogos incompletos (só os resultados que a página traz)
- dois grupos de 6 (só parte dos jogos), a final entre os campeões dos grupos (Nimba United x LISCR, 0-0 e 0-0, 3-2 nos pênaltis) e o play-off do rebaixamento entre os 5ºs (Keitrace 2-0 MC Breweries)
- decidido fora de campo — LISCR FC LPRC Oilers (2015-06-28): awarded 3-0; abandoned at 1-1 in second half due to crowd trouble
- abandonado/suspenso, sem valer — Keitrace FC LISCR FC (2015-07-15): abandoned in 25' due to heavy rain

### 2016

- A RSSSF traz duas tabelas finais: a publicada ("Reported Final Table"), que é a classificação, e uma correção dela ("the above standings show a number of inconsistencies ... the correct final standings may look like this"), que fica fora: muda a campanha do Keitrace, do Mighty Dragons e do NPA Anchors, não a ordem.
- jogos incompletos (só os resultados que a página traz)
- o Invincible Eleven e o NPA Anchors ficaram sem licença; o NPA Anchors voltou em fevereiro, com 3 pontos a menos ("NPA Anchors 3 points deducted"), e o Invincible Eleven não quis jogar
- W.O./pontos para o visitante — ELWA United LPRC Oilers (2016-05-05): lt; probably 0-1; data entre 05/05/2016 e 08/05/2016 (a página dá só o intervalo)
- W.O./pontos para o mandante — Watanga FC Mighty Dragons (2016-05-05): bt; probably 4-0; data entre 05/05/2016 e 08/05/2016 (a página dá só o intervalo)
- W.O./pontos para o mandante — FC Fassell de Sanniquellie NPA Anchors (s/d): bt; probably 4-1
- W.O./pontos para o mandante — Nimba United Mighty Dragons (s/d): bt; probably 1-0
- W.O./pontos para o visitante — LISCR FC Watanga FC (s/d): lt; probably 1-2
- W.O./pontos para o mandante — LISCR FC Barrack Young Controllers (s/d): bt; probably 2-0
- W.O./pontos para o visitante — ELWA United Nimba United (s/d): lt; probably 0-2
- W.O./pontos para o mandante — Mighty Dragons Holder FC (s/d): bt; probably 1-0
- W.O./pontos para o visitante — NPA Anchors Barrack Young Controllers (2016-07-16): lt

### 2016/17

- A tabela de 10 de agosto ("Table at Conclusion of League") fica fora: o jogo LPRC Oilers x FC Fassell da 19ª rodada foi dado ao LPRC Oilers um mês depois do fim, e a tabela de 10 de setembro ("Final (?!) Table") é a que vale: o Mighty Barrolle cai no lugar do LPRC Oilers.
- ogol: 132 jogos casados (edição 125451 do ogol, 132 jogos)
- data diferente no ogol em 32 jogos (mais de 3 dias; fica a da RSSSF), por exemplo: MC Breweries x LISCR FC: RSSSF 2017-02-02, ogol 2017-01-24; LISCR FC x ELWA United: RSSSF 2017-03-04, ogol 2017-02-24; LPRC Oilers x Watanga FC: RSSSF 2017-03-16, ogol 2017-03-12; Keitrace FC x MC Breweries: RSSSF 2017-03-16, ogol 2017-03-12
- decidido fora de campo — FC Fassell de Sanniquellie Watanga FC (2017-03-22): awarded 0-2; originally 2-0, Fassell fielded suspended player
- decidido fora de campo — Watanga FC FC Fassell de Sanniquellie (2017-04-14): awarded 2-0; originally 0-3, Fassell fielded suspended player
- decidido fora de campo — Mighty Barrolle FC Fassell de Sanniquellie (2017-05-31): awarded 2-0; originally 0-5, Fassell fielded suspended player
- decidido fora de campo — FC Fassell de Sanniquellie LISCR FC (2017-05-14): awarded 0-2; originally 1-1, Fassell fielded suspended player
- decidido fora de campo — Jubilee FC FC Fassell de Sanniquellie (2017-06-19): awarded 2-0; originally 0-1, Fassell fielded suspended player
- decidido fora de campo — LISCR FC MC Breweries (2017-06-26): awarded 2-0; originally 1-1, Breweries fielded suspended player
- decidido fora de campo — LPRC Oilers FC Fassell de Sanniquellie (2017-07-02): awarded 2-0 one month after end of season; originally 0-1
- decidido fora de campo — FC Fassell de Sanniquellie ELWA United (2017-08-09): awarded 3-0, ELWA dns

### 2018

- dois grupos de 5 (o FC Fassell de Sanniquellie e o Nimba FC desistiram três dias antes do começo) e a final entre os campeões dos grupos (Barrack Young Controllers 2-2 LPRC Oilers, 4-2 nos pênaltis); ninguém caiu nem subiu
- ogol: 41 jogos casados (edição 129811 do ogol, 41 jogos)

### 2019

- ogol: 132 jogos casados (edição 135665 do ogol, 132 jogos)
- data diferente no ogol — Small Town FC x NPA Anchors: RSSSF 2019-04-05, ogol 2019-03-29; fica a da RSSSF
- data diferente no ogol — LISCR FC x MC Breweries: RSSSF 2019-04-05, ogol 2019-03-29; fica a da RSSSF
- data diferente no ogol — NPA Anchors x Nimba FC: RSSSF 2019-06-26, ogol 2019-06-19; fica a da RSSSF
- data diferente no ogol — Jubilee FC x FC Fassell de Sanniquellie: RSSSF 2019-06-26, ogol 2019-06-19; fica a da RSSSF
- data diferente no ogol — Jubilee FC x Small Town FC: RSSSF 2019-04-07, ogol 2019-03-27; fica a da RSSSF
- data diferente no ogol — Keitrace FC x LISCR FC: RSSSF 2019-04-07, ogol 2019-03-27; fica a da RSSSF
- decidido fora de campo — Jubilee FC Small Town FC (2019-04-07): awarded 0-2; originally 2-1; Jubilee used ineligible player
- decidido fora de campo — Jubilee FC MC Breweries (2019-03-31): awarded 0-2; originally 0-0; Jubilee used ineligible player
- decidido fora de campo — Small Town FC Jubilee FC (2019-05-26): awarded 2-0, Jubilee showed late
- decidido fora de campo — Keitrace FC Small Town FC (2019-06-12): awarded 0-2, Keitrace arrived late

### 2019/20

- temporada parada pela Covid-19 e abandonada em 4 de maio de 2020 ("league suspended due to Covid-19 pandemic and abandoned on May 4")

### 2020/21

- ogol: 132 jogos casados (edição 154229 do ogol, 132 jogos)
- decidido fora de campo — Bea Mountain Nimba FC (2020-12-06): awarded 2-0, Nimba FC dns
- decidido fora de campo — Nimba United Small Town FC (2021-03-07): awarded 2-0, Small Town dns
- decidido fora de campo — Small Town FC Nimba FC (2021-03-14): awarded 2-0, Nimba FC dns
- decidido fora de campo — Small Town FC Mighty Barrolle (2021-04-18): awarded 0-2, Small Town dns

### 2021/22

- Nimba United 2-1 LPRC Oilers (6/1/2022) tem a nota "[awarded 3-0?]": a tabela da RSSSF conta o 2-1 de campo e a da Wikipédia o 3-0 dado; fica o 3-0 (a nota e a Wikipédia), e a classificação usa os números dos jogos (os pontos são os mesmos).
- Dois jogos do ogol ficam sem par: Freeport 0-3 LISCR e Watanga 0-0 Mighty Barrolle, com data de março de 2023 (um ano depois); a RSSSF tem Freeport FC 3-3 LISCR FC (27/3/2022) e Watanga FC 4-1 Mighty Barrolle (3/4/2022), e a tabela fecha com eles.
- Os play-offs do rebaixamento entram (só clubes da 1ª divisão): o 1º entre o 9º e o 10º (MC Breweries 0-2 Invincible Eleven e Invincible Eleven 2-3 MC Breweries, 4-3 no total: o Invincible Eleven fica) e o 2º, um triangular entre o MC Breweries e os dois últimos (Heaven Eleven e Sandi FC ficam, o MC Breweries cai).
- ogol: 130 jogos casados (edição 166135 do ogol, 132 jogos)
- tabela publicada x jogos — liber2022:28: Nimba United tabela [22, 10, 2, 10, 31, 38] jogos [22, 10, 2, 10, 32, 37] — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)
- tabela publicada x jogos — liber2022:28: LPRC Oilers tabela [22, 8, 5, 9, 32, 26] jogos [22, 8, 5, 9, 31, 27] — a tabela da Wikipédia fecha com os jogos: erro de digitação da tabela da RSSSF (a classificação usa os números dos jogos)
- data diferente no ogol — Bea Mountain x Watanga FC: RSSSF 2022-03-27, ogol 2022-03-20; fica a da RSSSF
- data diferente no ogol — Nimba United x Invincible Eleven: RSSSF 2022-03-27, ogol 2022-03-20; fica a da RSSSF
- data diferente no ogol — MC Breweries x LPRC Oilers: RSSSF 2022-03-27, ogol 2022-03-20; fica a da RSSSF
- data diferente no ogol — Mighty Barrolle x Nimba Kwado: RSSSF 2022-03-27, ogol 2022-03-20; fica a da RSSSF
- data diferente no ogol — Heaven Eleven x Sandi FC: RSSSF 2022-03-27, ogol 2022-03-20; fica a da RSSSF
- data diferente no ogol — Nimba United x LISCR FC: RSSSF 2022-04-10, ogol 2023-03-19; fica a da RSSSF
- data diferente no ogol — Mighty Barrolle x Bea Mountain: RSSSF 2022-04-10, ogol 2023-03-19; fica a da RSSSF
- decidido fora de campo — LISCR FC Bea Mountain (2021-12-05): awarded 2-0; abandoned at 1-2 in 81' due to attack on referee by Bea Mountain player
- decidido fora de campo — Nimba United 2-1 LPRC Oilers (2022-01-06): awarded 3-0?
- decidido fora de campo — Sandi FC Invincible Eleven (2022-01-23): awarded 2-0, Invincible Eleven showed without player cards
- decidido fora de campo — Heaven Eleven LISCR FC (2022-01-30): awarded 0-2; Heaven Eleven failed to register match day squad

### 2022/23

- ogol: 182 jogos casados (edição 167508 do ogol, 182 jogos)
- O ogol troca o mandante e o visitante (mesma data e o placar trocado) em 5 jogos (Jubilee FC x Bea Mountain (2022-09-15); Jubilee FC x Heaven Eleven (2022-10-09); Jubilee FC x Sandi FC (2022-10-21); Invincible Eleven x Jubilee FC (2023-02-22); Bea Mountain x Heaven Eleven (2023-04-09)); fica o mando da RSSSF.
- placar diferente no ogol — FC Fassell x LPRC Oilers (2023-03-11): RSSSF 3-5, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Cece United x Invincible Eleven (2023-03-11): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Mighty Barrolle LPRC Oilers (2022-08-31): awarded 2-0; originally 0-2; Oilers fielded 3 ineligible players
- abandonado/suspenso, sem valer — Nimba Kwado Heaven Eleven (2022-09-07): abandoned at 0-0 at half-time
- abandonado/suspenso, sem valer — Watanga FC Bea Mountain (2022-09-06): abandoned at 0-0 in 26' due to torrential rain
- abandonado/suspenso, sem valer — LISCR FC Freeport FC (2022-10-09): abandoned at 0-0 in 52' due to power cut
- decidido fora de campo — Nimba United LPRC Oilers (2023-04-22): awarded 0-2, Nimba United forfeited

### 2023/24

- ogol: 182 jogos casados (edição 177589 do ogol, 182 jogos)
- O ogol troca o mandante e o visitante (mesma data e o placar trocado) em 1 jogo (Watanga FC x LISCR FC (2023-09-22)); fica o mando da RSSSF.
- placar diferente no ogol — Paynesville FC x LPRC Oilers (2024-03-03): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — NPA Anchors x Mighty Barrolle (2024-03-03): RSSSF 0-2, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — LPRC Oilers x NPA Anchors (2024-04-06): RSSSF 7-2, ogol 6-2; fica o da RSSSF
- abandonado/suspenso, sem valer — LPRC Oilers Cece United (2023-09-23): abandoned at 1-0 in 31' due to heavy rain
- abandonado/suspenso, sem valer — Freeport FC Bea Mountain (2024-01-27): abandoned at 0-0 in 57' due to insufficient light

### 2024/25

- ogol: 182 jogos casados (edição 191962 do ogol, 182 jogos)
- placar diferente no ogol — FC Fassell x Freeport FC (2024-11-06): RSSSF 5-0, ogol 6-0; fica o da RSSSF
- placar diferente no ogol — Freeport FC x Shaita FC (2025-02-28): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — FC Fassell x LISCR FC (2025-04-17): RSSSF 2-0, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Black Man Warrior x Paynesville FC (2025-04-20): RSSSF 4-0, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Heaven Eleven x Freeport FC: RSSSF 2024-11-27, ogol 2024-11-23; fica a da RSSSF
- data diferente no ogol — Mighty Barrolle x Black Man Warrior: RSSSF 2025-04-17, ogol 2025-04-09; fica a da RSSSF
- data diferente no ogol — Discoveries SA x Mighty Barrolle: RSSSF 2025-04-20, ogol 2025-04-12; fica a da RSSSF
- data diferente no ogol — Freeport FC x LISCR FC: RSSSF 2025-04-20, ogol 2025-04-12; fica a da RSSSF
- data diferente no ogol — Global Pharma x Invincible Eleven: RSSSF 2025-04-20, ogol 2025-04-12; fica a da RSSSF
- data diferente no ogol — Bea Mountain x Shaita FC: RSSSF 2025-04-20, ogol 2025-04-13; fica a da RSSSF
- data diferente no ogol — FC Fassell x LPRC Oilers: RSSSF 2025-04-20, ogol 2025-04-13; fica a da RSSSF
- data diferente no ogol — Paynesville FC x Freeport FC: RSSSF 2025-04-06, ogol 2025-01-24; fica a da RSSSF
- decidido fora de campo — Global Pharma Heaven Eleven (2024-11-30): awarded 2-0; not played, Heaven Eleven failed to register players
- abandonado/suspenso, sem valer — LPRC Oilers LISCR FC (2025-02-16): abandoned at 0-0 in first half injury time due to insufficient light

### 2025/26

- 28 jogos do Jubilee FC fora do pacote: incluído pela CAS depois da 9ª rodada e excluído depois da 24ª, com todos os resultados anulados ("excluded; all results annulled"); decisão do Guilherme (23/12): os jogos ficam de fora

