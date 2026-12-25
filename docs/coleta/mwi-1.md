# Campeonato Malauiano (1ª divisão) — coleta de dados

Gerado por `python coleta/mwi-1/importar.py`. Pacote em `data/coleta/mwi-1/pacote/`.

**Edições:** 42, de 1983 a 2025, como a contagem da lista de campeões da RSSSF (`malawchamp.html`, "Number of Titles (since 1983) (42)"): o National Playoff de 1983 a 1985 e a Super League de 1986 a 2025, todas com campeão. Temporadas como as páginas da RSSSF: ano civil de 1983 a 1995; duas metades de 1995/96 a 2002/03; 2004, 2005/06 (a temporada de 2005), 2006, 2007, 2008; duas metades de 2009/10 a 2013/14; ano civil de 2014 a 2019; 2020/21; ano civil de 2022 a 2025. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A em todas):** a série começa em 1983, com o National Playoff; a National Football League de 1967/68 e 1968/69, a era colonial, os regionais de Blantyre e a liga da Rodésia e Niassalândia de 1961 ficam de fora; 1987 com o CIVO United campeão (a lista e as Wikipédias), sem a tabela do jornal Notícias que põe o Wanderers em 1º; as edições só com o campeão entram, e as tabelas incompletas entram como parciais; os rótulos são os das páginas da RSSSF; o Berec Power Pack e o MDC United são o mesmo clube.

