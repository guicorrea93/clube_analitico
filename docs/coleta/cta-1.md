# Campeonato Centro-Africano (1ª divisão) — coleta de dados

Gerado por `python coleta/cta-1/importar.py`. Pacote em `data/coleta/cta-1/pacote/`.

**Edições:** 52, de 1968 a 2024/25, como a lista de campeões da RSSSF (`cafrchamp.html`, "since independence"; a Ligue de Bangui desde 2009): 49 com campeão e 1998, 2002 e 2019/20 sem campeão. Rótulos como as páginas da RSSSF: ano civil de 1968 a 2012 (mais a 1993/94, que a lista chama de 1994) e duas metades de 2013/14 em diante (a 2018/19, que a lista chama de 2019), menos a 2016, de ano civil, entre a 2015/16 e a 2016/17. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Decisões do Guilherme (24/12, opção A em todas):** de 2020/21 a 2023/24 a cta-1 é a Ligue de Bangui (a lista principal) e o Championnat National (lista à parte da RSSSF) fica de fora; 1998 (invalidado com duas rodadas por jogar) e 2002 (anulado, com o único jogo conhecido) entram sem campeão; 1969, 1970 e 1972 (a Wikipédia fr dá o Anges de Fatima, sem fonte) ficam de fora; a Super Ligue 2025/26 espera a página da RSSSF; os rótulos 1993/94, 2018/19 e 2015/16 das páginas; 2020/21 com os grupos e o playoff do título (o DFC8 campeão); 2003 e 2001 com o campeão declarado da lista; Olympique Réal = Réal Olympique Castel, Stade Centrafricain = SCAF Tocages, Sporting Club de Bangui = Publique Sportive Mouara = Sporting Moura, FC FDS = FACA, Anges de Fatima = ASDR (o Castel Foot separado do Olympique Réal); a era colonial (1958) fora.

**Fora do pacote:** 1958 (era colonial), 1969, 1970, 1972, 1987 e 2007 (campeão desconhecido), 2013 (cancelada antes de começar), 2014/15 ("not held"), o Championnat National de 2021 a 2024 e as zonas dele, a Coupe de l'Unité Nationale de 2025, a Super Ligue 2025/26, as copas e a 2ª divisão.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1968 a 1980, em 1983, de 1985 a 1992 e de 1995 a 1998 só o campeão; 1981, 1982, 1984, 2000, 2004 e 2011 só o topo da tabela ou a ordem; 1993, 1993/94, 2021/22 e 2024/25 a temporada inteira (2 jogos sem resultado em 1993, a 1993/94 até a 21ª rodada); os outros anos parte dos jogos, e 2017/18 e 2023/24 só a tabela final); ogol (Campeonato da Rep. Centro Africana: só os 3 jogos da fase final de 2003); Wikipédia (a lista de campeões do artigo en, e a do fr para a 2024/25, 2ª fonte do campeão; as tabelas dos artigos fr de 2010 e 2015/16, que copiam a RSSSF).

