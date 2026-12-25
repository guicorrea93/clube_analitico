# Campeonato Beninense (1ª divisão) — coleta de dados

Gerado por `python coleta/ben-1/importar.py`. Pacote em `data/coleta/ben-1/pacote/`.

**Edições:** 49, de 1969 a 2025/26, como a lista de campeões da RSSSF (`beninchamp.html`, "Number of Championships (43)"): 43 com campeão e 6 sem campeão (2004, 2008/09, 2010/11, 2014/15, 2016 e 2019/20, abandonadas ou invalidadas). Temporadas como a RSSSF: ano civil de 1969 a 1999, em 2003, 2004, 2007, 2016, 2017 e 2021; duas metades nas outras. Pesquisa de 22/12/2026, aprovada pelo Guilherme em 23/12.

**Decisões do Guilherme (23/12, opção A em todas):** começa em 1969 (a era colonial do Daomé, 1949 a 1959, fica de fora); 2000 e 2000/01 ("no official championship") ficam de fora; as temporadas abandonadas ou invalidadas entram sem campeão, com a tabela da interrupção (ou da 1ª fase); 1999 (o "mini tournoi") é edição normal; a temporada de janeiro a agosto de 2021 é "2021"; em 2001/02, 2003 e 2005/06 a 1ª fase e a "Super-Ligue" (a fase final, com a tabela oficial; a tabela somada da RSSSF não é oficial); os 2 jogos de maio de 2005 e os resultados anulados da Police em 2018/19 ficam de fora; 2007 com a tabela oficial; 2025/26 com o "AS Sobemap".

