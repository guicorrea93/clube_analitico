# Campeonato Queniano (1ª divisão) — coleta de dados

Gerado por `python coleta/ken-1/importar.py`. Pacote em `data/coleta/ken-1/pacote/`.

**Edições:** 65, de 1961 a 2025/26, como a lista de campeões da RSSSF (`kenyachamp.html`): 62 campeões, e 1961, 1971 e 2021/22 sem campeão. Temporadas como as páginas (ano civil até 2018, duas metades de 2018/19 em diante, e 1970/71 e 2002/03 a 2006/07); a lista usa o ano do fim nesses anos. Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Decisões do Guilherme (16/12, opção A nas duas):** 1961 e 1971 (abandonados) e 2021/22 (anulada pela federação em 09/11/2023, com o Tusker FC em 1º; a Wikipédia o dá campeão) entram sem campeão; 2003/04: a liga oficial (KFF/STC) e o torneio de 8 clubes, com o Ulinzi Stars campeão (a RSSSF o conta); a liga rebelde fica de fora.

**Pela RSSSF:** 1969 (Nakuru All Stars; "other sources: scrapped", a Wikipédia dá "not held"); 2002/03 (o título do Nzoia Sugar foi cassado e a final, refeita, deu o título ao Ulinzi Stars).

**Fora do pacote:** 1962 (sem campeonato), a liga rebelde de 2003/04, a 2026/27 (em andamento), as copas e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem vice; páginas de quase todos os anos: até 1999 jogos e tabelas incompletos, a temporada inteira de 1998 em diante); ogol (Kenya Premier League: os jogos de 2009 a 2025/26, para conferir data e placar); Wikipédia em inglês (lista de campeões, que copia a da RSSSF) e as tabelas dos artigos de temporada em inglês e em francês (3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/ken-1/clubes_ken.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1961 | 0 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1963 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Nakuru All Stars | sem jogos (só a tabela final) |
| 1964 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Luo Union | sem jogos (só a tabela final) |
| 1965 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Feisal FC | sem jogos (só a classificação incompleta) |
| 1966 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AFC Leopards | sem jogos (só o campeão) |
| 1967 | 12 | 1 (1) | 14 | 0 | 0 / 0 | AFC Leopards | jogos incompletos (só os resultados que a página traz) |
| 1968 | 1 | 1 (1) | 3 | 0 | 0 / 0 | Gor Mahia | jogos incompletos (só os resultados que a página traz) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Nakuru All Stars | sem jogos (só o campeão) |
| 1970/71 | 3 | 7 (7) | 38 | 0 | 0 / 0 | AFC Leopards | jogos incompletos (só os resultados que a página traz) |
| 1971 | 0 | 0 (0) | 0 | 0 | 0 / 0 | — | temporada não terminada |
| 1972 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Tusker FC | sem jogos (só o campeão) |
| 1973 | 3 | 3 (3) | 8 | 0 | 1 / 0 | AFC Leopards | pontos corridos |
| 1974 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Gor Mahia | sem jogos (só a tabela final) |
| 1975 | 14 | 4 (4) | 10 | 1 | 0 / 0 | Luo Union | jogos incompletos (só os resultados que a página traz) |
| 1976 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Gor Mahia | sem jogos (só a classificação incompleta) |
| 1977 | 13 | 110 (110) | 324 | 0 | 0 / 0 | Tusker FC | jogos incompletos (só os resultados que a página traz) |
| 1978 | 3 | 24 (24) | 72 | 0 | 0 / 0 | Tusker FC | jogos incompletos (só os resultados que a página traz) |
| 1979 | 3 | 1 (1) | 1 | 1 | 0 / 0 | Gor Mahia | jogos incompletos (só os resultados que a página traz) |
| 1980 | 13 | 153 (153) | 481 | 411 | 0 / 0 | AFC Leopards | jogos incompletos (só os resultados que a página traz) |
| 1981 | 18 | 0 (0) | 0 | 0 | 0 / 0 | AFC Leopards | sem jogos (só a classificação incompleta) |
| 1982 | 18 | 0 (0) | 0 | 0 | 0 / 0 | AFC Leopards | sem jogos (só a tabela final) |
| 1983 | 20 | 338 (338) | 925 | 794 | 0 / 0 | Gor Mahia | jogos incompletos (só os resultados que a página traz) |
| 1984 | 18 | 3 (3) | 21 | 0 | 0 / 0 | Gor Mahia | jogos incompletos (só os resultados que a página traz) |
| 1985 | 18 | 1 (1) | 3 | 0 | 0 / 0 | Gor Mahia | jogos incompletos (só os resultados que a página traz) |
| 1986 | 20 | 0 (0) | 0 | 0 | 0 / 0 | AFC Leopards | sem jogos (só a tabela final) |
| 1987 | 19 | 162 (162) | 430 | 0 | 0 / 0 | Gor Mahia | jogos incompletos (só os resultados que a página traz) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AFC Leopards | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | AFC Leopards | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Gor Mahia | sem jogos (só o campeão) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Gor Mahia | sem jogos (só o campeão) |
| 1992 | 1 | 222 (222) | 433 | 381 | 0 / 0 | AFC Leopards | jogos incompletos (só os resultados que a página traz) |
| 1993 | 1 | 1 (1) | 0 | 0 | 0 / 0 | Gor Mahia | jogos incompletos (só os resultados que a página traz) |
| 1994 | 21 | 0 (0) | 0 | 0 | 0 / 0 | Tusker FC | sem jogos (só a tabela final) |
| 1995 | 1 | 14 (14) | 33 | 0 | 0 / 0 | Gor Mahia | jogos incompletos (só os resultados que a página traz) |
| 1996 | 18 | 0 (0) | 0 | 0 | 0 / 0 | Tusker FC | sem jogos (só a tabela final) |
| 1997 | 17 | 20 (20) | 47 | 0 | 0 / 0 | Utalii FC | jogos incompletos (só os resultados que a página traz) |
| 1998 | 19 | 268 (268) | 510 | 0 | 0 / 0 | AFC Leopards | jogos incompletos (só os resultados que a página traz) |
| 1999 | 21 | 301 (301) | 598 | 0 | 0 / 0 | Tusker FC | jogos incompletos (só os resultados que a página traz) |
| 2000 | 24 | 167 (167) | 345 | 0 | 0 / 0 | Tusker FC | jogos incompletos (só os resultados que a página traz) |
| 2001 | 20 | 356 (356) | 734 | 0 | 0 / 1 | Oserian | pontos corridos |
| 2002 | 22 | 213 (213) | 453 | 4 | 0 / 0 | Oserian | jogos incompletos (só os resultados que a página traz) |
| 2002/03 | 24 | 254 (254) | 487 | 23 | 2 / 0 | Ulinzi Stars | 2 grupos + jogos de classificação + mata-mata |
| 2003/04 | 17 | 141 (141) | 230 | 127 | 0 / 0 | Ulinzi Stars | jogos incompletos (só os resultados que a página traz) |
| 2004/05 | 24 | 264 (264) | 483 | 138 | 0 / 0 | Ulinzi Stars | jogos incompletos (só os resultados que a página traz) |
| 2005/06 | 20 | 359 (359) | 707 | 105 | 0 / 0 | Sony Sugar | jogos incompletos (só os resultados que a página traz) |
| 2006/07 | 20 | 293 (293) | 485 | 4 | 1 / 0 | Tusker FC | pontos corridos |
| 2008 | 16 | 242 (242) | 451 | 0 | 1 / 0 | Mathare United | pontos corridos |
| 2009 | 16 | 241 (241) | 487 | 10 | 1 / 0 | Sofapaka | pontos corridos |
| 2010 | 16 | 242 (242) | 455 | 77 | 1 / 0 | Ulinzi Stars | pontos corridos |
| 2011 | 16 | 241 (241) | 488 | 217 | 1 / 0 | Tusker FC | pontos corridos |
| 2012 | 16 | 240 (240) | 458 | 0 | 1 / 0 | Tusker FC | pontos corridos |
| 2013 | 16 | 240 (240) | 432 | 0 | 1 / 0 | Gor Mahia | pontos corridos |
| 2014 | 16 | 241 (241) | 453 | 0 | 1 / 0 | Gor Mahia | pontos corridos |
| 2015 | 16 | 240 (240) | 534 | 0 | 1 / 0 | Gor Mahia | pontos corridos |
| 2016 | 16 | 240 (240) | 456 | 0 | 1 / 0 | Tusker FC | pontos corridos |
| 2017 | 18 | 306 (306) | 620 | 0 | 1 / 0 | Gor Mahia | pontos corridos |
| 2018 | 18 | 306 (306) | 711 | 0 | 1 / 0 | Gor Mahia | pontos corridos |
| 2018/19 | 18 | 307 (307) | 687 | 0 | 1 / 0 | Gor Mahia | pontos corridos |
| 2019/20 | 18 | 202 (202) | 506 | 0 | 1 / 0 | Gor Mahia | pontos corridos |
| 2020/21 | 18 | 287 (287) | 603 | 0 | 0 / 1 | Tusker FC | pontos corridos |
| 2021/22 | 18 | 306 (306) | 672 | 0 | 1 / 0 | — | temporada não terminada |
| 2022/23 | 18 | 306 (306) | 676 | 0 | 1 / 0 | Gor Mahia | pontos corridos |
| 2023/24 | 18 | 307 (307) | 628 | 0 | 1 / 0 | Gor Mahia | pontos corridos |
| 2024/25 | 18 | 308 (308) | 605 | 0 | 1 / 0 | Kenya Police | pontos corridos |
| 2025/26 | 18 | 307 (307) | 613 | 0 | 1 / 0 | Gor Mahia | pontos corridos |

## Conferência e correções, edição a edição

### 1961

- campeonato abandonado ("abandoned"), sem campeão

### 1963

- a RSSSF só traz a tabela final

### 1964

- a RSSSF só traz uma tabela "reportada" (faltam quatro jogos, sem resultado)

### 1965

- a RSSSF só traz a tabela final "reportada", com os números completos só do campeão

### 1966

- a RSSSF só traz o campeão

### 1967

- jogos incompletos (só os resultados que a página traz)

### 1968

- jogos incompletos (só os resultados que a página traz)
- a RSSSF só traz os jogos do Gor Mahia (o mando não é certo) e os participantes

### 1969

- a RSSSF só traz o campeão (Nakuru All Stars; "other sources: scrapped", a Wikipédia en: "not held"): vale a RSSSF

### 1970/71

- jogos incompletos (só os resultados que a página traz)
- temporada de 1970, terminada em março de 1971; a RSSSF só traz o topo da tabela e alguns jogos
- abandonado/suspenso, sem valer — AFC Leopards Kenya Prisons (s/d): abandoned at 0-0 in 60'

### 1971

- campeonato abandonado ("abandoned"), sem campeão

### 1972

- a RSSSF só traz o campeão

### 1973

- sem ocorrências

### 1974

- a RSSSF só traz a tabela final

### 1975

- jogos incompletos (só os resultados que a página traz)

### 1976

- a RSSSF só traz a tabela final "reportada" (uma linha sem as vitórias, empates e derrotas)

### 1977

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final "reportada", que a própria RSSSF chama de "patently absurd"; os jogos são só os resultados conhecidos
- decidido fora de campo — Gor Mahia Luo Union (1977-04-09): Gor Mahia dns, awarded 0-3

### 1978

- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — Imara FC Kahawa Cannons (1978-06-28): originally 1-1; awarded to Maragoli after protest

### 1979

- jogos incompletos (só os resultados que a página traz)

### 1980

- jogos incompletos (só os resultados que a página traz)
- não jogado — MoW Kakamega Re-Union (1980-11-15)

### 1981

- a RSSSF só traz a tabela final (os gols do Kenya Textile Mills e do Re-Union estão errados na fonte da página)

### 1982

- a RSSSF só traz a tabela final

### 1983

- jogos incompletos (só os resultados que a página traz)

### 1984

- jogos incompletos (só os resultados que a página traz)

### 1985

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela de pouco antes do fim da temporada (falta a última rodada)

### 1986

- a RSSSF só traz a tabela final

### 1987

- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final, só com os pontos; a página traz uma tabela de agosto e parte dos jogos

### 1988

- a RSSSF só traz o campeão

### 1989

- a RSSSF só traz o campeão

### 1990

- a RSSSF só traz o campeão

### 1991

- a RSSSF só traz o campeão

### 1992

- jogos incompletos (só os resultados que a página traz)
- abandonado/suspenso, sem valer — Transcom 1-1 Eldoret KCC (1992-03-15): Abandoned - ruling not clear
- W.O./pontos para o mandante — Kisumu Telkom Eldoret FC (1992-03-22): Rivatex fail to show up - match awarded to Kisumu Posta

### 1993

- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — Bandari de Mombasa Eldoret FC (1993-04-03): bt; data incerta

### 1994

- a RSSSF só traz a tabela final

### 1995

- jogos incompletos (só os resultados que a página traz)

### 1996

- a RSSSF só traz a tabela final

### 1997

- jogos incompletos (só os resultados que a página traz)

### 1998

- jogos incompletos (só os resultados que a página traz)
- linha lida como jogo e descartada (clube não reconhecido): kenya98:286 «Kenya Breweries x Gor Mahia (?)»
- abandonado/suspenso, sem valer — Chemelil Sugar Sony Sugar (1998-02-02): abandoned at 1-1 in 85'
- W.O./pontos para o visitante — Utalii FC Mumias Sugar (1998-02-21): lt; data entre 21/02/1998 e 22/02/1998 (a página dá só o intervalo)
- W.O./pontos para o visitante — Reli FC Nzoia Sugar (1998-02-21): lt; data entre 21/02/1998 e 22/02/1998 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Shabana Sony Sugar (1998-03-15): abandoned at 0-2
- decidido fora de campo — Mumias Sugar Ulinzi Stars (1998-04-04): awarded 0-2 to Ulinzi; originally 0-0; data entre 04/04/1998 e 05/04/1998 (a página dá só o intervalo)
- decidido fora de campo — Mumias Sugar Re-Union (1998-04-18): awarded 0-2 to Re-Union; originally 3-0; data entre 18/04/1998 e 19/04/1998 (a página dá só o intervalo)
- W.O./pontos para o visitante — Shabana Eldoret FC (1998-04-25): lt; data entre 25/04/1998 e 26/04/1998 (a página dá só o intervalo)
- W.O./pontos para o mandante — Oserian Sony Sugar (1998-04-25): bt; data entre 25/04/1998 e 26/04/1998 (a página dá só o intervalo)
- decidido fora de campo — Gor Mahia Re-Union (s/d): awarded 0-2 to Re-Union; originally 3-0
- abandonado/suspenso, sem valer — Reli FC Mafuko Bombers (1998-05-24): abandoned at 0-1 due to rain
- abandonado/suspenso, sem valer — Re-Union Green Berets (1998-05-24): abandoned at 1-1 due to rain
- anulado — Oserian 1-1 Sony Sugar (1998-08-08): annulled?; data entre 08/08/1998 e 09/08/1998 (a página dá só o intervalo)
- decidido fora de campo — Ulinzi Stars Reli FC (1998-08-29): awarded 0-2, originally 2-0
- não jogado — AFC Leopards Mumias Sugar (1998-09-12): first awarded 2-0; not played due to temporary suspension Mumias; award revoked, to be replayed
- decidido fora de campo — Nzoia Sugar Sony Sugar (1998-10-17): awarded 0-2, originally 1-1
- decidido fora de campo — Nzoia Sugar Mafuko Bombers (1998-10-26): awarded 0-2, originally 4-0
- decidido fora de campo — Nzoia Sugar Reli FC (1998-11-07): awarded 2-0 to Nzoia
- decidido fora de campo — Ulinzi Stars Re-Union (1998-11-07): awarded 0-2 to Re-Union
- decidido fora de campo — Mafuko Bombers Re-Union (1998-11-14): awarded 0-2 to Re-Union, Mafuko dns; Mafuko won an appeal against this ruling...
- decidido fora de campo — Nzoia Sugar Gor Mahia (1998-11-14): awarded 0-2, originally 1-0
- decidido fora de campo — Shabana AFC Leopards (1998-11-21): awarded 0-2 as Shabna refused to play in Kericho, where the game was moved due to incidents at Shabana v Eldoret on Nov 7

### 1999

- a tabela final "reportada" (os 21 clubes com 40 jogos) entra no lugar da tabela do African Soccer do meio da temporada, que vinha partida em duas, sem o KCB e o Kisumu All Stars (pesquisa de 25/12, D1); o título é do Tusker FC, como na lista da RSSSF (o Mumias, com os mesmos 73 pontos e na frente pelo saldo, foi punido pelo 10-0 armado contra o Kisumu All Stars: "the title is awarded to Tusker"), e o Mumias segue em 2º
- "Eldoret FC" é o Rivatex renomeado ("Rivatex changed name to Eldoret FC during the season"; Daily Nation de 17/05 e 19/07/1999), não o Eldoret KCC: o Eldoret KCC 1-2 Eldoret FC de 30/10 era lido como KCC x KCC (pesquisa de 25/12, B1)
- dois jogos da rodada 34 que a página traz sem placar entram com o resultado do Daily Nation de 18/10/1999 (pesquisa de 25/12, B2)
- jogos incompletos (só os resultados que a página traz)
- a classificação é a tabela final "reportada" ("Reported Standings"), só com os jogos e os pontos
- jogo acrescentado à mão — Gor Mahia 1-0 Brooke Bond: resultado do Daily Nation de 18/10/1999 (nationaudio.com, 181099/Sports/Sports10.html): City Stadium, Nairóbi, gol de Odidi (12'); a página da RSSSF traz o jogo sem placar
- jogo acrescentado à mão — Eldoret KCC 1-1 Ulinzi Stars: resultado do Daily Nation de 18/10/1999 (nationaudio.com, 181099/Sports/Sports10.html): estádio Kipchoge Keino, Eldoret, gols de Nyangweso (46') e Kilibwa (68'); rodada de 16 a 18/10/1999; a página da RSSSF traz o jogo sem placar
- anulado — Shabana 0-1 Red Berets (1999-02-06): temporarily annulled
- anulado — Red Berets 1-2 Sony Sugar (1999-02-14): temporarily annulled
- anulado — Red Berets 0-2 Re-Union (1999-02-15): temporarily annulled
- anulado — Red Berets 1-4 Mumias Sugar (1999-03-06): temporarily annulled; data entre 06/03/1999 e 07/03/1999 (a página dá só o intervalo)
- anulado — Red Berets 1-2 Coast Stars (1999-03-13): temporarily annulled; data entre 13/03/1999 e 14/03/1999 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Mathare United Shabana (1999-04-24): abd at 2-0; data entre 24/04/1999 e 25/04/1999 (a página dá só o intervalo)
- decidido fora de campo — Mumias Sugar Chemelil Sugar (1999-04-24): abd at 2-1, awarded 0-2; data entre 24/04/1999 e 25/04/1999 (a página dá só o intervalo)
- decidido fora de campo — Nzoia Sugar Re-Union (1999-05-08): awarded 2-0; data entre 08/05/1999 e 09/05/1999 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Coast Stars Eldoret FC (1999-05-15): abandoned at 2-0; data entre 15/05/1999 e 16/05/1999 (a página dá só o intervalo)
- decidido fora de campo — AFC Leopards Oserian (1999-06-05): abd at 0-0, awarded 0-2; data entre 05/06/1999 e 06/06/1999 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Brooke Bond Kisumu All Stars (1999-07-31): abd at 1-0 in 63'; data entre 31/07/1999 e 01/08/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — Shabana Oserian (1999-09-18): bt; data entre 18/09/1999 e 19/09/1999 (a página dá só o intervalo)
- W.O./pontos para o visitante — Utalii FC Eldoret KCC (s/d): lt
- decidido fora de campo — Red Berets Mumias Sugar (s/d): Red Berets didn t show; awd 0-2
- decidido fora de campo — Mumias Sugar Kisumu All Stars (1999-10-16): Kisumu dns; data entre 16/10/1999 e 18/10/1999 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Coast Stars Sony Sugar (1999-10-23): abd at 3-0 in 86'; data entre 23/10/1999 e 24/10/1999 (a página dá só o intervalo)
- decidido fora de campo — Re-Union Eldoret FC (1999-11-13): awd 2-0; data entre 13/11/1999 e 14/11/1999 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Gor Mahia Chemelil Sugar (1999-11-13): abd at 1-2 in 80', awd 0-2; data entre 13/11/1999 e 14/11/1999 (a página dá só o intervalo)
- W.O./pontos para o visitante — Oserian Tusker FC (1999-11-27): lt; data entre 27/11/1999 e 28/11/1999 (a página dá só o intervalo)

### 2000

- "Eldoret FC" (o Rivatex renomeado em 1999) é um clube, e o Eldoret KCC é outro: os 9 jogos e a linha do grupo B do Eldoret FC iam para o Eldoret KCC (pesquisa de 25/12, B1)
- grupo de cada jogo pelas tabelas dos dois grupos (as rodadas da página misturam os grupos sem dizer qual é qual; o título "Group B" da tabela do topo marcava todos os jogos como do grupo B; pesquisa de 25/12, B9)
- jogos incompletos (só os resultados que a página traz)
- abandonado/suspenso, sem valer — Chemelil Sugar Pan Paper (2000-03-11): awd 3-0 to Chemelil; data entre 11/03/2000 e 12/03/2000 (a página dá só o intervalo)
- W.O./pontos para o mandante — Oserian Brooke Bond (2000-03-11): bt; data entre 11/03/2000 e 12/03/2000 (a página dá só o intervalo)
- W.O./pontos para o visitante — Eldoret FC Nzoia Sugar (2000-03-11): lt; data entre 11/03/2000 e 12/03/2000 (a página dá só o intervalo)
- decidido fora de campo — Nakuru Police Shabana (2000-03-11): awd 3-0, Shabana dns; data entre 11/03/2000 e 12/03/2000 (a página dá só o intervalo)
- decidido fora de campo — AFC Leopards Nzoia Sugar (2000-04-15): awd 0-3
- decidido fora de campo — KCB Eldoret FC (2000-04-29): awd 3-0
- abandonado/suspenso, sem valer — Mumias Sugar Utalii FC (2000-05-06): abd at 0-0 in 21' due to rain; data entre 06/05/2000 e 07/05/2000 (a página dá só o intervalo)
- decidido fora de campo — KCB AFC Leopards (2000-07-08): abd at 1-0 in 78'; awarded 3-0 to KCB; data entre 08/07/2000 e 09/07/2000 (a página dá só o intervalo)
- decidido fora de campo — Sony Sugar Pan Paper (2000-07-08): awarded 3-0 to Sony in Sep; data entre 08/07/2000 e 09/07/2000 (a página dá só o intervalo)
- decidido fora de campo — Re-Union Pan Paper (2000-08-05): awarded 0-3; originally 2-0; data entre 05/08/2000 e 06/08/2000 (a página dá só o intervalo)
- W.O./pontos para o mandante — Ulinzi Stars Kimbo FC (2000-08-05): bt; data entre 05/08/2000 e 06/08/2000 (a página dá só o intervalo)
- decidido fora de campo — Chemelil Sugar Kimbo FC (2000-09-02): abd in 50', Kimbo walked out; awarded 3-0 to Chemelil; data entre 02/09/2000 e 03/09/2000 (a página dá só o intervalo)
- decidido fora de campo — Brooke Bond 0-0 Coast Stars (2000-09-16): award of 3-0 to Brooke Bond revoked; data entre 16/09/2000 e 17/09/2000 (a página dá só o intervalo)
- decidido fora de campo — Nzoia Sugar Brooke Bond (s/d): awd 0-3, originally 2-1
- decidido fora de campo — Mumias Sugar Sony Sugar (2000-10-14): awarded 3-0, abd at 3-1 in 65'; data entre 14/10/2000 e 15/10/2000 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Kisumu Telkom Administration Police (2000-10-21): abd at 2-0 in 63'
- não jogado — Administration Police Kisumu Telkom (2000-11-03): Telkom dns; assumed awarded 3-0

### 2001

- a tabela da página é a da RSSSF "based on known results" (os números entre colchetes são os da fonte da página, que não fecham): ela conta os dois jogos abandonados do Coast Stars (3-0 contra o Shabana, "result apparently stood"; 0-2 contra o Mathare United, "apparently awarded 0-2") e não conta o Coast Stars 3-2 Sony Sugar e o AFC Leopards 1-0 Ulinzi Stars de 13-14/10 (linhas 445 e 446); por isso o Coast Stars, o Shabana, o Mathare, o Sony, o AFC Leopards e o Ulinzi não fecham, e os gols somam 731 na tabela e 733 nos jogos. Os dois abandonados seguem sem valer (decisão do Guilherme, 26/12; pesquisa de 25/12, A4)
- tabela publicada x jogos — kenya01:17: Oserian tabela [37, 28, 4, 5, 73, 19] jogos [37, 28, 4, 5, 74, 19] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — kenya01:17: Mathare United tabela [37, 25, 6, 6, 55, 22] jogos [36, 24, 6, 6, 53, 22] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — kenya01:17: AFC Leopards tabela [37, 17, 14, 6, 50, 25] jogos [38, 18, 14, 6, 51, 25] — sobram 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — kenya01:17: Sony Sugar tabela [35, 14, 10, 11, 37, 30] jogos [36, 14, 10, 12, 39, 33] — sobram 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — kenya01:17: Ulinzi Stars tabela [34, 12, 9, 13, 30, 33] jogos [35, 12, 9, 14, 30, 34] — sobram 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — kenya01:17: Coast Stars tabela [33, 9, 12, 12, 21, 29] jogos [32, 9, 12, 11, 21, 29] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — kenya01:17: Shabana tabela [32, 7, 12, 13, 22, 38] jogos [31, 7, 12, 12, 22, 35] — faltam 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — kenya01:17: Chemelil Sugar tabela [34, 7, 10, 17, 26, 50] jogos [34, 7, 10, 17, 27, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- abandonado/suspenso, sem valer — Coast Stars Shabana (2001-03-10): abandoned at 3-0 due to Shabana s fans; result apparently stood; data entre 10/03/2001 e 11/03/2001 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Coast Stars Mathare United (2001-04-07): abd at 1-2 in 85; apparently awarded 0-2; data entre 07/04/2001 e 08/04/2001 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Chemelil Sugar Oserian (2001-05-05): abd at 0-1 due to rain; data entre 05/05/2001 e 06/05/2001 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Nzoia Sugar Ulinzi Stars (2001-05-12): abd at 0-0 in 63' due to rain; data entre 12/05/2001 e 13/05/2001 (a página dá só o intervalo)
- decidido fora de campo — Gor Mahia Mombasa Heroes (2001-05-19): Gor Mahia went to wrong field, Heroes to none; awarded 2-0; data entre 19/05/2001 e 20/05/2001 (a página dá só o intervalo)
- decidido fora de campo — Gor Mahia Nzoia Sugar (2001-05-26): awarded 0-2, originally 2-1 but Gor Mahia used ineligible player; data entre 26/05/2001 e 27/05/2001 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Shabana Gor Mahia (2001-06-09): abd at 0-1 in 45' due to rain; data entre 09/06/2001 e 10/06/2001 (a página dá só o intervalo)
- decidido fora de campo — Oserian Mathare United (2001-07-14): awarded 2-0, originally 1-1; Mathare appealed; data entre 14/07/2001 e 15/07/2001 (a página dá só o intervalo)
- decidido fora de campo — KCB Oserian (2001-08-11): awarded 0-2, originally 1-1 or 1-0, KCB appealed; data entre 11/08/2001 e 12/08/2001 (a página dá só o intervalo)
- W.O./pontos para o mandante — Coast Stars Brooke Bond (2001-08-25): bt; data entre 25/08/2001 e 26/08/2001 (a página dá só o intervalo)
- decidido fora de campo — Brooke Bond AFC Leopards (2001-09-01): abandoned at 2-3 in 90', awarded 0-2; data entre 01/09/2001 e 03/09/2001 (a página dá só o intervalo)
- decidido fora de campo — Brooke Bond Gor Mahia (2001-09-08): abandoned at 3-2 in 88', awarded 2-0; data entre 08/09/2001 e 09/09/2001 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Mumias Sugar Nakuru Police (2001-09-15): abandoned at 2-0 in 72'; data entre 15/09/2001 e 16/09/2001 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Kisumu Telkom Sony Sugar (2001-09-29): abandoned at 0-0 in 20' due to rain; data entre 29/09/2001 e 30/09/2001 (a página dá só o intervalo)
- decidido fora de campo — KCB Tusker FC (2001-10-13): awarded 2-0, Tusker left the pitch at 2-2 in 85' citing darkness; data entre 13/10/2001 e 14/10/2001 (a página dá só o intervalo)
- decidido fora de campo — Coast Stars Oserian (2001-11-03): awarded 0-2, abandoned at 1-2 in 87'; data entre 03/11/2001 e 04/11/2001 (a página dá só o intervalo)
- decidido fora de campo — Oserian Nakuru Police (2001-11-10): awarded 2-0; data entre 10/11/2001 e 12/11/2001 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Shabana AFC Leopards (2001-11-17): abd at 0-0 in 26' due to heavy rain; data entre 17/11/2001 e 18/11/2001 (a página dá só o intervalo)
- decidido fora de campo — Sony Sugar Tusker FC (2001-11-24): awarded 2-0, Tusker dns; data entre 24/11/2001 e 25/11/2001 (a página dá só o intervalo)
- decidido fora de campo — Coast Stars KCB (2001-12-08): awarded 0-2, Coast Stars dns; data entre 08/12/2001 e 09/12/2001 (a página dá só o intervalo)

### 2002

- o Brooke Bond x Utalii (16/06) e o Shabana x Utalii (15/06), adiados na página ("ppd"), não foram jogados (Daily Nation de 17/06/2002): são dois dos jogos que faltam na tabela ("missing Brooke Bond vs Utalii, Shabana vs Utalii"; pesquisa de 25/12, B6)
- grupo de cada jogo pelas tabelas dos dois grupos (as rodadas da página misturam os grupos: o título "Group B" da 1ª rodada marcava 201 jogos como do grupo B; pesquisa de 25/12, B9)
- jogos incompletos (só os resultados que a página traz)
- corrigido — Kisima Bombers x Nzoia Sugar (2002-06-22): mando invertido na página: o Kisima Bombers era o dono da casa, em Meru (Daily Nation de 24/06/2002, "defeat hosts Kisima Bombers 2-1 in Meru"; pesquisa de 25/12, B5)
- decidido fora de campo — Shabana AFC Leopards (2002-02-09): Leopards dns (player strike); awarded 2-0; data entre 09/02/2002 e 10/02/2002 (a página dá só o intervalo)
- decidido fora de campo — Brooke Bond AFC Leopards (2002-02-09): Leopards dns (player strike); awarded 2-0; data entre 09/02/2002 e 10/02/2002 (a página dá só o intervalo)
- decidido fora de campo — AFC Leopards Kisima Bombers (2002-03-16): abd at 1-1 in 80', awarded 0-2; data entre 16/03/2002 e 17/03/2002 (a página dá só o intervalo)
- decidido fora de campo — Gor Mahia Ulinzi Stars (2002-03-31): Gor Mahia dns, awarded 0-2
- decidido fora de campo — Shabana Mathare United (2002-04-06): awarded 0-2 walkover
- decidido fora de campo — Oserian Chemelil Sugar (2002-04-13): awarded 2-0, Chemelil dns
- abandonado/suspenso, sem valer — AFC Leopards Mathare United (2002-04-20): abd at 1-1 in 40' due to heavy rain; data entre 20/04/2002 e 21/04/2002 (a página dá só o intervalo)
- abandonado/suspenso, sem valer — Gor Mahia Thika United (2002-04-27): abd at 1-1 in 45'; data entre 27/04/2002 e 28/04/2002 (a página dá só o intervalo)
- decidido fora de campo — Brooke Bond Shabana (2002-05-01): awarded 2-0
- abandonado/suspenso, sem valer — Sony Sugar Oserian (2002-05-18): abd at 0-0 in 76'; unclear whether finished
- decidido fora de campo — Pan Paper Mombasa Heroes (2002-05-18): awarded 2-0
- decidido fora de campo — Mathare United AFC Leopards (2002-06-01): abd at 1-1 in 88'; award of 2-0 declared void by High Court; to be replayed; data entre 01/06/2002 e 02/06/2002 (a página dá só o intervalo)
- decidido fora de campo — Mathare United Brooke Bond (2002-06-08): awarded 2-0, Brooke Bond dns - or ppd?; data entre 08/06/2002 e 09/06/2002 (a página dá só o intervalo)
- decidido fora de campo — Nzoia Sugar Brooke Bond (2002-06-22): Brooke Bond dns; awarded 2-0; data entre 22/06/2002 e 23/06/2002 (a página dá só o intervalo)

### 2002/03

- linha lida como jogo e descartada (clube não reconhecido): kenya03:467 «Red Berets awarded x against them»
- decidido fora de campo — Nzoia Sugar Shabana (2002-09-21): awarded 2-0; Shabana dns
- não jogado — Mumias Sugar Brooke Bond (2002-09-21): annulled; BB dns
- não jogado — Nzoia Sugar Brooke Bond (2002-09-22): annulled; BB dns
- decidido fora de campo — Mumias Sugar Shabana (2002-09-22): awarded 2-0; Shabana dns
- anulado — Sony Sugar 0-1 Oserian (2002-09-28): to be annulled?
- anulado — Chemelil Sugar 1-1 Oserian (2002-09-29): to be annulled?
- não jogado — Brooke Bond Re-Union (2002-09-28)
- não jogado — Brooke Bond Kisima Bombers (2002-09-29)
- anulado — Oserian 1-0 Ulinzi Stars (2002-10-06): to be annulled?
- não jogado — Karuturi Sports Brooke Bond (2002-10-05): BB dns
- não jogado — Gor Mahia Brooke Bond (2002-10-06): BB dns
- anulado — Nairobi City Stars 2-4 Oserian (2002-10-13): to be annulled?
- não jogado — Brooke Bond AFC Leopards (2002-10-13)
- anulado — Oserian 4-2 Pan Paper (2002-10-20): to be annulled?
- decidido fora de campo — Mombasa Heroes Oserian (2002-10-29): awarded 2-0, Nakuru dns; to be annulled?
- anulado — Oserian 4-3 Red Berets (2002-11-02): to be annulled?
- anulado — Mathare United 4-0 Oserian (2002-11-03): to be annulled?
- anulado — Oserian 0-1 Thika United (2002-11-09): to be annulled?
- anulado — KCB 1-1 Oserian (2002-11-10): to be annulled?
- decidido fora de campo — Coast Stars AFC Leopards (2002-11-09): awarded 2-0, Leopards dns
- anulado — Oserian 1-1 Tusker FC (2002-11-17): to be annulled?
- decidido fora de campo — AFC Leopards Kisima Bombers (2002-11-24): awarded 2-0, Meru dns
- decidido fora de campo — Kenya Pipeline Shabana (2002-11-30): awarded 2-0; abandoned at 1-0 in 22' after Shabana players attacked the referee
- decidido fora de campo — Mumias Sugar Kisima Bombers (2003-01-03): awarded 2-0
- decidido fora de campo — Oserian Nairobi City Stars (2003-01-18): Nakuru dns; awarded 0-2 (to be annulled?)
- decidido fora de campo — Oserian Mombasa Heroes (2003-01-25): Nakuru dns; awarded 0-2 (annulled?)
- não jogado — Kisima Bombers Karuturi Sports (2003-02-02): unclear whether played; if yes, the (inferred) result of 0-1 may have been annulled
- W.O./pontos para o mandante — Pan Paper KCB (2003-02-15): bt; inferred; possibly played later
- decidido fora de campo — AFC Leopards Re-Union (2003-02-16): abandoned at 3-0 at half-time; Re-Union refused to take field for 2nd half; awarded to Leopards, presumably by 3-0
- decidido fora de campo — Gor Mahia Kisima Bombers (2003-03-01): awarded 2-0, Meru dns
- abandonado/suspenso, sem valer — Nzoia Sugar Kisima Bombers (2003-03-09): abandoned at 3-0 in 55', Meru withdrew
- decidido fora de campo — Mombasa Heroes Nairobi City Stars (2003-03-23): awarded 2-0; Kawangware dns
- não jogado — Gor Mahia Re-Union (2003-03-22)
- W.O./pontos para o visitante — Shabana Nzoia Sugar (2003-03-23): lt
- decidido fora de campo — Coast Stars Kisima Bombers (2003-03-29): awarded 2-0; Meru dns
- abandonado/suspenso, sem valer — Kisima Bombers AFC Leopards (2003-03-30): abandoned at half time
- decidido fora de campo — Kenya Pipeline Kisima Bombers (2003-04-05): awarded 2-0; Meru dns
- decidido fora de campo — Re-Union Kisima Bombers (2003-04-06): awarded 2-0; Meru dns
- não jogado — Re-Union Gor Mahia (2003-04-12): neither team showed
- não jogado — Re-Union Shabana (2003-04-19): teams had not been informed of fixture by KFF

### 2003/04

- o torneio de 8 clubes ("African Competitions Qualifying Playoff", setembro de 2004) é a fase final, com os dois grupos de 3, o 3º lugar e a final; os jogos dos grupos iam para a 1ª fase da liga oficial, com o ano de 2003, e davam grupo a jogos da liga (Sony x Chemelil, Coast Stars x Ulinzi; pesquisa de 25/12, B8)
- jogos incompletos (só os resultados que a página traz)
- duas ligas: a oficial (KFF/STC; "apparently won by Coast Stars", sem proclamação) e a dos clubes rebeldes (KNFL, ganha pelo Utalii, fora do pacote); o título foi para o Ulinzi Stars, vencedor do torneio de 8 clubes (4 de cada liga; final Ulinzi 2-2 Tusker, 4-3 nos pênaltis), que a RSSSF conta (decisão do Guilherme, 16/12/2026)
- corrigido — Tusker FC x Sony Sugar (2004-09-11): o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- corrigido — Chemelil Sugar x Sony Sugar (2004-09-13): o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- corrigido — Chemelil Sugar x Tusker FC (2004-09-15): o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- corrigido — Kenya Pipeline x Ulinzi Stars (2004-09-12): o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- corrigido — Ulinzi Stars x Coast Stars (2004-09-14): o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- corrigido — Coast Stars x Kenya Pipeline (2004-09-16): o torneio de 8 clubes foi de 11 a 19/09/2004 ("Sep 11 to 19", depois da liga oficial, que acabou em agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003 (pesquisa de 25/12, B8)
- jogos do Nairobi City Stars anulados: Kawangware excluído em 11 de novembro, sem jogar ("Kawangware were excluded on Nov 11 after failing to play a match")
- jogos do Mombasa Heroes anulados: Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- linha lida como jogo e descartada (clube não reconhecido): kenya04:49 «Adm. Police x Kisumu Telkom or Re-Union»
- linha lida como jogo e descartada (clube não reconhecido): kenya04:50 «Panpaper x Re-Union or Kisumu Telkom»
- anulado — Mombasa Heroes 1-0 Red Berets (2003-10-04): to be annulled?; Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- anulado — Mombasa Heroes 0-2 Coast Stars (2003-10-20): to be annulled?; Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- anulado — Mombasa Heroes 1-3 Pan Paper (2003-11-02): to be annulled?; Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- anulado — Re-Union Nairobi City Stars (2003-11-02): Kawangware excluído em 11 de novembro, sem jogar ("Kawangware were excluded on Nov 11 after failing to play a match")
- anulado — Mombasa Heroes 2-1 Kisumu Telkom (2003-11-08): to be annulled?; Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- decidido fora de campo — Pan Paper Shabana (2003-11-16): Shabana dns; awarded 2-0
- W.O./pontos para o mandante — Red Berets Administration Police (2003-11-16): bt
- anulado — Shabana Mombasa Heroes (2003-11-22): Cook N Lite dns; awarded 2-0; to be annulled?; Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- não jogado — Coast Stars Chemelil Sugar (2003-11-29): Mombasa stadium being renovated, fixture not communicated
- anulado — Mombasa Heroes Chemelil Sugar (2003-11-30): Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- anulado — Ulinzi Stars Mombasa Heroes (2003-12-13): Cook N Lite dns, awarded 2-0; to be annulled?; Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- anulado — Mombasa Heroes 1-1 Securicor (2003-12-21): to be annulled?; Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- decidido fora de campo — Sony Sugar Coast Stars (2004-01-10): Coast Stars dns, awarded 2-0
- anulado — Shabana Mombasa Heroes (2004-01-10): Cook N Lite dns, awarded 2-0; to be annulled?; Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- anulado — Mombasa Heroes Re-Union (2004-01-17): Cook N Lite excluded; Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora ("Cook 'N Lite were excluded mid-January"); a tabela da página não conta os jogos dele
- decidido fora de campo — AFC Leopards Chemelil Sugar (2004-01-24): awarded 0-2; Leopards dns; data entre 24/01/2004 e 25/01/2004 (a página dá só o intervalo)
- decidido fora de campo — AFC Leopards Kisumu Telkom (2004-01-24): awarded 0-2; Leopards dns; data entre 24/01/2004 e 25/01/2004 (a página dá só o intervalo)
- decidido fora de campo — Coast Stars Re-Union (2004-02-28): awarded 0-2; Coast Stars dns, preferring a friendly match in Dar-es-Salaam
- abandonado/suspenso, sem valer — Shabana Securicor (2004-05-15): abandoned at 0-2 in 45' due to lack
- não jogado — Shabana Ulinzi Stars (2004-05-23): Ulinzi dns
- decidido fora de campo — Chemelil Sugar Re-Union (2004-06-05): awarded 2-0, Re-Union dns
- decidido fora de campo — Re-Union Administration Police (2004-06-06): awarded 2-0; Adm. Police dns
- abandonado/suspenso, sem valer — Chemelil Sugar Ulinzi Stars (2004-06-13): abandoned at 1-0 in 65'; Ulinzi walked off
- não jogado — AFC Leopards Sony Sugar (2004-07-03): Leopards dns on Jul 3, Sony dns on Jul 4; both now claim the 3 points; data entre 03/07/2004 e 04/07/2004 (a página dá só o intervalo)
- não jogado — Kisumu Telkom AFC Leopards (2004-07-10): Leopards dns
- não jogado — Chemelil Sugar AFC Leopards (2004-07-11): Leopards dns
- não jogado — Sony Sugar Re-Union (2004-07-17): Re-Union dns
- não jogado — Shabana Re-Union (2004-07-18): Re-Union dns
- não jogado — Sony Sugar Kangemi United (2004-07-24): Kangemi dns
- não jogado — Shabana Kisumu Telkom (2004-07-24): Kisumu Telkom in road incident
- não jogado — Shabana Kangemi United (2004-07-25): Kangemi dns
- não jogado — Red Berets Re-Union (2004-07-31): Re-Union dns
- não jogado — Pan Paper Re-Union (2004-08-01): Re-Union dns
- abandonado/suspenso, sem valer — Ulinzi Stars Coast Stars (2004-08-01): abandoned at 3-2 in 88'

### 2004/05

- o Mumias Sugar x Kangemi United aparece três vezes no grupo A (11/10/2004 3-1 para o Mumias fora, 16/01/2005 3-1 em casa, 05/03/2005 1-0 em casa); dois são iguais com o mando trocado, sem fonte para dizer qual sobra: ficam os três, com nota (pesquisa de 25/12, B7)
- jogos incompletos (só os resultados que a página traz)
- decidido fora de campo — Karuturi Sports 0-1 Thika United (2004-10-16): awarded 2-0 to Sher but Sher have announced an appeal, stating that they used outdated player cards like Thika as endorsed by the Normalization
- decidido fora de campo — Mumias Sugar Shabana (2004-10-24): awarded 2-0; abandoned at 0-0 in 67'; Shabana walked off as a penalty was awarded to Mumias
- decidido fora de campo — Mumias Sugar Dubai Bank (2005-01-15): awarded 2-0 (?); abandoned at 3-0 in 2nd half, Dubai Bank walked off
- decidido fora de campo — Dubai Bank AFC Leopards (2005-01-29): awarded 2-0, Leopards dns
- não jogado — AFC Leopards Mumias Sugar (2005-02-12): match could not be played because Gor Mahia were playing a friendly against Moro United at City stadium!
- decidido fora de campo — Dubai Bank Kangemi United (2005-03-27): awarded 2-0; Kangemi dns
- não jogado — Karuturi Sports Red Berets (2005-03-27)
- decidido fora de campo — Kenya Pipeline Nairobi City Stars (2005-03-27): awarded 0-2
- não jogado — Gor Mahia National Bank of Kenya (2005-03-28)
- decidido fora de campo — Ulinzi Stars Re-Union (2005-04-02): awarded 2-0; Re-Union dns
- decidido fora de campo — Re-Union Shabana (2005-04-09): awarded 0-2; Re-Union dns
- abandonado/suspenso, sem valer — Sony Sugar Tusker FC (2005-04-10): abandoned at 0-0 in 15' heavy rain
- decidido fora de campo — Shabana Re-Union (2005-04-16): awarded 2-0, Re-Union dns
- decidido fora de campo — Kisumu Telkom Re-Union (2005-04-17): awarded 2-0, Re-Union dns
- W.O./pontos para o visitante — Karuturi Sports Red Berets (2005-04-23): lt
- não jogado — Tusker FC Pan Paper (2005-04-30): Panpaper dns
- não jogado — Shabana AFC Leopards (2005-05-01): Leopards dns

### 2005/06

- jogos incompletos (só os resultados que a página traz)
- não jogado — Securicor Gor Mahia (2005-09-07): Gor Mahia dns
- decidido fora de campo — Sony Sugar Kisumu Telkom (2005-09-24): awarded 2-0; Telkom dns; their 2nd no-show
- decidido fora de campo — Chemelil Sugar Shabana (2005-10-09): awarded 2-0; two Shabana teams showed up, both claiming to be the real one
- não jogado — Mumias Sugar Coast Stars (2005-10-15): Coast Stars dns
- não jogado — Kisumu Telkom Coast Stars (2005-10-16): Coast Stars dns
- não jogado — Securicor Thika United (2005-10-22)
- não jogado — Coast Stars Tusker FC (2005-10-23)
- decidido fora de campo — Sony Sugar Red Berets (2005-11-27): awarded 2-0 on Feb 18; abandoned at 1-0 when Red Berets walked off
- decidido fora de campo — Mathare United Shabana (2005-12-04): awarded 2-0 on Feb 11; abandoned at 1-0 in 60', Shabana walked off
- abandonado/suspenso, sem valer — Shabana Coast Stars (2005-12-12): abandoned at 0-1 after first half; Shabana hadn t paid referee dues
- não jogado — Nairobi City Stars Sony Sugar (2005-12-17)
- não jogado — Kisumu Telkom Chemelil Sugar (2005-12-18): not played, no money for referee dues
- não jogado — Shabana Kisumu Telkom (2006-01-07): awarded 0-2 to Kisumu on Feb 14?
- decidido fora de campo — Nairobi City Stars Shabana (2006-02-04): awarded 0-2, originally 1-1; World Hope fielded ineligible player
- abandonado/suspenso, sem valer — Mathare United Coast Stars (2006-02-19): abandoned in 88', Coast Stars players attacked referee
- abandonado/suspenso, sem valer — Ulinzi Stars Mathare Youth (2006-03-25): abandoned at 1-1 due to rain
- anulado — Kangemi United 0-1 AFC Leopards (2006-04-01): annulled, replay Jul 15
- decidido fora de campo — Mumias Sugar Kisumu Telkom (2006-04-16): awarded 2-0; Telkom dns
- decidido fora de campo — Gor Mahia Coast Stars (2006-05-13): awarded 0-2; Gor Mahia suspended for failure to pay fine
- abandonado/suspenso, sem valer — Mathare United Red Berets (2006-05-14): abandoned due to heavy rain
- abandonado/suspenso, sem valer — AFC Leopards Kisumu Telkom (2006-05-14): abandoned in 48' due to waterlogged pitch
- decidido fora de campo — Gor Mahia Thika United (2006-05-21): awarded 0-2; Gor Mahia suspended for failure to pay fine
- decidido fora de campo — Kangemi United Securicor (2006-05-24): awarded 2-0; abandoned at 0-0 in 77'; Securicor players assaulted referee
- decidido fora de campo — KCB Gor Mahia (2006-05-28): awarded 2-0, Gor Mahia dns
- não jogado — Gor Mahia AFC Leopards (2006-06-01)
- decidido fora de campo — Shabana Kangemi United (2006-06-03): awarded 2-0
- decidido fora de campo — Gor Mahia Mathare United (2006-06-04): awarded 0-2, Gor Mahia dns
- decidido fora de campo — Gor Mahia Nairobi City Stars (2006-06-11): awarded 0-2, Gor Mahia dns
- não jogado — Kisumu Telkom Shabana (2006-06-17)
- decidido fora de campo — Sony Sugar Agro-Chemical (2006-06-24): awarded 2-0
- abandonado/suspenso, sem valer — Agro-Chemical Ulinzi Stars (s/d): abandoned at 0-1
- decidido fora de campo — Kangemi United AFC Leopards (2006-07-15): awarded 2-0; replay of Apr 1; Leopards dns

### 2006/07

- corrigido — Coast Stars x Red Berets (2007-04-15): linha repetida: o Coast Stars 2-3 Red Berets de 15/04/2007 já está na linha 400; a tabela conta um jogo só (pesquisa de 25/12, A3)
- corrigido — Sony Sugar x Coast Stars (2007-05-19): fica o 2-0 de campo do Sony: o tribunal da KFF (IDAT) deu o jogo ao Coast Stars em 23/01/2008, mas a FIFA derrubou a decisão em 28/02/2008 ("KCB therefore remain at the top level"): vale o placar de campo, como na tabela da página (pesquisa de 25/12, A3)
- corrigido — Coast Stars x Nairobi City Stars (2007-10-07): fica o 1-1 de campo: o tribunal da KFF (IDAT) deu o jogo ao Coast Stars em 23/01/2008, mas a FIFA derrubou a decisão em 28/02/2008 ("KCB therefore remain at the top level"): vale o placar de campo, como na tabela da página (pesquisa de 25/12, A3)
- jogos do Kangemi United anulados: desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- jogos do Mumias Sugar anulados: dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- jogos do AFC Leopards anulados: os jogos da liga paralela (KFF PL) não entram na liga unificada ("all matches from previous leagues are included in the standings, apart from those involving AFC Leopards and Shabana")
- jogos do Shabana anulados: os jogos da liga paralela (KFF PL) não entram na liga unificada
- anulado — Karuturi Sports 2-0 Mumias Sugar (2006-09-24): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Mumias Sugar 1-0 Thika United (2006-10-29): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Mahakama 2-1 AFC Leopards (2006-09-30): annulled; os jogos da liga paralela (KFF PL) não entram na liga unificada ("all matches from previous leagues are included in the standings, apart from those involving AFC Leopards and Shabana")
- anulado — Homegrown 3-1 AFC Leopards (2006-10-01): annulled; os jogos da liga paralela (KFF PL) não entram na liga unificada ("all matches from previous leagues are included in the standings, apart from those involving AFC Leopards and Shabana")
- anulado — Shabana 3-2 Homegrown (2006-10-15): annulled; os jogos da liga paralela (KFF PL) não entram na liga unificada
- anulado — Sony Sugar 1-0 Shabana (2006-12-02): annulled; os jogos da liga paralela (KFF PL) não entram na liga unificada
- anulado — Ulinzi Stars 1-0 Mumias Sugar (2006-12-09): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Red Berets 1-0 Mumias Sugar (2006-12-10): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Mumias Sugar 0-4 Sony Sugar (2007-01-13): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Kangemi United 0-2 Chemelil Sugar (2007-01-13): awarded?; annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — AFC Leopards 0-1 Mahakama (2007-01-21): annulled; os jogos da liga paralela (KFF PL) não entram na liga unificada ("all matches from previous leagues are included in the standings, apart from those involving AFC Leopards and Shabana")
- anulado — Gor Mahia 1-1 Mumias Sugar (2007-02-03): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Kangemi United 1-2 Mumias Sugar (2007-02-04): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled"); dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Shabana 0-0 Mahakama (2007-02-04): annulled; os jogos da liga paralela (KFF PL) não entram na liga unificada
- anulado — KCB 2-1 Kangemi United (2007-02-10): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Chemelil Sugar 3-1 Shabana (2007-02-11): annulled; os jogos da liga paralela (KFF PL) não entram na liga unificada
- anulado — Mumias Sugar 3-0 Shabana (2007-02-17): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled"); os jogos da liga paralela (KFF PL) não entram na liga unificada
- anulado — Kangemi United 1-1 Agro-Chemical (2007-02-17): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — AFC Leopards KCB (2007-02-18): lt; annulled; os jogos da liga paralela (KFF PL) não entram na liga unificada ("all matches from previous leagues are included in the standings, apart from those involving AFC Leopards and Shabana")
- anulado — Mumias Sugar 0-0 Chemelil Sugar (2007-02-24): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Mahakama 3-1 Kangemi United (2007-03-03): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Agro-Chemical 0-1 Mumias Sugar (2007-03-10): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Thika United Kangemi United (2007-03-10): awarded 2-0; annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- decidido fora de campo — Homegrown Agro-Chemical (2007-03-10): awarded 2-0
- anulado — Mathare United 1-2 Mumias Sugar (2007-03-17): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Coast Stars Kangemi United (2007-03-17): awarded 2-0; annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- decidido fora de campo — Nairobi City Stars Mahakama (2007-03-17): awarded 2-0
- decidido fora de campo — Ulinzi Stars Agro-Chemical (2007-03-18): awarded 0-0 loss against both
- anulado — Mahakama 0-3 Mumias Sugar (2007-03-31): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Kangemi United Mathare United (2007-04-01): awarded 0-2; annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Kangemi United 2-2 Nairobi City Stars (2007-04-06): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Kangemi United 2-0 Gor Mahia (2007-04-09): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Tusker FC 4-0 Kangemi United (2007-04-15): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Mumias Sugar 1-1 KCB (2007-04-15): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Mumias Sugar 0-1 Tusker FC (2007-04-21): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Homegrown 3-1 Kangemi United (2007-04-22): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Mathare Youth 4-1 Kangemi United (2007-04-28): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Red Berets 5-1 Kangemi United (2007-05-01): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Coast Stars 1-0 Mumias Sugar (2007-05-06): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Kangemi United 1-4 Sony Sugar (2007-05-06): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- decidido fora de campo — Mathare United Agro-Chemical (2007-05-12): abandoned at 1-0, Agro walked off, awarded 2-0
- anulado — Kangemi United 0-1 Karuturi Sports (2007-05-13): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Mumias Sugar 4-3 Nairobi City Stars (2007-05-19): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Mumias Sugar 0-0 Homegrown (2007-05-26): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Mathare Youth 1-3 Mumias Sugar (2007-06-09): annulled; dissolvido em junho de 2007, com todos os resultados anulados ("disbanded; all results annulled")
- anulado — Kangemi United 0-2 Ulinzi Stars (2007-07-07): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Kangemi United 3-1 Mathare Youth (2007-07-15): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Kangemi United 0-3 Mahakama (2007-07-21): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- decidido fora de campo — Homegrown Coast Stars (2007-07-22): abandoned at 2-0, Coast Stars attacked referee; awarded 2-0
- anulado — Ulinzi Stars 5-0 Kangemi United (2007-07-29): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Gor Mahia 0-2 Kangemi United (2007-08-11): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Sony Sugar 1-0 Kangemi United (2007-08-18): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Chemelil Sugar 3-0 Kangemi United (2007-08-19): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Kangemi United 1-2 Thika United (2007-08-25): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Mathare United Kangemi United (2007-09-02): awarded 2-0; abandoned at 1-1, Kangemi walked off; annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- decidido fora de campo — Ulinzi Stars Coast Stars (2007-09-15): awarded 2-0; Coast Stars dns
- anulado — Karuturi Sports 2-0 Kangemi United (2007-09-16): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Kangemi United 1-2 Tusker FC (2007-09-30): annulled; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- anulado — Kangemi United KCB (2007-10-14): Kangemi dns; desclassificado, com todos os resultados anulados ("disqualied; all results annulled")
- decidido fora de campo — Ulinzi Stars Mahakama (2007-11-03): awarded 0-2, stadium unavailable
- decidido fora de campo — Thika United Coast Stars (2007-11-04): awarded 0-2, stadium unavailable

### 2008

- abandonado/suspenso, sem valer — Western Stima Sony Sugar (2008-03-24): abandoned at 0-0 in 26' due to rain
- abandonado/suspenso, sem valer — Gor Mahia Mathare United (2008-08-24): abandoned at 0-1 in 45' due to crowd trouble
- decidido fora de campo — Gor Mahia Red Berets (2008-10-05): awarded 2-0; originally 0-1, Red Berets used an ineligible player

### 2009

- ogol: 239 jogos casados (edição 10306 do ogol, 240 jogos)
- placar diferente no ogol — Tusker FC x Bandari de Mombasa (2009-05-17): RSSSF 5-0, ogol 7-0; fica o da RSSSF
- placar diferente no ogol — Karuturi Sports x Nairobi City Stars (2009-05-23): RSSSF 1-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Mathare United x KCB (2009-05-23): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Ulinzi Stars x Sofapaka (2009-07-11): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- decidido fora de campo — Nairobi City Stars AFC Leopards (2009-02-08): awarded 2-0; abandoned at 1-0 in 60' due to collapsed fence after AFC fans invaded pitch
- decidido fora de campo — Ulinzi Stars Karuturi Sports (2009-03-08): awarded 2-0; abandoned at 2-0 in 87' when Sher had 6 players left
- abandonado/suspenso, sem valer — Sony Sugar Thika United (2009-04-04): abandoned at 1-1 in 71' due to heavy rain

### 2010

- ogol: 239 jogos casados (edição 53193 do ogol, 240 jogos)
- abandonado/suspenso, sem valer — Red Berets Thika United (2010-02-21): abandoned at 1-1 due to rain
- decidido fora de campo — Red Berets Thika United (2010-03-10): awarded 2-0, Thika United dns; jogo repetido (o primeiro foi suspenso)
- abandonado/suspenso, sem valer — Western Stima Mathare United (2010-09-11): abandoned at 0-1 in 35' due to rain
- decidido fora de campo — Chemelil Sugar Thika United (2010-09-18): awarded 2-0; abandoned at 0-0 provide player cards in time

### 2011

- ogol: 239 jogos casados (edição 53168 do ogol, 240 jogos)
- abandonado/suspenso, sem valer — Western Stima Ulinzi Stars (2011-05-14): abandoned at 0-1 in 68' due to rain

### 2012

- ogol: 240 jogos casados (edição 44486 do ogol, 240 jogos)
- placar diferente no ogol — Thika United x Sofapaka (2012-07-28): RSSSF 1-4, ogol 1-3; fica o da RSSSF
- placar diferente no ogol — Thika United x Posta Rangers (2012-09-15): RSSSF 4-0, ogol 5-0; fica o da RSSSF

### 2013

- ogol: 240 jogos casados (edição 54125 do ogol, 240 jogos)
- placar diferente no ogol — Chemelil Sugar x Nairobi City Stars (2013-11-09): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Sony Sugar Gor Mahia (2013-09-01): awarded 0-2 on Oct 23; abandoned

### 2014

- ogol: 239 jogos casados (edição 66702 do ogol, 240 jogos)
- corrigido — Tusker FC x Muhoroni Youth (2014-10-19): vale o 2-0 dado pela KPL ao Tusker ("awarded 2-0 by KPL"); o 2-0 ao Muhoroni dado pela FKF foi anulado pela KPL ("declared void by the KPL"); com isso o Tusker e o Muhoroni fecham com a tabela da RSSSF e a da Wikipédia (pesquisa de 25/12, A1)
- placar diferente no ogol — Thika United x Chemelil Sugar (2014-11-08): RSSSF 0-0, ogol 2-0; fica o da RSSSF
- decidido fora de campo — Thika United AFC Leopards (2014-05-11): awarded 2-0, abandoned at 1-0
- não jogado — Sony Sugar AFC Leopards (2014-08-06): SoNy Sugar dns after late change venue from Awendo to Nakuru
- decidido fora de campo — Sony Sugar AFC Leopards (2014-12-10): awarded 2-0; AFC Leopards dns after an FKF warning against honouring the match fixtured by the KPL
- decidido fora de campo — Tusker FC Muhoroni Youth (2014-10-19): awarded 2-0 by KPL; match abandoned at 2-1 in 75' as Muhoroni refused to continue match claiming Tusker had played with 12 players; a ruling by FKF to award the match 2-0 to Muhoroni declared void by the KPL

### 2015

- ogol: 240 jogos casados (edição 87174 do ogol, 240 jogos)
- decidido fora de campo — Gor Mahia AFC Leopards (2015-08-23): awarded 2-0; abandoned at 0-0 in 65' due to crowd trouble

### 2016

- ogol: 240 jogos casados (edição 95128 do ogol, 240 jogos)
- decidido fora de campo — AFC Leopards Ulinzi Stars (2016-04-23): awarded 0-2; abandoned at 1-1 in 81' due to crowd trouble; Leopards 3 points deducted

### 2017

- ogol: 305 jogos casados (edição 104180 do ogol, 306 jogos)
- decidido fora de campo — Kakamega Homeboyz Muhoroni Youth (2017-03-26): awarded 2-0; abandoned at 1-0 in 87' after Muhoroni officials disrupted the match
- decidido fora de campo — Zoo FC Tusker FC (2017-05-10): awarded 2-0, originally 0-2

### 2018

- ogol: 306 jogos casados (edição 120773 do ogol, 306 jogos)

### 2018/19

- ogol: 306 jogos casados (edição 131140 do ogol, 306 jogos)
- data diferente no ogol — Nzoia Sugar x Zoo FC: RSSSF 2019-03-20, ogol 2019-03-27; fica a da RSSSF
- placar diferente no ogol — Kakamega Homeboyz x Tusker FC (2019-05-01): RSSSF 1-3, ogol 0-3; fica o da RSSSF
- decidido fora de campo — Western Stima Tusker FC (2018-12-16): awarded 0-2; originally 1-0, Western Stima fielded ineligible player (Kevin Okoth)
- decidido fora de campo — Mount Kenya United Gor Mahia (2019-04-25): awarded 0-2, Mount Kenya dns
- abandonado/suspenso, sem valer — Sony Sugar AFC Leopards (2019-04-14): abandoned at 0-1 in 63' due to rain
- decidido fora de campo — Nzoia Sugar AFC Leopards (2019-05-01): awarded 0-2, Nzoia dns
- decidido fora de campo — Mathare United Mount Kenya United (2019-05-12): awarded 2-0, Mount Kenya dns

### 2019/20

- ogol: 202 jogos casados (edição 139224 do ogol, 306 jogos)
- jogos do Sony Sugar anulados: expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- data diferente no ogol — Kariobangi Sharks x Posta Rangers: RSSSF 2019-12-15, ogol 2019-12-22; fica a da RSSSF
- anulado — Sony Sugar 0-3 KCB (2019-08-31): annulled; expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- anulado — Nzoia Sugar 1-2 Sony Sugar (2019-09-14): annulled; expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- anulado — Sony Sugar 0-1 Bandari de Mombasa (2019-09-22): annulled; expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- anulado — Ulinzi Stars 3-1 Sony Sugar (2019-09-29): annulled; expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- anulado — Sony Sugar AFC Leopards (2019-10-05): annulled; originally awarded 0-2, SoNy dns; expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- decidido fora de campo — Bandari de Mombasa Chemelil Sugar (2019-10-19): awarded 2-0, Chemelil dns
- anulado — Tusker FC Sony Sugar (2019-10-19): annulled; originally awarded 2-0, SoNy dns; expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- anulado — Sony Sugar 1-1 Kisumu All Stars (2019-10-26): annulled; expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- anulado — Wazito FC 4-3 Sony Sugar (2019-11-02): annulled; expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- anulado — Sony Sugar 2-3 Mathare United (2019-11-10): annulled; expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- anulado — Zoo FC Sony Sugar (2019-11-20): SoNy dns; expulso por não ir a três jogos, com todos os resultados anulados ("expelled; all results annulled")
- decidido fora de campo — KCB Chemelil Sugar (2019-11-20): awarded 2-0, Chemelil dns
- decidido fora de campo — Bandari de Mombasa Nzoia Sugar (2020-01-04): awarded 2-0, Nzoia dns

### 2020/21

- o AFC Leopards e o Gor Mahia perderam 3 pontos e 2 gols marcados cada um pelo jogo entre eles a que nenhum dos dois foi ("both deducted 3 points and 2 goals scored"): por isso os dois têm 2 gols a menos na tabela que nos jogos (pesquisa de 25/12, A2)
- ogol: 286 jogos casados (edição 148729 do ogol, 306 jogos)
- tabela publicada x jogos — kenya2021:26: AFC Leopards tabela [32, 15, 6, 11, 37, 31] jogos [32, 15, 6, 11, 39, 31] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — kenya2021:26: Gor Mahia tabela [32, 14, 6, 12, 32, 29] jogos [32, 14, 6, 12, 34, 29] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- jogos do Zoo FC anulados: excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Gor Mahia 3-0 Zoo FC (2021-01-27): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Zoo FC Ulinzi Stars (2021-04-03): excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Sofapaka 2-0 Zoo FC (2021-02-10): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Zoo FC 1-1 Posta Rangers (2021-01-13): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Zoo FC 1-1 Bandari de Mombasa (2021-01-09): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Mathare United 2-0 Zoo FC (2021-01-18): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Zoo FC 1-2 Tusker FC (2021-01-23): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Nzoia Sugar 2-1 Zoo FC (2021-01-31): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Zoo FC 0-2 Bidco United (2021-02-07): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Nairobi City Stars 2-1 Zoo FC (2021-02-20): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Zoo FC 1-1 Kakamega Homeboyz (2021-02-24): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Wazito FC 1-0 Zoo FC (2021-03-01): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Zoo FC 1-0 Vihiga United (2021-03-06): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — Zoo FC 0-0 Western Stima (2021-03-10): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- anulado — KCB 1-1 Zoo FC (2021-03-21): annulled; excluído, com todos os resultados anulados ("excluded; all results annulled")
- decidido fora de campo — AFC Leopards Gor Mahia (2021-07-31): awarded loss against both; neither team showed; both deducted 3 points and 2 goals scored

### 2021/22

- temporada anulada pela federação ("declared null and void" em 09/11/2023), sem campeão; o Tusker FC terminou em 1º (a Wikipédia o dá como campeão; decisão do Guilherme, 16/12/2026: vale a RSSSF)
- ogol: 304 jogos casados (edição 159132 do ogol, 306 jogos)
- não jogado — Ulinzi Stars Sofapaka (2022-03-26): Sofapaka refused to play due to unavailablity ambulance
- decidido fora de campo — Gor Mahia Vihiga Bullets (2022-02-13): awarded 0-2; abandoned at 1-0 at half-time due to crowd trouble; Gor Mahia appealed ruling
- não jogado — Ulinzi Stars AFC Leopards (2022-03-09): AFC Leopards refused to play due to unavailablity ambulance
- decidido fora de campo — Mathare United Bandari de Mombasa (2022-04-24): awarded 0-2, Mathare dns
- decidido fora de campo — Ulinzi Stars Mathare United (2022-04-30): awarded 2-0, Mathare dns
- decidido fora de campo — Mathare United Sofapaka (2022-05-06): awarded 0-2, Mathare dns
- decidido fora de campo — AFC Leopards Kariobangi Sharks (2022-05-14): awarded 2-0, Kariobangi dns
- decidido fora de campo — Kenya Police Mathare United (2022-05-15): awarded 2-0, Mathare suspended
- decidido fora de campo — Mathare United Wazito FC (2022-05-21): awarded 0-2, Mathare suspended
- decidido fora de campo — Mathare United Tusker FC (2022-05-28): awarded 0-2, Mathare suspended
- decidido fora de campo — KCB Mathare United (2022-06-05): awarded 2-0, Mathare suspended
- decidido fora de campo — FC Talanta Kakamega Homeboyz (2022-06-05): awarded 0-2, Talanta dns
- decidido fora de campo — Kakamega Homeboyz Kariobangi Sharks (2022-06-12): awarded 2-0, Kariobangi dns
- decidido fora de campo — Mathare United Gor Mahia (2022-06-12): awarded 0-2, Mathare suspended
- decidido fora de campo — Wazito FC Vihiga Bullets (2022-06-12): awarded 2-0, Vihiga dns

### 2022/23

- ogol: 306 jogos casados (edição 167586 do ogol, 311 jogos)
- placar diferente no ogol — Vihiga Bullets x Nairobi City Stars (2023-01-08): RSSSF 4-2, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Nzoia Sugar x Vihiga Bullets (2023-01-25): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- decidido fora de campo — Sofapaka Vihiga Bullets (2023-01-28): awarded 2-0, Vihiga forfeited
- decidido fora de campo — Kakamega Homeboyz AFC Leopards (2023-04-16): awarded 2-0; abandoned at 1-0 in 34' due to crowd trouble by Leopards fans

### 2023/24

- ogol: 306 jogos casados (edição 176680 do ogol, 306 jogos)
- placar diferente no ogol — Shabana x Kenya Police (2023-09-16): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- decidido fora de campo — Wazito FC KCB (2023-10-09): awarded 0-2; abandoned at 0-1 in 90' due to crowd trouble
- abandonado/suspenso, sem valer — Wazito FC Kenya Police (2023-12-10): abandoned at 1-1 in 52' due to heavy rain

### 2024/25

- ogol: 297 jogos casados (edição 188802 do ogol, 306 jogos)
- data diferente no ogol — AFC Leopards x Kakamega Homeboyz: RSSSF 2025-04-05, ogol 2025-03-29; fica a da RSSSF
- data diferente no ogol — FC Talanta x AFC Leopards: RSSSF 2025-06-15, ogol 2025-06-10; fica a da RSSSF
- data diferente no ogol — KCB x Nairobi City Stars: RSSSF 2025-06-15, ogol 2025-06-10; fica a da RSSSF
- não jogado — Shabana Posta Rangers (2024-09-28): referees dns
- abandonado/suspenso, sem valer — Kakamega Homeboyz Kariobangi Sharks (2024-09-29): abandoned at 0-1 in 58' due to heavy rain

### 2025/26

- ogol: 288 jogos casados (edição 204073 do ogol, 306 jogos)
- data diferente no ogol — Mara Sugar x Bidco United: RSSSF 2025-10-24, ogol 2025-10-19; fica a da RSSSF
- data diferente no ogol — APS Bomet x AFC Leopards: RSSSF 2026-05-24, ogol 2026-05-16; fica a da RSSSF
- data diferente no ogol — KCB x Posta Rangers: RSSSF 2026-05-23, ogol 2026-05-16; fica a da RSSSF
- data diferente no ogol — Nairobi United x Kenya Police: RSSSF 2026-05-24, ogol 2026-05-16; fica a da RSSSF
- data diferente no ogol — Bandari de Mombasa x Tusker FC: RSSSF 2026-05-24, ogol 2026-05-16; fica a da RSSSF
- data diferente no ogol — Bidco United x Murang'a SEA: RSSSF 2026-05-24, ogol 2026-05-16; fica a da RSSSF
- data diferente no ogol — Ulinzi Stars x Mathare United: RSSSF 2026-05-23, ogol 2026-05-16; fica a da RSSSF
- data diferente no ogol — Sofapaka x Shabana: RSSSF 2026-05-24, ogol 2026-05-16; fica a da RSSSF
- decidido fora de campo — Ulinzi Stars Murang'a SEA (2026-01-25): awarded 0-2; abandoned at 1-2 in 90+4', Ulinzi walked off
- abandonado/suspenso, sem valer — APS Bomet Nairobi United (2026-03-28): abandoned at 0-0 at half-time due to heavy rain