**Fora do pacote:** a era colonial (1948 a 1963/64), os regionais de Blantyre (1964/65 a 1966/67 e 1970 a 1982), a National Football League de 1967/68 e 1968/69, a liga de 1961, a 2026 (em andamento), os play-offs do rebaixamento contra os clubes das ligas regionais (1999/00, 2000/01, 2001/02), as copas e as ligas regionais (a 2ª divisão).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1983 a 1997/98 só o campeão, os participantes ou uma tabela incompleta; de 1998/99 a 2006 a tabela final e parte dos jogos; a temporada inteira de 2007 em diante); ogol (Liga do Maláui: os jogos de 2017 a 2025, sem 2022, para conferir data e placar); Wikipédia em inglês (a lista de campeões e vices, 2ª fonte do campeão; a de artilheiros; as tabelas dos artigos de temporada, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome (quase sempre por patrocínio) são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/mwi-1/clubes_mwi.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 3 pontos por vitória). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | MDC United | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Wanderers | sem jogos (só o campeão) |
| 1985 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Silver Strikers | sem jogos (só a classificação incompleta) |
| 1986 | 8 | 1 (1) | 1 | 1 | 0 / 0 | Nyasa Big Bullets | jogos incompletos (a página só traz um jogo da 1ª rodada) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | CIVO United | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | MDC United | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Tigers | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Wanderers | sem jogos (só o campeão) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Nyasa Big Bullets | sem jogos (só o campeão) |
| 1992 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Nyasa Big Bullets | sem jogos (só a classificação incompleta) |
| 1993 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Silver Strikers | sem jogos (só o campeão) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Silver Strikers | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Wanderers | sem jogos (só o campeão) |
| 1995/96 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Silver Strikers | sem jogos (só o campeão) |
| 1996/97 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Wanderers | sem jogos (só o campeão) |
| 1997/98 | 16 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Wanderers | sem jogos (só a classificação incompleta) |
| 1998/99 | 14 | 87 (87) | 275 | 0 | 0 / 0 | Nyasa Big Bullets | jogos incompletos (só parte do 2º turno, pela matriz da página) |
| 1999/00 | 13 | 77 (77) | 203 | 0 | 0 / 0 | Nyasa Big Bullets | jogos incompletos (só os resultados que a página traz) |
| 2000/01 | 15 | 137 (137) | 397 | 0 | 0 / 0 | Nyasa Big Bullets | jogos incompletos (só os resultados que a página traz) |
| 2001/02 | 13 | 41 (41) | 130 | 0 | 0 / 0 | Nyasa Big Bullets | jogos incompletos (só os resultados que a página traz) |
| 2002/03 | 16 | 111 (111) | 360 | 0 | 0 / 0 | Nyasa Big Bullets | jogos incompletos (só os resultados que a página traz) |
| 2004 | 8 | 104 (104) | 194 | 1 | 0 / 0 | Nyasa Big Bullets | jogos incompletos (só os resultados que a página traz) |
| 2005/06 | 14 | 118 (118) | 306 | 153 | 0 / 0 | Nyasa Big Bullets | jogos incompletos (só os resultados que a página traz) |
| 2006 | 15 | 162 (162) | 305 | 0 | 0 / 0 | Mighty Wanderers | jogos incompletos (só os resultados que a página traz) |
| 2007 | 15 | 210 (210) | 468 | 296 | 1 / 0 | ESCOM United | pontos corridos |
| 2008 | 15 | 212 (212) | 501 | 0 | 1 / 0 | Silver Strikers | pontos corridos |
| 2009/10 | 15 | 210 (210) | 521 | 0 | 1 / 0 | Silver Strikers | pontos corridos |
| 2010/11 | 15 | 211 (211) | 520 | 0 | 1 / 0 | ESCOM United | pontos corridos |
| 2011/12 | 15 | 210 (210) | 510 | 0 | 1 / 0 | Silver Strikers | pontos corridos |
| 2012/13 | 15 | 210 (210) | 563 | 0 | 1 / 0 | Silver Strikers | pontos corridos |
| 2013/14 | 15 | 213 (213) | 486 | 0 | 1 / 0 | Silver Strikers | pontos corridos |
| 2014 | 15 | 210 (210) | 518 | 0 | 1 / 0 | Nyasa Big Bullets | pontos corridos |
| 2015 | 15 | 213 (213) | 497 | 0 | 2 / 0 | Nyasa Big Bullets | pontos corridos + grupo do rebaixamento |
| 2016 | 16 | 240 (240) | 560 | 0 | 1 / 0 | Kamuzu Barracks | pontos corridos |
| 2017 | 16 | 240 (240) | 559 | 0 | 1 / 0 | Mighty Wanderers | pontos corridos |
| 2018 | 16 | 240 (240) | 540 | 0 | 1 / 0 | Nyasa Big Bullets | pontos corridos |
| 2019 | 16 | 240 (240) | 565 | 0 | 1 / 0 | Nyasa Big Bullets | pontos corridos |
| 2020/21 | 16 | 240 (240) | 516 | 0 | 1 / 0 | Nyasa Big Bullets | pontos corridos |
| 2022 | 16 | 240 (240) | 559 | 0 | 1 / 0 | Nyasa Big Bullets | pontos corridos |
| 2023 | 16 | 240 (240) | 498 | 0 | 1 / 0 | Nyasa Big Bullets | pontos corridos |
| 2024 | 16 | 240 (240) | 534 | 0 | 1 / 0 | Silver Strikers | pontos corridos |
| 2025 | 16 | 241 (241) | 522 | 0 | 1 / 0 | Mighty Wanderers | pontos corridos |

## Conferência e correções, edição a edição

### 1983

- O campeão da lista é o "Berec Power Pack (Blantyre)", o mesmo clube do MDC United ("Berec Power Pack were renamed MDC United", página de 1986; a Wikipédia en: "Berec Power Pack who, through a new sponsorship agreement, changed to MDC United"). A contagem da lista da RSSSF separa os dois (decisão do Guilherme, 23/12: um clube só).
- a página só traz os participantes (Berec Power Pack e Limbe Leaf Wanderers, de Blantyre; Civil Service United e CDCC, de Lilongwe) e o campeão (Berec Power Pack, "won all four matches")

### 1984

