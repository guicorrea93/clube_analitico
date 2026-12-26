# Campeonato Seichelense (1ª divisão) — coleta de dados

Gerado por `python coleta/sey-1/importar.py`. Pacote em `data/coleta/sey-1/pacote/`.

**Edições:** 46, de 1979 a 2025/26, como a lista de campeões da RSSSF (`seychamp.html`, "Number of Titles (45 (of which 1 shared, so 46 winners); since 1979)") e as Wikipédias en, fr e pt (fundação em 1979): 45 com campeão (2002 com título dividido) e a 2020/21 sem campeão (abandonada pela Covid-19). Temporadas: ano civil de 1979 a 2018 (sem 1993, que não teve competição); duas metades de 2019/20 a 2025/26. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Decisões do Guilherme (24/12, opção A em todas):** começa em 1979 (o 1976, Juventus Rangers, que a RSSSF não conta, fica de fora); a era da regionalização (1982 a 1992, times de distrito) e a "classification league" de 1994 entram como edições normais; 2019 (temporada de transição, "no official championship") fica de fora; 2002 com o La Passe campeão e o St Michel United co-campeão; de 2020/21 a 2022/23 entram os grupos (Mahé e Inner-Island), a fase final e os playoffs de baixo, com o campeão e a classificação pela fase final; Saint Louis, Sunshine e Saint Louis Suns United separados, e o Mont Fleuri de 1982/84 diferente do Foresters e do Mont Fleuri FC; os W.O. de 2019/20 (data fictícia de 30/06) entram como resultado decidido fora de campo, sem data.

