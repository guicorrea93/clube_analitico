# Campeonato Botsuanês (1ª divisão) — coleta de dados

Gerado por `python coleta/bot-1/importar.py`. Pacote em `data/coleta/bot-1/pacote/`.

**Edições:** 51, de 1967 a 2025/26, como a lista de campeões da RSSSF (`botschamp.html`): 51 campeões. Temporadas como as páginas: ano civil até 1999 e em 2003, duas metades de 1999/2000 em diante; a lista usa o ano do fim (o "2000" é a 1999/00 ... o "2026" a 2025/26). Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Decisões do Guilherme (16/12, opção A nas duas):** a mini liga de transição de 1999 entra, com a nota da RSSSF ("this title may not be official"; D-141 = BOT1-D1, opção A); 1967, 1969 e 1970 entram sem jogos, só com o campeão. 2003/04: classificação incompleta (D-142 = BOT1-D2, opção A).

**Fora do pacote:** a liga da época colonial (Bechuanaland Union, 1949 a 1977), os anos sem campeão conhecido (1966, 1968, 1971 a 1977), a 2020/21 (não teve campeonato), a 2026/27 (em andamento), as copas e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem vice; páginas de 1980, 1981, 1983, 1988, 1990 a 1994, 1996 a 1999 e de cada temporada de 1999/2000 em diante: até 1998 só o campeão, o topo ou a tabela final; a temporada inteira de 1999/2000 em diante, fora 2003 e 2011/12); ogol (Botswana Premier League: os jogos de 2009/10 a 2025/26, para conferir data e placar, e a base dos jogos de 2011/12, em que a RSSSF só traz a tabela); Wikipédia em inglês (lista de campeões, que copia a da RSSSF; artilheiros) e as tabelas dos artigos de temporada em inglês e em francês (3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas. Regras em `coleta/bot-1/clubes_bot.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar, com o resultado especial "vit_m"/"vit_v" (vitória sem placar, não W.O.); empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1967 | — | 0 (0) | 0 | 0 | 0 / 0 | Gaborone United | sem jogos (só o campeão) |
| 1969 | — | 0 (0) | 0 | 0 | 0 / 0 | Gaborone United | sem jogos (só o campeão) |
| 1970 | — | 0 (0) | 0 | 0 | 0 / 0 | Gaborone United | sem jogos (só o campeão) |
| 1978 | — | 0 (0) | 0 | 0 | 0 / 0 | Notwane FC | sem jogos (só o campeão) |
| 1979 | — | 0 (0) | 0 | 0 | 0 / 0 | Township Rollers | sem jogos (só o campeão) |
| 1980 | — | 0 (0) | 0 | 0 | 0 / 0 | Township Rollers | sem jogos (só o campeão e o vice) |
| 1981 | — | 0 (0) | 0 | 0 | 0 / 0 | BDF XI | sem jogos (só o campeão e o vice) |
| 1982 | — | 0 (0) | 0 | 0 | 0 / 0 | Township Rollers | sem jogos (só o campeão) |
| 1983 | — | 0 (0) | 0 | 0 | 0 / 0 | Township Rollers | sem jogos (só o campeão) |
| 1984 | — | 0 (0) | 0 | 0 | 0 / 0 | Township Rollers | sem jogos (só o campeão) |
| 1985 | — | 0 (0) | 0 | 0 | 0 / 0 | Township Rollers | sem jogos (só o campeão) |
| 1986 | — | 0 (0) | 0 | 0 | 0 / 0 | Gaborone United | sem jogos (só o campeão) |
| 1987 | — | 0 (0) | 0 | 0 | 0 / 0 | Township Rollers | sem jogos (só o campeão) |
| 1988 | 12 | 0 (0) | 0 | 0 | 0 / 0 | BDF XI | sem jogos (só a tabela final) |
| 1989 | — | 0 (0) | 0 | 0 | 0 / 0 | BDF XI | sem jogos (só o campeão) |
| 1990 | — | 0 (0) | 0 | 0 | 0 / 0 | Gaborone United | sem jogos (só a classificação incompleta) |
| 1991 | — | 0 (0) | 0 | 0 | 0 / 0 | BDF XI | sem jogos (só o campeão) |
| 1992 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Extension Gunners | sem jogos (só a tabela final) |
| 1993 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Extension Gunners | sem jogos (só a classificação incompleta) |
| 1994 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Extension Gunners | sem jogos (só a classificação incompleta) |
| 1995 | — | 0 (0) | 0 | 0 | 0 / 0 | Township Rollers | sem jogos (só o campeão) |
| 1996 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Notwane FC | sem jogos (só o campeão) |
| 1997 | 12 | 0 (0) | 0 | 0 | 0 / 0 | BDF XI | sem jogos (só a tabela final) |
| 1998 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Notwane FC | sem jogos (só a tabela final) |
| 1999 | 12 | 66 (66) | 190 | 0 | 0 / 0 | Mogoditshane Fighters | jogos incompletos (só os resultados que a página traz) |
| 1999/00 | 12 | 126 (126) | 325 | 0 | 0 / 0 | Mogoditshane Fighters | jogos incompletos (só os resultados que a página traz) |
| 2000/01 | 12 | 132 (132) | 431 | 0 | 1 / 0 | Mogoditshane Fighters | pontos corridos |
| 2001/02 | 12 | 132 (132) | 330 | 0 | 1 / 0 | BDF XI | pontos corridos |
| 2003 | 12 | 16 (16) | 35 | 0 | 0 / 0 | Mogoditshane Fighters | jogos incompletos (só os resultados que a página traz) |
| 2003/04 | 12 | 131 (131) | 278 | 0 | 0 / 0 | BDF XI | jogos incompletos (só os resultados que a página traz) |
| 2004/05 | 16 | 221 (221) | 545 | 0 | 0 / 0 | Township Rollers | jogos incompletos (só os resultados que a página traz) |
| 2005/06 | 16 | 243 (243) | 640 | 0 | 1 / 0 | Police XI | pontos corridos |
| 2006/07 | 16 | 244 (244) | 654 | 0 | 1 / 0 | ECCO City Greens | pontos corridos |
| 2007/08 | 16 | 240 (240) | 641 | 12 | 1 / 0 | Mochudi Centre Chiefs | pontos corridos |
| 2008/09 | 16 | 240 (240) | 742 | 0 | 1 / 0 | Gaborone United | pontos corridos |
| 2009/10 | 16 | 240 (240) | 733 | 103 | 1 / 0 | Township Rollers | pontos corridos |
| 2010/11 | 16 | 240 (240) | 741 | 163 | 1 / 0 | Township Rollers | pontos corridos |
| 2011/12 | 16 | 240 (240) | 708 | 0 | 0 / 1 | Mochudi Centre Chiefs | pontos corridos |
| 2012/13 | 16 | 242 (242) | 668 | 0 | 1 / 0 | Mochudi Centre Chiefs | pontos corridos |
| 2013/14 | 16 | 240 (240) | 582 | 0 | 1 / 0 | Township Rollers | pontos corridos |
| 2014/15 | 16 | 241 (241) | 603 | 0 | 1 / 0 | Mochudi Centre Chiefs | pontos corridos |
| 2015/16 | 16 | 241 (241) | 639 | 0 | 1 / 0 | Township Rollers | pontos corridos + desempate |
| 2016/17 | 16 | 241 (241) | 556 | 0 | 1 / 0 | Township Rollers | pontos corridos |
| 2017/18 | 16 | 243 (243) | 597 | 0 | 1 / 0 | Township Rollers | pontos corridos |
| 2018/19 | 16 | 240 (240) | 589 | 64 | 1 / 0 | Township Rollers | pontos corridos |
| 2019/20 | 16 | 160 (160) | 409 | 0 | 1 / 0 | Jwaneng Galaxy | pontos corridos |
| 2021/22 | 16 | 240 (240) | 641 | 0 | 1 / 0 | Gaborone United | pontos corridos |
| 2022/23 | 16 | 241 (241) | 611 | 0 | 1 / 0 | Jwaneng Galaxy | pontos corridos |
| 2023/24 | 16 | 242 (242) | 523 | 17 | 1 / 0 | Jwaneng Galaxy | pontos corridos |
| 2024/25 | 16 | 241 (241) | 577 | 0 | 1 / 0 | Gaborone United | pontos corridos |
| 2025/26 | 16 | 242 (242) | 524 | 0 | 1 / 0 | Gaborone United | pontos corridos |

## Conferência e correções, edição a edição

### 1967

- a RSSSF só traz o campeão ("Gaberones United"; Gaborone se chamava Gaberones até 1969)

### 1969

- a RSSSF só traz o campeão

### 1970

- a RSSSF só traz o campeão

### 1978

- a RSSSF só traz o campeão

### 1979

- a RSSSF só traz o campeão

### 1980

- a RSSSF só traz o campeão e o vice (o Township Rollers ganhou o título depois de um protesto)

### 1981

- a RSSSF só traz o campeão e o vice (o BDF XI ganhou o título com uma vitória dada contra o Police XI, que escalou jogador irregular; o Centre Chiefs terminou um ponto atrás)

### 1982

- a RSSSF só traz o campeão

### 1983

- a RSSSF só traz o campeão e uma tabela de novembro, do meio da temporada (o BDF XI na frente); o campeão foi o Township Rollers

### 1984

- a RSSSF só traz o campeão

### 1985

- a RSSSF só traz o campeão

### 1986

- a RSSSF só traz o campeão

### 1987

- a RSSSF só traz o campeão

### 1988

- a RSSSF só traz a tabela final ("Reported Final Table")

### 1989

- a RSSSF só traz o campeão

### 1990

- a RSSSF só traz os dois primeiros da tabela final e dois jogos da fase final; rebaixado: Nico United ("NB: Nico United were relegated"), fora da classificação: a página não diz a posição nem o número de clubes da liga

### 1991

- a RSSSF só traz o campeão e uma tabela de agosto, do meio da temporada

### 1992

- a RSSSF só traz a tabela final

### 1993

- a RSSSF só traz os dois primeiros da tabela final (empatados em pontos) e um jogo

### 1994

- a RSSSF só traz os três primeiros e os dois últimos da tabela final, sem números

### 1995

- a RSSSF só traz o campeão

### 1996

- a RSSSF só traz o campeão e uma tabela do meio da temporada (o Notwane na frente)

### 1997

- a RSSSF só traz a tabela final

### 1998

- a RSSSF só traz a tabela final

### 1999

- jogos incompletos (só os resultados que a página traz)
- "Mini League" de transição, em turno único, sem acesso nem rebaixamento; a RSSSF avisa que o título "may not be official" (entra como a lista da RSSSF a conta; decisão do Guilherme, 16/12/2026, D-141)
- texto da página corrigido — bots99:99 «[May 16-29;» -> «[May 16-May 29;»: intervalo de datas (16 a 29/05): o dia de cada jogo não é conhecido
- texto da página corrigido — bots99:120 «[ppd]» -> «[postponed]»: jogo adiado: a data não é a de cima (e o "ppd" não é autor de gol do jogo de cima)

### 1999/00

- jogos incompletos (só os resultados que a página traz)
- vários jogos com o placar incerto na página ("[?]", "[inferred]", "also reported") e alguns sem resultado; a classificação é a tabela final
- corrigido — Mogoditshane Fighters x BDF XI (None): jogo de "Other Matches" (sem data) que repete o da rodada 9 (BDF XI 1-2 Fighters; a página diz só "Fighters bt BDF [?]"): fica o da rodada
- corrigido — Jwaneng Comets x Township Rollers (None): jogo de "Other Matches" (sem data) que repete o da rodada 7 (Comets 0-0 Rollers): fica o da rodada
- corrigido — Jwaneng Comets x Extension Gunners (None): jogo de "Other Matches" (sem data) que repete o da rodada 9 (Gunners 1-2 Comets [inferred]; o Comets manda o 2º jogo em 15/03): fica o da rodada
- W.O./pontos para o visitante — Jwaneng Comets Police XI (1999-09-04): lt; data entre 04/09/1999 e 05/09/1999 (a página dá só o intervalo)
- W.O./pontos para o mandante — FC Satmos Police XI (s/d): bt

### 2000/01

- texto da página corrigido — bots01:170 «[between Feb 26 and Mar 9]» -> «[between Feb 26-Mar 9]»: intervalo de datas: o dia não é conhecido

### 2001/02

- sem ocorrências

### 2003

- "Tafic lost 2-3" (rodada 4): a página não diz o adversário, o jogo fica de fora
- jogos incompletos (só os resultados que a página traz)
- "Mini-League" em turno único, depois da briga entre as duas federações (BFA e BOSA), que adiou a 2002/03; o Police XI terminou na frente, mas com pontos ganhos num protesto, e o regulamento pedia 4 pontos de vantagem: houve um desempate, e o Mogoditshane Fighters ganhou (2-1)
- linha lida como jogo e descartada (clube não reconhecido): bots03:51 «Tafic x lost»
- não jogado — Jwaneng Comets BDF XI (2003-02-22): Comets dns; data entre 22/02/2003 e 26/02/2003 (a página dá só o intervalo)
- W.O./pontos para o mandante — FC Satmos Mochudi Centre Chiefs (2003-03-14): bt
- W.O./pontos para o mandante — Mogoditshane Fighters TASC (s/d): bt
- W.O./pontos para o mandante — Police XI FC Satmos (s/d): bt
- não jogado — Mochudi Centre Chiefs TASC (2003-04-11): stadium booked for rugby match

### 2003/04

- jogos incompletos (só os resultados que a página traz)
- a página só traz uma tabela "reportada" (20 a 22 jogos por clube, com os resultados conhecidos desde 10 de maio), que não é a final: a classificação é incompleta (D-142): o campeão (BDF XI) e o vice (Police XI) que a página dá abaixo dela e, no fim, os dois últimos, que foram à repescagem com a 2ª divisão (fora do pacote): o Jwaneng Comets caiu e o Mochudi Centre Chiefs ficou; do 3º ao 10º a ordem final não é conhecida (a tabela reportada fica nas tabelas publicadas)
- W.O./pontos para o visitante — Jwaneng Comets Police XI (2003-09-27): lt; data entre 27/09/2003 e 28/09/2003 (a página dá só o intervalo)
- não jogado — Gilport Lions Notwane FC (2003-11-15): no referees
- não jogado — Prisons XI TASC (2003-11-15): no referees
- W.O./pontos para o mandante — Police XI TAFIC (s/d): bt; inferred
- W.O./pontos para o mandante — TAFIC Mogoditshane Fighters (2004-02-21): bt; inferred
- W.O./pontos para o mandante — BDF XI Prisons XI (2004-03-07): bt
- W.O./pontos para o visitante — Mogoditshane Fighters TASC (2004-03-27): lt; reported 1-0; away win or awarded against Fighters?
- W.O./pontos para o mandante — Gilport Lions Jwaneng Comets (2004-03-28): bt
- não jogado — Mogoditshane Fighters Police XI (2004-05-02): or draw?
- W.O./pontos para o mandante — BDF XI Jwaneng Comets (s/d): bt; inferred

### 2004/05

- jogos incompletos (só os resultados que a página traz)
- faltam alguns jogos na página (221 de 240); a classificação é a tabela final
- texto da página corrigido — bots05:353 «[inferred, before Jun 28]» -> «[played before Jun 28; inferred]»: antes de 28/06: o dia não é conhecido (o texto não é autor de gol do jogo de cima)
- decidido fora de campo — BDF XI 1-0 Gilport Lions (s/d): dates, home/away not known; awarded 0-0 win to BDF?
- decidido fora de campo — TAFIC 0-2 TASC (2005-06-05): inferred (awarded?), reported 1-0
- W.O./pontos para o mandante — FC Satmos Gilport Lions (2005-07-23): bt

### 2005/06

- abandonado/suspenso, sem valer — TASC Police XI (2005-10-23): abandoned at 2-1 in 80' due to darkness
- abandonado/suspenso, sem valer — Mochudi Centre Chiefs Naughty Boys (2005-12-16): abandoned at 5-1 in 85' due to darkness
- abandonado/suspenso, sem valer — Prisons XI Nico United (2006-01-28): abandoned due to rain

### 2006/07

- abandonado/suspenso, sem valer — Nico United Jwaneng Comets (2006-11-18): abandoned at half-time due to darkness
- abandonado/suspenso, sem valer — ECCO City Greens Mochudi Centre Chiefs (2006-12-02): abandoned at 1-0 in injury time due to darkness; to be replayed
- não jogado — Extension Gunners Union Flamengo Santos (2006-12-17): match officials dns
- não jogado — Gaborone United FC Satmos (2007-01-27)

### 2007/08

- sem ocorrências

### 2008/09

- sem ocorrências

### 2009/10

- ogol: 237 jogos casados (edição 54512 do ogol, 240 jogos)
- placar diferente no ogol — Mochudi Centre Chiefs x Gilport Lions (2010-02-20): RSSSF 5-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — ECCO City Greens x Township Rollers (2010-04-05): RSSSF 3-6, ogol 0-0; fica o da RSSSF

### 2010/11

- ogol: 226 jogos casados (edição 53172 do ogol, 240 jogos)
- placar diferente no ogol — Union Flamengo Santos x Black Peril (2011-02-13): RSSSF 5-3, ogol 5-2; fica o da RSSSF

### 2011/12

- os jogos vêm do ogol (a página da RSSSF só traz a tabela final); seis clubes não fecham com a tabela da RSSSF por 1 a 4 gols (Mochudi Centre Chiefs, BDF XI, Mogoditshane Fighters, Union Flamengo Santos, Great North Tigers, FC Satmos): placares diferentes entre as duas fontes, sem terceira fonte para dizer qual
- ogol: base dos jogos (240 jogos)
- tabela publicada x jogos — bots2012:22: Mochudi Centre Chiefs tabela [30, 25, 3, 2, 96, 26] jogos [30, 25, 3, 2, 95, 30] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — bots2012:22: BDF XI tabela [30, 14, 6, 10, 41, 36] jogos [30, 13, 7, 10, 41, 37] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — bots2012:22: Mogoditshane Fighters tabela [30, 12, 4, 14, 38, 60] jogos [30, 12, 4, 14, 37, 60] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — bots2012:22: Union Flamengo Santos tabela [30, 8, 4, 18, 31, 56] jogos [30, 8, 4, 18, 31, 55] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — bots2012:22: Great North Tigers tabela [30, 6, 8, 16, 22, 49] jogos [30, 5, 9, 16, 23, 50] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- tabela publicada x jogos — bots2012:22: FC Satmos tabela [30, 4, 4, 22, 33, 74] jogos [30, 5, 4, 21, 37, 72] — mesmo número de jogos; placar diferente em algum jogo do clube (sem terceira fonte para dizer qual)
- provável jogo da diferença: Union Flamengo Santos 2-0 Mogoditshane Fighters (2011-08-28, ogol:2132322); com 2-1 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Mogoditshane Fighters 2-1 Union Flamengo Santos (2012-07-07, ogol:2132428); com 3-1 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- corrigido — Township Rollers x Gilport Lions (2012-07-03): data do Soccerway (03/07/2012; o ogol dá 04/07)
- corrigido — Mogoditshane Fighters x Gaborone United (2012-07-03): data do Soccerway (03/07/2012; o ogol dá 07/07, o mesmo dia de outro jogo do Mogoditshane)

### 2012/13

- ogol: 236 jogos casados (edição 52891 do ogol, 240 jogos)
- placar diferente no ogol — Nico United x Extension Gunners (2012-12-01): RSSSF 4-1, ogol 4-0; fica o da RSSSF
- placar diferente no ogol — Gaborone United x Mogoditshane Fighters (2013-04-09): RSSSF 5-2, ogol 3-1; fica o da RSSSF
- abandonado/suspenso, sem valer — Gaborone United Mochudi Centre Chiefs (2012-10-27): abandoned at 1-0 in 72' due to waterlogged pitch
- decidido fora de campo — Gaborone United Mochudi Centre Chiefs (2012-10-31): replay; awarded 2-0; originally 0-0, Chiefs fielded ineligible player; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — Motlakase Power Dynamos TAFIC (2012-12-19): awarded 2-0; TAFIC dns due to player strike
- abandonado/suspenso, sem valer — Motlakase Power Dynamos Extension Gunners (2013-02-27): abandoned at 0-1 due to power failure

### 2013/14

- ogol: 240 jogos casados (edição 63048 do ogol, 240 jogos)
- texto da página corrigido — bots2014:401 «[Mar 11]» -> «[Apr 11]»: rodada 28 em abril (Soccerway: 11/04/2014), não em março
- texto da página corrigido — bots2014:403 «[Mar 12]» -> «[Apr 12]»: rodada 28 em abril (Soccerway: 12/04/2014), não em março
- placar diferente no ogol — Motlakase Power Dynamos x FC Satmos (2013-11-09): RSSSF 5-2, ogol 3-2; fica o da RSSSF
- decidido fora de campo — Motlakase Power Dynamos Gilport Lions (2013-09-14): awarded 2-0 on Dec 17; BMC showed with 2 teams

### 2014/15

- ogol: 240 jogos casados (edição 70926 do ogol, 240 jogos)
- placar diferente no ogol — Mochudi Centre Chiefs x Police XI (2015-05-16): RSSSF 2-1, ogol 2-0; fica o da RSSSF
- decidido fora de campo — Motlakase Power Dynamos Sankoyo Bush Bucks (2015-01-18): awarded 2-0, originally 0-1; Bush Bucks used ineligible player; appeal Bush Bucks rejected May 28
- decidido fora de campo — Sankoyo Bush Bucks FC Satmos (2015-01-24): awarded 0-2, originally 2-1; Bush Bucks used ineligible player
- decidido fora de campo — Extension Gunners MR Highlanders (2015-02-08): awarded 0-2; originally 1-0; Extension Gunners used ineligible player
- abandonado/suspenso, sem valer — Letlapeng Mochudi Centre Chiefs (2015-03-08): abandoned at 0-1 at half-time due to heavy rain

### 2015/16

- o Centre Chiefs terminou 1 ponto à frente, mas a federação mandou jogar um desempate (o título não pode vir só de jogos decididos fora de campo): Township Rollers 5-1 no Centre Chiefs, campeão
- ogol: 241 jogos casados (edição 96693 do ogol, 241 jogos)
- corrigido — Mochudi Centre Chiefs x Township Rollers (2016-08-11): desempate em campo neutro (bots2016: "[Aug 11, Lobatse Sports Complex]")
- placar diferente no ogol — FC Satmos x Gilport Lions (2016-05-08): RSSSF 1-9, ogol 1-0; fica o da RSSSF
- decidido fora de campo — FC Satmos Green Lovers (2015-09-18): awarded 0-2, originally 3-0; Satmos fielded ineligible player Sadiki Takunda
- decidido fora de campo — Gilport Lions Township Rollers (2016-02-14): awarded 2-0, originally 0-3
- decidido fora de campo — Nico United FC Satmos (2016-03-19): awarded 2-0, originally 2-4
- decidido fora de campo — Township Rollers Miscellaneous (2016-04-02): awarded 0-2, originally 5-0
- decidido fora de campo — Mochudi Centre Chiefs Township Rollers (2016-04-09): awarded 2-0, originally 1-1

### 2016/17

- ogol: 238 jogos casados (edição 103884 do ogol, 240 jogos)
- abandonado/suspenso, sem valer — Gilport Lions Jwaneng Galaxy (2017-02-05): abandoned in 10' due to waterlogged pitch

### 2017/18

- ogol: 237 jogos casados (edição 122245 do ogol, 240 jogos)
- abandonado/suspenso, sem valer — Union Flamengo Santos BDF XI (2017-11-17): abandoned at 0-0 in 19' due to floodlight failure
- abandonado/suspenso, sem valer — Jwaneng Galaxy Gilport Lions (2017-12-02): abandoned at 2-0 as Lions had only 6 players left on the pitch having started the match with 8
- abandonado/suspenso, sem valer — Gaborone United Police XI (2018-05-12): abandoned when Gaborone United, who started the match with 8 players, were reduced to 6 due to injuries

### 2018/19

- ogol: 207 jogos casados (edição 134124 do ogol, 240 jogos)
- data diferente no ogol — Black Forest x Township Rollers: RSSSF 2018-08-22, ogol 2018-09-01; fica a da RSSSF
- data diferente no ogol — Mochudi Centre Chiefs x Gaborone United: RSSSF 2018-09-15, ogol 2018-09-22; fica a da RSSSF
- data diferente no ogol — Miscellaneous x Jwaneng Galaxy: RSSSF 2018-09-15, ogol 2018-09-22; fica a da RSSSF
- data diferente no ogol — Prisons XI x Police XI: RSSSF 2018-09-15, ogol 2018-09-22; fica a da RSSSF
- data diferente no ogol — Extension Gunners x Orapa United: RSSSF 2018-09-15, ogol 2018-09-22; fica a da RSSSF
- data diferente no ogol — Sankoyo Bush Bucks x Security Systems: RSSSF 2018-09-15, ogol 2018-09-22; fica a da RSSSF
- data diferente no ogol — Molepolole City Stars x Township Rollers: RSSSF 2018-09-15, ogol 2018-09-22; fica a da RSSSF
- data diferente no ogol — Black Forest x Notwane FC: RSSSF 2018-09-16, ogol 2018-09-22; fica a da RSSSF
- data diferente no ogol — BDF XI x MR Highlanders: RSSSF 2018-09-16, ogol 2018-09-22; fica a da RSSSF
- data diferente no ogol — Notwane FC x Molepolole City Stars: RSSSF 2018-09-22, ogol 2018-09-29; fica a da RSSSF
- data diferente no ogol — Gaborone United x MR Highlanders: RSSSF 2018-09-22, ogol 2018-09-29; fica a da RSSSF
- data diferente no ogol — Extension Gunners x Prisons XI: RSSSF 2018-09-22, ogol 2018-09-29; fica a da RSSSF
- data diferente no ogol — Orapa United x Mochudi Centre Chiefs: RSSSF 2018-09-22, ogol 2018-09-29; fica a da RSSSF
- data diferente no ogol — Jwaneng Galaxy x Black Forest: RSSSF 2018-09-22, ogol 2018-09-29; fica a da RSSSF
- data diferente no ogol — Miscellaneous x BDF XI: RSSSF 2018-09-22, ogol 2018-09-29; fica a da RSSSF
- data diferente no ogol — Township Rollers x Sankoyo Bush Bucks: RSSSF 2018-09-22, ogol 2018-09-29; fica a da RSSSF
- data diferente no ogol — Security Systems x Police XI: RSSSF 2018-09-23, ogol 2018-09-29; fica a da RSSSF
- data diferente no ogol — Sankoyo Bush Bucks x Gaborone United: RSSSF 2018-09-26, ogol 2018-10-06; fica a da RSSSF
- data diferente no ogol — Molepolole City Stars x Miscellaneous: RSSSF 2018-09-26, ogol 2018-10-06; fica a da RSSSF
- data diferente no ogol — Security Systems x Extension Gunners: RSSSF 2018-09-26, ogol 2018-10-06; fica a da RSSSF
- data diferente no ogol — Black Forest x BDF XI: RSSSF 2018-09-26, ogol 2018-10-06; fica a da RSSSF
- data diferente no ogol — MR Highlanders x Orapa United: RSSSF 2018-09-26, ogol 2018-10-06; fica a da RSSSF
- data diferente no ogol — Police XI x Township Rollers: RSSSF 2018-09-27, ogol 2018-10-06; fica a da RSSSF
- data diferente no ogol — Extension Gunners x Township Rollers: RSSSF 2018-10-06, ogol 2018-10-13; fica a da RSSSF
- data diferente no ogol — Prisons XI x MR Highlanders: RSSSF 2018-10-06, ogol 2018-10-13; fica a da RSSSF
- data diferente no ogol — Black Forest x Sankoyo Bush Bucks: RSSSF 2018-10-06, ogol 2018-10-13; fica a da RSSSF
- data diferente no ogol — Orapa United x Gaborone United: RSSSF 2018-10-06, ogol 2018-10-13; fica a da RSSSF
- data diferente no ogol — Jwaneng Galaxy x Molepolole City Stars: RSSSF 2018-10-06, ogol 2018-10-13; fica a da RSSSF
- data diferente no ogol — Mochudi Centre Chiefs x Security Systems: RSSSF 2018-10-07, ogol 2018-10-13; fica a da RSSSF
- data diferente no ogol — Miscellaneous x Police XI: RSSSF 2018-10-07, ogol 2018-10-13; fica a da RSSSF
- data diferente no ogol — BDF XI x Notwane FC: RSSSF 2018-10-07, ogol 2018-10-13; fica a da RSSSF
- data diferente no ogol — Jwaneng Galaxy x Mochudi Centre Chiefs: RSSSF 2018-11-28, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — BDF XI x Extension Gunners: RSSSF 2018-11-28, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — MR Highlanders x Notwane FC: RSSSF 2018-11-28, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Molepolole City Stars x Security Systems: RSSSF 2018-11-29, ogol 2018-11-24; fica a da RSSSF
- data diferente no ogol — Sankoyo Bush Bucks x Mochudi Centre Chiefs: RSSSF 2018-12-11, ogol 2018-12-15; fica a da RSSSF
- data diferente no ogol — Molepolole City Stars x MR Highlanders: RSSSF 2018-12-11, ogol 2018-12-15; fica a da RSSSF
- data diferente no ogol — Extension Gunners x Notwane FC: RSSSF 2018-12-15, ogol 2018-12-22; fica a da RSSSF
- data diferente no ogol — BDF XI x Gaborone United: RSSSF 2018-12-16, ogol 2018-12-22; fica a da RSSSF
- data diferente no ogol — Security Systems x Black Forest: RSSSF 2018-12-16, ogol 2018-12-22; fica a da RSSSF
- data diferente no ogol — MR Highlanders x Sankoyo Bush Bucks: RSSSF 2018-12-16, ogol 2018-12-22; fica a da RSSSF
- data diferente no ogol — Prisons XI x Molepolole City Stars: RSSSF 2018-12-16, ogol 2018-12-22; fica a da RSSSF
- data diferente no ogol — Extension Gunners x Gaborone United: RSSSF 2019-01-30, ogol 2019-01-26; fica a da RSSSF
- data diferente no ogol — Mochudi Centre Chiefs x Notwane FC: RSSSF 2019-01-30, ogol 2019-01-26; fica a da RSSSF
- data diferente no ogol — Orapa United x MR Highlanders: RSSSF 2019-01-30, ogol 2019-01-26; fica a da RSSSF
- data diferente no ogol — Jwaneng Galaxy x Prisons XI: RSSSF 2019-01-30, ogol 2019-01-26; fica a da RSSSF
- data diferente no ogol — Township Rollers x Security Systems: RSSSF 2019-01-31, ogol 2019-01-26; fica a da RSSSF
- data diferente no ogol — Prisons XI x Gaborone United: RSSSF 2019-02-13, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Notwane FC x BDF XI: RSSSF 2019-02-13, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Black Forest x Mochudi Centre Chiefs: RSSSF 2019-02-15, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Molepolole City Stars x Sankoyo Bush Bucks: RSSSF 2019-02-16, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Jwaneng Galaxy x Police XI: RSSSF 2019-02-16, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Orapa United x Township Rollers: RSSSF 2019-02-16, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Miscellaneous x Extension Gunners: RSSSF 2019-02-16, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Security Systems x MR Highlanders: RSSSF 2019-02-17, ogol 2019-02-09; fica a da RSSSF
- data diferente no ogol — Jwaneng Galaxy x BDF XI: RSSSF 2019-03-13, ogol 2019-03-09; fica a da RSSSF
- data diferente no ogol — Mochudi Centre Chiefs x MR Highlanders: RSSSF 2019-03-13, ogol 2019-03-09; fica a da RSSSF
- data diferente no ogol — Notwane FC x Gaborone United: RSSSF 2019-03-14, ogol 2019-03-09; fica a da RSSSF
- data diferente no ogol — Police XI x Mochudi Centre Chiefs: RSSSF 2019-04-09, ogol 2019-04-13; fica a da RSSSF
- data diferente no ogol — Orapa United x Molepolole City Stars: RSSSF 2019-04-09, ogol 2019-04-13; fica a da RSSSF
- data diferente no ogol — Jwaneng Galaxy x Miscellaneous: RSSSF 2019-04-09, ogol 2019-04-13; fica a da RSSSF
- data diferente no ogol — Security Systems x Sankoyo Bush Bucks: RSSSF 2019-04-09, ogol 2019-04-13; fica a da RSSSF
- data diferente no ogol — Black Forest x Gaborone United: RSSSF 2019-04-24, ogol 2019-04-20; fica a da RSSSF
- data diferente no ogol — Security Systems x Molepolole City Stars: RSSSF 2019-04-24, ogol 2019-04-20; fica a da RSSSF
- data diferente no ogol — Mochudi Centre Chiefs x Jwaneng Galaxy: RSSSF 2019-04-25, ogol 2019-04-20; fica a da RSSSF
- data diferente no ogol — Molepolole City Stars x Police XI: RSSSF 2019-05-01, ogol 2019-04-27; fica a da RSSSF
- data diferente no ogol — Township Rollers x Mochudi Centre Chiefs: RSSSF 2019-05-01, ogol 2019-04-27; fica a da RSSSF
- data diferente no ogol — Miscellaneous x Prisons XI: RSSSF 2019-05-01, ogol 2019-04-27; fica a da RSSSF
- data diferente no ogol — Jwaneng Galaxy x Orapa United: RSSSF 2019-05-01, ogol 2019-04-27; fica a da RSSSF
- data diferente no ogol — BDF XI x Gaborone United: RSSSF 2019-05-01, ogol 2019-04-27; fica a da RSSSF
- data diferente no ogol — Black Forest x Security Systems: RSSSF 2019-05-01, ogol 2019-04-27; fica a da RSSSF
- decidido fora de campo — Miscellaneous Mochudi Centre Chiefs (2018-10-26): awarded 3-0, Centre Chiefs dns

### 2019/20

- abandonado em 14 de junho de 2020 (covid-19); a tabela do abandono vale como final (Jwaneng Galaxy campeão)
- ogol: 140 jogos casados (edição 150099 do ogol, 168 jogos)
- placar diferente no ogol — Police XI x Extension Gunners (2019-09-22): RSSSF 2-1, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Morupule Wanderers x Miscellaneous (2020-01-11): RSSSF 3-0, ogol 4-0; fica o da RSSSF

### 2021/22

- ogol: 240 jogos casados (edição 166055 do ogol, 240 jogos)

### 2022/23

- ogol: 239 jogos casados (edição 179342 do ogol, 240 jogos)
- abandonado/suspenso, sem valer — Security Systems Sua Flamingoes (2023-05-19): abandoned at 1-0 in 63' due to floodlight failure

### 2023/24

- as rodadas 13 e 14 foram boicotadas pela maioria dos clubes: 12 jogos com derrota por 0-0 para os dois ("awarded 0-0 loss to both"), que a tabela conta
- ogol: 239 jogos casados (edição 179344 do ogol, 240 jogos)
- placar diferente no ogol — Morupule Wanderers x Sua Flamingoes (2024-01-27): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — BDF XI x Gaborone United (2024-01-28): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Security Systems x Holy Ghost FC (2024-04-06): RSSSF 3-1, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Security Systems x Holy Ghost FC: RSSSF 2024-04-06, ogol 2024-03-31; fica a da RSSSF
- placar diferente no ogol — Matebele FC x Eleven Angels (2024-04-03): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Eleven Angels x Gaborone United (2024-04-06): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Nico United x Sua Flamingoes (2024-04-27): RSSSF 3-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Morupule Wanderers x Holy Ghost FC (2024-04-27): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Police XI x Jwaneng Galaxy (2024-04-28): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Eleven Angels x VTM FC (2024-04-28): RSSSF 1-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Jwaneng Galaxy x Eleven Angels (2024-05-08): RSSSF 1-1, ogol 2-1; fica o da RSSSF
- placar diferente no ogol — Holy Ghost FC x Police XI (2024-05-08): RSSSF 1-0, ogol 1-1; fica o da RSSSF
- data diferente no ogol — Security Systems x Sua Flamingoes: RSSSF 2024-05-19, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — Masitaoka FC x Nico United: RSSSF 2024-05-18, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — Morupule Wanderers x TAFIC: RSSSF 2024-05-18, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — Police XI x BDF XI: RSSSF 2024-05-18, ogol 2024-05-11; fica a da RSSSF
- placar diferente no ogol — Eleven Angels x Holy Ghost FC (2024-05-18): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Eleven Angels x Holy Ghost FC: RSSSF 2024-05-18, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — Township Rollers x Jwaneng Galaxy: RSSSF 2024-05-19, ogol 2024-05-11; fica a da RSSSF
- data diferente no ogol — Matebele FC x VTM FC: RSSSF 2024-05-19, ogol 2024-05-12; fica a da RSSSF
- data diferente no ogol — Gaborone United x Orapa United: RSSSF 2024-05-18, ogol 2024-05-12; fica a da RSSSF
- data diferente no ogol — Police XI x Nico United: RSSSF 2024-05-21, ogol 2024-05-25; fica a da RSSSF
- data diferente no ogol — Jwaneng Galaxy x Orapa United: RSSSF 2024-05-25, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — Holy Ghost FC x Gaborone United: RSSSF 2024-05-25, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — BDF XI x Matebele FC: RSSSF 2024-05-24, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — TAFIC x Township Rollers: RSSSF 2024-05-25, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — Nico United x Eleven Angels: RSSSF 2024-05-25, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — VTM FC x Sua Flamingoes: RSSSF 2024-05-25, ogol 2024-06-01; fica a da RSSSF
- placar diferente no ogol — Security Systems x Police XI (2024-05-24): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Security Systems x Police XI: RSSSF 2024-05-24, ogol 2024-06-01; fica a da RSSSF
- data diferente no ogol — Masitaoka FC x Morupule Wanderers: RSSSF 2024-05-25, ogol 2024-06-01; fica a da RSSSF
- abandonado/suspenso, sem valer — Holy Ghost FC Matebele FC (2023-12-10): abandoned at 0-0 in 8' due to heavy rain
- decidido fora de campo — Police XI Security Systems (2024-01-12): awarded 0-2
- decidido fora de campo — Gaborone United Holy Ghost FC (2024-01-12): awarded 2-0
- decidido fora de campo — Sua Flamingoes VTM FC (2024-01-13): awarded 0-2
- decidido fora de campo — Orapa United Jwaneng Galaxy (2024-01-13): awarded 0-0 loss against both
- decidido fora de campo — Township Rollers TAFIC (2024-01-13): awarded 0-0 loss against both
- decidido fora de campo — Matebele FC BDF XI (2024-01-13): awarded 0-0 loss against both
- decidido fora de campo — Morupule Wanderers Masitaoka FC (2024-01-13): awarded 0-0 loss against both
- decidido fora de campo — Eleven Angels Nico United (2024-01-14): awarded 0-0 loss against both
- decidido fora de campo — VTM FC Holy Ghost FC (2024-01-16): awarded 0-0 loss against both
- decidido fora de campo — Sua Flamingoes Jwaneng Galaxy (2024-01-16): awarded 0-0 loss against both
- decidido fora de campo — Orapa United BDF XI (2024-01-16): awarded 0-0 loss against both
- decidido fora de campo — Gaborone United TAFIC (2024-01-16): awarded 2-0
- decidido fora de campo — Police XI Morupule Wanderers (2024-01-17): awarded 0-0 loss against both
- decidido fora de campo — Township Rollers Security Systems (2024-01-17): awarded 0-0 loss against both
- decidido fora de campo — Eleven Angels Masitaoka FC (2024-01-17): awarded 0-0 loss against both
- decidido fora de campo — Matebele FC Nico United (2024-01-17): awarded 0-0 loss against both
- abandonado/suspenso, sem valer — Gaborone United Nico United (2024-02-16): abandoned at 1-0 in 52' due to insufficient light

### 2024/25

- ogol: 240 jogos casados (edição 189254 do ogol, 240 jogos)
- placar diferente no ogol — Morupule Wanderers x Mochudi Centre Chiefs (2024-10-05): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Extension Gunners x Sua Flamingoes (2024-10-05): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — TAFIC x Nico United (2024-10-05): RSSSF 3-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — VTM FC x Jwaneng Galaxy (2024-10-05): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — TAFIC x Mochudi Centre Chiefs (2024-11-30): RSSSF 1-0, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Mochudi Centre Chiefs x Nico United (2025-01-12): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Sua Flamingoes x Extension Gunners (2025-05-24): RSSSF 4-0, ogol 1-0; fica o da RSSSF
- abandonado/suspenso, sem valer — VTM FC Sua Flamingoes (2025-02-15): abandoned at 0-1 in 47' due to waterlogged pitch

### 2025/26

- ogol: 240 jogos casados (edição 202862 do ogol, 240 jogos)
- decidido fora de campo — Township Rollers Calendar Stars (2025-09-25): awarded 0-3, Rollers dns
- abandonado/suspenso, sem valer — Orapa United Santa Green (2025-11-15): abandoned at 2-0 in 83' due to heavy rain
- abandonado/suspenso, sem valer — Police XI Black Lions de Gaborone (2026-05-05): abandoned at 0-0 due to waterlogged pitch