- a página só traz os participantes (Bata Bullets e Limbe Leaf Wanderers, de Blantyre; Civil Service United e Silver Strikers, de Lilongwe; "double round robin") e o campeão (Limbe Leaf Wanderers)

### 1985

- a página só traz os seis participantes (dois de Blantyre, dois de Lilongwe e dois do Norte) e os dois primeiros (Silver Strikers e Limbe Leaf Wanderers)

### 1986

- jogos incompletos (a página só traz um jogo da 1ª rodada)
- a classificação é a "Reported Final Table" da página (8 clubes, 21 jogos cada); o Red Lions não apareceu nos últimos dez jogos ("all awarded 0-2 against them")

### 1987

- só o campeão (CIVO United, pela lista da RSSSF e pelas Wikipédias): a tabela da página (do jornal Notícias de 9/10/1987, só com os pontos) põe o Wanderers em 1º (26 pontos, contra 23 do CIVO) e diz "other sources claim Civo won the championship?!"; fica de fora (decisão do Guilherme, 23/12)

### 1988

- a RSSSF não tem página da temporada: só o campeão da lista

### 1989

- a RSSSF não tem página da temporada: só o campeão da lista

### 1990

- a RSSSF não tem página da temporada: só o campeão da lista

### 1991

- a RSSSF não tem página da temporada: só o campeão da lista

### 1992

- a classificação é a tabela da página, de 11 jogos (o 1º turno), só com os pontos: "it is not known whether a second round of 11 matches was played. Bata Bullets won the championship"

### 1993

- a RSSSF não tem página da temporada: só o campeão da lista

### 1994

- a RSSSF não tem página da temporada: só o campeão da lista

### 1995

- a RSSSF não tem página da temporada: só o campeão da lista

### 1995/96

- a página só traz os 12 participantes (o Spearhead rebaixado) e o campeão (Silver Strikers)

### 1996/97

- a página só traz os 12 participantes e o campeão ("Limbe Leaf Wanderers"; a lista: Telecom Wanderers, o mesmo clube)

### 1997/98

- a tabela da página está incompleta (25 a 30 jogos por clube) e põe o Bata Bullets em 1º (66 pontos em 29 jogos, contra 65 do Telecom Wanderers em 26); a página diz "Champions: Wanderers", como a lista e a Wikipédia: o Wanderers fica em 1º

### 1998/99

- jogos incompletos (só parte do 2º turno, pela matriz da página)
- a página só traz a tabela final e parte dos jogos do 2º turno (uma matriz com células em branco)

### 1999/00

- jogos incompletos (só os resultados que a página traz)
- a liga tinha 13 clubes (24 jogos cada); a página só traz os jogos conhecidos ("Known scores") e a tabela final; o play-off do rebaixamento (ADMARC Tigers e ACT Stars) fica de fora
- abandonado/suspenso, sem valer — Mighty Wanderers CIVO United (2000-02-27): abd at 1-0 in 12'

### 2000/01

- jogos incompletos (só os resultados que a página traz)
- o play-off do rebaixamento (o CIVO United, 13º, "saved themselves in the playoffs") fica de fora
- W.O./pontos para o mandante — Michiru Castles Mighty Tigers (s/d): bt; 4-1?
- decidido fora de campo — MDC United CIVO United (2001-05-12): awarded 2-0, CIVO dns; protest running
- decidido fora de campo — Nyasa Big Bullets University FC de Blantyre (2001-05-19): awarded 2-0; UFC dns

### 2001/02

- jogos incompletos (só os resultados que a página traz)
- o play-off dos três últimos com os regionais não decidiu nada: a liga passou a 16 clubes e ninguém caiu ("no teams were relegated")

### 2002/03

- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — MDC United Nyasa Big Bullets (2003-03-10): finished 0-3 but awarded to MDC because of ineligble player (Aaron Nyasulu) for Bullets
- abandonado/suspenso, sem valer — Nchalo United Nyasa Big Bullets (2003-04-26): abandoned at 0-1 in 41'
- não jogado — CIVO United Nyasa Big Bullets (2003-07-12): CIVO dns after having been communicated the venue of the match very late
- W.O./pontos para o mandante — Mighty Wanderers Nyasa Big Bullets (2003-07-13): Bullets dns having already left for a training trip to England; later apparently awarded to Wanderers

### 2004

- O MTL Wanderers fica em 2º sem pontos: "18 points behind" é a distância para o campeão (ver CONSERTA_TEXTO).
- jogos incompletos (só os resultados que a página traz)
- a página não tem a tabela final completa, só o "Top of Final Table" (a ordem de 8 dos 14 clubes, sem os números); caíram o MZADD Rangers (saiu da liga no meio da temporada) e o Illovo; o Super ESCOM e o DWASCO ficaram com a saída do MDC United e a renúncia do Eagles Beaks
- W.O./pontos para o mandante — Nyasa Big Bullets Mighty Tigers (2004-01-10): bt
- W.O./pontos para o visitante — Dwangwa United Silver Strikers (2004-01-10): lt
- W.O./pontos para o visitante — Nchalo United Blue Eagles de Lilongwe (2004-01-10): lt
- W.O./pontos para o mandante — Dwangwa United ESCOM United (2004-01-11): bt
- W.O./pontos para o mandante — Red Lions de Zomba Blue Eagles de Lilongwe (2004-01-11): bt
- W.O./pontos para o visitante — MAFCO Mighty Wanderers (2004-01-17): lt
- W.O./pontos para o mandante — Blue Eagles de Lilongwe MZADD Rangers (2004-01-17): bt
- W.O./pontos para o visitante — MDC United Nyasa Big Bullets (2004-01-18): lt
- W.O./pontos para o mandante — Silver Strikers MZADD Rangers (2004-01-18): bt
- W.O./pontos para o mandante — Mighty Wanderers Sammy's United (2004-03-13): bt
- não jogado — MDC United MZADD Rangers (2004-05-15)
- não jogado — Mighty Wanderers MZADD Rangers (2004-05-16)
- decidido fora de campo — MAFCO MZADD Rangers (2004-07-10): MZADD dns
- W.O./pontos para o visitante — MZADD Rangers Nyasa Big Bullets (2004-07-31): lt; data entre 31/07/2004 e 01/08/2004 (a página dá só o intervalo)
- decidido fora de campo — MAFCO Nyasa Big Bullets (2004-07-31): awarded 2-0, originally 1-2; Bullets fielded 4 players for which they have not paid transfer fees; data entre 31/07/2004 e 01/08/2004 (a página dá só o intervalo)

### 2005/06

- jogos incompletos (só os resultados que a página traz)
- é a temporada de fevereiro a dezembro de 2005 (o rótulo da página é "2005/06"); a "final" CIVO United x Big Bullets de 18/12 não foi jogada e foi dada como derrota para os dois
- corrigido — CIVO United x Nyasa Big Bullets (2005-12-18): não jogado e dado como derrota para os dois ("SULOM eventually declared the match forfeited for both"; a tabela tem 2 derrotas a mais que vitórias)
- W.O./pontos para o mandante — Red Lions de Zomba MAFCO (2005-04-10): bt
- W.O./pontos para o mandante — Silver Strikers Mighty Tigers (2005-12-17): bt
- decidido fora de campo — CIVO United Nyasa Big Bullets (2005-12-18): both forfeited

### 2006