**Fora do pacote:** 1941 a 1978 (campeão desconhecido, menos o 1976, que fica de fora por decisão), 1993 (sem competição), 2019, 2026/27 (em andamento), o play-off de acesso entre o penúltimo da 1ª divisão e o vice da 2ª ("Promotion/Relegation Playoff"), as copas (Seychelles Cup, Airtel Cup, President's Cup e as outras), o "Premier League Tournament" de 2025/26 e as divisões de baixo.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1988 a 1995 só tabelas, de 1997 a 2003 parte dos jogos, a temporada inteira de 2000 e de 2002 em diante, menos 2003 e 2016); ogol (Liga Seicheles: os jogos de 2010 a 2013, 2017, 2018, 2019/20 e das fases finais de 2021/22 e 2022/23, para conferir data e placar); Wikipédia (a lista de campeões em francês, 2ª fonte do campeão, conferida também com a inglesa e a portuguesa; as tabelas dos artigos de temporada em francês, 3ª fonte; a lista de artilheiros em inglês).

**Clubes:** o nome da lista da RSSSF ou o mais usado pelas tabelas recentes; os que mudaram de nome são um só, pelas notas das páginas; nome genérico ou repetido leva a cidade (ou o país). Regras em `coleta/sey-1/clubes_sey.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1994). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols). De 2020/21 a 2022/23, abaixo da fase final, os clubes vêm pela posição no playoff de baixo (ou no grupo) e pelos pontos, como nas outras ligas com grupos.

**Campeões (RSSSF x Wikipédia):**
- lista francesa: 45 batem; nenhuma diverge
- lista inglesa: 44 batem; nenhuma diverge; faltam: 2025/26
- lista portuguesa: 35 batem; nenhuma diverge; faltam: 2015, 2016, 2017, 2018, 2019/20, 2021/22, 2022/23, 2023/24, 2024/25, 2025/26

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1979 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só o campeão) |
| 1980 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só o campeão) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mont Fleuri | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mont Fleuri | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só o campeão) |
| 1988 | 10 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só a classificação incompleta) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só o campeão) |
| 1990 | 9 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só a classificação incompleta) |
| 1991 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só o campeão) |
| 1992 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só o campeão) |
| 1994 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Saint Louis FC | sem jogos (só a tabela final) |
| 1995 | 12 | 0 (0) | 0 | 0 | 0 / 0 | Sunshine SC | sem jogos (só a classificação incompleta) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Saint Michel United | sem jogos (só o campeão) |
| 1997 | 10 | 3 (3) | 4 | 0 | 0 / 0 | Saint Michel United | jogos incompletos (só os resultados que a página traz) |
| 1998 | 9 | 18 (18) | 75 | 0 | 0 / 0 | Red Star de Anse-aux-Pins | jogos incompletos (só os resultados que a página traz) |
| 1999 | 8 | 84 (84) | 292 | 0 | 0 / 0 | Saint Michel United | jogos incompletos (só os resultados que a página traz) |
| 2000 | 9 | 113 (113) | 336 | 0 | 0 / 1 | Saint Michel United | pontos corridos |
| 2001 | 8 | 77 (77) | 221 | 0 | 0 / 0 | Red Star de Anse-aux-Pins | jogos incompletos (só os resultados que a página traz) |
| 2002 | 9 | 145 (145) | 405 | 0 | 1 / 0 | La Passe FC | pontos corridos |
| 2003 | 10 | 90 (90) | 244 | 0 | 0 / 0 | Saint Michel United | jogos incompletos (só os resultados que a página traz) |
| 2004 | 10 | 90 (90) | 305 | 0 | 1 / 0 | La Passe FC | pontos corridos |
| 2005 | 10 | 90 (90) | 247 | 0 | 1 / 0 | La Passe FC | pontos corridos |
| 2006 | 10 | 90 (90) | 254 | 0 | 1 / 0 | Anse Réunion FC | pontos corridos |
| 2007 | 9 | 72 (72) | 210 | 0 | 1 / 0 | Saint Michel United | pontos corridos |
| 2008 | 8 | 84 (84) | 311 | 260 | 1 / 0 | Saint Michel United | pontos corridos |
| 2009 | 8 | 80 (80) | 258 | 236 | 3 / 0 | La Passe FC | pontos corridos + grupos do título e do rebaixamento |
| 2010 | 8 | 84 (84) | 260 | 82 | 1 / 0 | Saint Michel United | pontos corridos |
| 2011 | 10 | 91 (91) | 313 | 0 | 1 / 0 | Saint Michel United | pontos corridos |
| 2012 | 10 | 90 (90) | 321 | 0 | 1 / 0 | Saint Michel United | pontos corridos |
| 2013 | 10 | 91 (91) | 305 | 0 | 1 / 0 | Côte d'Or FC | pontos corridos |
| 2014 | 10 | 91 (91) | 296 | 0 | 1 / 0 | Saint Michel United | pontos corridos |
| 2015 | 10 | 84 (84) | 231 | 0 | 1 / 0 | Saint Michel United | pontos corridos |
| 2016 | 12 | 114 (114) | 336 | 0 | 0 / 0 | Côte d'Or FC | jogos incompletos (só os resultados que a página traz) |
| 2017 | 12 | 132 (132) | 436 | 2 | 1 / 0 | Saint Louis Suns United | pontos corridos |
| 2018 | 12 | 133 (133) | 449 | 0 | 1 / 0 | Côte d'Or FC | pontos corridos |
| 2019/20 | 12 | 133 (133) | 492 | 0 | 1 / 0 | Foresters | pontos corridos |
| 2020/21 | 12 | 20 (20) | 55 | 0 | 2 / 0 | — | temporada não terminada |
| 2021/22 | 14 | 132 (132) | 429 | 0 | 5 / 0 | La Passe FC | 2 grupos + grupos do título e do rebaixamento |
| 2022/23 | 18 | 202 (202) | 734 | 0 | 6 / 0 | Foresters | 3 grupos + grupos do título e do rebaixamento |
| 2023/24 | 10 | 94 (94) | 287 | 0 | 1 / 0 | Saint Louis Suns United | pontos corridos |
| 2024/25 | 10 | 90 (90) | 285 | 0 | 1 / 0 | Côte d'Or FC | pontos corridos |
| 2025/26 | 10 | 91 (91) | 286 | 0 | 1 / 0 | Foresters | pontos corridos |

## Conferência e correções, edição a edição

### 1979

- a RSSSF só traz o campeão (não há página da temporada)

### 1980

- a RSSSF só traz o campeão (não há página da temporada)

### 1981

- a RSSSF só traz o campeão (não há página da temporada)

### 1982

- Campeão Mont Fleuri (time de distrito, "Mont Fleuri (Victoria)" na lista da RSSSF): separado do Foresters (Mont Fleuri) e do Mont Fleuri FC de 2022/23, como a lista da RSSSF conta os títulos (a Wikipédia en liga o Mont Fleuri ao Foresters; decisão do Guilherme, 24/12).
- era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)

### 1983

- era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)

### 1984

- Campeão Mont Fleuri (time de distrito): separado do Foresters, como em 1982.
- era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)

### 1985

- era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)

### 1986

- era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)

### 1987

- era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)

### 1988

- era da regionalização ("time of regionalisation"): times de distrito; a tabela final da RSSSF só traz jogos, gols e pontos, e a página avisa que ela não fecha ("2 points less than fits; total goal difference -3")

### 1989

- era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)

### 1990

- era da regionalização ("time of regionalisation"): times de distrito; a tabela final da RSSSF tem 10 times, mas o 10º vem sem nome ("[unknown]", 18 jogos, saldo -38, 4 pontos) e fica de fora

### 1991

- era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)

### 1992

- era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)

### 1994

- Classificação: a tabela parcial da página (os 12 primeiros dos 21); o St. Louis e o Red Star empatam com 36 pontos, e a página põe o St. Louis em 1º (é o campeão da lista).
- "classification league" de 21 times, depois da volta dos clubes; a página só traz a parte de cima da tabela (12 times; os outros 9, "with far worse records", caíram: Mont Buxton, Mont Fleuri, Anse Royale, Grande Anse, Western Tigers, Foresters, Anse-aux-Pins, Bel Ombre e La Passe); a página não sabe por que o Beau Vallon tem 31 pontos ("[33?]") nem por que o Plaisance está em 9º, e não em 7º

### 1995

- a RSSSF só traz a tabela final ("Reported Final Table"), que não fecha ("total GD -15"; o Falcons com a nota "[5 9 7 24?]"); a linha do St. Louis também não fecha (14 vitórias, 2 empates e 7 derrotas em 22 jogos) e fica só com os jogos, os gols e os pontos

### 1996

- a página da RSSSF só traz o campeão (Saint Michel United) e o play-off de acesso (Bel Air x Ascot, fora da coleta)

### 1997

- jogos incompletos (só os resultados que a página traz)
- a página só traz a tabela final e três resultados (dois deles só com o vencedor); a linha do Western Tigers não fecha (5 vitórias, 3 empates e 8 derrotas em 18 jogos; a página: "2 more losses than wins"), e a classificação é a da página, com os jogos e os pontos dele
- W.O./pontos para o mandante — La Passe FC Falcons (Seicheles) (s/d): bt
- W.O./pontos para o mandante — La Passe FC Red Star de Anse-aux-Pins (s/d): bt

### 1998

- jogos incompletos (só os resultados que a página traz)
- a página só traz a tabela final e 18 resultados
- decidido fora de campo — Red Star de Anse-aux-Pins Saint Michel United (1998-06-23): abandoned at 1-1 in 55', awarded 2-0

### 1999

- A tabela do meio da temporada ("Table:", só com os pontos) fica de fora; o "Ascot - St. Michel" de 3/9 vem sem resultado e o "St Louis 2-0 [?]" de 24/10, sem o adversário: os dois ficam de fora.
- jogos incompletos (só os resultados que a página traz)
- a página traz a tabela final e 84 dos 112 resultados
- abandonado/suspenso, sem valer — Saint Louis FC La Passe FC (1999-09-17): abd at 0-0 in 82' Replay Sep 21; data entre 17/09/1999 e 19/09/1999 (a página dá só o intervalo)

### 2000

- Divergência que fica (sem terceira fonte: a tabela da Wikipédia fr é a da RSSSF): o Saint Louis e o Ascot têm, cada um, um gol a mais de pró e um a mais de contra na tabela do que nos jogos; qualquer um dos quatro jogos entre os dois fecharia a conta com um gol a mais para cada lado. Nenhum placar foi mudado.
- tabela publicada x jogos — sey00:14: Saint Louis FC tabela [28, 8, 12, 8, 46, 40] jogos [28, 8, 12, 8, 45, 39] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- tabela publicada x jogos — sey00:14: Ascot United tabela [28, 5, 6, 17, 31, 59] jogos [28, 5, 6, 17, 30, 58] — a tabela da Wikipédia confirma a da RSSSF: algum placar do clube está diferente na fonte dos jogos
- provável jogo da diferença: Saint Louis FC 6-1 Ascot United (2000-04-16, sey00:68); com 7-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Ascot United 2-2 Saint Louis FC (2000-06-02, sey00:117); com 3-3 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Saint Louis FC 1-0 Ascot United (2000-07-22, sey00:174); com 2-1 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar
- provável jogo da diferença: Ascot United 1-1 Saint Louis FC (2000-09-03, sey00:232); com 2-2 as linhas dos dois clubes fechariam com a tabela. Não corrigido: só a tabela indica o placar

### 2001

- jogos incompletos (só os resultados que a página traz)
- a página traz a tabela final e 77 dos 112 resultados
- decidido fora de campo — Anse Réunion FC Ascot United (2001-11-03): awarded 2-0; Ascot dns

### 2002

- O Anse Réunion x St Michel do returno foi jogado (4-1), anulado e mandado repetir; a repetição (17/12) não foi jogada, e a federação deu o título aos dois líderes: os dois jogos entram como não jogados, e a tabela (St Michel e Anse Réunion com 31 jogos) fecha assim.
- título dividido: a federação declarou campeões o La Passe e o St Michel United ("[shared]"), depois que o Anse Réunion x St Michel não foi jogado; o La Passe, 1º na tabela, fica como campeão e o St Michel como co-campeão
- não jogado — Anse Réunion FC Saint Michel United (2002-08-24): annulled; originally 4-1 but replayed
- não jogado — Anse Réunion FC Saint Michel United (2002-12-17): after the match had been rescheduled various times, the federation thought it better not to play it at all and declare two champions
- decidido fora de campo — Saint Louis FC Saint Michel United (2002-10-30): abandoned at 1-0 in 55'; St. Louis walked off; awarded 0-2 to St Michel

### 2003

- jogos incompletos (só os resultados que a página traz)
- a página traz a tabela final e 90 resultados, alguns sem os gols
- W.O./pontos para o mandante — Saint Michel United Ascot United (s/d): bt; inferred
- W.O./pontos para o mandante — Saint Michel United Light Stars (s/d): bt; inferred
- W.O./pontos para o visitante — Ascot United La Passe FC (s/d): lt; inferred
- W.O./pontos para o mandante — La Passe FC Northern Dynamo (s/d): bt; inferred
- W.O./pontos para o visitante — Ascot United Red Star de Anse-aux-Pins (s/d): lt; inferred
- W.O./pontos para o visitante — Sunshine SC Plaisance FC (s/d): lt; inferred
- W.O./pontos para o visitante — Plaisance FC Saint Louis FC (s/d): lt; inferred
- W.O./pontos para o mandante — Light Stars Northern Dynamo (s/d): bt; inferred
- W.O./pontos para o visitante — Ascot United Light Stars (s/d): lt; inferred
- W.O./pontos para o mandante — Light Stars Plaisance FC (s/d): bt; inferred
- decidido fora de campo — Anse Réunion FC Ascot United (2003-08-03): Ascot dns; awarded 2-0?
- decidido fora de campo — Anse Réunion FC Sunshine SC (2003-11-02): Sunshine dns; awarded 2-0

### 2004

- decidido fora de campo — Northern Dynamo Light Stars (2004-07-23): awarded 2-0, originally 1-1; ineligible player
- abandonado/suspenso, sem valer — Sunshine SC Plaisance FC (2004-09-09): abandoned at 4-0 in 40' due to rain

### 2005

- decidido fora de campo — Red Star de Anse-aux-Pins Baie Sainte Anne 96ers (2005-10-27): awarded 2-0, Ste Anne dns

### 2006

- sem ocorrências

### 2007

- decidido fora de campo — Anse Réunion FC Red Star de Anse-aux-Pins (2007-11-03): awarded 2-0, Red Star dns

### 2008

- A página dá a tabela com os gols contados pelos jogos e, entre colchetes, os números "reported" ([77-14] do St Michel, [34-33] do Anse Réunion, [28-59] do Foresters, [23-79] do Plaisance): a classificação é a tabela da página, que fecha com os jogos.
- corrigido — Saint Michel United x Foresters (2008-04-30): a nota diz "later awarded 2-0?" (com interrogação), mas a tabela da página fecha com o 2-1 de campo; só os números "reported" da página ([77-14], [28-59]) fecham com o 2-0

### 2009

- Depois de 14 rodadas, os 4 primeiros jogam o "Championship Playoff" e os 4 últimos o "Relegation Playoff" (turno e returno), com os pontos da fase regular divididos por dois; a classificação é a dos dois playoffs, com esses pontos (o ajuste de pontos das linhas é a metade levada da fase regular). O St Michel protestou contra a divisão dos pontos ("claiming regulations state a win should count for 3"), sem efeito na página.
- decidido fora de campo — Foresters Light Stars (2009-10-08): awarded 0-2, Foresters dns

### 2010

- Ninguém caiu ("as top level was later extended to 10 clubs for 2011, no club was relegated"): o Saint Roch United, último, fica sem a situação de rebaixado.
- ogol: 84 jogos casados (edição 36620 do ogol, 84 jogos)
- placar diferente no ogol — Saint Roch United x La Passe FC (2010-04-16): RSSSF 2-3, ogol 1-3; fica o da RSSSF
- data diferente no ogol — Saint Francis de Baie Lazare x La Passe FC: RSSSF 2010-04-30, ogol 2010-02-20; fica a da RSSSF
- data diferente no ogol — Northern Dynamo x Anse Réunion FC: RSSSF 2010-07-23, ogol 2010-05-23; fica a da RSSSF
- data diferente no ogol — Light Stars x Saint Louis Suns United: RSSSF 2010-07-24, ogol 2010-05-24; fica a da RSSSF
- data diferente no ogol — Saint Michel United x Saint Roch United: RSSSF 2010-07-24, ogol 2010-05-24; fica a da RSSSF
- data diferente no ogol — La Passe FC x Saint Francis de Baie Lazare: RSSSF 2010-07-24, ogol 2010-05-24; fica a da RSSSF

### 2011

- ogol: 90 jogos casados (edição 40166 do ogol, 90 jogos)
- placar diferente no ogol — Anse Réunion FC x Saint Francis de Baie Lazare (2011-09-10): RSSSF 3-1, ogol 3-0; fica o da RSSSF
- placar diferente no ogol — The Lions de Cascade x Northern Dynamo (2011-11-08): RSSSF 1-2, ogol 2-1; fica o da RSSSF
- data diferente no ogol — Saint Michel United x Saint Roch United: RSSSF 2011-09-10, ogol 2011-05-07; fica a da RSSSF
- decidido fora de campo — La Passe FC Saint Roch United (2011-10-29): awarded 2-0
- não jogado — The Lions de Cascade Northern Dynamo (2011-10-31): originally awarded 2-0 but replayed after protest Lions

### 2012

- O ogol não tem a 3ª rodada da RSSSF (29 a 31/03) e traz, como "R10" (7 a 9/06), cinco jogos que a RSSSF não tem e que repetem confrontos de outras rodadas (La Passe 7-2 Quincy, Saint Michel 3-2 Lightstars, Anse Réunion 2-1 Northern Dynamo, Côte d'Or 4-0 St. Roch, Saint Louis 2-0 St. Francis): ficam sem par; fica a RSSSF, cuja tabela fecha com os 90 jogos.
- ogol: 85 jogos casados (edição 54174 do ogol, 90 jogos)
- O ogol troca o mandante e o visitante (mesma data, até 3 dias, e o mesmo placar) em 21 jogo(s): La Passe FC x Saint Roch United; Light Stars x Anse Réunion FC; Light Stars x Saint Roch United; Northern Dynamo x Côte d'Or FC; Northern Dynamo x Saint Francis de Baie Lazare; Northern Dynamo x Saint Louis Suns United; Northern Dynamo x Saint Michel United; Quincy FC x Anse Réunion FC; Quincy FC x Côte d'Or FC; Quincy FC x Light Stars; Quincy FC x Northern Dynamo; Quincy FC x Saint Francis de Baie Lazare; Saint Francis de Baie Lazare x Light Stars; Saint Francis de Baie Lazare x Quincy FC; Saint Francis de Baie Lazare x Saint Michel United; Saint Louis Suns United x Côte d'Or FC; Saint Louis Suns United x La Passe FC; Saint Michel United x Côte d'Or FC; Saint Roch United x Anse Réunion FC; Saint Roch United x Quincy FC; Saint Roch United x Saint Michel United; fica o mando da RSSSF.

### 2013

- O ogol repete a 13ª rodada como 14ª (os mesmos cinco jogos, uma semana depois) e não tem a 14ª rodada da RSSSF (17 a 19/10): os cinco jogos repetidos ficam sem par.
- ogol: 85 jogos casados (edição 66209 do ogol, 90 jogos)
- O ogol troca o mandante e o visitante (mesma data, até 3 dias, e o mesmo placar) em 1 jogo(s): Saint Francis de Baie Lazare x La Passe FC; fica o mando da RSSSF.
- abandonado/suspenso, sem valer — Saint Louis Suns United The Lions de Cascade (2013-10-24): abandoned at 0-0 in 48' due to waterlogged pitch
- decidido fora de campo — Côte d'Or FC Saint Roch United (2013-11-02): awarded 2-0, Saint Roch dns

### 2014

- W.O./pontos para o mandante — Light Stars Saint Francis de Baie Lazare (s/d): bt
- abandonado/suspenso, sem valer — Côte d'Or FC Light Stars (2014-11-15): abandoned due to torrential rain

### 2015

- a página traz 84 dos 90 jogos e a tabela deles (17 das 18 rodadas): "unclear whether any of the remaining matches were played"; ninguém caiu (a liga passou a 12 clubes em 2016)
- decidido fora de campo — Côte d'Or FC Northern Dynamo (2015-10-30): awarded 2-0, Northern Dynamo dns
- abandonado/suspenso, sem valer — Saint Michel United Northern Dynamo (2015-11-17): abandoned at 1-0 at half-time due to floodlight failure

### 2016

- jogos incompletos (só os resultados que a página traz)
- a tabela da página é "based on known results": faltam 7 jogos ("tba") e os 10 jogos do Plaisance no returno, dados 0-2 contra ele depois da exclusão ("indicated as byes for their opponents"), que a página não lista (sem o mando, ficam de fora); a classificação é a tabela da página
- corrigido — Plaisance FC x Saint Michel United (2016-07-14): o Plaisance não compareceu (o 2º W.O., que o excluiu: "excluded after second failure to show"); a tabela conta o jogo como 0-2
- decidido fora de campo — Saint Louis Suns United Foresters (2016-03-19): awarded 0-2; not played due to colour clash kits
- W.O./pontos para o mandante — Saint Louis Suns United Saint John Bosco (2016-03-31): bt; data incerta
- decidido fora de campo — Côte d'Or FC Plaisance FC (2016-07-09): awarded 2-0, Plaisance dns
- decidido fora de campo — Plaisance FC Saint Michel United (2016-07-14)
- decidido fora de campo — Light Stars Saint John Bosco (2016-11-25): awarded 2-0, St John Bosco dns

### 2017

- ogol: 132 jogos casados (edição 125465 do ogol, 132 jogos)
- data diferente no ogol — Saint John Bosco x Côte d'Or FC: RSSSF 2017-05-24, ogol 2017-06-01; fica a da RSSSF
- data diferente no ogol — Saint Michel United x Foresters: RSSSF 2017-11-28, ogol 2017-11-22; fica a da RSSSF
- data diferente no ogol — Saint Louis Suns United x Northern Dynamo: RSSSF 2017-05-02, ogol 2017-03-30; fica a da RSSSF
- data diferente no ogol — Côte d'Or FC x Light Stars: RSSSF 2017-05-03, ogol 2017-03-30; fica a da RSSSF
- data diferente no ogol — The Lions de Cascade x Northern Dynamo: RSSSF 2017-05-16, ogol 2017-04-06; fica a da RSSSF
- data diferente no ogol — Saint Michel United x The Lions de Cascade: RSSSF 2017-06-14, ogol 2017-05-04; fica a da RSSSF
- data diferente no ogol — La Passe FC x Red Star Defence Forces: RSSSF 2017-06-10, ogol 2017-05-25; fica a da RSSSF
- data diferente no ogol — Red Star Defence Forces x Côte d'Or FC: RSSSF 2017-11-03, ogol 2017-09-27; fica a da RSSSF

### 2018

- ogol: 132 jogos casados (edição 130832 do ogol, 132 jogos)
- data diferente no ogol — Anse Réunion FC x Au Cap: RSSSF 2018-11-24, ogol 2018-11-29; fica a da RSSSF
- data diferente no ogol — Saint Louis Suns United x La Passe FC: RSSSF 2018-11-24, ogol 2018-11-29; fica a da RSSSF
- data diferente no ogol — Saint Michel United x Anse Réunion FC: RSSSF 2018-11-28, ogol 2018-12-06; fica a da RSSSF
- data diferente no ogol — Red Star Defence Forces x Saint Louis Suns United: RSSSF 2018-12-01, ogol 2018-12-06; fica a da RSSSF
- data diferente no ogol — La Passe FC x Northern Dynamo: RSSSF 2018-12-15, ogol 2018-12-06; fica a da RSSSF
- data diferente no ogol — Foresters x Saint Michel United: RSSSF 2018-12-11, ogol 2018-12-20; fica a da RSSSF
- data diferente no ogol — Au Cap x Côte d'Or FC: RSSSF 2018-12-13, ogol 2018-12-20; fica a da RSSSF
- data diferente no ogol — Côte d'Or FC x Light Stars: RSSSF 2018-06-23, ogol 2018-04-19; fica a da RSSSF
- data diferente no ogol — La Passe FC x Foresters: RSSSF 2018-06-23, ogol 2018-04-19; fica a da RSSSF
- data diferente no ogol — Northern Dynamo x Revengers: RSSSF 2018-09-21, ogol 2018-04-19; fica a da RSSSF
- data diferente no ogol — Foresters x Revengers: RSSSF 2018-10-27, ogol 2018-10-04; fica a da RSSSF
- data diferente no ogol — La Passe FC x Saint Michel United: RSSSF 2018-10-27, ogol 2018-11-08; fica a da RSSSF
- data diferente no ogol — The Lions de Cascade x Au Cap: RSSSF 2018-11-20, ogol 2018-11-08; fica a da RSSSF
- data diferente no ogol — Red Star Defence Forces x Revengers: RSSSF 2018-11-22, ogol 2018-11-08; fica a da RSSSF
- data diferente no ogol — Côte d'Or FC x Anse Réunion FC: RSSSF 2018-12-16, ogol 2018-11-08; fica a da RSSSF
- data diferente no ogol — Saint Louis Suns United x Northern Dynamo: RSSSF 2018-12-18, ogol 2018-11-08; fica a da RSSSF
- data diferente no ogol — Light Stars x Foresters: RSSSF 2018-12-29, ogol 2018-11-08; fica a da RSSSF
- data diferente no ogol — Northern Dynamo x Saint Michel United: RSSSF 2018-09-27, ogol 2018-11-29; fica a da RSSSF
- data diferente no ogol — Red Star Defence Forces x Light Stars: RSSSF 2018-12-19, ogol 2018-11-29; fica a da RSSSF
- data diferente no ogol — The Lions de Cascade x Revengers: RSSSF 2018-12-18, ogol 2018-12-06; fica a da RSSSF
- data diferente no ogol — Au Cap x Foresters: RSSSF 2018-09-26, ogol 2018-12-13; fica a da RSSSF
- data diferente no ogol — Côte d'Or FC x Saint Michel United: RSSSF 2018-12-01, ogol 2018-12-13; fica a da RSSSF
- data diferente no ogol — La Passe FC x Red Star Defence Forces: RSSSF 2018-12-07, ogol 2018-12-20; fica a da RSSSF
- data diferente no ogol — Revengers x Saint Louis Suns United: RSSSF 2018-12-07, ogol 2018-12-20; fica a da RSSSF
- decidido fora de campo — Saint Louis Suns United Revengers (2018-06-15): awarded 2-0, Revengers dns
- não jogado — Foresters Revengers (2018-10-04): Revengers dns, unable to pay the ferry
- decidido fora de campo — Côte d'Or FC Anse Réunion FC (2018-12-16): awarded 2-0, Anse Réunion dns
- decidido fora de campo — Light Stars Foresters (2018-12-29): awarded 2-0, Foresters dns
- decidido fora de campo — The Lions de Cascade Northern Dynamo (2018-12-22): awarded 2-0, Northern Dynamo dns

### 2019/20

- O Victoria City foi excluído em dezembro ("struck off the list of SFF members and excluded from the league"), com o resto dos jogos dado 0-2 contra ele; a tabela da página o põe no fim, sem posição ("Excluded"), e ele fica em 12º. Depois da parada da Covid-19, Saint Michel, Northern Dynamo, Red Star Defence Forces e Au Cap não voltaram, e os jogos que faltavam deles foram dados 0-2 (o Saint Michel x Au Cap, derrota para os dois); a página os põe na data fictícia de 30/06, e eles ficam sem data (decisão do Guilherme).
- O ogol dá 11-2 no Northern Dynamo x Lightstars de 30/08/2019 (a RSSSF: 0-2; a tabela fecha com o 0-2).
- ogol: 132 jogos casados (edição 154179 do ogol, 132 jogos)
- placar diferente no ogol — Northern Dynamo x Light Stars (2019-08-30): RSSSF 0-2, ogol 11-2; fica o da RSSSF
- data diferente no ogol — Saint Louis Suns United x Côte d'Or FC: RSSSF 2020-07-22, ogol 2020-07-15; fica a da RSSSF
- data diferente no ogol — Au Cap x Côte d'Or FC: RSSSF 2019-10-08, ogol 2019-09-25; fica a da RSSSF
- data diferente no ogol — Victoria City x Côte d'Or FC: RSSSF 2019-12-18, ogol 2019-10-23; fica a da RSSSF
- data diferente no ogol — Anse Réunion FC x Foresters: RSSSF 2020-02-01, ogol 2019-10-23; fica a da RSSSF
- data diferente no ogol — Côte d'Or FC x Anse Réunion FC: RSSSF 2019-12-14, ogol 2019-10-30; fica a da RSSSF
- data diferente no ogol — La Passe FC x Foresters: RSSSF 2019-12-14, ogol 2019-11-27; fica a da RSSSF
- data diferente no ogol — Red Star Defence Forces x Saint Louis Suns United: RSSSF 2020-02-14, ogol 2019-11-27; fica a da RSSSF
- data diferente no ogol — Côte d'Or FC x Foresters: RSSSF 2020-02-07, ogol 2019-12-11; fica a da RSSSF
- data diferente no ogol — La Passe FC x Anse Réunion FC: RSSSF 2020-07-11, ogol 2019-12-11; fica a da RSSSF
- data diferente no ogol — Côte d'Or FC x La Passe FC: RSSSF 2020-01-31, ogol 2020-01-15; fica a da RSSSF
- data diferente no ogol — Foresters x Light Stars: RSSSF 2020-02-15, ogol 2020-01-15; fica a da RSSSF
- data diferente no ogol — Anse Réunion FC x Saint Louis Suns United: RSSSF 2020-07-18, ogol 2020-01-15; fica a da RSSSF
- data diferente no ogol — Saint Michel United x Anse Réunion FC: RSSSF 2020-02-16, ogol 2020-01-22; fica a da RSSSF
- data diferente no ogol — Au Cap x Foresters: RSSSF 2020-02-19, ogol 2020-01-22; fica a da RSSSF
- data diferente no ogol — La Passe FC x Saint Louis Suns United: RSSSF 2020-02-21, ogol 2020-01-22; fica a da RSSSF
- data diferente no ogol — Light Stars x Côte d'Or FC: RSSSF 2020-07-18, ogol 2020-01-22; fica a da RSSSF
- data diferente no ogol — Revengers x Saint Louis Suns United: RSSSF 2020-08-08, ogol 2020-02-26; fica a da RSSSF
- data diferente no ogol — Foresters x La Passe FC: RSSSF 2020-08-01, ogol 2020-07-08; fica a da RSSSF
- data diferente no ogol — Saint Louis Suns United x Light Stars: RSSSF 2020-07-31, ogol 2020-07-18; fica a da RSSSF
- abandonado/suspenso, sem valer — Anse Réunion FC Foresters (2019-10-26): abandoned in 30' due to waterlogged pitch
- decidido fora de campo — Victoria City Côte d'Or FC (2019-12-18): awarded 0-2, Victoria City forfeited
- decidido fora de campo — Red Star Defence Forces Saint Louis Suns United (2020-02-14): awarded 0-2; originally 3-2, Red Star included suspended player
- decidido fora de campo — Victoria City Saint Michel United (2020-01-18): awarded 0-2
- decidido fora de campo — Revengers Red Star Defence Forces (s/d): awarded 2-0
- decidido fora de campo — Revengers Victoria City (2020-01-25): awarded 2-0
- decidido fora de campo — Victoria City Foresters (2020-02-29): awarded 0-2
- decidido fora de campo — Anse Réunion FC Northern Dynamo (s/d): awarded 2-0
- decidido fora de campo — Côte d'Or FC Victoria City (2020-03-05): awarded 2-0
- decidido fora de campo — Victoria City Light Stars (2020-03-13): awarded 0-2
- decidido fora de campo — Au Cap Victoria City (s/d): awarded 2-0
- decidido fora de campo — Foresters Saint Michel United (s/d): awarded 2-0
- decidido fora de campo — Revengers Northern Dynamo (s/d): awarded 2-0
- decidido fora de campo — La Passe FC Red Star Defence Forces (s/d): awarded 2-0
- decidido fora de campo — Red Star Defence Forces Victoria City (s/d): awarded 2-0
- decidido fora de campo — Anse Réunion FC Au Cap (s/d): awarded 2-0
- decidido fora de campo — Northern Dynamo La Passe FC (s/d): awarded 0-2
- decidido fora de campo — Côte d'Or FC Saint Michel United (s/d): awarded 2-0
- decidido fora de campo — Au Cap Saint Louis Suns United (s/d): awarded 0-2
- decidido fora de campo — Light Stars Saint Michel United (s/d): awarded 2-0
- decidido fora de campo — La Passe FC Victoria City (s/d): awarded 2-0
- decidido fora de campo — Northern Dynamo Foresters (s/d): awarded 0-2
- decidido fora de campo — Red Star Defence Forces Anse Réunion FC (s/d): awarded 0-2
- decidido fora de campo — Côte d'Or FC Northern Dynamo (s/d): awarded 2-0
- decidido fora de campo — Anse Réunion FC Victoria City (s/d): awarded 2-0
- decidido fora de campo — Saint Michel United Au Cap (s/d): awarded 0-0 loss against both
- decidido fora de campo — Saint Louis Suns United Red Star Defence Forces (s/d): awarded 2-0
- decidido fora de campo — Foresters Red Star Defence Forces (s/d): awarded 2-0
- decidido fora de campo — Victoria City Northern Dynamo (s/d): awarded 0-2
- decidido fora de campo — Saint Louis Suns United Saint Michel United (s/d): awarded 2-0
- decidido fora de campo — Côte d'Or FC Au Cap (s/d): awarded 2-0

### 2020/21

- Abandonada com 4 rodadas (o Championship Playoff e o Relegation Playoff foram cancelados): a classificação junta as duas tabelas da interrupção (Mahé e Inner-Island) pela posição no grupo e pelos pontos, sem campeão nem rebaixados.
- temporada abandonada em 25/02/2021 pela Covid-19 ("abandoned"), sem campeão: ficam as tabelas dos dois grupos na interrupção, e o playoff final foi cancelado

### 2021/22

- O "Promotion/Relegation Playoff" (Mont Fleuri x Real Maldives, no meio dos playoffs de baixo) foi cancelado e fica de fora; ninguém caiu da 1ª divisão ("both Real Maldives and PTL Bazar Brothers remained at top level", com a seção de Mahé aumentada para 12): o PTL Bazar Brothers fica sem a situação de rebaixado que a tabela dá.
- Classificação: o Championship Playoff (os 3 primeiros de cada grupo) dá do 1º ao 6º; abaixo, os clubes dos playoffs de baixo (as tabelas deles somam os jogos do grupo) pela posição e pelos pontos.
- ogol: 15 jogos casados (edição 184237 do ogol, 15 jogos)
- decidido fora de campo — La Passe FC Foresters (2022-07-01): awarded 2-0, Foresters forfeited
- decidido fora de campo — Red Star Defence Forces Saint John Bosco (2022-06-30): awarded 0-2, Red Star DF forfeited

### 2022/23

- O Anse Royale foi desclassificado depois de dois W.O. ("all matches were awarded 0-2 losses against them"), e a página o põe no fim do Mahé Bottom Playoff, sem posição: fica em 7º dele. No Inner-Island Bottom Playoff, dois jogos do Santos foram adiados e não foram jogados ("ppd"), e o Revengers x Santos de 12/01 foi abandonado (3-0) e não repetido: a tabela da página conta 8 e 7 jogos.
- Classificação: a National Champions League dá do 1º ao 8º; abaixo, os clubes dos playoffs de baixo (Mahé e Inner-Island) pela posição e pelos pontos. O Mont Fleuri FC (promovido em 2022) é separado do Mont Fleuri dos anos 1980 e do Foresters (decisão do Guilherme).
- ogol: 56 jogos casados (edição 184236 do ogol, 56 jogos)
- abandonado/suspenso, sem valer — Côte d'Or FC PTL Bazar Brothers (2023-03-18)
- decidido fora de campo — Anse Royale Mont Fleuri FC (2023-01-12): awarded 0-2, Anse Royale forfeited
- decidido fora de campo — Bel Air Real Maldives de Anse Etoile (2023-01-14): awarded 2-0, Real Maldives forfeited
- decidido fora de campo — Anse Royale Bel Air (2023-01-17): awarded 0-2, Anse Royale forfeited
- decidido fora de campo — Saint John Bosco Anse Royale (2023-02-01): awarded 2-0, Anse Royale excluded
- decidido fora de campo — Anse Royale LMS United (2023-02-08): awarded 0-2, Anse Royale excluded
- decidido fora de campo — Real Maldives de Anse Etoile Anse Royale (2023-02-18): awarded 2-0, Anse Royale excluded
- decidido fora de campo — Anse Royale Northern Dynamo (2023-03-18): awarded 0-2, Anse Royale excluded
- decidido fora de campo — Mont Fleuri FC Anse Royale (2023-04-04): awarded 2-0, Anse Royale excluded
- decidido fora de campo — Bel Air Anse Royale (2023-04-12): awarded 2-0, Anse Royale excluded
- decidido fora de campo — Anse Royale Saint John Bosco (2023-04-19): awarded 0-2, Anse Royale excluded
- decidido fora de campo — LMS United Anse Royale (2023-04-26): awarded 2-0, Anse Royale excluded
- decidido fora de campo — Anse Royale Real Maldives de Anse Etoile (2023-05-06): awarded 0-2, Anse Royale excluded
- decidido fora de campo — Northern Dynamo Anse Royale (2023-05-20): awarded 2-0, Anse Royale excluded
- abandonado/suspenso, sem valer — Revengers Santos de Baie Sainte Anne (2023-01-12): abandoned at 3-0 in second half due to waterlogged pitch

### 2023/24

- abandonado/suspenso, sem valer — La Passe FC Light Stars (2024-02-09): abandoned at 0-0
- abandonado/suspenso, sem valer — Anse Réunion FC Northern Dynamo (2024-02-24): abandoned at 2-1 in 58' due to heavy rain
- abandonado/suspenso, sem valer — La Passe FC Saint Michel United (2024-04-06): abandoned at 2-2 in 67' due to waterlogged pitch
- abandonado/suspenso, sem valer — La Passe FC Anse Réunion FC (2024-05-03): abandoned at 0-0 in 13' due to heavy rain

### 2024/25

- sem ocorrências

### 2025/26

- abandonado/suspenso, sem valer — Bel Air Saint Michel United (2026-02-05): abandoned at 2-0 in 24' due to power cut

