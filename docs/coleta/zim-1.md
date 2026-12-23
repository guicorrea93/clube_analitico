# Campeonato Zimbabuense (1ª divisão) — coleta de dados

Gerado por `python coleta/zim-1/importar.py`. Pacote em `data/coleta/zim-1/pacote/`.

**Edições:** 62, de 1962 a 2026, como a lista de campeões da RSSSF (`zimbchamp.html`, "Number of Titles (62; 44 since independence, 18 before)") e a Wikipédia en ("List of Zimbabwean football champions"): todas com campeão. Temporadas: ano civil, menos 1998/99 e 2021/22. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12.

**Decisões do Guilherme (23/12, opção A em todas):** a era da Rodésia (1962 a 1979, 18 edições) entra; 2026 entra (de ano civil, acabou em 25/11/2026); em 1962, 1966, 1973 e 1979 entra a fase nacional (a final ou o playoff entre os campeões das zonas ou das ligas) e, em 1973, também a tabela da Castle League; os topos das zonas de 1966 só na observação; o vice de 1973 é o Highlanders, finalista; o Chibuku (1975) e o Black Aces (1992) são o mesmo clube e o State House Tornados (1967) é outro, como a RSSSF; 1966 com o St Pauls, como a RSSSF e a Wikipédia en; as competições de transição de 1999 ficam de fora.