- jogos incompletos (só os resultados que a página traz)
- W.O./pontos para o mandante — CIVO United Mzuzu Central Hospital (2006-06-03): bt
- W.O./pontos para o mandante — Nchalo United Cobbe Barracks (2006-06-10): bt
- W.O./pontos para o mandante — Blue Eagles de Lilongwe Sammy's United (2006-06-10): bt
- W.O./pontos para o mandante — Silver Strikers Sammy's United (2006-06-11): bt
- W.O./pontos para o visitante — Mighty Tigers Red Lions de Zomba (2006-06-11): lt
- W.O./pontos para o visitante — Cobbe Barracks ESCOM United (2006-06-14): lt
- W.O./pontos para o visitante — Sammy's United Dwangwa United (2006-07-01): lt
- W.O./pontos para o visitante — Nchalo United Mzuzu Central Hospital (2006-07-09): awarded to Mzuzu original fixture not played Jul 9 when Nchalo failed to show due
- W.O./pontos para o visitante — Dwangwa United Mighty Wanderers (2006-07-15): lt
- W.O./pontos para o visitante — CIVO United Silver Strikers (2006-08-06): awarded to Silver, originally 2-1
- decidido fora de campo — Red Lions de Zomba Sammy's United (2006-08-06): awarded, Sammy s dns
- decidido fora de campo — Silver Strikers Dwangwa United (s/d): awarded, Dwangwa dns

### 2007

- sem ocorrências

### 2008

- Silver Strikers x CIVO United e ESCOM United x Eagle Strikers, marcados para 25/05 e não jogados ("n/p"), foram jogados depois (0-0 e 4-0, que a página também traz): as linhas de 25/05 ficam como não jogadas.
- não jogado — Silver Strikers CIVO United (2008-05-25)
- não jogado — ESCOM United Eagle Strikers (2008-05-25)
- decidido fora de campo — ESCOM United Silver Strikers (2008-09-27): awarded 0-2, Escom dns
- decidido fora de campo — Eagle Beaks Mighty Wanderers (2008-09-27): awarded 2-0, Wanderers dns
- decidido fora de campo — CIVO United Mighty Wanderers (2008-09-28): awarded 2-0, Wanderers dns

### 2009/10

- decidido fora de campo — Blue Eagles de Lilongwe Red Lions de Zomba (2009-06-27): awarded 0-2, Blue Eagles dns

### 2010/11

- abandonado/suspenso, sem valer — Red Lions de Zomba Nyasa Big Bullets (2010-07-25): abandoned at 1-1 in 53'
- decidido fora de campo — Juke Box Blackpool de Lunzu (2011-02-06): awarded 2-0, Blackpool dns

### 2011/12

- decidido fora de campo — Cobbe Barracks Embangweni United (2011-10-29): abandoned at 1-0 in 85', awarded 2-0

### 2012/13

- sem ocorrências

### 2013/14

