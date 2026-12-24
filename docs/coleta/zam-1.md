# Campeonato Zambiano (1ª divisão) — coleta de dados

Gerado por `python coleta/zam-1/importar.py`. Pacote em `data/coleta/zam-1/pacote/`.

**Edições:** 65, de 1962 a 2025/26, como a lista de campeões da RSSSF (`zambchamp.html`): ano civil até 2019, duas metades de 2019/20 em diante (o "2020" da lista é a 2019/20). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Fora do pacote:** a liga da Rodésia e Niassalândia de 1961 (interrompida), os campeonatos das federações regionais de antes de 1962, 2026/27 (em andamento), a copa, a supercopa e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem vice; página de cada temporada, fora 1992 e 1996: poucos jogos ou só a tabela até 1998, a temporada inteira de 1999 em diante e em 1972); Wikipédia em inglês (lista de campeões por clube, 2ª fonte). O ogol não tem a liga.

**Clubes:** o nome mais usado (a RSSSF recente). Regras em `coleta/zam-1/clubes_zam.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1962 | 3 | 17 (17) | 85 | 0 | 0 / 0 | Roan United | jogos incompletos (só os resultados que a página traz) |
| 1963 | 3 | 1 (1) | 17 | 0 | 0 / 0 | Mufulira Wanderers | jogos incompletos (só os resultados que a página traz) |
| 1964 | 3 | 1 (1) | 13 | 0 | 0 / 0 | City of Lusaka | jogos incompletos (só os resultados que a página traz) |
| 1965 | 2 | 10 (10) | 57 | 0 | 0 / 0 | Mufulira Wanderers | jogos incompletos (só os resultados que a página traz) |
| 1966 | 4 | 1 (1) | 3 | 0 | 0 / 0 | Mufulira Wanderers | jogos incompletos (só os resultados que a página traz) |
| 1967 | 3 | 1 (1) | 2 | 0 | 0 / 0 | Mufulira Wanderers | jogos incompletos (só os resultados que a página traz) |
| 1968 | 3 | 2 (2) | 7 | 0 | 0 / 0 | Kabwe Warriors | jogos incompletos (só os resultados que a página traz) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mufulira Wanderers | sem jogos (só o campeão) |
| 1970 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Kabwe Warriors | sem jogos (só a classificação incompleta) |
| 1971 | 3 | 1 (1) | 3 | 0 | 0 / 0 | Kabwe Warriors | jogos incompletos (só os resultados que a página traz) |
| 1972 | 14 | 149 (149) | 646 | 0 | 0 / 0 | Kabwe Warriors | jogos incompletos (só os resultados que a página traz) |
| 1973 | 2 | 1 (1) | 5 | 0 | 0 / 0 | Green Buffaloes | jogos incompletos (só os resultados que a página traz) |
| 1974 | 4 | 0 (0) | 0 | 0 | 0 / 0 | Green Buffaloes | sem jogos (só a classificação incompleta) |
| 1975 | 2 | 1 (1) | 1 | 0 | 0 / 0 | Green Buffaloes | jogos incompletos (só os resultados que a página traz) |
| 1976 | 3 | 1 (1) | 3 | 0 | 0 / 0 | Mufulira Wanderers | jogos incompletos (só os resultados que a página traz) |
| 1977 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Green Buffaloes | sem jogos (só o campeão) |
| 1978 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mufulira Wanderers | sem jogos (só o campeão) |
| 1979 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Green Buffaloes | sem jogos (só a tabela final) |
| 1980 | 2 | 2 (2) | 6 | 0 | 0 / 0 | Nchanga Rangers | jogos incompletos (só os resultados que a página traz) |
| 1981 | 2 | 3 (3) | 13 | 0 | 0 / 0 | Green Buffaloes | jogos incompletos (só os resultados que a página traz) |
| 1982 | 5 | 4 (4) | 8 | 2 | 0 / 0 | Nkana | jogos incompletos (só os resultados que a página traz) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Nkana | sem jogos (só o campeão) |
| 1984 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Power Dynamos | sem jogos (só a tabela final) |
| 1985 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Nkana | sem jogos (só a tabela final) |
| 1986 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Nkana | sem jogos (só a classificação incompleta) |
| 1987 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Kabwe Warriors | sem jogos (só a tabela final) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Nkana | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Nkana | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Nkana | sem jogos (só o campeão) |
| 1991 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Power Dynamos | sem jogos (só a tabela final) |
| 1992 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Nkana | sem jogos (só o campeão) |
| 1993 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Nkana | sem jogos (só a tabela final) |
| 1994 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Power Dynamos | sem jogos (só a tabela final) |
| 1995 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Mufulira Wanderers | sem jogos (só a tabela final) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mufulira Wanderers | sem jogos (só o campeão) |
| 1997 | 16 | 13 (13) | 30 | 0 | 0 / 0 | Power Dynamos | jogos incompletos (só os resultados que a página traz) |
| 1998 | 15 | 0 (0) | 0 | 0 | 0 / 0 | Nchanga Rangers | sem jogos (só a classificação incompleta) |
| 1999 | 16 | 139 (139) | 274 | 0 | 0 / 0 | Nkana | jogos incompletos (só os resultados que a página traz; a classificação é a última tabela) |
| 2000 | 16 | 239 (239) | 458 | 281 | 0 / 0 | Power Dynamos | jogos incompletos (faltam 2 jogos na página; alguns placares não fecham com a tabela) |
| 2001 | 17 | 237 (237) | 504 | 325 | 0 / 0 | Nkana | jogos incompletos (faltam 3 jogos na página; alguns placares não fecham com a tabela) |
| 2002 | 16 | 241 (241) | 500 | 230 | 1 / 0 | Zanaco | pontos corridos |
| 2003 | 16 | 240 (240) | 533 | 507 | 1 / 0 | Zanaco | pontos corridos |
| 2004 | 16 | 241 (241) | 449 | 443 | 1 / 0 | Red Arrows | pontos corridos |
| 2005 | 16 | 240 (240) | 493 | 478 | 1 / 0 | Zanaco | pontos corridos |
| 2006 | 16 | 240 (240) | 489 | 477 | 0 / 1 | Zanaco | pontos corridos |
| 2007 | 16 | 240 (240) | 466 | 455 | 1 / 0 | Zesco United | pontos corridos |
| 2008 | 16 | 240 (240) | 432 | 429 | 1 / 0 | Zesco United | pontos corridos |
| 2009 | 16 | 242 (242) | 449 | 437 | 1 / 0 | Zanaco | pontos corridos |
| 2010 | 16 | 237 (237) | 435 | 406 | 1 / 0 | Zesco United | pontos corridos |
| 2011 | 16 | 240 (240) | 467 | 446 | 1 / 0 | Power Dynamos | pontos corridos |
| 2012 | 16 | 240 (240) | 474 | 0 | 1 / 0 | Zanaco | pontos corridos |
| 2013 | 16 | 240 (240) | 510 | 498 | 1 / 0 | Nkana | pontos corridos |
| 2014 | 16 | 240 (240) | 533 | 524 | 1 / 0 | Zesco United | pontos corridos |
| 2015 | 16 | 240 (240) | 475 | 458 | 1 / 0 | Zesco United | pontos corridos |
| 2016 | 18 | 306 (306) | 605 | 588 | 1 / 0 | Zanaco | pontos corridos |
| 2017 | 20 | 381 (381) | 761 | 754 | 1 / 0 | Zesco United | pontos corridos |
| 2018 | 20 | 380 (380) | 741 | 711 | 1 / 0 | Zesco United | pontos corridos |
| 2019 | 20 | 183 (183) | 406 | 387 | 2 / 0 | Zesco United | pontos corridos + jogos de classificação + mata-mata |
| 2019/20 | 18 | 245 (263) | 500 | 471 | 1 / 0 | Nkana | pontos corridos + fase final |
| 2020/21 | 18 | 306 (306) | 644 | 628 | 1 / 0 | Zesco United | pontos corridos |
| 2021/22 | 18 | 306 (306) | 592 | 587 | 1 / 0 | Red Arrows | pontos corridos |
| 2022/23 | 18 | 308 (308) | 641 | 623 | 1 / 0 | Power Dynamos | pontos corridos |
| 2023/24 | 18 | 307 (307) | 574 | 564 | 1 / 0 | Red Arrows | pontos corridos |
| 2024/25 | 18 | 307 (307) | 578 | 551 | 1 / 0 | Power Dynamos | pontos corridos |
| 2025/26 | 18 | 310 (310) | 536 | 485 | 1 / 0 | Power Dynamos | pontos corridos |

## Conferência e correções, edição a edição

### 1962

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

### 1963

- jogos incompletos (só os resultados que a página traz)

### 1964

- jogos incompletos (só os resultados que a página traz)

### 1965

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

### 1966

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

### 1967

- jogos incompletos (só os resultados que a página traz)

### 1968

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

### 1969

- a RSSSF só traz o campeão

### 1970

- a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

### 1971

- jogos incompletos (só os resultados que a página traz)

### 1972

- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — Green Buffaloes Kalulushi Modern Stars (1972-07-02): points awarded to Army; Kalulushi dns twice
- W.O./pontos para o mandante — Kabwe Warriors Mufulira Blackpool (1972-08-26): points awarded to Warriors; Blackpool dns due to bus breaking down on the way
- W.O./pontos para o mandante — Kabwe Warriors Roan United (1972-11-19): abandoned after 30'; awarded to Warriors

### 1973

- jogos incompletos (só os resultados que a página traz)

### 1974

- a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

### 1975

- jogos incompletos (só os resultados que a página traz)

### 1976

- jogos incompletos (só os resultados que a página traz)

### 1977

- a RSSSF só traz o campeão

### 1978

- a RSSSF só traz o campeão

### 1979

- a RSSSF só traz a tabela final

### 1980

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

### 1981

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

### 1982

- jogos incompletos (só os resultados que a página traz)

### 1983

- a RSSSF só traz o campeão

### 1984

- a RSSSF só traz a tabela final

### 1985

- a RSSSF só traz a tabela final

### 1986

- a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

### 1987

- a RSSSF só traz a tabela final

### 1988

- a RSSSF só traz o campeão

### 1989

- a RSSSF só traz o campeão

### 1990

- a RSSSF só traz o campeão

### 1991

- a RSSSF só traz a tabela final

### 1992

- a RSSSF só traz o campeão (sem página do ano)

### 1993

- a RSSSF só traz a tabela final

### 1994

- a RSSSF só traz a tabela final

### 1995

- a RSSSF só traz a tabela final

### 1996

- a RSSSF só traz o campeão (sem página do ano)

### 1997

- jogos incompletos (só os resultados que a página traz)

### 1998

- a RSSSF só traz a ordem dos primeiros (ou a ordem e os pontos)

### 1999

- jogos incompletos (só os resultados que a página traz; a classificação é a última tabela)
- tabela zamb99:103 fora da conferência: tabela do meio da temporada (depois da rodada 18)
- tabela zamb99:233 fora da conferência: tabela do meio da temporada ("Table around this stage")
- tabela zamb99:236 fora da conferência: tabela do meio da temporada ("Table around this stage", continuação)
- W.O./pontos para o visitante — Mufulira Blackpool Nchanga Rangers (1999-03-06): lt
- W.O./pontos para o mandante — Nkana Roan United (s/d): awarded to Nkana
- decidido fora de campo — Lusaka Tigers Railway Express (1999-11-10): R.E. used unregistered player
- abandonado/suspenso, sem valer — Ndola Wanderers Green Buffaloes (1999-11-21)

### 2000

- jogos incompletos (faltam 2 jogos na página; alguns placares não fecham com a tabela)

### 2001

- jogos incompletos (faltam 3 jogos na página; alguns placares não fecham com a tabela)

### 2002

- abandonado/suspenso, sem valer — Lusaka Dynamos Zanaco (2002-05-12): abandoned at 0-0 in 96'
- decidido fora de campo — Forest Rangers City of Lusaka (2002-06-30): Forest R. dns (players' strike); awarded 1-2 (?) to City
- decidido fora de campo — Forest Rangers Mufulira Wanderers (2002-07-02): Forest R. dns; awarded 1-2 (?) to Mufulira W.

### 2003

- sem ocorrências

### 2004

- decidido fora de campo — Kitwe United Chambishi (2004-07-06): abandoned in 83' at 1-0 when Chambishi walked off; awarded 3-0
- decidido fora de campo — Zanaco Forest Rangers (2004-10-02): abandoned in 86' at 0-0 when Rangers walked off after a penalty had been awarded to Zanaco; awarded 3-0 to Zanaco
- não jogado — Red Arrows Green Buffaloes (2004-11-07): Buffaloes dns

### 2005

- decidido fora de campo — National Assembly Chilanga Heroes (2005-10-14): awarded 3-0, Chilanga dns

### 2006

- Nkwazi não fecha com a tabela por um gol (27-36 x 28-37); sem terceira fonte (o ogol não tem a liga), os placares ficam os da página
- tabela publicada x jogos — zamb06:16: Nkwazi tabela [30, 9, 9, 12, 27, 36] jogos [30, 9, 9, 12, 28, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- decidido fora de campo — Green Buffaloes Kitwe United (2006-06-03): awarded 3-0, Kitwe dns

### 2007

- sem ocorrências

### 2008

- decidido fora de campo — Nkwazi Nkana (2008-11-29): awarded 2-0; abandoned at 1-1 in 90+4' due to crowd trouble following a penalty award to Nkwazi

### 2009

- abandonado/suspenso, sem valer — Roan United Nakambala Leopards (2009-05-09): abandoned at 1-0 due to bad weather
- decidido fora de campo — Zamtel Lusaka Dynamos (2009-05-23): awarded 0-2; Zamtel players on strike
- abandonado/suspenso, sem valer — Roan United Zanaco (2009-09-26): abandoned at 0-0 in 74' after linesman struck by object
- decidido fora de campo — Choma Eagles Zamtel (2009-11-15): awarded 2-0, Zamtel dns
- decidido fora de campo — Konkola Blades Zamtel (2009-11-29): awarded 2-0, Zamtel dns

### 2010

- não jogado — Konkola Blades Red Arrows (2010-11-06): neither team showed
- decidido fora de campo — Lusaka Dynamos Nchanga Rangers (2010-11-06): awarded 0-2, Dynamos withdrew
- não jogado — Green Buffaloes Nkana (2010-11-06): Green Buffaloes dns
- não jogado — Kabwe Warriors Roan United (2010-11-06): Kabwe Warriors dns
- não jogado — National Assembly Forest Rangers (2010-11-06): National Assembly dns
- não jogado — Zesco United City of Lusaka (2010-11-06): City of Lusaka dns
- não jogado — Choma Eagles Konkola Blades (2010-11-13)
- não jogado — Nchanga Rangers Red Arrows (2010-11-13)
- não jogado — Forest Rangers Green Buffaloes (2010-11-13): Green Buffaloes dns
- não jogado — City of Lusaka Kabwe Warriors (2010-11-13)
- não jogado — Roan United National Assembly (2010-11-13): National Assembly dns
- decidido fora de campo — Nkana Lusaka Dynamos (2010-11-13): awarded 2-0, Dynamos withdrew

### 2011

- sem ocorrências

### 2012

- decidido fora de campo — Roan United Power Dynamos (2012-10-06): awarded 0-3; abandoned at 1-2 in injury time due to crowd trouble

### 2013

- decidido fora de campo — Power Dynamos Nchanga Rangers (2013-08-10): awarded 0-3; originally 0-0, Dynamos used ineligible player
- decidido fora de campo — Konkola Blades Nkana (2013-10-27): awarded 3-0; abandoned at 1-0 in 87' due to crowd trouble

### 2014

- decidido fora de campo — Kabwe Warriors Green Eagles (2014-04-12): awarded 0-3; abandoned at 0-2 in 70' due to crowd trouble
- decidido fora de campo — Roan United Red Arrows (2014-05-17): awarded 0-2; abandoned at 0-1 in 95' due to crowd trouble
- decidido fora de campo — Kabwe Warriors Nkana (2014-08-30): awarded 0-2; abandoned at 0-1 in 87' due to crowd trouble
- decidido fora de campo — Zanaco Kabwe Warriors (2014-09-07): awarded 2-0; abandoned at 1-0 in 90' due to crowd trouble

### 2015

- decidido fora de campo — Forest Rangers Nchanga Rangers (2015-07-19): awarded 0-3, originally 1-1
- decidido fora de campo — Mufulira Wanderers Zesco United (2015-08-08): awarded 0-3; abandoned at 0-1 in 31' due to crowd trouble

### 2016

- decidido fora de campo — Lumwana Radiants NAPSA Stars (2016-06-26): awarded 3-0; abandoned at 1-1 in 84', Napsa walked off
- decidido fora de campo — Mufulira Blackpool Green Eagles (2016-10-22): awarded 0-3; abandoned at 1-1 in 87' due to crowd trouble
- decidido fora de campo — Power Dynamos Mufulira Wanderers (2016-10-23): awarded 0-3; abandoned at 0-1 at half-time due to crowd trouble

### 2017

- decidido fora de campo — Lusaka Dynamos Power Dynamos (2017-04-09): awarded 0-2; originally 3-3
- abandonado/suspenso, sem valer — Nakambala Leopards Green Eagles (2017-11-15): abandoned at 1-0 in 35' due to storm and waterlogged pitch

### 2018

- decidido fora de campo — Nkana Forest Rangers (2018-03-25): awarded 3-0, Forest Rangers dns
- decidido fora de campo — Nkana Red Arrows (2018-06-02): awarded 3-0; abandoned at 3-2 in 90', Red Arrows walked off
- decidido fora de campo — Zesco United Nkana (2018-07-13): awarded 0-3; abandoned at 1-1 in injury time due to crowd trouble following penalty award to Nkana
- decidido fora de campo — Power Dynamos New Monze Swallows (2018-09-15): awarded 3-0, Swallows dns

### 2019

- abandonado/suspenso, sem valer — Kitwe United Kabwe Warriors (2019-02-02): abandoned at 0-0 in 54' due to heavy rain
- decidido fora de campo — Prison Leopards Mufulira Wanderers (2019-03-30): awarded 0-3; originally 1-0, Prison Leopards fielded incorrectly registered player
- decidido fora de campo — Green Buffaloes Prison Leopards (2019-04-06): awarded 3-0; originally 1-0, Prison Leopards fielded incorrectly registered player
- decidido fora de campo — Kabwe Warriors Nakambala Leopards (2019-04-20): awarded 3-0; abandoned at 2-0 in 88', Nakambala walked off

### 2019/20

- decidido fora de campo — Nkwazi Forest Rangers (2019-08-31): awarded 0-3, originally 1-0; Nkwazi used ineligible player (Shaderick Mayembe)
- abandonado/suspenso, sem valer — Kansanshi Dynamos Nakambala Leopards (2020-01-04): abandoned at 0-0 at half-time due to heavy rain
- não jogado — Forest Rangers Zanaco (2020-07-18): first awarded 0-3, Forest dns; award revoked Aug 6
- decidido fora de campo — Buildcon Nakambala Leopards (2020-07-22): awarded 3-0, Nakambala dns
- decidido fora de campo — Green Buffaloes Kabwe Youth Academy (2020-08-02): awarded 3-0, Kabwe Youth dns
- decidido fora de campo — Nakambala Leopards Zanaco (2020-08-02): awarded 0-3, Nakambala dns
- decidido fora de campo — Nkana Nakambala Leopards (2020-08-06): awarded 3-0, Nakambala dns
- decidido fora de campo — Kabwe Warriors Power Dynamos (2020-08-06): awarded 0-3, Kabwe dns
- decidido fora de campo — Kabwe Youth Academy Mufulira Wanderers (2020-08-06): awarded 0-3, Kabwe Youth dns

### 2020/21

- decidido fora de campo — Young Green Eagles Nkana (2021-06-12): awarded 0-3, originally 3-2; Young Green Eagles had suspended player on bench for which they had received permission by the FAZ

### 2021/22

- sem ocorrências

### 2022/23

- decidido fora de campo — Chambishi Red Arrows (2022-10-15): awarded 0-3; abandoned at 3-4 due to crowd trouble
- abandonado/suspenso, sem valer — Zesco United Green Eagles (2023-02-04): abandoned at 1-0 in 53' due to heavy rain
- abandonado/suspenso, sem valer — Kansanshi Dynamos Zesco United (2023-03-04): abandoned at 1-0 at half-time due to heavy rain
- decidido fora de campo — Kansanshi Dynamos Buildcon (2023-04-16): awarded 3-0, Buildcon dns
- decidido fora de campo — Red Arrows FC MUZA (2023-04-22): awarded 0-3; abandoned at 1-1 at half-time due to tunnel incident involving MUZA players and Red Arrows officials

### 2023/24

- abandonado/suspenso, sem valer — Nkwazi Trident (2023-11-25): abandoned at 1-1 at half-time due to heavy rain
- decidido fora de campo — FC MUZA Nkwazi (2024-04-24): awarded 3-0; abandoned at 0-0 in 84' due to protest Nkwazi against penalty awarded to MUZA

### 2024/25

- abandonado/suspenso, sem valer — Atletico Lusaka Kabwe Warriors (2025-03-12): abandoned at 0-0 in 33' due to heavy rain

### 2025/26

- decidido fora de campo — Zesco United Konkola Blades (2025-08-16): awarded 0-3; originally 0-0, Zesco used ineligible players
- decidido fora de campo — Nkana Green Buffaloes (2025-08-30): awarded 0-3; originally 1-0, Nkana used ineligible player
- abandonado/suspenso, sem valer — Kabwe Warriors Mines United (2025-11-29): abandoned at 1-0 in 69' due to heavy rain
- abandonado/suspenso, sem valer — Green Eagles Kansanshi Dynamos (2026-02-28): abandoned at 1-0 in 15' due to heavy rain
- abandonado/suspenso, sem valer — Nchanga Rangers Zesco United (2026-03-19): abandoned at 0-0 after 5' due to heavy rain
- abandonado/suspenso, sem valer — Power Dynamos FC Leopards (2026-03-19): abandoned at 0-0 after 7' due to heavy rain