**Fora do pacote:** a era colonial, 1975, 1976, 1977 e 1988 ("no competition"), 2000 e 2000/01, a 2026/27 (em andamento), as copas, a 2ª e a 3ª divisões e os torneios regionais.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1969 a 1997 só o campeão, com a ordem dos primeiros em 1982, 1996 e 1997; 1998, 2010/11 e 2011/12 só a tabela; jogos em 1999 e de 2001/02 em diante); ogol (Liga Benin: os jogos de 2009/10, 2014/15 e de 2018/19 em diante, para conferir data e placar); Wikipédia (as listas de campeões dos artigos en e fr, 2ª fonte do campeão, e as tabelas dos artigos de temporada em francês, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas ("were renamed", "changed name to", "new name for"). Regras em `coleta/ben-1/clubes_ben.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3 pontos por vitória em todos os anos com números). Jogo com só o vencedor conhecido ("bt", "lt") ou com vitória dada sem gols ("awarded 0-0 win to") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Adjidja FC | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Porto-Novo | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Cotonou | sem jogos (só o campeão) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Porto-Novo | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Porto-Novo | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Étoile Sportive de Porto-Novo | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dragons de l'Ouémé | sem jogos (só o campeão) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dragons de l'Ouémé | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Buffles du Borgou | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Adjidja FC | sem jogos (só o campeão) |
| 1982 | 5 | 0 (0) | 0 | 0 | 0 / 0 | Dragons de l'Ouémé | sem jogos (só a classificação incompleta) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dragons de l'Ouémé | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Lions de l'Atakora | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Requins de l'Atlantique | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dragons de l'Ouémé | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Requins de l'Atlantique | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dragons de l'Ouémé | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Requins de l'Atlantique | sem jogos (só o campeão) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Postel Sport | sem jogos (só o campeão) |
| 1992 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Buffles du Borgou | sem jogos (só o campeão) |
| 1993 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dragons de l'Ouémé | sem jogos (só o campeão) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dragons de l'Ouémé | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Toffa | sem jogos (só o campeão) |
| 1996 | 6 | 0 (0) | 0 | 0 | 0 / 0 | Mogas 90 | sem jogos (só a classificação incompleta) |
| 1997 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Mogas 90 | sem jogos (só a classificação incompleta) |
| 1998 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Dragons de l'Ouémé | sem jogos (só a tabela final) |
| 1999 | 12 | 15 (15) | 36 | 0 | 4 / 0 | Dragons de l'Ouémé | 4 grupos + mata-mata |
| 2001/02 | 18 | 176 (176) | 355 | 0 | 2 / 1 | Dragons de l'Ouémé | 2 grupos + fase final |
| 2003 | 18 | 176 (176) | 362 | 0 | 3 / 0 | Dragons de l'Ouémé | 2 grupos + fase final |
| 2004 | 18 | 141 (141) | 267 | 0 | 2 / 0 | — | temporada não terminada |
| 2005/06 | 17 | 221 (221) | 377 | 2 | 4 / 0 | Mogas 90 | 2 grupos + grupos do título e do rebaixamento |
| 2007 | 18 | 306 (306) | 553 | 0 | 1 / 0 | Tonnerre d'Abomey | pontos corridos |
| 2008/09 | 20 | 181 (181) | 284 | 0 | 2 / 0 | — | temporada não terminada |
| 2009/10 | 14 | 182 (182) | 360 | 0 | 1 / 0 | ASPAC | pontos corridos |
| 2010/11 | 14 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 2011/12 | 12 | 0 (0) | 0 | 0 | 0 / 0 | ASPAC | sem jogos (só a tabela final) |
| 2012/13 | 14 | 161 (161) | 254 | 0 | 1 / 0 | JA Kétou | pontos corridos |
| 2013/14 | 14 | 162 (162) | 222 | 0 | 1 / 0 | Buffles du Borgou | pontos corridos |
| 2014/15 | 14 | 70 (70) | 119 | 0 | 1 / 0 | — | temporada não terminada |
| 2016 | 14 | 84 (84) | 162 | 0 | 2 / 0 | — | temporada não terminada |
| 2017 | 19 | 180 (180) | 322 | 0 | 5 / 0 | Buffles du Borgou | 2 grupos + fase final |
| 2018/19 | 18 | 306 (306) | 542 | 0 | 1 / 0 | Buffles du Borgou | pontos corridos |
| 2019/20 | 16 | 152 (152) | 276 | 0 | 1 / 0 | — | temporada não terminada |
| 2021 | 34 | 485 (485) | 986 | 0 | 6 / 1 | Loto-Popo FC | 4 grupos + grupos do título e do rebaixamento + mata-mata |
| 2021/22 | 36 | 663 (663) | 1337 | 0 | 7 / 0 | Coton Sport de Ouidah | 4 grupos + grupos do título e do rebaixamento + mata-mata |
| 2022/23 | 36 | 580 (580) | 1125 | 0 | 7 / 0 | Coton Sport de Ouidah | 4 grupos + grupos do título e do rebaixamento |
| 2023/24 | 36 | 580 (580) | 1144 | 0 | 7 / 0 | Coton Sport de Ouidah | 4 grupos + grupos do título e do rebaixamento |
| 2024/25 | 35 | 581 (581) | 1071 | 2 | 1 / 1 | Dadjè FC | 2 grupos + mata-mata |
| 2025/26 | 18 | 306 (306) | 572 | 1 | 1 / 0 | AS Sobemap | pontos corridos |

## Conferência e correções, edição a edição

### 1969

- sem ocorrências

### 1970

- sem ocorrências

### 1971

- sem ocorrências

### 1972

- sem ocorrências

### 1973

- sem ocorrências

### 1974

- sem ocorrências

### 1978

- sem ocorrências

### 1979

- sem ocorrências

### 1980

- sem ocorrências

### 1981

- sem ocorrências

### 1982

- a página só traz os cinco primeiros da tabela final, sem os números

### 1983

- sem ocorrências

### 1984

- sem ocorrências

### 1985

- sem ocorrências

### 1986

- sem ocorrências

### 1987

- sem ocorrências

### 1989

- sem ocorrências

### 1990

- sem ocorrências

### 1991

- sem ocorrências

### 1992

- sem ocorrências

### 1993

- sem ocorrências

### 1994

- sem ocorrências

### 1995

- sem ocorrências

### 1996

- A classificação é só a ordem do "Championship Playoff" (Mogas 90, Dragons de l'Ouémé, Buffles du Borgou, Energie Sport, Postel Sport e o Toffa, desclassificado); os outros 10 clubes da 1ª fase (Olympic de Porto-Novo, Requins, ASACO, Vautour, Lions d'Atakora, Entente Forces Armées, Etoile de Porto-Novo, UNB, Panthères e Cheminots) ficam de fora: a página não dá a ordem deles.
- a página só traz os dois grupos da 1ª fase (sem números; os três primeiros de cada um se classificaram) e a ordem do "Championship Playoff" (o Toffa desclassificado), sem jogos

### 1997

- Os outros participantes (Requins, Energie Sport, Postel Sport, Lions d'Atakora, Etoile Porto-Novo e Buffles) e os rebaixados (Olympic de Porto-Novo e Entente Forces Armées) ficam de fora: a página não dá a ordem deles.
- a página só traz os três primeiros da tabela final (Mogas 90, Dragons de l'Ouémé e ASACO), sem os números, os outros participantes e os rebaixados (Olympic de Porto-Novo e Entente Forces Armées)

### 1998

- a RSSSF só traz a tabela ("Source: Africa Soccer"), sem jogos; os clubes não jogaram o mesmo número de jogos

### 1999

- "Mini Tournoi de Football", "to bridge a transition period until the resurrection of the league": 4 grupos de 3, semifinais e final; a disputa do 5º lugar (Variétés x UNB e Buffles x Postel) não tem placar na página e fica de fora
- W.O./pontos para o mandante — Dragons de l'Ouémé Requins de l'Atlantique (1999-11-24): bt
- W.O./pontos para o mandante — Mogas 90 ASACO (1999-11-24): bt

### 2001/02

- Divergências que ficam (sem terceira fonte; a tabela da Wikipédia fr do grupo B é de outra fonte, com outros números para quase todos os clubes): o Soleil FC tem 1 gol pró e 2 contra a mais nos jogos que na tabela, e o Vautours d'Ilacondji 1 gol pró e 2 contra a menos; não há jogo entre os dois cuja troca de placar feche as duas linhas.
- A fase final ("Super-Ligue") é a tabela oficial: os 8 só jogam contra os do outro grupo, e a tabela somada da RSSSF (com os confrontos da 1ª fase) não é oficial (decisão do Guilherme, 23/12).
- tabela publicada x jogos — benin02:350: Soleil FC tabela [16, 9, 2, 5, 19, 16] jogos [16, 9, 2, 5, 20, 18] — a Wikipédia traz [16, 10, 3, 3, 27, 12]
- tabela publicada x jogos — benin02:350: Vautours d'Ilacondji tabela [16, 6, 4, 6, 12, 15] jogos [16, 6, 4, 6, 11, 13] — a Wikipédia traz [16, 7, 2, 7, 21, 16]
- tabela benin02:455 fora da conferência: tabela não oficial da RSSSF ("(Unofficial) Table including head-to-head preliminary round"), que soma os jogos da 1ª fase entre os 8 da fase final: não vale (decisão do Guilherme, 23/12)
- decidido fora de campo — Postel Sport Cavaliers de Parakou (2002-02-24): awarded 3-0 to Postel, Cavaliers dns
- decidido fora de campo — Buffles du Borgou ASACO (2002-03-03): awarded 3-0 to Buffles, ASACO dns
- decidido fora de campo — Cavaliers de Parakou Étoile Sportive de Porto-Novo (2002-04-14): awarded 3-0 to Cavaliers, Etoile dns
- decidido fora de campo — Vautours d'Ilacondji Tatapouranou (2001-10-14): awarded 3-0 win to Vautour, originally 1-0
- decidido fora de campo — Lions de l'Atakora Tatapouranou (2001-10-21): awarded 3-0 win to Lions, originally draw
- decidido fora de campo — UAC Tatapouranou (2001-11-04): awarded 3-0 win to UNB; originally 1-0
- decidido fora de campo — Requins de l'Atlantique Avrankou Omnisport (2001-12-16): awarded 3-0 win to Requins; ASJA dns
- decidido fora de campo — Tatapouranou Tonnerre d'Abomey (2001-11-11): awarded 3-0 win to Tonnerre; originally 2-1
- decidido fora de campo — Tatapouranou Dragons de l'Ouémé (2001-11-18): awarded 0-3 win to Dragons; originally 0-2
- W.O./pontos para o visitante — Tatapouranou Lions de l'Atakora (2002-02-24): win without goals given to Lions, Tatapouranou dns
- decidido fora de campo — Requins de l'Atlantique Vautours d'Ilacondji (2002-04-28): awarded 3-0 win to Requins; Vautours dns
- decidido fora de campo — Tatapouranou Requins de l'Atlantique (2002-04-14): awarded 3-0 win to Tatapouranou; Requins dns
- decidido fora de campo — UAC Lions de l'Atakora (2002-04-21): awarded 3-0 win to UNB; Lions dns

### 2003

- A fase final ("Super-Division") é a tabela oficial: os 8 só jogam contra os do outro grupo (decisão do Guilherme, 23/12).
- corrigido — Panthères de Djougou x ASACO (2003-10-24): a vitória dada ao Panthères (3-0, "ASACO forfeited") não valeu: o jogo foi remarcado ("but later rescheduled") e a tabela conta o 0-1
- corrigido — JA Kétou x Cavaliers de Parakou (2003-10-27): derrota por 0-3 dada aos dois ("awarded 0-3 loss to both teams; referees dns"): a tabela conta 3 gols contra de cada um
- decidido fora de campo — Dragons de l'Ouémé Panthères de Djougou (2003-10-30): awarded 3-0; Panthères forfait
- decidido fora de campo — Dragons de l'Ouémé Cavaliers de Parakou (2003-10-15): awarded 3-0; Cavaliers forfait
- decidido fora de campo — Avrankou Omnisport Vautours d'Ilacondji (2003-10-18): awarded 3-0; Vautours forfait
- decidido fora de campo — JA Kétou Cavaliers de Parakou (2003-10-27): awarded 0-3 loss against both teams; referees dns
- decidido fora de campo — Lions de l'Atakora Vautours d'Ilacondji (2003-10-26): awarded 3-0; Vautours forfait
- decidido fora de campo — Dragons de l'Ouémé Lions de l'Atakora (2003-12-28): awarded 3-0; Lions forfait

### 2004

- a "Super-Ligue" (a fase final) foi cancelada pela federação e o título não foi dado: fica a 1ª fase completa
- decidido fora de campo — Panthères de Djougou Dynamo de Parakou (2004-06-13): awarded 0-3; originally 0-0; Panthères forgot one player card
- decidido fora de campo — ASACO Dragons de l'Ouémé (2004-06-27): awarded 0-3; originally 0-0; ASACO fielded inelegible player
- decidido fora de campo — Postel Sport ASACO (2004-06-30): awarded 3-0; originally 1-2; ASACO fielded inelegible player
- decidido fora de campo — ASACO Vautours d'Ilacondji (2004-07-11): awarded 0-3; originally 2-0; ASACO fielded inelegible player
- decidido fora de campo — ASACO JA Kétou (2004-07-15): awarded 0-3; originally 3-0; ASACO fielded inelegible player
- decidido fora de campo — UAC ASACO (2004-08-15): awarded 3-0; ASACO forgot four players cards
- decidido fora de campo — UAC Panthères de Djougou (2004-08-26): awarded 3-0; abandoned at 1-1 in 75 as Panthères walked off when a penalty was given to UNB
- decidido fora de campo — Avrankou Omnisport Tonnerre d'Abomey (2004-10-14): awarded 3-0; Tonnerre forfeit

### 2005/06

- A fase final ("Super-League") é a tabela oficial (10 clubes, os 4 ou 5 primeiros de cada grupo); o "Barrage" (os de baixo dos dois grupos, menos o Vautours, que desistiu) é o grupo do rebaixamento. As tabelas da página vêm "w/o some goals" e com jogos não disputados ("---") nas duas fases.
- os 2 jogos de maio de 2005 (Dynamo 0-0 Energie e JAM 0-1 Postel, a 1ª rodada "as originally announced") foram anulados e ficam de fora: a temporada recomeçou em novembro; os jogos do Vautours d'Hillacondji, que desistiu na 1ª fase com os resultados anulados, também ficam de fora
- 8 jogos do Vautours d'Ilacondji fora do pacote: desistiu na 1ª fase ("Withdrew") e os jogos dele foram anulados ("[annulled]"); a tabela da Poule A não o conta
- W.O./pontos para o mandante — JA Kétou Tonnerre d'Abomey (2005-11-05): win without goals given to JSP, forfait Tonnerre
- W.O./pontos para o mandante — Dynamo de Parakou Mambas Noirs (2005-11-05): win without goals given to Dynamo, forfait Mambas
- W.O./pontos para o mandante — Buffles du Borgou Avrankou Omnisport (2005-11-23): win without goals given to Buffles, forfait Avrankou
- W.O./pontos para o mandante — Buffles du Borgou Postel Sport (2005-12-04): win without goals given to Buffles, forfait Postel
- W.O./pontos para o visitante — JA Missérété Avrankou Omnisport (2005-12-18): lt
- W.O./pontos para o mandante — Panthères de Djougou Postel Sport (2005-12-24): win without goals given to Panthères, forfait Postel
- W.O./pontos para o visitante — Soleil FC Avrankou Omnisport (s/d): lt
- abandonado/suspenso, sem valer — JA Missérété Panthères de Djougou (2005-12-28): 2-1, abd at 70'
- abandonado/suspenso, sem valer — Espoir de Savalou USC (2006-01-07): 0-0, abd at 70' due to rain
- W.O./pontos para o mandante — JA Kétou Mambas Noirs (2006-01-11): win without goals given to JSP, forfait Mambas
- W.O./pontos para o visitante — USC Avrankou Omnisport (2006-01-18): lt; data entre 18/01/2006 e 19/01/2006 (a página dá só o intervalo)
- W.O./pontos para o mandante — Soleil FC Buffles du Borgou (2006-05-11): win without goals given to Soleil, forfait Buffles
- W.O./pontos para o mandante — Panthères de Djougou Mogas 90 (2006-05-11): win without goals given to Panthères, forfait Mogas 90
- W.O./pontos para o visitante — UAC Dragons de l'Ouémé (2006-06-15): win without goals given to Dragons, forfait UNB
- W.O./pontos para o mandante — Buffles du Borgou Requins de l'Atlantique (2006-05-18): win without goals given to Buffles, forfait Requins
- W.O./pontos para o mandante — Soleil FC Requins de l'Atlantique (2006-06-03): win without goals given to Soleil, forfait Requins
- W.O./pontos para o mandante — Buffles du Borgou Avrankou Omnisport (2006-06-04): win without goals given to Buffles, forfait Avrankou
- W.O./pontos para o mandante — Espoir de Savalou JA Missérété (2006-03-08): win without goals given to Espoir, forfait JA Missérété
- W.O./pontos para o mandante — Dynamo de Parakou JA Missérété (2006-04-01): win without goals given to Dynamo, forfait JA Missérété
- W.O./pontos para o mandante — Tonnerre d'Abomey Postel Sport (2006-04-19): win without goals given to Tonnerre, forfait Postel

### 2007

- a classificação é a tabela oficial da página ("Official Final Table", sem os gols: só o saldo), com resultados dados fora de campo que faltam na lista de jogos ("presumably 3 matches were awarded 0-0 losses against both teams"); os jogos são conferidos com a tabela calculada pela RSSSF ("based on reported results"). Espoir e JAM caíram, mas "eventually no clubs were relegated"
- corrigido — Panthères de Djougou x Tonnerre d'Abomey (2007-05-20): abandonado com 1-1 e dado ao Tonnerre ("match awarded 0-0 to Tonnerre"): vitória sem gols, como a tabela conta
- corrigido — Espoir de Savalou x Buffles du Borgou (2007-08-12): abandonado com 1-0 aos 16', o Buffles saiu de campo ("to be awarded 0-0 to Espoir"): vitória sem gols do Espoir, como a tabela conta
- W.O./pontos para o mandante — JA Missérété Mambas Noirs (2007-01-20): placar em campo 1-1; win without goals given to JA Missérété
- W.O./pontos para o visitante — Panthères de Djougou Espoir de Savalou (2007-01-21): placar em campo 1-0; win without goals given to Espoir; Panthères fielded ineligible players
- W.O./pontos para o mandante — JA Kétou Dragons de l'Ouémé (2007-01-21): win without goals given to JS Pobè; Dragons dns
- W.O./pontos para o visitante — Panthères de Djougou Dynamo de Parakou (2007-01-31): placar em campo 1-1; win without goals given to Dynamo Parakou; Panthères fielded ineligible players
- W.O./pontos para o visitante — Requins de l'Atlantique Soleil FC (2007-01-31): placar em campo 3-1; win without goals given to Soleil; Requins fielded ineligible players
- W.O./pontos para o visitante — Dynamo d'Abomey Avrankou Omnisport (2007-02-01): placar em campo 2-1; win without goals given to Avrankou; Dynamo Abomey fielded ineligible players
- W.O./pontos para o mandante — Buffles du Borgou Panthères de Djougou (2007-02-04): placar em campo 1-1; win without goals given to Buffles; Panthères fielded ineligible players
- W.O./pontos para o visitante — Requins de l'Atlantique USC (2007-02-04): placar em campo 1-1; win without goals given to Cheminots; Requins fielded ineligible players
- W.O./pontos para o mandante — JA Kétou Dynamo d'Abomey (2007-02-04): placar em campo 1-1; win without goals given to JS Pobè; Dynamo Abomey fielded ineligible players
- W.O./pontos para o visitante — Panthères de Djougou Energie FC (2007-02-14): placar em campo 1-0; win without goals given to Energie; Panthères fielded ineligible players
- W.O./pontos para o visitante — Requins de l'Atlantique Dragons de l'Ouémé (2007-02-14): placar em campo 1-0; win without goals given to Dragons; Requins fielded ineligible players
- W.O./pontos para o visitante — Dynamo d'Abomey UAC (2007-02-14): placar em campo 2-1; win without goals given to UN Bénin; Dynamo Abomey fielded ineligible players
- W.O./pontos para o mandante — AS Oussou Saka Requins de l'Atlantique (2007-02-17): placar em campo 2-2; win without goals given to ASOS; Requins fielded ineligible players
- W.O./pontos para o mandante — USC Panthères de Djougou (2007-02-25): placar em campo 2-2; win without goals given to Cheminots; Panthères fielded ineligible players
- W.O./pontos para o visitante — Dynamo d'Abomey Requins de l'Atlantique (2007-02-25): placar em campo 1-1; win without goals given to Requins; Dynamo Abomey fielded ineligible players
- W.O./pontos para o mandante — Dragons de l'Ouémé Panthères de Djougou (2007-03-04): placar em campo 0-0; win without goals given to Dragons; Panthères fielded ineligible players
- W.O./pontos para o visitante — Tonnerre d'Abomey UAC (2007-03-04): placar em campo 2-1; win without goals given to UN Bénin; Tonnerre fielded ineligible players
- W.O./pontos para o mandante — Avrankou Omnisport Dynamo de Parakou (2007-03-14): win without goals given to Avrankou; Dynamo Parakou dns
- decidido fora de campo — Dynamo d'Abomey Panthères de Djougou (2007-03-18): placar em campo 0-0; awarded 0-0 loss against both; Dynamo Abomey and Panthères fielded ineligible players
- W.O./pontos para o visitante — Tonnerre d'Abomey JA Missérété (2007-03-22): placar em campo 4-0; win without goals given to JA Missérété; Tonnerre fielded ineligible players
- W.O./pontos para o mandante — Dragons de l'Ouémé Dynamo d'Abomey (2007-04-11): placar em campo 0-2; win without goals given to Dragons; Dynamo Abomey fielded ineligible players
- W.O./pontos para o mandante — AS Oussou Saka Dynamo d'Abomey (2007-04-15): placar em campo 1-1; win without goals given to ASOS; Dynamo Abomey fielded ineligible players
- W.O./pontos para o visitante — Panthères de Djougou Tonnerre d'Abomey (2007-05-20): abd at 1-1; match awarded 0-0 to Tonnerre
- W.O./pontos para o mandante — Panthères de Djougou Dynamo d'Abomey (2007-07-11): win without goals given to Panthères; forfait Dynamo Abomey
- W.O./pontos para o visitante — Mogas 90 Tonnerre d'Abomey (2007-07-12): placar em campo 2-1; win without goals given to Tonnerre; Mogas 90 fielded ineligible players
- W.O./pontos para o mandante — Buffles du Borgou JA Kétou (2007-07-15): win without goals given to Buffles; forfait JSP
- W.O./pontos para o mandante — JA Kétou Soleil FC (2007-08-05): win without goals given to JSP; forfait Soleil
- W.O./pontos para o mandante — USC JA Kétou (2007-08-08): win without goals given to Cheminots; forfait JSP
- W.O./pontos para o mandante — Requins de l'Atlantique Panthères de Djougou (2007-08-12): win without goals given to Requins; forfait Panthères
- W.O./pontos para o mandante — Espoir de Savalou Buffles du Borgou (2007-08-12): abandoned at 1-0 in 16', Buffles walked off; to be awarded 0-0 to Espoir
- W.O./pontos para o mandante — JA Missérété JA Kétou (2007-08-12): win without goals given to JA Missérété; forfait JS Pobè

### 2008/09

- o campeonato de transição foi declarado inválido em 2/7/2009 ("transitional championship, declared invalid")
- decidido fora de campo — Dynamo d'Abomey USC (2008-08-06): awarded 0-0 loss against both
- W.O./pontos para o visitante — Buffles du Borgou Avrankou Omnisport (2008-09-04): win without goals given to Avrankou, originally 1-1
- W.O./pontos para o mandante — ASPAC JA Missérété (2008-09-10): win without goals given to ASPAC, JAM showed late
- W.O./pontos para o visitante — Dynamo de Parakou AS Oussou Saka (2008-10-01): win without goals given to ASOS, originally 0-0
- W.O./pontos para o mandante — Avrankou Omnisport ASPAC (2008-10-12): win without goals given to Avrankou, originally 0-2
- W.O./pontos para o visitante — Panthères de Djougou Requins de l'Atlantique (2008-10-15): win without goals given to Requins, originally 1-0, Panthères fielded ineligible player
- W.O./pontos para o visitante — Espoir de Savalou JA Kétou (2008-10-15): win without goals given to JS Pobè, originally 2-0, Espoir fielded two ineligible players
- W.O./pontos para o visitante — Soleil FC Avrankou Omnisport (2008-10-30): win without goals given to Avrankou, originally 2-0
- W.O./pontos para o visitante — Espoir de Savalou Panthères de Djougou (2008-11-13): win without goals given to Panthères; abandoned at 1-0 in 39'
- abandonado/suspenso, sem valer — Avrankou Omnisport Requins de l'Atlantique (2008-11-13): abandoned at 1-1 in 75' due to light failure

### 2009/10

- ogol: 182 jogos casados (edição 11040 do ogol, 182 jogos)
- placar diferente no ogol — Avrankou Omnisport x Requins de l'Atlantique (2010-01-03): RSSSF 3-1, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — Requins de l'Atlantique x Avrankou Omnisport (2010-05-15): RSSSF 3-0, ogol 4-0; fica o da RSSSF
- placar diferente no ogol — Dragons de l'Ouémé x Buffles du Borgou (2010-05-22): RSSSF 1-2, ogol 2-1; fica o da RSSSF
- W.O./pontos para o visitante — Tonnerre d'Abomey Mogas 90 (2009-10-24): win without goals given to Mogas; originally 0-0

### 2010/11

- abandonado em abril de 2011 pelos conflitos entre clubes e a federação; a RSSSF só traz a tabela da interrupção, sem jogos

### 2011/12

- sem ocorrências

### 2012/13

- A lista da Wikipédia pt dá o "JS Cotonou" campeão; a RSSSF e as Wikipédias en e fr dão o JA Plateau (Pobè), hoje JA Kétou: é erro da pt (a lista dela não entra na conferência).
- não jogado — Buffles du Borgou Soleil FC (2013-02-13)
- não jogado — Soleil FC AS Police Républicaine (2012-11-24): forfait Soleil
- não jogado — AS Sobemap Soleil FC (2012-12-05)
- não jogado — AS Sobemap Loto-Popo FC (2013-02-09): players USS Kraké on strike
- abandonado/suspenso, sem valer — Panthères de Djougou Tonnerre d'Abomey (2013-05-22): abandoned due to rain

### 2013/14

- corrigido — Energie FC x Dragons de l'Ouémé (2014-04-30): a nota "later annulled" é do Avrankou x ASPAC, da linha de cima (a página põe o fim dela na coluna da direita): o 1-1 valeu, como a tabela conta
- W.O./pontos para o mandante — Ayéma d'Adjarra AS Police Républicaine (2014-01-05): win without goals given to Ayéma; originally 2-2
- W.O./pontos para o visitante — AS Oussou Saka Avrankou Omnisport (2014-04-05): win without goals given to Avrankou; ASOS dns
- não jogado — Loto-Popo FC Energie FC (2014-04-06): Adjobi dns
- não jogado — Panthères de Djougou JA Kétou (2014-04-06): JA Plateau dns
- W.O./pontos para o visitante — Dragons de l'Ouémé Tonnerre d'Abomey (2014-04-06): win without goals given to Tonnerre; Dragons dns
- não jogado — Loto-Popo FC JA Kétou (2014-04-09)
- anulado — Ayéma d'Adjarra 1-0 Buffles du Borgou (2014-04-23): annulled
- W.O./pontos para o visitante — Ayéma d'Adjarra Buffles du Borgou (2014-06-04): replay; win without goals given to Buffles; originally 1-0, Ayéma fielded suspended player
- abandonado/suspenso, sem valer — Avrankou Omnisport ASPAC (2014-04-30): abandoned at 0-0; result initially allowed to stand but later annulled

### 2014/15

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Dragons de l'Ouémé x AS Sobemap, 15/3/2015); fica o mando da RSSSF.
- O ogol traz o calendário inteiro (182 jogos), com "ADI" (adiado) nos que não foram jogados depois da interrupção: só os 68 jogados casam com a RSSSF.
- abandonado depois da 10ª rodada ("season abandoned"); fica a tabela da interrupção
- ogol: 68 jogos casados (edição 80272 do ogol, 182 jogos)
- corrigido — JS Agonlin x ASPAC (2015-01-25): "result for JSA stood but awarded 0-1 loss against ASPAC": empate para o JSA e derrota por 0-1 para o ASPAC, como a tabela conta
- corrigido — Mogas 90 x Ayéma d'Adjarra (2015-01-25): "result for Mogas stood but awarded 0-2 loss against Ayéma": empate para o Mogas 90 e derrota por 0-2 para o Ayéma, como a tabela conta
- decidido fora de campo — JS Agonlin 1-1 ASPAC (2015-01-25): result for JSA stood but awarded 0-1 loss against ASPAC as they fielded ineligible players
- decidido fora de campo — Mogas 90 2-2 Ayéma d'Adjarra (2015-01-25): result for Mogas stood but awarded 0-2 loss against Ayéma as they fielded ineligible players
- decidido fora de campo — Ayéma d'Adjarra JS Agonlin (2015-01-28): awarded 0-3; originally 1-0, Ayéma fielded ineligible players
- decidido fora de campo — Tonnerre d'Abomey Ayéma d'Adjarra (2015-02-01): awarded 3-0, Ayéma did not show licenses (3 points deducted)
- abandonado/suspenso, sem valer — JS Agonlin Buffles du Borgou (2015-03-15): abandoned at 1-1 due to rain

### 2016

- abandonado antes da fase final ("abandoned"); fica a 1ª fase completa
- tabela benin2016:303 fora da conferência: tabela da fase final, que não começou ("season abandoned before start final stage"): os 8 classificados com 0 jogos
- W.O./pontos para o mandante — AS Police Républicaine Tonnerre d'Abomey (2016-04-06): win without goals given to Police; Tonnerre dns
- W.O./pontos para o visitante — Tonnerre d'Abomey Mogas 90 (2016-04-10): win without goals given to Mogas; Tonnerre dns
- W.O./pontos para o visitante — Energie FC Mogas 90 (2016-04-24): win without goals given to Mogas; originally 1-0, Energie fielded ineligible player

### 2017

- sem ocorrências

### 2018/19

- os jogos da AS Police, desclassificada depois de dois W.O. com todos os resultados anulados, ficam de fora (decisão do Guilherme, 23/12); vale a tabela oficial, de 18 clubes
- ogol: 306 jogos casados (edição 135652 do ogol, 306 jogos)
- 18 jogos do AS Police Républicaine fora do pacote: desclassificada depois de dois W.O. ("disqualified; all results annulled", 14 jogos); a tabela oficial não a conta
- decidido fora de campo — JS Pobè Béké FC (2019-06-09): awarded 0-3; abandoned at 0-1 due to pitch invasion

### 2019/20

- suspenso pela Covid-19 e anulado em 29/6/2020: sem campeão, sem acesso e sem rebaixamento; fica a tabela da interrupção
- ogol: 151 jogos casados (edição 150098 do ogol, 240 jogos)

### 2021

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (AS Police Républicaine x ASPAC, 31/1/2021); fica o mando da RSSSF.
- Divergência que fica (sem terceira fonte): o Réal Sport tem 1 gol pró e 1 contra a mais na tabela do grupo A/B da "Super Ligue Suite" que nos jogos; o jogo dele da 10ª rodada ("Réal Sport drw Dadjè") não tem placar na página ("[*] missing goals round 10").
- 34 clubes (os da 1ª e da 2ª divisões de 2019/20) em 4 zonas; os 3 primeiros de cada zona jogam a "Super Ligue Pro" (o título) e os outros a "Super Ligue Suite" (2 grupos e a final entre os primeiros); "all clubs remain at the top level for 2021/22"
- ogol: 483 jogos casados (edição 159964 do ogol, 484 jogos)
- tabela publicada x jogos — benin2021:940: Réal Sport de Parakou tabela [10, 0, 4, 6, 4, 12] jogos [10, 0, 4, 6, 3, 11] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela benin2021:1180 fora da conferência: tabela do grupo A/B da "Super Ligue Suite" depois da 9ª rodada (de 12): não é a final
- tabela benin2021:1194 fora da conferência: tabela do grupo C/D da "Super Ligue Suite" depois da 9ª rodada (de 12): não é a final
- data diferente no ogol — Espoir de Savalou x Dynamo d'Abomey: RSSSF 2021-04-04, ogol 2021-03-25; fica a da RSSSF
- decidido fora de campo — Energie FC Tonnerre d'Abomey (2021-02-20): awarded 3-0; Tonnerre dns
- W.O./pontos para o mandante — Energie FC Coton Sport de Ouidah (2021-06-09): bt
- W.O./pontos para o visitante — AS Cavaliers de Nikki Tonnerre d'Abomey (2021-06-10): lt
- W.O./pontos para o visitante — Panthères de Djougou Dynamo d'Abomey (2021-06-10): lt; by 1 goal
- W.O./pontos para o mandante — Espoir de Savalou Dynamique de Djougou (2021-06-10): bt
- W.O./pontos para o visitante — Soleil FC AS Sobemap (2021-06-10): lt; by 2 goals?

### 2021/22

- ogol: 479 jogos casados (edição 161580 do ogol, 480 jogos)
- placar diferente no ogol — Energie FC x Tonnerre d'Abomey (2021-11-13): RSSSF 1-0, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Soleil FC x Energie FC (2021-11-27): RSSSF 3-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — JA Kétou x AS Sobemap (2022-01-30): RSSSF 2-4, ogol 2-5; fica o da RSSSF
- data diferente no ogol — Espoir de Savalou x Buffles du Borgou: RSSSF 2022-05-18, ogol 2022-05-22; fica a da RSSSF
- data diferente no ogol — Aïnonvi FC x Djèffa FC: RSSSF 2022-05-18, ogol 2022-05-22; fica a da RSSSF
- data diferente no ogol — Dadjè FC x Béké FC: RSSSF 2022-05-18, ogol 2022-05-22; fica a da RSSSF
- data diferente no ogol — JS Pobè x Coton Sport de Ouidah: RSSSF 2022-05-18, ogol 2022-05-22; fica a da RSSSF
- placar diferente no ogol — AS Cotonou x AS Cavaliers de Nikki (2022-06-01): RSSSF 1-0, ogol 2-0; fica o da RSSSF
- abandonado/suspenso, sem valer — ASPAC Aziza FC (2021-11-07): abandoned at 2-1 in 55' due to heavy rain
- decidido fora de campo — Djèffa FC Avrankou Omnisport (2021-11-20): awarded 3-0, Avrankou forfeited
- decidido fora de campo — Béké FC Réal Sport de Parakou (2021-12-19): awarded 3-0; originally 0-0
- abandonado/suspenso, sem valer — Aïnonvi FC Buffles du Borgou (2022-05-21): abandoned in 20' due to unplayable pitch
- decidido fora de campo — AS Takunnin Damissa FC (2022-05-28): awarded 0-3; abandoned at 0-1 at half-time due to attack on referees
- decidido fora de campo — Dynamique de Djougou Dynamo de Parakou (2022-05-29): awarded 3-0; abandoned at 2-2 in 88', Parakou walked off
- decidido fora de campo — Aziza FC AS Oussou Saka (2022-06-11): awarded 3-0; abandoned at 2-1 due to attack ASOS players on referees

### 2022/23

- ogol: 478 jogos casados (edição 169987 do ogol, 480 jogos)
- placar diferente no ogol — Adjidja FC x Aïnonvi FC (2022-11-27): RSSSF 1-2, ogol 2-3; fica o da RSSSF
- placar diferente no ogol — Bani Gansè FC x Dragons de l'Ouémé (2023-03-11): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Bani Gansè FC x ASPAC (2023-05-17): RSSSF 2-0, ogol 1-2; fica o da RSSSF
- decidido fora de campo — Adjidja FC Avrankou Omnisport (2023-04-01): awarded 3-0; abandoned at 3-1 due to aggression against assistant referee

### 2023/24

- O ogol troca o adversário do Requins de l'Atlantique em 25/11/2023 ("Requins 2-1 AS Cotonou"; a RSSSF: Requins 2-1 Aïnonvi FC): fica a RSSSF.
- O ogol dá 0-0 em 37 jogos (de fevereiro a junho de 2024) que a RSSSF tem com outro placar, e outro placar em mais 9: o 0-0 é o que o ogol põe nos jogos sem resultado. Fica a RSSSF, cuja soma dos jogos fecha com todas as tabelas da temporada.
- ogol: 579 jogos casados (edição 179548 do ogol, 580 jogos)
- placar diferente no ogol — Espoir de Savalou x AS Cotonou (2024-02-10): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — ASPAC x Dadjè FC (2024-03-23): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Ayéma d'Adjarra x Bani Gansè FC (2024-03-24): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Hodio FC x Panthères de Djougou (2024-03-30): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Cavaliers de Nikki x Ayéma d'Adjarra (2024-03-30): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dynamique de Djougou x Abeilles de Parakou (2024-03-31): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Soleil FC x Béké FC (2024-03-31): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — JA Kétou x Aïnonvi FC (2024-03-31): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Coton Sport de Ouidah x Bani Gansè FC (2024-04-03): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Requins de l'Atlantique x Damissa FC (2024-04-27): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Cavaliers de Nikki x Coton Sport de Ouidah (2024-04-28): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Adjidja FC x Avrankou Omnisport (2024-05-04): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — ASVO x Aïnonvi FC (2024-05-04): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Soleil FC x Dynamo de Parakou (2024-05-05): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Abeilles de Parakou x Dynamique de Djougou (2024-05-11): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Béké FC x Soleil FC (2024-05-11): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dynamo de Parakou x Réal Sport de Parakou (2024-05-11): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Panthères de Djougou x Hodio FC (2024-05-11): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dadjè FC x ASPAC (2024-05-11): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Bani Gansè FC x Ayéma d'Adjarra (2024-05-11): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Aïnonvi FC x JA Kétou (2024-05-12): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — ASVO x Adjidja FC (2024-05-12): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Ayéma d'Adjarra x AS Cotonou (2024-05-18): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Ayéma d'Adjarra x Coton Sport de Ouidah (2024-05-22): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Damissa FC x Dadjè FC (2024-05-22): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Loto-Popo FC x Bani Gansè FC (2024-05-22): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Cavaliers de Nikki x ASPAC (2024-05-26): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dragons de l'Ouémé x Dynamo d'Abomey (2024-06-01): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Requins de l'Atlantique x AS Cavaliers de Nikki (2024-06-01): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dadjè FC x Ayéma d'Adjarra (2024-06-02): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Damissa FC x Coton Sport de Ouidah (2024-06-02): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Takunnin x AS Cotonou (2024-06-02): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Sobemap x Damissa FC (2024-06-12): RSSSF 1-2, ogol 1-3; fica o da RSSSF
- placar diferente no ogol — AS Cotonou x Dragons de l'Ouémé (2024-06-15): RSSSF 1-2, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — AS Cavaliers de Nikki x Espoir de Savalou (2024-06-15): RSSSF 1-1, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — AS Takunnin x Dynamo d'Abomey (2024-06-15): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Dadjè FC x AS Cavaliers de Nikki (2024-06-19): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Damissa FC x Dynamo d'Abomey (2024-06-19): RSSSF 2-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Espoir de Savalou x Bani Gansè FC (2024-06-19): RSSSF 0-2, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Requins de l'Atlantique x Ayéma d'Adjarra (2024-06-19): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Cotonou x Espoir de Savalou (2024-06-22): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Ayéma d'Adjarra x Damissa FC (2024-06-22): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Bani Gansè FC x JS Pobè (2024-06-22): RSSSF 3-1, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — Coton Sport de Ouidah x Dadjè FC (2024-06-23): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dragons de l'Ouémé x AS Cavaliers de Nikki (2024-06-22): RSSSF 3-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dynamo d'Abomey x Requins de l'Atlantique (2024-06-22): RSSSF 2-2, ogol 0-1; fica o da RSSSF
- decidido fora de campo — JS Pobè JS Ouidah (2023-11-08): awarded 3-0; abandoned at 2-1, JS Ouidah walked off

### 2024/25

- Divergência que fica (sem terceira fonte): o Coton Sport de Ouidah tem 2 gols pró e 2 contra a mais na tabela da Zona B que nos jogos (talvez o 1-1 anulado contra o JS Ouidah, "[1-1]", contado pela página, e mais um gol de cada lado em outro jogo).
- O ogol usa o código do antigo US Kraké (o AS Sobemap) para o USS Kraké novo, e chama o AS Sobemap de "USSK" (2024/25 e 2025/26).
- O ogol dá 0-0 em 35 jogos que a RSSSF tem com outro placar, e outro placar em mais 19 (quase sempre com menos gols): fica a RSSSF, cuja soma dos jogos fecha com as duas tabelas (menos a linha do Coton Sport). Os jogos do JS Ouidah, anulados, o ogol marca "ANU".
- 2 zonas de 18 (a Zona B com 17 depois da exclusão do JS Ouidah, rebaixado à 3ª divisão no meio da temporada com todos os resultados anulados: os jogos dele ficam de fora, como os da Police em 2018/19) e a final entre os primeiros, decidida nos pênaltis
- ogol: 566 jogos casados (edição 195241 do ogol, 600 jogos)
- tabela publicada x jogos — benin2025:545: Coton Sport de Ouidah tabela [32, 16, 12, 4, 36, 18] jogos [32, 16, 12, 4, 34, 16] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- 17 jogos do JS Ouidah fora do pacote: rebaixado para a 3ª divisão depois do 1º turno por escalar jogadores irregulares ("all their results were annulled", 17 jogos); a tabela oficial não o conta
- placar diferente no ogol — Béké FC x Abeilles de Parakou (2024-09-28): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Takunnin x BOA de Sinendé (2024-09-28): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Requins de l'Atlantique x Aziza FC (2024-09-28): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Damissa FC x Réal Sport de Parakou (2024-09-29): RSSSF 3-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Espoir de Savalou x Dynamo de Parakou (2024-09-29): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Coton Sport de Ouidah x JA Kétou (2024-09-29): RSSSF 3-0, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Dynamo de Parakou x Bani Gansè FC (2024-10-05): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Hodio FC x Damissa FC (2024-10-06): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — BOA de Sinendé x Panthères de Djougou (2024-10-06): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — JA Kétou x Requins de l'Atlantique (2024-10-06): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Avrankou Omnisport x AS Cotonou (2024-10-06): RSSSF 3-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Damissa FC x Dynamo de Parakou (2024-10-16): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Espoir de Savalou x Béké FC (2024-10-16): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Bani Gansè FC x Abeilles de Parakou (2024-10-16): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dragons de l'Ouémé x ASPAC (2024-10-19): RSSSF 2-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — ASVO x JS Pobè (2024-10-19): RSSSF 2-2, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Abeilles de Parakou x AS Takunnin (2024-10-20): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Tonnerre d'Abomey x Réal Sport de Parakou (2024-10-26): RSSSF 2-1, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — AS Cotonou x AS Sobemap (2024-10-26): RSSSF 0-2, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Dynamo d'Abomey x Dynamo de Parakou (2024-10-27): RSSSF 3-1, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Bani Gansè FC x Espoir de Savalou (2024-10-27): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — JS Pobè x Adjidja FC (2024-10-27): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Réal Sport de Parakou x Buffles du Borgou (2024-11-02): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Béké FC x AS Takunnin (2024-11-03): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Espoir de Savalou x Damissa FC (2024-11-03): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Adjidja FC x Ayéma d'Adjarra (2024-11-03): RSSSF 0-1, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Aziza FC x Sitatunga FC (2024-11-03): RSSSF 3-1, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — Loto-Popo FC x Espoir de Savalou (2024-11-09): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — BOA de Sinendé x Réal Sport de Parakou (2024-11-10): RSSSF 4-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Bani Gansè FC x Loto-Popo FC (2024-11-17): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Damissa FC x Loto-Popo FC (2024-11-20): RSSSF 0-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Béké FC x Tonnerre d'Abomey (2024-11-20): RSSSF 0-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Espoir de Savalou x Buffles du Borgou (2024-11-20): RSSSF 0-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — USS Kraké x Ayéma d'Adjarra (2024-11-20): RSSSF 0-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Ayéma d'Adjarra x Requins de l'Atlantique (2024-12-09): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — USS Kraké x AS Police Républicaine (2024-12-15): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Béké FC x AS Cavaliers de Nikki (2025-01-11): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dynamo d'Abomey x Buffles du Borgou (2025-01-11): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Takunnin x Tonnerre d'Abomey (2025-01-11): RSSSF 5-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dragons de l'Ouémé x AS Sobemap (2025-01-11): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Cavaliers de Nikki x Espoir de Savalou (2025-01-18): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Réal Sport de Parakou x AS Takunnin (2025-01-18): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dynamo de Parakou x Béké FC (2025-01-18): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Abeilles de Parakou x Damissa FC (2025-01-18): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — USS Kraké x Requins de l'Atlantique (2025-01-18): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Aziza FC x AS Elite Sport de Godomey (2025-01-18): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Dynamique de Djougou x Loto-Popo FC (2025-01-19): RSSSF 2-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Tonnerre d'Abomey x Panthères de Djougou (2025-01-19): RSSSF 1-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — BOA de Sinendé x Dynamo d'Abomey (2025-01-19): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Hodio FC x Bani Gansè FC (2025-01-19): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Avrankou Omnisport x JS Pobè (2025-01-19): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Sitatunga FC x Ayéma d'Adjarra (2025-01-19): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Police Républicaine x Requins de l'Atlantique (2025-05-31): RSSSF 4-1, ogol 4-2; fica o da RSSSF
- placar diferente no ogol — AS Sobemap x Dragons de l'Ouémé (2025-06-01): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- abandonado/suspenso, sem valer — Tonnerre d'Abomey Loto-Popo FC (2025-05-17): abandoned at 0-0 in 18' due to unplayable pitch
- abandonado/suspenso, sem valer — Requins de l'Atlantique ASVO (2025-03-26): abandoned at 0-1 in 56' due to rain
- decidido fora de campo — Sitatunga FC ASVO (2025-04-06): awarded 0-3, no health personnel present

### 2025/26

- ogol: 306 jogos casados (edição 207030 do ogol, 306 jogos)
- placar diferente no ogol — Espoir de Savalou x Buffles du Borgou (2026-01-17): RSSSF 0-3, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — AS Sobemap x JS Pobè (2026-03-29): RSSSF 0-0, ogol 0-2; fica o da RSSSF
- data diferente no ogol — USS Kraké x Hodio FC: RSSSF 2026-04-14, ogol 2026-04-10; fica a da RSSSF