- Mighty Wanderers x Silver Strikers de 28/12 (abandonado com 0-1 aos 61', tumulto com uma morte) foi repetido em 18/02 (1-2), que vale; as duas datas da repetição que não se cumpriram (05/01 e 26/01, "n/p") ficam como não jogadas. As punições viraram pontos tirados na temporada seguinte (ver 2014).
- abandonado/suspenso, sem valer — Mighty Wanderers Silver Strikers (2013-12-28): abandoned at 0-1 in 61' due to crowd disturbances, killing one
- não jogado — Mighty Wanderers Silver Strikers (2014-01-05): replay; jogo repetido (o primeiro foi suspenso)
- não jogado — Mighty Wanderers Silver Strikers (2014-01-26): replay

### 2014

- A tabela da página já tira 9 pontos do Silver Strikers e 6 do Mighty Wanderers ("because of scandal surrounding their final league match last season"): fica como ajuste de pontos.
- decidido fora de campo — Silver Strikers Kamuzu Barracks (2014-05-07): awarded 0-2, originally 1-0
- decidido fora de campo — Moyale Barracks Silver Strikers (2014-07-27): awarded 3-0; abandoned at 1-1 in 84'

### 2015

- O play-off do rebaixamento (os três últimos pela vaga a mais da liga de 16, em março de 2016) entra como grupo do rebaixamento: FISD Wizards 2-1 Airborne Rangers; os outros dois jogos não foram jogados (o Dedza Young Soccer se recusou a jogar). O FISD Wizards ficou; o Airborne Rangers e o Dedza Young Soccer caíram (SITUACAO_FIXA).
- não jogado — Airborne Rangers Dedza Young Soccer (2016-03-12)
- não jogado — Dedza Young Soccer FISD Wizards (2016-03-13)

### 2016

- decidido fora de campo — Civil Service United de Lilongwe Max Bullets (2016-10-08): awarded 3-0; abandoned at 1-1
- decidido fora de campo — MAFCO Max Bullets (2016-10-29): awarded 2-0, Max Bullets dns
- decidido fora de campo — Dwangwa United Max Bullets (2016-10-30): awarded 2-0, Max Bullets dns
- decidido fora de campo — Max Bullets Mzuzu University (2016-11-12): awarded 0-2, Max Bullets dns
- decidido fora de campo — Max Bullets Moyale Barracks (2016-11-19): awarded 0-2, Max Bullets dns
- decidido fora de campo — Karonga United Max Bullets (2016-11-26): awarded 2-0, Max Bullets dns
- decidido fora de campo — Max Bullets Mighty Wanderers (2016-12-04): awarded 0-2, Max Bullets dns
- decidido fora de campo — Max Bullets Mighty Tigers (2016-12-18): awarded 0-2, Max Bullets dns
- decidido fora de campo — Max Bullets CIVO United (2016-12-24): awarded 0-2, Max Bullets dns

### 2017

- ogol: 240 jogos casados (edição 125453 do ogol, 240 jogos)
- decidido fora de campo — Nyasa Big Bullets Master Security Rangers (2017-12-23): awarded 2-0, Master Security dns

### 2018

- ogol: 240 jogos casados (edição 130834 do ogol, 240 jogos)

### 2019

- ogol: 240 jogos casados (edição 141458 do ogol, 240 jogos)
- decidido fora de campo — Master Security Rangers Mzuzu University (2019-07-21): awarded 0-2
- decidido fora de campo — Chitipa United Thomas Nyirenda Stars (2019-08-31): awarded 2-0, TN Stars forfeited
- decidido fora de campo — Karonga United Thomas Nyirenda Stars (2019-09-01): awarded 2-0, TN Stars forfeited

### 2020/21

- ogol: 240 jogos casados (edição 163997 do ogol, 240 jogos)
- decidido fora de campo — Blue Eagles de Lilongwe Mzuzu City Hammers (2021-05-08): awarded 2-0; not played as Ekwendeni showed without player cards
- decidido fora de campo — Silver Strikers Red Lions de Zomba (2021-06-05): awarded 2-0; abandoned at 0-0 in 89' after Silver Strikers were awarded a penalty
- decidido fora de campo — Moyale Barracks Mighty Tigers (2021-06-14): awarded 2-0; abandoned at 1-2 in 78' after Moyale were awarded a penalty
- decidido fora de campo — Karonga United Silver Strikers (2021-06-20): awarded 0-2; abandoned at 0-1 in 87' after a penalty award to Karonga was revoked

### 2022

- sem ocorrências

### 2023

- O ogol dá "Mighty Wanderers 1-0 Karonga United" em 04/11, onde a RSSSF tem o Mighty Tigers (o ogol já tem os dois jogos do Wanderers com o Karonga, em 04/06 e 20/09): erro de nome do ogol, fica a RSSSF. Os 4 placares diferentes no ogol ficam com a RSSSF (a tabela da página fecha com os jogos dela).
- ogol: 239 jogos casados (edição 178886 do ogol, 240 jogos)
- placar diferente no ogol — MAFCO x Karonga United (2023-04-29): RSSSF 2-3, ogol 1-2; fica o da RSSSF
- placar diferente no ogol — MAFCO x Red Lions de Zomba (2023-07-22): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Mighty Wanderers x Red Lions de Zomba (2023-08-09): RSSSF 1-1, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Kamuzu Barracks x Chitipa United (2023-09-24): RSSSF 2-0, ogol 3-0; fica o da RSSSF
- decidido fora de campo — Moyale Barracks Civil Service United de Lilongwe (2023-10-04): awarded 0-3, originally 1-0

### 2024

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Silver Strikers x Civil Service United, 0-0, em 27/10); fica o mando da RSSSF.
- Bangwe All Stars 1-0 Moyale Barracks (03/11): o ogol dá Moyale Barracks 1-0 Bangwe All Stars (o mando e o vencedor trocados); fica a RSSSF (a tabela da página fecha com os jogos dela).
- O ogol dá 0-0 em 12 jogos em que a RSSSF tem outro placar (e outros 2 placares diferentes) e outra data em 8 jogos adiados (a RSSSF os põe na rodada, com a data em que foram jogados): fica a RSSSF, cuja tabela fecha com os jogos dela. O ogol não tem ficha do FOMO e do Creck Sporting (código "999999"), mas dá os nomes: os jogos casam pelo nome.
- ogol: 238 jogos casados (edição 188417 do ogol, 240 jogos)
- placar diferente no ogol — Karonga United x Creck Sporting (2024-05-05): RSSSF 1-1, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Karonga United x Nyasa Big Bullets (2024-07-21): RSSSF 2-1, ogol 2-2; fica o da RSSSF
- placar diferente no ogol — Nyasa Big Bullets x Moyale Barracks (2024-08-11): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Mighty Tigers x Moyale Barracks (2024-08-17): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Moyale Barracks x Creck Sporting: RSSSF 2024-09-21, ogol 2024-09-15; fica a da RSSSF
- placar diferente no ogol — Mighty Wanderers x Baka City (2024-09-21): RSSSF 10-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Moyale Barracks x FOMO (2024-10-19): RSSSF 3-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Creck Sporting x Silver Strikers (2024-10-20): RSSSF 2-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Bangwe All Stars x Kamuzu Barracks (2024-10-27): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — MAFCO x Baka City (2024-10-27): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Chitipa United x Mzuzu City Hammers (2024-11-03): RSSSF 1-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Moyale Barracks x Kamuzu Barracks (2024-11-23): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Mighty Wanderers x Silver Strikers (2024-11-30): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Creck Sporting x Mighty Wanderers (2024-12-04): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- data diferente no ogol — MAFCO x Silver Strikers: RSSSF 2024-11-20, ogol 2024-08-17; fica a da RSSSF
- data diferente no ogol — Bangwe All Stars x Civil Service United de Lilongwe: RSSSF 2024-11-16, ogol 2024-09-07; fica a da RSSSF
- data diferente no ogol — Kamuzu Barracks x Mzuzu City Hammers: RSSSF 2024-10-06, ogol 2024-09-07; fica a da RSSSF
- data diferente no ogol — Dedza Dynamos x Mighty Tigers: RSSSF 2024-10-06, ogol 2024-09-08; fica a da RSSSF
- data diferente no ogol — Baka City x Dedza Dynamos: RSSSF 2024-11-20, ogol 2024-10-12; fica a da RSSSF
- data diferente no ogol — FOMO x Creck Sporting: RSSSF 2024-11-20, ogol 2024-10-26; fica a da RSSSF
- data diferente no ogol — Mighty Wanderers x Bangwe All Stars: RSSSF 2024-11-20, ogol 2024-11-09; fica a da RSSSF

### 2025

- ogol: 240 jogos casados (edição 196413 do ogol, 240 jogos)
- data diferente no ogol — Dedza Dynamos x Silver Strikers: RSSSF 2025-12-07, ogol 2025-11-05; fica a da RSSSF
- abandonado/suspenso, sem valer — Mighty Wanderers Ekhaya (2025-11-05): abandoned at 0-0 in 52' due to heavy rain; replayed Dec 7