**Clubes:** todos de Bangui; o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas da RSSSF e pela decisão do Guilherme; nomes genéricos levam a cidade. Regras em `coleta/cta-1/clubes_cta.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993/94); onde a página só traz o topo, a classificação fica só com ele; onde só traz tabelas do meio da temporada, só o campeão da lista. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | US Cattin | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympique Réal de Bangui | sem jogos (só o campeão) |
| 1973 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympique Réal de Bangui | sem jogos (só o campeão) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Anges de Fatima | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympique Réal de Bangui | sem jogos (só o campeão) |
| 1976 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Tempête Mocaf | sem jogos (só o campeão) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade Centrafricain | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Anges de Fatima | sem jogos (só o campeão) |
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Olympique Réal de Bangui | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | TP USCA | sem jogos (só o campeão) |
| 1981 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Club de Bangui | sem jogos (só a classificação incompleta) |
| 1982 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Olympique Réal de Bangui | sem jogos (só a classificação incompleta) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Anges de Fatima | sem jogos (só o campeão) |
| 1984 | 5 | 0 (0) | 0 | 0 | 0 / 0 | AS Tempête Mocaf | sem jogos (só a classificação incompleta) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade Centrafricain | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Sporting Club de Bangui | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Anges de Fatima | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade Centrafricain | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Tempête Mocaf | sem jogos (só o campeão) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC FDS (Bangui) | sem jogos (só o campeão) |
| 1992 | 1 | 0 (0) | 0 | 0 | 0 / 0 | TP USCA | sem jogos (só o campeão) |
| 1993 | 12 | 130 (130) | 423 | 0 | 1 / 0 | AS Tempête Mocaf | pontos corridos |
| 1993/94 | 13 | 108 (108) | 345 | 0 | 1 / 0 | AS Tempête Mocaf | pontos corridos |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC FDS (Bangui) | sem jogos (só o campeão) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Tempête Mocaf | sem jogos (só o campeão) |
| 1997 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AS Tempête Mocaf | sem jogos (só o campeão) |
| 1998 | 0 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1999 | 4 | 4 (4) | 14 | 0 | 0 / 0 | AS Tempête Mocaf | jogos incompletos (só o playoff final) |
| 2000 | 10 | 1 (1) | 2 | 0 | 0 / 0 | Olympique Réal de Bangui | jogos incompletos (só um jogo) |
| 2001 | 1 | 6 (6) | 13 | 0 | 0 / 0 | Olympique Réal de Bangui | jogos incompletos (só seis jogos) |
| 2002 | 8 | 1 (1) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 2003 | 16 | 19 (19) | 65 | 0 | 0 / 0 | AS Tempête Mocaf | jogos incompletos (só parte dos jogos dos grupos e a fase final) |
| 2004 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Olympique Réal de Bangui | sem jogos (só a classificação incompleta) |
| 2005 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Anges de Fatima | sem jogos (só o campeão) |
| 2006 | 12 | 64 (64) | 108 | 0 | 0 / 0 | DFC8 | jogos incompletos (só os resultados que a página traz) |
| 2008 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Stade Centrafricain | sem jogos (só o campeão) |
| 2009 | 1 | 1 (1) | 0 | 0 | 0 / 0 | DFC8 | jogos incompletos (só um jogo, abandonado) |
| 2010 | 12 | 14 (14) | 36 | 0 | 0 / 0 | Olympique Réal de Bangui | jogos incompletos (só os resultados que a página traz) |
| 2011 | 12 | 0 (0) | 0 | 0 | 0 / 0 | DFC8 | sem jogos (só a classificação incompleta) |
| 2012 | 12 | 10 (10) | 17 | 0 | 0 / 0 | Olympique Réal de Bangui | jogos incompletos (só os resultados que a página traz) |
| 2013/14 | 12 | 95 (95) | 205 | 0 | 0 / 0 | AS Tempête Mocaf | jogos incompletos (só os resultados que a página traz) |
| 2015/16 | 12 | 33 (33) | 91 | 0 | 0 / 0 | DFC8 | jogos incompletos (só os resultados que a página traz) |
| 2016 | 12 | 78 (78) | 194 | 0 | 0 / 0 | Olympique Réal de Bangui | jogos incompletos (só os resultados que a página traz) |
| 2016/17 | 12 | 28 (28) | 76 | 0 | 0 / 0 | Olympique Réal de Bangui | jogos incompletos (só os resultados que a página traz) |
| 2017/18 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Stade Centrafricain | sem jogos (só a tabela final) |
| 2018/19 | 1 | 4 (4) | 14 | 0 | 0 / 0 | AS Tempête Mocaf | jogos incompletos (só quatro jogos) |
| 2019/20 | 12 | 48 (48) | 95 | 0 | 0 / 0 | — | temporada não terminada (jogos incompletos (só os resultados que a página traz)) |
| 2020/21 | 20 | 156 (156) | 517 | 0 | 0 / 0 | DFC8 | jogos incompletos (só os resultados que a página traz) |
| 2021/22 | 12 | 131 (131) | 358 | 0 | 1 / 0 | Olympique Réal de Bangui | pontos corridos |
| 2022/23 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Red Star de Bangui | sem jogos (só o campeão) |
| 2023/24 | 12 | 0 (0) | 0 | 0 | 0 / 0 | AS Tempête Mocaf | sem jogos (só a tabela final) |
| 2024/25 | 11 | 110 (110) | 289 | 0 | 1 / 0 | AS Tempête Mocaf | pontos corridos |

## Conferência e correções, edição a edição

### 1968

- a RSSSF não tem página da temporada: só o campeão da lista

### 1971

- a RSSSF não tem página da temporada: só o campeão da lista

### 1973

- a RSSSF não tem página da temporada: só o campeão da lista

### 1974

- a RSSSF não tem página da temporada: só o campeão da lista

### 1975

- a RSSSF não tem página da temporada: só o campeão da lista

### 1976

- a RSSSF não tem página da temporada: só o campeão da lista

### 1977

- a RSSSF não tem página da temporada: só o campeão da lista

### 1978

- a RSSSF não tem página da temporada: só o campeão da lista

### 1979

- a RSSSF não tem página da temporada: só o campeão da lista

### 1980

- a RSSSF não tem página da temporada: só o campeão da lista

### 1981

- a página da RSSSF (cafr81) só traz os três primeiros ("Top Final Table"), sem números: o USCA "1 point behind"

### 1982

- a página da RSSSF (cafr82) só traz os três primeiros ("Top Final Table"), sem números: o USCA e o Publique Sportive Mouara "1 point behind"

### 1983

- a página da RSSSF (cafr83) só traz a final da copa: da liga, só o campeão da lista

### 1984

- a página da RSSSF (cafr84) só traz os cinco primeiros com os pontos; o Tempête Mocaf e o Publique Sportive Mouara empatados com 31

### 1985

- a RSSSF não tem página da temporada: só o campeão da lista

### 1986

- a RSSSF não tem página da temporada: só o campeão da lista

### 1988

- a RSSSF não tem página da temporada: só o campeão da lista

### 1989

- a RSSSF não tem página da temporada: só o campeão da lista

### 1990

- a RSSSF não tem página da temporada: só o campeão da lista

### 1991

- a RSSSF não tem página da temporada: só o campeão da lista

### 1992

- a RSSSF não tem página da temporada: só o campeão da lista

### 1993

- temporada de dezembro de 1992 a setembro de 1993; dois jogos da última rodada (SCB x Pétroca e ASCOM x Anges de Fatima) não têm resultado na página e a tabela não os conta (21 jogos)
- W.O./pontos para o visitante — ASCOM Bangui TP USCA (1993-01-07): awarded 0-0 win to USCA; data entre 07/01/1993 e 10/01/1993 (a página dá só o intervalo)
- decidido fora de campo — AS Pétroca AC Voie Navigable (1993-02-25): Pétroca forfeited; awarded 0-3; data entre 25/02/1993 e 28/02/1993 (a página dá só o intervalo)
- decidido fora de campo — ASCOM Bangui AC Voie Navigable (1993-07-22): ASCOM forfeited; awarded 0-3; data entre 22/07/1993 e 25/07/1993 (a página dá só o intervalo)

### 1993/94

- A tabela da página depois da 13ª rodada ("Halfway Table") e a última (até a 21ª, com os jogos sem resultado fora) fecham com os jogos lidos. O título é do Tempête Mocaf pela lista da RSSSF (a página não diz como terminou).
- a página da RSSSF (cafr94, "Ligue de Bangui", 13 clubes) termina na 21ª rodada ("no more data"), com vários jogos sem resultado a partir da 16ª; a última tabela da página (o Olympique Réal em 1º) não é a final; campeão o Tempête Mocaf pela lista da RSSSF (que diz 1994)

### 1995

- a RSSSF não tem página da temporada: só o campeão da lista

### 1996

- a RSSSF não tem página da temporada: só o campeão da lista

### 1997

- a RSSSF não tem página da temporada: só o campeão da lista

### 1998

- campeonato interrompido e invalidado com duas rodadas por jogar ("discontinued; invalidated with two rounds left to play"): sem campeão; segundo o [Bak 01], citado pela RSSSF, o ASDR Fatima foi campeão
- a RSSSF não tem página da temporada: nenhum jogo nem classificação

### 1999

- jogos incompletos (só o playoff final)
- a página da RSSSF (cafr99) só traz o playoff de 4 clubes em Bangui (outubro), com 4 jogos e um sem resultado (Tempête x Anges de Fatima, 14/10): "Tempête won championship"

### 2000

- jogos incompletos (só um jogo)
- a página da RSSSF (cafr00) só traz um jogo (22/10/2000, Olympique Réal 1-1 Anges de Fatima), os dois primeiros (Olympique Réal e Anges de Fatima) e os outros oito participantes, sem classificação

### 2001

- jogos incompletos (só seis jogos)
- a página da RSSSF (cafr01) só traz seis jogos; o campeonato foi interrompido em setembro por uma greve dos árbitros (depois da agressão de jogadores do FCDN ao árbitro), e a federação fez um "Tournoi Quadrangulaire" para indicar os clubes das copas africanas (fica de fora); "Olympic Real won championship"

### 2002

- campeonato anulado pela federação em outubro, depois de um boicote do Tempête Mocaf contra uma sanção: sem campeão
- a página da RSSSF (cafr02) só traz o jogo da 1ª rodada (24/05, o Anges de Fatima perdeu por W.O. para o ASOPT); 8 clubes
- corrigido — Anges de Fatima x ASOPT (2002-05-24): o Anges de Fatima perdeu por W.O. ("Anges forfeited the match"): vitória do ASOPT
- W.O./pontos para o visitante — Anges de Fatima ASOPT (2002-05-24): Anges forfeited the match; their technical director has disappeared, taking the players' licenses

### 2003

- ogol (edição "2004", 3 jogos da fase final): casa o Tempête Mocaf 5-0 DFC8, com outra data (11/09 no ogol, 11/11 na RSSSF; fica a da RSSSF); nos outros dois, o ogol põe o Réal Comboni no lugar do Olympique Réal (o Tempête 1-0 de 09/11, que a RSSSF só dá como vitória do Tempête, e o 0-0 com o DFC8 de 18/11): ficam a RSSSF e o Olympique Réal, que a página dá como classificado do grupo A.
- jogos incompletos (só parte dos jogos dos grupos e a fase final)
- dois grupos de 8 (fevereiro a outubro, todos os jogos em Bangui-M'poko) e uma fase final de 4: a página só traz a 8ª, a 11ª e a 14ª rodadas e um jogo adiado, as tabelas depois da 8ª rodada (só jogos e pontos) e o topo das tabelas finais; na fase final o SCAF desistiu e a federação a abandonou em 18/11, depois de três jogos, e declarou o Tempête Mocaf campeão como líder da 1ª fase (decisão do Guilherme: vale o campeão declarado)
- ogol: 1 jogos casados (edição 91777 do ogol, 3 jogos)
- corrigido — ASOPT x TP USCA (2003-05-18): a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo
- corrigido — Espérance du 5e Arrondissement x CS Plateau (2003-05-18): a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo
- corrigido — Mpoko Sport x AS Tempête Mocaf (2003-05-18): a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo
- corrigido — Anges de Fatima x AC Voie Navigable (2003-05-18): a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo
- corrigido — Stade Centrafricain x Sica Sport (2003-05-18): a 8ª rodada vem sem o grupo na página: o grupo sai das tabelas dos grupos logo abaixo
- corrigido — AS Tempête Mocaf x ASCOM Bangui (2003-08-31): o W.O. contra o ASCOM (o time sofreu um acidente de carro a 500 metros do estádio) foi substituído pelo jogo remarcado de 12/10 ("Moved match", 3-0)
- data diferente no ogol — AS Tempête Mocaf x DFC8: RSSSF 2003-11-11, ogol 2003-09-11; fica a da RSSSF
- anulado — AS Tempête Mocaf ASCOM Bangui (2003-08-31): ASCOM forfeit
- W.O./pontos para o mandante — AS Tempête Mocaf Olympique Réal de Bangui (2003-11-09): bt

### 2004

- a página da RSSSF (cafr04) só traz a tabela final com os pontos, sem jogos (terminou em 26/09)

### 2005

- a página da RSSSF (cafr05) só traz a 1ª rodada sem resultados; o Anges de Fatima é o campeão "assumed" pela vaga na Liga dos Campeões da CAF de 2006

### 2006

- A tabela do meio da temporada da página ("Table (based on known and inferred results)") fecha com os jogos lidos até ela em 8 das 12 linhas; as outras 4 (Sporting Club de Bangui, ASCOM, Asset de Gobongo e Stade Centrafricain) só diferem pelos dois jogos da 10ª rodada que a página põe antes dela, mas com data posterior ("[Oct 11?]"): a leitura dos jogos está certa (conferência à parte, fora do pacote).
- jogos incompletos (só os resultados que a página traz)
- a página da RSSSF (cafr06) traz uns 40 jogos com placar e muitos só com o vencedor ("bt", "lt") ou o empate ("drw"); a classificação é a última tabela da página (depois da 21ª rodada, só os pontos)
- tabela cafr06:181 fora da conferência: tabela do meio da temporada ("based on known and inferred results", de 7 a 10 jogos)
- W.O./pontos para o visitante — ASCOM Bangui AS Kpéténé Star (2006-03-24): lt
- W.O./pontos para o visitante — Sporting Club de Bangui Castel Foot (2006-03-25): lt
- W.O./pontos para o visitante — DFC8 Anges de Fatima (2006-03-25): lt
- W.O./pontos para o visitante — TP USCA Stade Centrafricain (2006-03-26): lt
- W.O./pontos para o visitante — AS Kpéténé Star Olympique Réal de Bangui (s/d): lt
- W.O./pontos para o visitante — Sporting Club de Bangui Asset de Gobongo (2006-04-07): lt
- W.O./pontos para o visitante — ASCOM Bangui Olympique Réal de Bangui (2006-04-08): lt
- W.O./pontos para o mandante — Espérance du 5e Arrondissement AS Kpéténé Star (2006-04-08): bt
- W.O./pontos para o mandante — DFC8 Stade Centrafricain (2006-04-09): bt
- W.O./pontos para o visitante — Stade Centrafricain Espérance du 5e Arrondissement (2006-04-14): lt
- W.O./pontos para o visitante — Asset de Gobongo DFC8 (2006-04-15): lt
- W.O./pontos para o visitante — AS Kpéténé Star Sporting Club de Bangui (2006-04-16): lt
- W.O./pontos para o mandante — Castel Foot ASCOM Bangui (2006-04-16): bt
- W.O./pontos para o visitante — ASCOM Bangui Espérance du 5e Arrondissement (s/d): lt
- W.O./pontos para o mandante — Anges de Fatima Asset de Gobongo (s/d): bt
- W.O./pontos para o mandante — AS Tempête Mocaf Sporting Club de Bangui (2006-08-26): bt
- W.O./pontos para o visitante — Castel Foot Stade Centrafricain (2006-08-26): lt
- W.O./pontos para o visitante — AS Kpéténé Star DFC8 (2006-08-27): lt
- W.O./pontos para o visitante — TP USCA Olympique Réal de Bangui (2006-08-27): lt
- W.O./pontos para o visitante — ASCOM Bangui DFC8 (s/d): lt

### 2008

- a página da RSSSF (cafr08) só traz jogos sem resultado e o campeão; em 3 de junho o Olympique Réal e o ASCOM foram excluídos por se recusarem a jogar

### 2009

- jogos incompletos (só um jogo, abandonado)
- a página da RSSSF (cafr09) só traz um jogo abandonado (Tempête Mocaf x Anges de Fatima, 23/08) e o campeão: "Champions: DFC8 (other sources: Tempête Mocaf)"; a Wikipédia (en e fr) e o ogol também dão o DFC8
- abandonado/suspenso, sem valer — AS Tempête Mocaf Anges de Fatima (2009-08-23): abandoned at 0-0 in 90'+4'

### 2010

- jogos incompletos (só os resultados que a página traz)
- a página da RSSSF traz a tabela final e só uns 15 jogos; o Espérance (10º) foi rebaixado no lugar do Castel Foot (11º): "it is unclear why Espérance were relegated instead of Castel Foot; presumably one or more matches were later awarded"
- W.O./pontos para o mandante — AS Tempête Mocaf Anges de Fatima (s/d): bt

### 2011

- a página da RSSSF (cafr2011) só traz a tabela depois da 2ª rodada e o "Top Final Table": o DFC8 campeão (22 jogos, 57 pontos) e o Anges de Fatima em 8º

### 2012

- jogos incompletos (só os resultados que a página traz)
- a página da RSSSF (cafr2012) só traz uns poucos jogos, a classificação depois da 7ª rodada (incompleta) e o topo depois da 19ª, da 20ª e da 21ª (o DFC8 em 1º); "Champions: Olympique Réal"
- W.O./pontos para o mandante — AS Tempête Mocaf Anégrée Freese (2012-08-05): bt
- abandonado/suspenso, sem valer — DFC8 Stade Centrafricain (2012-08-05): ???

### 2013/14

- A tabela do meio da temporada da página (depois da 4ª e da 6ª rodadas) fecha com os jogos lidos até ela (conferência à parte, fora do pacote): a leitura dos jogos está certa.
- jogos incompletos (só os resultados que a página traz)
- a temporada de 2013 foi cancelada antes de começar pela crise militar; a 2013/14 começou em 01/11/2013, parou depois da 4ª rodada e voltou em 18/04/2014; a página traz uns 94 jogos e a tabela final só com os jogos e os pontos (o Tempête Mocaf e o DFC8 com 48; o Olympique Réal perdeu 3 pontos pela violência da torcida)
- corrigido — Réal Comboni x Olympique Réal de Bangui (2014-08-03): jogo mandado repetir ("to replay"); a repetição não tem resultado na página
- tabela cafr2013:96 fora da conferência: tabela do meio da temporada (depois da 4ª rodada)
- tabela cafr2013:138 fora da conferência: tabela do meio da temporada (depois da 6ª rodada, "w/o some goals")
- abandonado/suspenso, sem valer — Réal Comboni Stade Centrafricain (2014-04-20)
- W.O./pontos para o mandante — DFC8 Sporting Club de Bangui (2014-04-21): bt
- W.O./pontos para o visitante — Réal Comboni Stade Centrafricain (s/d): lt
- W.O./pontos para o mandante — DFC8 Réal Comboni (2014-05-02): bt
- W.O./pontos para o mandante — Stade Centrafricain Sporting Club de Bangui (2014-05-03): bt
- W.O./pontos para o visitante — FC SOS de Gbangouma TP USCA (2014-05-03): lt
- anulado — Réal Comboni 0-1 Olympique Réal de Bangui (2014-08-03): to replay
- abandonado/suspenso, sem valer — Anges de Fatima Anégrée Freese (2014-08-22): abd 0-0 45'; police dns
- abandonado/suspenso, sem valer — FC SOS de Gbangouma Anges de Fatima (2014-09-13): abd at 0-3; FC SOS goalkeeper deteriorate the balloons, making it impossible play the match
- abandonado/suspenso, sem valer — Réal Comboni AS Tempête Mocaf (2014-09-14): abd at 0-0; Referees suspended match due insecurity; to replay
- não jogado — DFC8 Stade Centrafricain (2014-09-28)

### 2015/16

- jogos incompletos (só os resultados que a página traz)
- de abril de 2015 a janeiro de 2016, 33 rodadas (a página se chama "2015" e a seção "Première Division 2015/16"); a página traz uns 31 jogos e a "Reported Final Table", que não fecha ("5 more losses than wins; goals do not add up"): é a classificação, como publicada
- tabela cafr2015:38 fora da conferência: a "Reported Final Table" do topo da página, partida pelo leitor na linha que não fecha (a classificação é a mesma tabela, lida inteira)
- tabela cafr2015:41 fora da conferência: a "Reported Final Table" do topo da página, partida pelo leitor na linha que não fecha (a classificação é a mesma tabela, lida inteira)
- tabela cafr2015:86 fora da conferência: tabela do meio da temporada (2 de maio, "based on known results")
- tabela cafr2015:196 fora da conferência: a "Reported Final Table", partida pelo leitor na linha que não fecha (a classificação é a mesma tabela, lida inteira)
- tabela cafr2015:199 fora da conferência: a "Reported Final Table", partida pelo leitor na linha que não fecha (a classificação é a mesma tabela, lida inteira)
- não jogado — Sica Sport AS Tempête Mocaf (2016-05-02): rainned off

### 2016

- A tabela do meio da temporada da página (depois da 11ª rodada) fecha com os jogos lidos até ela (conferência à parte, fora do pacote): a leitura dos jogos está certa.
- jogos incompletos (só os resultados que a página traz)
- de abril a novembro de 2016 (ano civil, entre a 2015/16 e a 2016/17); a página traz uns 78 jogos e só o topo da tabela final: o Olympique Réal campeão (22 jogos, 42 pontos) e o Tempête Mocaf (21, 37)
- tabela cafr2016:145 fora da conferência: tabela do meio da temporada (depois da 11ª rodada)

### 2016/17

- A tabela do meio da temporada da página (depois da 3ª rodada) fecha com os jogos lidos até ela (conferência à parte, fora do pacote): a leitura dos jogos está certa.
- jogos incompletos (só os resultados que a página traz)
- de dezembro de 2016 a outubro de 2017, 33 rodadas; a página traz uns 28 jogos e só os três primeiros da tabela final (Olympique Réal, Anges de Fatima e Tempête Mocaf), sem números
- tabela cafr2017:68 fora da conferência: tabela do meio da temporada (depois da 3ª rodada, "based on known results")

### 2017/18

- a página da RSSSF (cafr2018) só traz a "Reported Final Table", sem jogos; os números não fecham ("3 more wins than losses; odd number of draws; total goal difference +1"): é a classificação, como publicada

### 2018/19

- jogos incompletos (só quatro jogos)
- a página da RSSSF (cafr2019, "Ligue de Football de Bangui 2018/19") só traz quatro jogos de maio de 2019 e o campeão; o começo foi adiado para fevereiro de 2019 (a lista da RSSSF diz 2019)

### 2019/20

- A tabela do meio da temporada da página (7 de outubro) fecha com os jogos lidos até ela (conferência à parte, fora do pacote): a leitura dos jogos está certa.
- temporada suspensa pela Covid-19 em março de 2020 e abandonada em 30/05, sem campeão ("no champions declared (season 2019/20 annulled)")
- jogos incompletos (só os resultados que a página traz)
- a classificação é a "Reported Table (Mar 7)" da página (16 jogos, a última completa); depois dela, a página só traz uns poucos jogos até 16/03 e o topo da tabela de 16/03; dois jogos da 17ª rodada sem o nome do adversário ("DFC6 bt N.N.", "Anges de Fatima bt N.N.") ficam de fora
- tabela cafr2020:85 fora da conferência: tabela do meio da temporada (7 de outubro, depois da 3ª rodada)
- tabela cafr2020:218 fora da conferência: o topo da tabela de 16/03 (só os quatro primeiros)
- tabela cafr2020:221 fora da conferência: o topo da tabela de 16/03 (só os quatro primeiros)
- W.O./pontos para o visitante — TP USCA DFC8 (2020-02-18): lt
- W.O./pontos para o visitante — Espérance du 5e Arrondissement Castel Foot (2020-02-19): lt
- W.O./pontos para o visitante — Espoir Club de Bégoua AS Tempête Mocaf (2020-02-22): lt
- W.O./pontos para o mandante — Red Star de Bangui Olympique Réal de Bangui (2020-02-23): bt
- W.O./pontos para o visitante — Espoir Club de Bégoua Castel Foot (2020-02-26): lt
- W.O./pontos para o mandante — DFC8 FC FDS (Bangui) (2020-02-27): bt
- W.O./pontos para o visitante — AS Gbangré Red Star de Bangui (2020-02-29): lt

### 2020/21

- As tabelas da RSSSF com os resultados que ela conhece ("based on available reported results") fecham com os jogos lidos no grupo A; no grupo B, só diferem o FC FDS e o JS Boeing, pelo jogo FC FDS 1-3 JS Boeing (03/02): a tabela conta 3-1 para o FC FDS. Sem terceira fonte; fica o placar da linha do jogo.
- jogos incompletos (só os resultados que a página traz)
- a Ligue de Bangui em dois grupos de 10 (outubro de 2020 a abril de 2021; as tabelas oficiais da página) e o playoff do título entre os vencedores (Red Star 1-1 e 0-0 DFC8, e o desempate DFC8 1-0, 23/05); o DFC8 é o campeão (decisão do Guilherme); faltam vários jogos das últimas rodadas. O Championnat National de 2021 (o DFC8 contra os campeões regionais, em Berbérati) fica de fora (decisão do Guilherme)
- tabela cafr2021:454 fora da conferência: tabela da RSSSF com os resultados que ela conhece ("based on available reported results"), não a da federação
- tabela cafr2021:467 fora da conferência: tabela da RSSSF com os resultados que ela conhece ("based on available reported results"), não a da federação
- decidido fora de campo — Sica Sport 1-7 Anges de Fatima (2021-01-01): awarded 2-0; originally 1-7
- decidido fora de campo — Sica Sport 0-2 RC3 (2021-01-20): awarded 2-0; originally 0-2
- decidido fora de campo — TP USCA 1-4 Anges de Fatima (2021-01-23): awarded 2-0; originally 1-4
- decidido fora de campo — AS Gbangré 1-3 AS Kpéténé Star (2021-02-05): awarded 2-0; originally 1-3
- decidido fora de campo — FC FDS (Bangui) 1-2 ASOPT (2021-02-20): awarded 2-0; originally 1-2
- decidido fora de campo — Sica Sport 2-2 Red Star de Bangui (2021-02-20): awarded 0-2; originally 2-2
- decidido fora de campo — AS Kpéténé Star 2-1 AS Gbangré (2021-02-21): awarded 0-2; originally 2-1

### 2021/22

- A "Halfway Table" da página também fecha com os jogos das 11 primeiras rodadas.
- quatro jogos da última rodada e um da 19ª não têm resultado na página e a tabela não os conta. O Championnat National de 2022 (o Olympique Réal contra os campeões regionais) fica de fora (decisão do Guilherme)
- anulado — Anges de Fatima 1-0 Espoir Club de Bégoua (2021-09-09): annulled; originally 1-0
- anulado — DFC8 1-0 TP USCA (2021-09-29): annulled; originally 1-0
- anulado — UFC Bangui 1-1 AS Tempête Mocaf (2021-10-03): annulled; originally 1-1
- decidido fora de campo — AS Tempête Mocaf 1-1 Olympique Réal de Bangui (2022-05-01): awarded 0-3; originally 1-1

### 2022/23

- a página da RSSSF (cafr2023) só traz a tabela do meio da temporada ("Reported Halfway Table", 11 jogos) e o campeão: "Champions: Red Star / Relegated: Castel Foot, Sica Sport". O Championnat National de 2023 (o Red Star campeão) fica de fora (decisão do Guilherme)

### 2023/24

- a página da RSSSF (cafr2024) só traz a tabela final da federação ("Reported Final Table (by the FCF)"), sem jogos; os gols não fecham ("total goal difference +19"; os gols sofridos do ASOPT "certainly incorrect"): é a classificação, como publicada. O Championnat National de 2024 (o Tempête Mocaf campeão, em Bambari) fica de fora (decisão do Guilherme)

### 2024/25

- A "Halfway Table" da página também fecha com os jogos das 11 primeiras rodadas.
- 11 clubes (o AS CNSS saiu ou foi excluído antes de jogar: "withdrew or excluded"). Em 2025 não houve Championnat National (no lugar dele, a Coupe de l'Unité Nationale, uma copa, fica de fora); a Super Ligue nacional de 2025/26 (desde abril de 2026) fica para quando a RSSSF publicar a página (decisão do Guilherme)
- decidido fora de campo — SOS Pius Njawe TP USCA (2024-12-05): awarded 3-0; data incerta
- decidido fora de campo — AS Gbangré Red Star de Bangui (2025-04-12): awarded 0-3