**Fora do pacote:** 2020 (não disputado, pela Covid-19), a liga da Rodésia e Niassalândia de 1961 (abortada), as ligas locais de antes de 1962, a South Zone Soccer League (a liga paralela do Highlanders, 1977), o Madison Trophy 1999 e a "Transitional Competition 1999/2000", os play-offs de acesso, as copas e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1962 a 1998/99 só o campeão, o topo da tabela, a tabela final ou parte dos jogos; 2000 e 2001 com parte dos jogos; a temporada inteira de 2002 em diante); ogol (Liga do Zimbabué: os jogos de 2008 a 2019 e de 2023 a 2026, para conferir data e placar); Wikipédia em inglês (a lista de campeões e vices, 2ª fonte, a de artilheiros e as tabelas dos artigos de temporada de 2012 em diante, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas; as franquias vendidas são clubes diferentes. Regras em `coleta/zim-1/clubes_zim.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória nos anos antigos). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1962 | 2 | 1 (1) | 1 | 0 | 0 / 0 | Bulawayo Rovers | mata-mata |
| 1963 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Dynamos de Harare | sem jogos (só o campeão e o vice) |
| 1964 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Bulawayo Rovers | sem jogos (só o campeão) |
| 1965 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dynamos de Harare | sem jogos (só o campeão) |
| 1966 | 2 | 2 (2) | 9 | 0 | 0 / 0 | St Pauls de Musami | mata-mata |
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | State House Tornados | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Bulawayo Sables | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Bulawayo Sables | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dynamos de Harare | sem jogos (só o campeão) |
| 1971 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Arcadia United | sem jogos (só a tabela final) |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Salisbury Sables | sem jogos (só o campeão) |
| 1973 | 13 | 2 (2) | 8 | 0 | 0 / 0 | Metal Box | jogos incompletos (só os resultados que a página traz) |
| 1974 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Salisbury Sables | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Black Aces de Harare | sem jogos (só o campeão) |
| 1976 | 10 | 1 (1) | 4 | 0 | 0 / 0 | Dynamos de Harare | jogos incompletos (só os resultados que a página traz) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Zimbabwe Saints | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dynamos de Harare | sem jogos (só o campeão) |
| 1979 | 2 | 1 (1) | 3 | 0 | 0 / 0 | CAPS United | mata-mata |
| 1980 | 12 | 1 (1) | 2 | 0 | 0 / 0 | Dynamos de Harare | jogos incompletos (só os resultados que a página traz) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dynamos de Harare | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dynamos de Harare | sem jogos (só o campeão) |
| 1983 | 3 | 1 (1) | 1 | 0 | 0 / 0 | Dynamos de Harare | jogos incompletos (só os resultados que a página traz) |
| 1984 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Black Rhinos | sem jogos (só a classificação incompleta) |
| 1985 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Dynamos de Harare | sem jogos (só a classificação incompleta) |
| 1986 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Dynamos de Harare | sem jogos (só a classificação incompleta) |
| 1987 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Black Rhinos | sem jogos (só a classificação incompleta) |
| 1988 | 4 | 0 (0) | 0 | 0 | 0 / 0 | Zimbabwe Saints | sem jogos (só a classificação incompleta) |
| 1989 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Dynamos de Harare | sem jogos (só a classificação incompleta) |
| 1990 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Highlanders de Bulawayo | sem jogos (só a classificação incompleta) |
| 1991 | 2 | 2 (2) | 15 | 0 | 0 / 0 | Dynamos de Harare | jogos incompletos (só os resultados que a página traz) |
| 1992 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Black Aces de Harare | sem jogos (só a tabela final) |
| 1993 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Highlanders de Bulawayo | sem jogos (só a tabela final) |
| 1994 | 16 | 4 (4) | 22 | 0 | 0 / 0 | Dynamos de Harare | jogos incompletos (só os resultados que a página traz) |
| 1995 | 16 | 5 (5) | 18 | 0 | 0 / 0 | Dynamos de Harare | jogos incompletos (só os resultados que a página traz) |
| 1996 | 16 | 13 (13) | 31 | 0 | 0 / 0 | CAPS United | jogos incompletos (só os resultados que a página traz) |
| 1997 | 16 | 23 (23) | 74 | 0 | 0 / 0 | Dynamos de Harare | jogos incompletos (só os resultados que a página traz) |
| 1998/99 | 16 | 77 (77) | 208 | 0 | 0 / 0 | Highlanders de Bulawayo | jogos incompletos (só os resultados que a página traz) |
| 2000 | 20 | 296 (296) | 789 | 0 | 0 / 0 | Highlanders de Bulawayo | jogos incompletos (só os resultados que a página traz) |
| 2001 | 16 | 180 (180) | 452 | 0 | 0 / 0 | Highlanders de Bulawayo | jogos incompletos (só os resultados que a página traz) |
| 2002 | 16 | 241 (241) | 681 | 224 | 1 / 0 | Highlanders de Bulawayo | pontos corridos |
| 2003 | 14 | 183 (183) | 491 | 402 | 1 / 0 | AmaZulu de Bulawayo | pontos corridos |
| 2004 | 16 | 240 (240) | 651 | 424 | 1 / 0 | CAPS United | pontos corridos |
| 2005 | 16 | 243 (243) | 570 | 513 | 1 / 0 | CAPS United | pontos corridos |
| 2006 | 16 | 240 (240) | 587 | 0 | 1 / 0 | Highlanders de Bulawayo | pontos corridos |
| 2007 | 16 | 241 (241) | 547 | 0 | 1 / 0 | Dynamos de Harare | pontos corridos |
| 2008 | 16 | 240 (240) | 564 | 391 | 1 / 0 | Monomotapa United | pontos corridos |
| 2009 | 16 | 241 (241) | 522 | 423 | 1 / 0 | Gunners de Harare | pontos corridos |
| 2010 | 16 | 243 (243) | 510 | 451 | 1 / 0 | Motor Action | pontos corridos |
| 2011 | 16 | 240 (240) | 518 | 0 | 1 / 0 | Dynamos de Harare | pontos corridos |
| 2012 | 16 | 240 (240) | 556 | 0 | 1 / 0 | Dynamos de Harare | pontos corridos |
| 2013 | 16 | 240 (240) | 570 | 0 | 1 / 0 | Dynamos de Harare | pontos corridos |
| 2014 | 16 | 240 (240) | 526 | 0 | 1 / 0 | Dynamos de Harare | pontos corridos |
| 2015 | 16 | 240 (240) | 502 | 0 | 1 / 0 | Chicken Inn | pontos corridos |
| 2016 | 16 | 240 (240) | 450 | 0 | 1 / 0 | CAPS United | pontos corridos |
| 2017 | 18 | 307 (307) | 620 | 0 | 1 / 0 | FC Platinum | pontos corridos |
| 2018 | 18 | 306 (306) | 608 | 0 | 1 / 0 | FC Platinum | pontos corridos |
| 2019 | 18 | 306 (306) | 619 | 0 | 1 / 0 | FC Platinum | pontos corridos |
| 2021/22 | 18 | 306 (306) | 593 | 42 | 1 / 0 | FC Platinum | pontos corridos |
| 2023 | 18 | 306 (306) | 567 | 20 | 1 / 0 | Ngezi Platinum Stars | pontos corridos |
| 2024 | 18 | 306 (306) | 553 | 0 | 1 / 0 | Simba Bhora | pontos corridos |
| 2025 | 18 | 306 (306) | 533 | 0 | 1 / 0 | Scottland FC | pontos corridos |
| 2026 | 18 | 307 (307) | 585 | 0 | 1 / 0 | Hardrock FC | pontos corridos |

## Conferência e correções, edição a edição

### 1962

- só a final do campeonato (Bulawayo Rovers 1-0 Salisbury City, em 14/10); a página traz também dois resultados soltos da National League de março (Salisbury City 4-1 Wankie e Cam and Motor Mine 1-4 Salisbury United), que ficam de fora (decisão do Guilherme: só a fase nacional)

### 1963

- a página só traz o campeão (Dynamos) e o vice (Salisbury Callies)

### 1964

- a RSSSF não tem página da temporada: só o campeão, da lista

### 1965

- a RSSSF não tem página da temporada: só o campeão, da lista

### 1966

- Campeão: o St Pauls (de Musami), como a lista da RSSSF e a Wikipédia en, com o playoff na página (Bulawayo Rovers 2-2 St Pauls e St Pauls 3-2, 5-4 no agregado); as Wikipédias fr e pt dão o Dynamos, sem fonte (decisão do Guilherme, 23/12: fica a RSSSF).
- só o playoff do título entre os campeões das zonas (St Pauls 5-4 no agregado sobre o Bulawayo Rovers); a página só traz o topo das duas zonas, que fica aqui: Northern Zone (9 clubes da região de Salisbury) 1.St Pauls 16 jogos 25 pts, 2.Salisbury Callies 21, 3.B.S.A.P. 21, 4.Mangula 21; Southern Zone (11 clubes da região de Bulawayo) 1.Bulawayo Rovers 19 jogos 35 pts, 2.Wankie 28, 3.Bulawayo Postals 26, 4.Bulawayo Mashona 21 (18 jogos)

### 1967

- O State House Tornados é um clube próprio, como a lista da RSSSF ("[defunct]"); a Wikipédia en diz que ele virou o Chibuku Shumba (1967/68), que a RSSSF junta ao Black Aces (decisão do Guilherme, 23/12: fica a RSSSF).
- a RSSSF não tem página da temporada: só o campeão, da lista

### 1968

- a RSSSF não tem página da liga (o link da lista vai para a copa de 1968): só o campeão, da lista

### 1969

- a RSSSF não tem página da temporada: só o campeão, da lista

### 1970

- a RSSSF não tem página da temporada: só o campeão, da lista

### 1971

- a página só traz a tabela final da Castle League; os dois resultados da Southern League (outra liga) ficam de fora

### 1972

- a RSSSF não tem página da temporada: só o campeão, da lista

### 1973

- Vice: o Highlanders, que perdeu a final "Champion of Champions" (como as Wikipédias en e pt); o 2º da Castle League foi o Bulawayo Sables (decisão do Guilherme, 23/12). A linha do Metal Box é a da Castle League, sem os dois jogos da final.
- jogos incompletos (só os resultados que a página traz)
- a Castle League (tabela final, sem jogos) e a final "Champion of Champions" em ida e volta contra o vencedor da Southern League (Metal Box 4-1 e 1-2 Highlanders); o Highlanders, finalista, é o vice (decisão do Guilherme); o 2º da Castle League foi o Bulawayo Sables

### 1974

- a RSSSF não tem página da temporada: só o campeão, da lista

### 1975

- O campeão Chibuku é o mesmo clube do Black Aces ("Black Aces (Harare) [includes Chibuku]"; "Black Aces FC were a splinter club from the previous Chibuku FC which folded"), como a RSSSF conta os títulos (decisão do Guilherme, 23/12).
- a RSSSF não tem página da temporada: só o campeão, da lista

### 1976

- jogos incompletos (só os resultados que a página traz)
- a página só traz um jogo (18ª rodada) e a tabela final; os jogos que faltavam não foram disputados por já não valerem nada ("remaining matches apparently not played due to irrelevance"); depois da temporada o Highlanders saiu da RNFL e fundou a South Zone Soccer League (fora do escopo)

### 1977

- a RSSSF não tem página da temporada: só o campeão, da lista

### 1978

- a RSSSF não tem página da temporada: só o campeão, da lista

### 1979

- só a final entre os campeões da Northern League (CAPS United) e da Southern League (Zimbabwe Saints): CAPS United 2-1

### 1980

- jogos incompletos (só os resultados que a página traz)
- a página só traz um jogo (Dynamos 2-0 Risco) e a tabela final publicada pelo The Herald (24/11/1980)

### 1981

- a página só traz o campeão: "Dynamos won the championship finishing with an unbeaten run of 20 matches; Rio Tinto and CAPS United were far behind"
- a Wikipédia dá o vice Rio Tinto (Zimbábue); a RSSSF não traz o vice: fica sem vice (uma fonte só)

### 1982

- a RSSSF não tem página da temporada: só o campeão, da lista

### 1983

- jogos incompletos (só os resultados que a página traz)
- a página só traz um jogo e os três primeiros (Dynamos e Rio Tinto com 36 pontos, o Dynamos pelo saldo; Gweru United com 30)

### 1984

- a página só traz o 1º (Black Rhinos), o 2º (Karls United, o Arcadia United com o nome do patrocinador) e o 4º (Gweru United)

### 1985

- a página só traz os três primeiros (Dynamos, Highlanders e CAPS United)

### 1986

- a página só traz os três primeiros (Dynamos, CAPS United e Zimbabwe Saints)

### 1987

- a página só traz o 1º (Black Rhinos) e o 2º (Dynamos), depois o Highlanders e o CAPS United sem posição, e o rebaixado (Wankie)

### 1988

- a página só traz os quatro primeiros (Zimbabwe Saints, Dynamos, Black Rhinos e Tornadoes)

### 1989

- a página só traz os três primeiros da tabela final (Dynamos, Zimbabwe Saints e Blue Line Aces, o Black Aces) e uma tabela de junho, fora da classificação

### 1990

- a página só traz os três primeiros (Highlanders; CAPS United e Dynamos empatados com 30 pontos)

### 1991

- jogos incompletos (só os resultados que a página traz)
- a página só traz dois jogos, uma tabela de setembro (fora da classificação) e o campeão (Dynamos, "2 points ahead of Black Rhinos"; "Tanganda were also reported to have finished runners-up")
- tabela zimb91:19 fora da conferência: tabela de setembro de 1991 (13 ou 14 jogos de 22): não é a final

### 1992

- a página só traz a tabela final; ninguém caiu (a liga passou a 16 clubes com a criação da Premier Soccer League)

### 1993

- a página só traz a tabela final (a do site oficial da PSL)

### 1994

- jogos incompletos (só os resultados que a página traz)

### 1995

- jogos incompletos (só os resultados que a página traz)

### 1996

- jogos incompletos (só os resultados que a página traz)
- a tabela depois da 23ª rodada fica fora da classificação

### 1997

- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — Hwange Dynamos de Harare (s/d): bt

### 1998/99

- jogos incompletos (só os resultados que a página traz)
- de agosto de 1998 a maio de 1999; o Madison Trophy 1999, a competição de transição do 2º semestre de 1999, fica de fora

### 2000

- jogos incompletos (só os resultados que a página traz)
- a página tem o título "1999/2000" (a lista e a Wikipédia: "2000"); a "Transitional Competition 1999/2000", regional, fica de fora; 20 clubes e 6 rebaixados
- tabela zimb00:486 fora da conferência: tabela calculada pela RSSSF com os jogos conhecidos ("Table (based on known results)"): não é a final

### 2001

- jogos incompletos (só os resultados que a página traz)

### 2002

- corrigido — Lancashire Steel x Sporting Lions (2002-10-02): vitória de 2-0 dada ao Sporting Lions ("awarded 0-2"; o jogo foi abandonado com 1-1 aos 74 minutos, com o Lancashire sentado em campo em protesto contra um pênalti), como a tabela final conta
- decidido fora de campo — Lancashire Steel Sporting Lions (2002-10-02): awarded 0-2; abandoned at 1-1 in 74'; Lancashire staged sit-in protesting penalty award against them
- não jogado — Black Rhinos Chapungu (2002-10-31): both (army) teams refused to play saying sewage water from a burst pipe contituted a health danger; referee wanted to play

### 2003

- não jogado — Chapungu Hwange (2003-06-01): Wankie dns due to fuel crisis

### 2004

- decidido fora de campo — Motor Action AmaZulu de Bulawayo (2004-08-07): awarded 2-0
- decidido fora de campo — Masvingo United Motor Action (2004-09-22): abandoned at 1-1 in 85' after Motor Action players prevented a penalty for Masvingo to be taken; awarded 2-0
- decidido fora de campo — Sporting Lions Motor Action (2004-12-01): awarded 0-2
- decidido fora de campo — Masvingo United Sporting Lions (2004-12-05): awarded 2-0
- decidido fora de campo — Sporting Lions Shabanie Mine (2004-12-11): awarded 0-2
- decidido fora de campo — CAPS United Sporting Lions (2004-12-15): awarded 2-0

### 2005

- decidido fora de campo — Eiffel Flats Lancashire Steel (2005-07-09): awarded 0-2 Eiffel Wild Cats dns due to boardroom squabbles; awarded 0-2 by PSL
- decidido fora de campo — Motor Action AmaZulu de Bulawayo (2005-10-15): awarded 2-0; Amazulu dns for religious reasons
- não jogado — Lancashire Steel Buymore (2005-10-22): referees dns after late fixture change by Lancashire
- não jogado — AmaZulu de Bulawayo Highlanders de Bulawayo (2005-11-06): not played due to suspension Amazulu
- decidido fora de campo — Njube Sundowns AmaZulu de Bulawayo (2005-11-19): awarded 2-0, Amazulu dns for religious reasons
- abandonado/suspenso, sem valer — Hwange Masvingo United (2005-11-20): abandoned at 0-0 in 75' due to unplayable pitch

### 2006

- não jogado — Lancashire Steel Zimbabwe Saints (2006-05-06): not played due to colour clash uniforms
- decidido fora de campo — Shooting Stars de Harare Dynamos de Harare (2006-12-17): abandoned at 3-0 in 61' due to crowd riots; apparently awarded 3-0

### 2007

- abandonado/suspenso, sem valer — Buymore Chapungu (2007-04-01): abandoned at 0-0 in 20' due to waterlogged pitch
- decidido fora de campo — Highlanders de Bulawayo CAPS United (2007-08-11): awarded 3-0; abandoned at 1-1 in 85', CAPS United walked off
- decidido fora de campo — Lengthens Hwange (2007-11-11): awarded 3-0; abandoned at 0-1 in 82', Hwange walked off

### 2008

- O ogol chama o Eastern Lions de "Bantu Rovers" (o clube que comprou a vaga dele em 2009). Eastern Lions x Motor Action (07/12) fica sem par no ogol: o ogol dá o 3-0 dado ao Eastern Lions, e a RSSSF o placar de campo, 3-2 quando o Motor Action saiu de campo (com o 3-0 dado).
- ogol: 239 jogos casados (edição 38068 do ogol, 240 jogos)
- data diferente no ogol — Lengthens x Highlanders de Bulawayo: RSSSF 2008-04-09, ogol 2008-04-05; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Lancashire Steel: RSSSF 2008-04-10, ogol 2008-04-05; fica a da RSSSF
- data diferente no ogol — Kiglon x Dynamos de Harare: RSSSF 2008-05-01, ogol 2008-04-27; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x CAPS United: RSSSF 2008-05-01, ogol 2008-04-27; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x Masvingo United: RSSSF 2008-05-22, ogol 2008-05-18; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Njube Sundowns: RSSSF 2008-05-22, ogol 2008-05-18; fica a da RSSSF
- data diferente no ogol — CAPS United x Monomotapa United: RSSSF 2008-05-22, ogol 2008-05-18; fica a da RSSSF
- data diferente no ogol — Buymore x Motor Action: RSSSF 2008-06-07, ogol 2008-06-01; fica a da RSSSF
- data diferente no ogol — Lancashire Steel x Dynamos de Harare: RSSSF 2008-07-26, ogol 2008-07-19; fica a da RSSSF
- data diferente no ogol — Chapungu x Masvingo United: RSSSF 2008-08-14, ogol 2008-08-09; fica a da RSSSF
- data diferente no ogol — Gunners de Harare x Njube Sundowns: RSSSF 2008-08-16, ogol 2008-08-20; fica a da RSSSF
- data diferente no ogol — Kiglon x CAPS United: RSSSF 2008-11-15, ogol 2008-11-08; fica a da RSSSF
- data diferente no ogol — Monomotapa United x Highlanders de Bulawayo: RSSSF 2008-11-16, ogol 2008-11-08; fica a da RSSSF
- data diferente no ogol — Eastern Lions x Shooting Stars de Harare: RSSSF 2008-11-16, ogol 2008-11-08; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Buymore: RSSSF 2008-11-12, ogol 2008-11-22; fica a da RSSSF
- data diferente no ogol — CAPS United x Chapungu: RSSSF 2008-11-26, ogol 2008-11-22; fica a da RSSSF
- data diferente no ogol — Lengthens x Eastern Lions: RSSSF 2008-11-30, ogol 2008-12-06; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Monomotapa United: RSSSF 2008-06-05, ogol 2008-05-07; fica a da RSSSF
- data diferente no ogol — Eastern Lions x Highlanders de Bulawayo: RSSSF 2008-06-07, ogol 2008-05-07; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x Dynamos de Harare: RSSSF 2008-07-13, ogol 2008-05-11; fica a da RSSSF
- data diferente no ogol — Underhill x Dynamos de Harare: RSSSF 2008-06-21, ogol 2008-06-01; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x CAPS United: RSSSF 2008-12-10, ogol 2008-08-02; fica a da RSSSF
- data diferente no ogol — CAPS United x Shooting Stars de Harare: RSSSF 2008-09-03, ogol 2008-08-20; fica a da RSSSF
- data diferente no ogol — Buymore x Lengthens: RSSSF 2008-09-05, ogol 2008-08-20; fica a da RSSSF
- data diferente no ogol — Masvingo United x Monomotapa United: RSSSF 2008-09-06, ogol 2008-08-20; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x Kiglon: RSSSF 2008-09-07, ogol 2008-08-20; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Chapungu: RSSSF 2008-10-12, ogol 2008-08-20; fica a da RSSSF
- data diferente no ogol — Lengthens x Dynamos de Harare: RSSSF 2008-12-07, ogol 2008-08-31; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Highlanders de Bulawayo: RSSSF 2008-11-02, ogol 2008-09-14; fica a da RSSSF
- data diferente no ogol — Monomotapa United x Dynamos de Harare: RSSSF 2008-12-17, ogol 2008-09-28; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Shooting Stars de Harare: RSSSF 2008-10-29, ogol 2008-10-04; fica a da RSSSF
- data diferente no ogol — Monomotapa United x CAPS United: RSSSF 2008-11-01, ogol 2008-10-18; fica a da RSSSF
- data diferente no ogol — Gunners de Harare x Eastern Lions: RSSSF 2008-11-01, ogol 2008-10-18; fica a da RSSSF
- data diferente no ogol — Njube Sundowns x Dynamos de Harare: RSSSF 2008-11-16, ogol 2008-10-18; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Gunners de Harare: RSSSF 2008-11-19, ogol 2008-10-26; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x Shooting Stars de Harare: RSSSF 2008-11-09, ogol 2008-11-22; fica a da RSSSF
- data diferente no ogol — Monomotapa United x Underhill: RSSSF 2008-12-10, ogol 2008-11-22; fica a da RSSSF
- data diferente no ogol — Motor Action x Dynamos de Harare: RSSSF 2008-11-22, ogol 2008-12-06; fica a da RSSSF
- decidido fora de campo — Gunners de Harare Highlanders de Bulawayo (2008-05-24): awarded 3-0; abandoned at 2-1 in 85', Highlanders walked off
- decidido fora de campo — Highlanders de Bulawayo Motor Action (2008-10-26): awarded 0-3; originally 1-0, Highlanders fielded suspended player (Cuthbert Malajila)
- decidido fora de campo — Eastern Lions Motor Action (2008-12-07): awarded 3-0; abandoned at 3-2 in 72'; Motor Action walked off
- decidido fora de campo — Gunners de Harare Buymore (2008-12-20): awarded 3-0, CAPS FC dns

### 2009

- O ogol troca o mandante e o visitante (mesmo placar, data perto) em 1 jogo (Dynamos de Harare x Highlanders de Bulawayo, 08/11); fica o mando da RSSSF.
- ogol: 239 jogos casados (edição 10068 do ogol, 240 jogos)
- decidido fora de campo — Highway de Mutare Monomotapa United (2009-07-12): awarded 3-0; Monomotapa dns, having been sent by ZIFA to Malaysia for a friendly of which the PSL was not informed
- abandonado/suspenso, sem valer — CAPS United Underhill (2009-11-23): abandoned at 1-1 at half-time due to waterlogged pitch

### 2010

- FC Victoria x Douglas Warriors não foi jogado ("ANU" no ogol, "n/p" na RSSSF). O ogol dá Dynamos x CAPS United (0-0) em 14/10, e a RSSSF em 14/11.
- ogol: 239 jogos casados (edição 53209 do ogol, 240 jogos)
- data diferente no ogol — Dynamos de Harare x CAPS United: RSSSF 2010-11-14, ogol 2010-10-14; fica a da RSSSF
- não jogado — Gunners de Harare Dynamos de Harare (2010-04-17): Dynamos dns
- abandonado/suspenso, sem valer — Hwange Kiglon (2010-04-19): abandoned at 0-0 in 12' due to rain
- decidido fora de campo — Hwange Lengthens (2010-07-18): awarded 3-0; Lengthens dns
- decidido fora de campo — Highlanders de Bulawayo FC Victoria (2010-09-01): awarded 3-0; abandoned at 1-0 in 38'; Victoria walked off
- decidido fora de campo — Highlanders de Bulawayo Dynamos de Harare (2010-09-26): awarded 0-3; abandoned at 1-2 in 90'+2'
- decidido fora de campo — Monomotapa United FC Victoria (2010-10-09): awarded 3-0, Victoria showed late
- não jogado — FC Victoria Douglas Warriors (2010-12-16)
- não jogado — Hwange Shooting Stars de Harare (2010-11-28): Stars dns

### 2011

- ogol: 240 jogos casados (edição 57186 do ogol, 240 jogos)
- placar diferente no ogol — Dynamos de Harare x Highlanders de Bulawayo (2011-10-16): RSSSF 3-1, ogol 3-2; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- decidido fora de campo — CAPS United Gunners de Harare (2011-07-17): awarded 0-3; abandoned at 0-2

### 2012

- ogol: 240 jogos casados (edição 44484 do ogol, 240 jogos)
- placar diferente no ogol — Dynamos de Harare x Hwange (2012-05-06): RSSSF 4-2, ogol 3-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Blue Rangers x Buffaloes de Mutare (2012-07-04): RSSSF 0-2, ogol 0-1; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Hardbody x Buffaloes de Mutare (2012-07-15): RSSSF 0-2, ogol 0-1; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Gunners de Harare x Black Mambas de Harare (2012-08-25): RSSSF 0-2, ogol 1-2; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Chicken Inn x Shabanie Mine (2012-08-26): RSSSF 2-1, ogol 2-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Black Mambas de Harare x Hardbody (2012-11-14): RSSSF 2-1, ogol 2-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- decidido fora de campo — CAPS United Chicken Inn (2012-04-07): awarded 0-3; abandoned at 0-2 in 92' due to pitch invasion
- decidido fora de campo — Motor Action CAPS United (2012-04-15): awarded 0-3, Motor Action dns

### 2013

- ogol: 240 jogos casados (edição 57178 do ogol, 240 jogos)
- placar diferente no ogol — How Mine x Triple B (2013-03-28): RSSSF 2-0, ogol 1-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Buffaloes de Mutare x Hwange (2013-04-07): RSSSF 4-2, ogol 2-1; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — FC Platinum x Triangle United (2013-04-27): RSSSF 3-0, ogol 3-1; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Triple B x Highlanders de Bulawayo (2013-05-01): RSSSF 2-3, ogol 1-3; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Chicken Inn x Motor Action (2013-05-11): RSSSF 2-1, ogol 2-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Harare City x FC Platinum (2013-07-20): RSSSF 2-0, ogol 1-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — How Mine x Hwange (2013-11-02): RSSSF 1-0, ogol 1-1; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — FC Platinum x Black Mambas de Harare (2013-11-13): RSSSF 3-1, ogol 2-1; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Triangle United x Chicken Inn (2013-11-24): RSSSF 2-1, ogol 2-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Triple B x How Mine (2013-11-24): RSSSF 2-2, ogol 2-1; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- decidido fora de campo — Shabanie Mine Harare City (2013-05-12): awarded 0-3; abandoned at 1-3 in 81' due to crowd trouble

### 2014

- ogol: 240 jogos casados (edição 74976 do ogol, 240 jogos)
- placar diferente no ogol — Bantu Rovers x Shabanie Mine (2014-10-25): RSSSF 1-4, ogol 0-4; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- decidido fora de campo — Chapungu Chiredzi FC (2014-09-27): awarded 3-0; Chiredzi turned up without licenses

### 2015

- O ogol troca o mandante e o visitante (mesmo placar, data perto) em 3 jogos (os dois jogos de How Mine x Highlanders de Bulawayo e How Mine x Chicken Inn); fica o mando da RSSSF.
- ogol: 237 jogos casados (edição 92913 do ogol, 240 jogos)
- decidido fora de campo — How Mine CAPS United (2015-04-02): awarded 3-0, CAPS United dns
- decidido fora de campo — Chicken Inn Dongo Sawmills (2015-06-27): awarded 3-0; abandoned at 1-0 in 60', Dongo walked off

### 2016

- ogol: 240 jogos casados (edição 102286 do ogol, 240 jogos)

### 2017

- Chapungu x Dynamos de Harare: abandonado em 18/06 com 0-4 aos 56 minutos (trave quebrada); os 34 minutos que faltavam foram jogados em 21/09 e o placar ficou 0-4 (a linha "remaining 34'"); o ogol dá o 0-4 em 21/08.
- ogol: 306 jogos casados (edição 116155 do ogol, 306 jogos)
- data diferente no ogol — ZPC Kariba x FC Platinum: RSSSF 2017-06-17, ogol 2017-06-08; fica a da RSSSF
- data diferente no ogol — Tsholotsho Pirates x Chicken Inn: RSSSF 2017-06-17, ogol 2017-06-08; fica a da RSSSF
- data diferente no ogol — Bulawayo City x Yadah Stars: RSSSF 2017-06-18, ogol 2017-06-08; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x Hwange: RSSSF 2017-06-18, ogol 2017-06-08; fica a da RSSSF
- data diferente no ogol — Shabanie Mine x Black Rhinos: RSSSF 2017-06-18, ogol 2017-06-08; fica a da RSSSF
- data diferente no ogol — Harare City x Triangle United: RSSSF 2017-06-18, ogol 2017-06-08; fica a da RSSSF
- data diferente no ogol — Ngezi Platinum Stars x Bantu Rovers: RSSSF 2017-06-18, ogol 2017-06-08; fica a da RSSSF
- placar diferente no ogol — Black Rhinos x ZPC Kariba (2017-11-19): RSSSF 1-0, ogol 0-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- data diferente no ogol — Chapungu x Dynamos de Harare: RSSSF 2017-09-21, ogol 2017-08-21; fica a da RSSSF
- decidido fora de campo — Highlanders de Bulawayo Dynamos de Harare (2017-05-14): awarded 0-3; abandoned at 1-1 in 42' due to crowd trouble
- abandonado/suspenso, sem valer — Chapungu Dynamos de Harare (2017-06-18): abandoned at 0-4 in 56' due to broken goal post

### 2018

- ogol: 306 jogos casados (edição 123065 do ogol, 306 jogos)
- placar diferente no ogol — Triangle United x FC Platinum (2018-09-26): RSSSF 3-1, ogol 1-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- data diferente no ogol — FC Platinum x Dynamos de Harare: RSSSF 2018-09-29, ogol 2018-10-06; fica a da RSSSF
- data diferente no ogol — Harare City x Chicken Inn: RSSSF 2018-09-29, ogol 2018-10-06; fica a da RSSSF
- placar diferente no ogol — ZPC Kariba x Bulawayo Chiefs (2018-11-24): RSSSF 0-0, ogol 1-2; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- data diferente no ogol — FC Platinum x Chicken Inn: RSSSF 2018-10-24, ogol 2018-11-16; fica a da RSSSF
- data diferente no ogol — Chapungu x Highlanders de Bulawayo: RSSSF 2018-10-25, ogol 2018-11-16; fica a da RSSSF
- decidido fora de campo — ZPC Kariba FC Platinum (2018-03-17): awarded 0-3; ZPC Kariba dns, refusing to play their home fixture in Harare

### 2019

- ogol: 306 jogos casados (edição 141469 do ogol, 306 jogos)
- data diferente no ogol — TelOne x Chicken Inn: RSSSF 2019-08-07, ogol 2019-08-02; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x Chapungu: RSSSF 2019-08-07, ogol 2019-08-02; fica a da RSSSF
- data diferente no ogol — Ngezi Platinum Stars x Triangle United: RSSSF 2019-08-14, ogol 2019-08-09; fica a da RSSSF
- data diferente no ogol — FC Platinum x Harare City: RSSSF 2019-08-14, ogol 2019-08-09; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x TelOne: RSSSF 2019-08-31, ogol 2019-09-06; fica a da RSSSF
- data diferente no ogol — Bulawayo Chiefs x CAPS United: RSSSF 2019-08-31, ogol 2019-09-06; fica a da RSSSF
- data diferente no ogol — FC Platinum x Chicken Inn: RSSSF 2019-08-31, ogol 2019-09-06; fica a da RSSSF
- data diferente no ogol — Ngezi Platinum Stars x Herentals: RSSSF 2019-08-31, ogol 2019-09-06; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x Mushowani Stars: RSSSF 2019-09-01, ogol 2019-09-06; fica a da RSSSF
- data diferente no ogol — Manica Diamonds x Hwange: RSSSF 2019-09-01, ogol 2019-09-06; fica a da RSSSF
- data diferente no ogol — Black Rhinos x Harare City: RSSSF 2019-09-01, ogol 2019-09-06; fica a da RSSSF
- data diferente no ogol — Chapungu x Triangle United: RSSSF 2019-09-01, ogol 2019-09-06; fica a da RSSSF
- data diferente no ogol — Yadah Stars x ZPC Kariba: RSSSF 2019-09-02, ogol 2019-09-06; fica a da RSSSF
- data diferente no ogol — Herentals x FC Platinum: RSSSF 2019-09-08, ogol 2019-09-13; fica a da RSSSF
- data diferente no ogol — Triangle United x Black Rhinos: RSSSF 2019-09-08, ogol 2019-09-13; fica a da RSSSF
- data diferente no ogol — Harare City x CAPS United: RSSSF 2019-09-18, ogol 2019-09-13; fica a da RSSSF
- data diferente no ogol — Yadah Stars x Bulawayo Chiefs: RSSSF 2019-09-18, ogol 2019-09-13; fica a da RSSSF
- data diferente no ogol — ZPC Kariba x FC Platinum: RSSSF 2019-10-05, ogol 2019-10-11; fica a da RSSSF
- data diferente no ogol — Yadah Stars x Ngezi Platinum Stars: RSSSF 2019-10-05, ogol 2019-10-11; fica a da RSSSF
- data diferente no ogol — Chicken Inn x Chapungu: RSSSF 2019-10-05, ogol 2019-10-11; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Bulawayo Chiefs: RSSSF 2019-10-06, ogol 2019-10-11; fica a da RSSSF
- data diferente no ogol — Herentals x Highlanders de Bulawayo: RSSSF 2019-10-06, ogol 2019-10-11; fica a da RSSSF
- data diferente no ogol — Mushowani Stars x CAPS United: RSSSF 2019-10-06, ogol 2019-10-11; fica a da RSSSF
- data diferente no ogol — Hwange x Black Rhinos: RSSSF 2019-10-06, ogol 2019-10-11; fica a da RSSSF
- data diferente no ogol — Triangle United x Harare City: RSSSF 2019-10-06, ogol 2019-10-11; fica a da RSSSF
- data diferente no ogol — TelOne x Manica Diamonds: RSSSF 2019-10-06, ogol 2019-10-11; fica a da RSSSF
- data diferente no ogol — Ngezi Platinum Stars x Dynamos de Harare: RSSSF 2019-10-12, ogol 2019-10-18; fica a da RSSSF
- data diferente no ogol — Black Rhinos x Chicken Inn: RSSSF 2019-10-12, ogol 2019-10-18; fica a da RSSSF
- data diferente no ogol — FC Platinum x Yadah Stars: RSSSF 2019-10-12, ogol 2019-10-18; fica a da RSSSF
- data diferente no ogol — Harare City x Mushowani Stars: RSSSF 2019-10-12, ogol 2019-10-18; fica a da RSSSF
- data diferente no ogol — CAPS United x Hwange: RSSSF 2019-10-13, ogol 2019-10-18; fica a da RSSSF
- data diferente no ogol — Bulawayo Chiefs x Triangle United: RSSSF 2019-10-13, ogol 2019-10-18; fica a da RSSSF
- data diferente no ogol — Chapungu x Herentals: RSSSF 2019-10-13, ogol 2019-10-18; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x TelOne: RSSSF 2019-10-13, ogol 2019-10-18; fica a da RSSSF
- data diferente no ogol — Manica Diamonds x ZPC Kariba: RSSSF 2019-10-13, ogol 2019-10-18; fica a da RSSSF
- data diferente no ogol — TelOne x Chapungu: RSSSF 2019-10-19, ogol 2019-10-25; fica a da RSSSF
- data diferente no ogol — Yadah Stars x Manica Diamonds: RSSSF 2019-10-19, ogol 2019-10-25; fica a da RSSSF
- data diferente no ogol — Mushowani Stars x Triangle United: RSSSF 2019-10-19, ogol 2019-10-25; fica a da RSSSF
- data diferente no ogol — Herentals x Black Rhinos: RSSSF 2019-10-19, ogol 2019-10-25; fica a da RSSSF
- data diferente no ogol — Hwange x Harare City: RSSSF 2019-10-20, ogol 2019-10-25; fica a da RSSSF
- data diferente no ogol — Ngezi Platinum Stars x Manica Diamonds: RSSSF 2019-11-02, ogol 2019-11-08; fica a da RSSSF
- data diferente no ogol — FC Platinum x Bulawayo Chiefs: RSSSF 2019-11-02, ogol 2019-11-08; fica a da RSSSF
- data diferente no ogol — Herentals x Harare City: RSSSF 2019-11-02, ogol 2019-11-08; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Highlanders de Bulawayo: RSSSF 2019-11-03, ogol 2019-11-08; fica a da RSSSF
- data diferente no ogol — Yadah Stars x Chapungu: RSSSF 2019-11-03, ogol 2019-11-08; fica a da RSSSF
- data diferente no ogol — ZPC Kariba x Black Rhinos: RSSSF 2019-11-03, ogol 2019-11-08; fica a da RSSSF
- data diferente no ogol — Hwange x Mushowani Stars: RSSSF 2019-11-03, ogol 2019-11-08; fica a da RSSSF
- data diferente no ogol — TelOne x CAPS United: RSSSF 2019-11-03, ogol 2019-11-08; fica a da RSSSF
- data diferente no ogol — FC Platinum x Highlanders de Bulawayo: RSSSF 2019-11-16, ogol 2019-11-22; fica a da RSSSF
- data diferente no ogol — Ngezi Platinum Stars x Chapungu: RSSSF 2019-11-16, ogol 2019-11-22; fica a da RSSSF
- data diferente no ogol — Chicken Inn x Hwange: RSSSF 2019-11-16, ogol 2019-11-22; fica a da RSSSF
- data diferente no ogol — TelOne x Triangle United: RSSSF 2019-11-16, ogol 2019-11-22; fica a da RSSSF
- data diferente no ogol — Herentals x Mushowani Stars: RSSSF 2019-11-16, ogol 2019-11-22; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Black Rhinos: RSSSF 2019-11-17, ogol 2019-11-22; fica a da RSSSF
- data diferente no ogol — Yadah Stars x CAPS United: RSSSF 2019-11-17, ogol 2019-11-22; fica a da RSSSF
- data diferente no ogol — Manica Diamonds x Bulawayo Chiefs: RSSSF 2019-11-17, ogol 2019-11-22; fica a da RSSSF
- data diferente no ogol — ZPC Kariba x Harare City: RSSSF 2019-11-17, ogol 2019-11-22; fica a da RSSSF
- data diferente no ogol — Bulawayo Chiefs x Chicken Inn: RSSSF 2019-11-23, ogol 2019-11-29; fica a da RSSSF
- data diferente no ogol — Harare City x Yadah Stars: RSSSF 2019-11-23, ogol 2019-11-29; fica a da RSSSF
- data diferente no ogol — CAPS United x Dynamos de Harare: RSSSF 2019-11-24, ogol 2019-11-29; fica a da RSSSF
- data diferente no ogol — Mushowani Stars x TelOne: RSSSF 2019-11-24, ogol 2019-11-29; fica a da RSSSF
- data diferente no ogol — Hwange x Herentals: RSSSF 2019-11-24, ogol 2019-11-29; fica a da RSSSF
- data diferente no ogol — Triangle United x ZPC Kariba: RSSSF 2019-11-24, ogol 2019-11-29; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x Manica Diamonds: RSSSF 2019-11-24, ogol 2019-11-29; fica a da RSSSF
- data diferente no ogol — Chapungu x FC Platinum: RSSSF 2019-11-24, ogol 2019-11-29; fica a da RSSSF
- data diferente no ogol — Black Rhinos x Ngezi Platinum Stars: RSSSF 2019-11-25, ogol 2019-11-29; fica a da RSSSF
- data diferente no ogol — Yadah Stars x Triangle United: RSSSF 2019-12-10, ogol 2019-12-06; fica a da RSSSF
- data diferente no ogol — Highlanders de Bulawayo x Bulawayo Chiefs: RSSSF 2019-12-11, ogol 2019-12-06; fica a da RSSSF
- data diferente no ogol — Manica Diamonds x Chapungu: RSSSF 2019-12-11, ogol 2019-12-06; fica a da RSSSF
- data diferente no ogol — Ngezi Platinum Stars x CAPS United: RSSSF 2019-12-11, ogol 2019-12-06; fica a da RSSSF
- data diferente no ogol — Herentals x Chicken Inn: RSSSF 2019-12-11, ogol 2019-12-06; fica a da RSSSF
- data diferente no ogol — TelOne x Hwange: RSSSF 2019-12-11, ogol 2019-12-06; fica a da RSSSF
- data diferente no ogol — ZPC Kariba x Mushowani Stars: RSSSF 2019-12-11, ogol 2019-12-06; fica a da RSSSF
- data diferente no ogol — FC Platinum x Black Rhinos: RSSSF 2019-12-11, ogol 2019-12-06; fica a da RSSSF
- data diferente no ogol — Dynamos de Harare x Harare City: RSSSF 2019-12-11, ogol 2019-12-06; fica a da RSSSF
- data diferente no ogol — Black Rhinos x Bulawayo Chiefs: RSSSF 2019-05-15, ogol 2019-04-12; fica a da RSSSF
- data diferente no ogol — CAPS United x Chapungu: RSSSF 2019-05-16, ogol 2019-04-12; fica a da RSSSF
- data diferente no ogol — Triangle United x Yadah Stars: RSSSF 2019-09-22, ogol 2019-07-26; fica a da RSSSF
- data diferente no ogol — Bulawayo Chiefs x Highlanders de Bulawayo: RSSSF 2019-09-25, ogol 2019-07-26; fica a da RSSSF
- data diferente no ogol — Chicken Inn x Herentals: RSSSF 2019-09-25, ogol 2019-07-26; fica a da RSSSF
- data diferente no ogol — Manica Diamonds x Triangle United: RSSSF 2019-09-04, ogol 2019-08-23; fica a da RSSSF
- data diferente no ogol — FC Platinum x Mushowani Stars: RSSSF 2019-09-21, ogol 2019-08-23; fica a da RSSSF
- data diferente no ogol — Triangle United x Hwange: RSSSF 2019-12-01, ogol 2019-11-01; fica a da RSSSF

### 2021/22

- decidido fora de campo — FC Platinum Highlanders de Bulawayo (2022-04-23): awarded 3-0; abandoned at 1-1 in 84' due to pitch invasion by Highlanders supporters
- decidido fora de campo — Highlanders de Bulawayo Dynamos de Harare (2022-05-15): awarded 3-0; abandoned at 1-0 in 93' due to crowd trouble

### 2023

- ogol: 306 jogos casados (edição 177881 do ogol, 306 jogos)
- decidido fora de campo — Sheasham CAPS United (2023-05-21): awarded 0-3, Sheasham dns
- decidido fora de campo — Dynamos de Harare Highlanders de Bulawayo (2023-09-10): awarded 3-0; abandoned at 2-0 in 38';

### 2024

- ZPC Kariba x Highlanders de Bulawayo (18/05): 1-1 na RSSSF, 0-0 no ogol; fica a RSSSF (a tabela final fecha com o 1-1).
- ogol: 306 jogos casados (edição 183868 do ogol, 306 jogos)
- placar diferente no ogol — ZPC Kariba x Highlanders de Bulawayo (2024-05-18): RSSSF 1-1, ogol 0-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- decidido fora de campo — FC Platinum CAPS United (2024-04-06): awarded 3-0; abandoned at 1-0 in 87' due to crowd trouble
- decidido fora de campo — Chegutu Pirates Dynamos de Harare (2024-04-25): awarded 0-3; abandoned at 0-1 in injury time due to crowd trouble

### 2025

- ogol: 306 jogos casados (edição 195776 do ogol, 306 jogos)
- placar diferente no ogol — Ngezi Platinum Stars x Kwekwe United (2025-06-28): RSSSF 5-2, ogol 1-1; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- placar diferente no ogol — Triangle United x Herentals (2025-08-31): RSSSF 4-2, ogol 3-0; fica o da RSSSF (a soma dos jogos da RSSSF fecha com a tabela final)
- data diferente no ogol — Triangle United x Simba Bhora: RSSSF 2025-10-12, ogol 2025-09-28; fica a da RSSSF
- decidido fora de campo — Kwekwe United Herentals (2025-04-21): awarded 0-3, Kwekwe dns
- decidido fora de campo — Scottland FC Chicken Inn (2025-05-23): awarded 3-0; abandoned at 0-0 in injury time due to crowd trouble after a penalty had been awarded to Scottland
- decidido fora de campo — FC Platinum Dynamos de Harare (2025-06-22): awarded 3-0; abandoned at 1-1 in 75', Dynamos walked off

### 2026

- ogol: 306 jogos casados (edição 212795 do ogol, 306 jogos)
- abandonado/suspenso, sem valer — Hardrock FC Dynamos de Harare (2026-05-24): abandoned at 1-1 in 76' due to crowd trouble
- decidido fora de campo — Manica Diamonds MWOS FC (2026-11-21): awarded 0-3, Manica dns

