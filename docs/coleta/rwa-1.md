# Campeonato Ruandês (1ª divisão) — coleta de dados

Gerado por `python coleta/rwa-1/importar.py`. Pacote em `data/coleta/rwa-1/pacote/`.

**Edições:** 47, de 1969 a 2025/26, os anos com campeão conhecido da lista de campeões da RSSSF (`rwanchamp.html`, "Number of (Known) Titles": 47): todas com campeão. Temporadas como os rótulos da lista: ano civil em 1969, 1971, 1975, 1980, 1981, de 1983 a 1989, 1992, 1993 e de 1996 a 2006; duas metades em 1989/90, 1994/95 e de 2006/07 a 2025/26. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12.

**Decisões do Guilherme (23/12, opção A em todas):** 2025/26 com os jogos do Al-Hilal e do Al-Merreikh (convidados do Sudão) e a tabela da página, o Al-Hilal em 1º sem situação de campeão e o APR campeão; 1989/90 (Kiyovu, 2-1 na final contra o Panthères Noires) como edição separada, sem jogos; 1968 (o "Tournoi National (status unclear)") fora; 2020/21 só com a temporada refeita (grupos e os dois play-offs), sem os 16 jogos de dezembro de 2020; 2019/20 com a tabela da 23ª rodada, sem os 4 jogos anulados da 24ª; os anos só com o campeão (1969 a 1999) sem jogos, e 1980, 2000 e 2001 com o topo da tabela; 2005 com a "Reported Final Table" e os 151 jogos conhecidos.

**Fora do pacote:** a era colonial (1945 a 1959), os anos de campeão desconhecido (1960 a 1968, 1970, 1972 a 1974, 1976 a 1979), 1982 e 1990-91 ("not held"), 1994 (o genocídio), a 2026/27 (em andamento), a Amahoro Cup (Coupe de la Paix), a Supercopa, os torneios de fim de temporada e a 2ª e a 3ª divisões.

**Fontes:** RSSSF (lista de campeões, com o vice só em 1989/90 e 1993 e na NB de 1992, 1998 e 1999; as páginas de temporada: o topo da tabela em 1980, 2000 e 2001, parte dos jogos de 2001 a 2005, a temporada inteira de 2006 em diante, menos a 2011/12, só com a tabela); ogol (Liga Ruanda: os jogos de 2014/15 e de 2017/18 a 2025/26, para conferir data e placar); Wikipédia (a lista de campeões do artigo fr, 2ª fonte do campeão, com o 1989/90 pela do en; a lista de artilheiros do en; as tabelas dos artigos de temporada em inglês, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas. Regras em `coleta/rwa-1/clubes_rwa.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Kiyovu Sports | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Kiyovu Sports | sem jogos (só o campeão) |
| 1975 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Rayon Sports | sem jogos (só o campeão) |
| 1980 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Panthères Noires | sem jogos (só a classificação incompleta) |
| 1981 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Rayon Sports | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Kiyovu Sports | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Panthères Noires | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Panthères Noires | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Panthères Noires | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Panthères Noires | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mukungwa FC | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mukungwa FC | sem jogos (só o campeão) |
| 1989/90 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Kiyovu Sports | sem jogos (só o campeão e o vice) |
| 1992 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Kiyovu Sports | sem jogos (só o campeão e o vice) |
| 1993 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Kiyovu Sports | sem jogos (só o campeão e o vice) |
| 1994/95 | 1 | 0 (0) | 0 | 0 | 0 / 0 | APR FC | sem jogos (só o campeão) |
| 1996 | 1 | 0 (0) | 0 | 0 | 0 / 0 | APR FC | sem jogos (só o campeão) |
| 1997 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Rayon Sports | sem jogos (só o campeão) |
| 1998 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Rayon Sports | sem jogos (só o campeão e o vice) |
| 1999 | 2 | 0 (0) | 0 | 0 | 0 / 0 | APR FC | sem jogos (só o campeão e o vice) |
| 2000 | 4 | 0 (0) | 0 | 0 | 0 / 0 | APR FC | sem jogos (só a classificação incompleta) |
| 2001 | 5 | 1 (1) | 2 | 0 | 0 / 0 | APR FC | jogos incompletos (só o resultado que a página traz) |
| 2002 | 4 | 6 (6) | 28 | 0 | 0 / 0 | Rayon Sports | jogos incompletos (só os resultados que a página traz) |
| 2003 | 14 | 3 (3) | 9 | 0 | 0 / 0 | APR FC | jogos incompletos (só os resultados que a página traz) |
| 2004 | 14 | 79 (79) | 178 | 0 | 0 / 0 | Rayon Sports | jogos incompletos (só os resultados que a página traz) |
| 2005 | 14 | 183 (183) | 374 | 0 | 0 / 0 | APR FC | jogos incompletos (só os resultados que a página traz) |
| 2006 | 14 | 184 (184) | 384 | 0 | 1 / 0 | APR FC | pontos corridos |
| 2006/07 | 14 | 183 (183) | 405 | 2 | 1 / 0 | APR FC | pontos corridos |
| 2007/08 | 12 | 132 (132) | 325 | 78 | 1 / 0 | ATRACO FC | pontos corridos |
| 2008/09 | 12 | 132 (132) | 330 | 105 | 1 / 0 | APR FC | pontos corridos |
| 2009/10 | 12 | 133 (133) | 329 | 197 | 1 / 0 | APR FC | pontos corridos |
| 2010/11 | 12 | 134 (134) | 294 | 5 | 1 / 0 | APR FC | pontos corridos |
| 2011/12 | 13 | 0 (0) | 0 | 0 | 0 / 0 | APR FC | sem jogos (só a tabela final) |
| 2012/13 | 14 | 182 (182) | 355 | 0 | 1 / 0 | Rayon Sports | pontos corridos |
| 2013/14 | 14 | 182 (182) | 423 | 0 | 1 / 0 | APR FC | pontos corridos |
| 2014/15 | 14 | 182 (182) | 337 | 0 | 2 / 0 | APR FC | pontos corridos |
| 2015/16 | 16 | 240 (240) | 504 | 0 | 1 / 0 | APR FC | pontos corridos |
| 2016/17 | 16 | 240 (240) | 513 | 0 | 1 / 0 | Rayon Sports | pontos corridos |
| 2017/18 | 16 | 241 (241) | 511 | 0 | 1 / 0 | APR FC | pontos corridos |
| 2018/19 | 16 | 240 (240) | 514 | 10 | 1 / 0 | Rayon Sports | pontos corridos |
| 2019/20 | 16 | 184 (184) | 418 | 0 | 1 / 0 | APR FC | pontos corridos |
| 2020/21 | 16 | 104 (104) | 285 | 0 | 6 / 0 | APR FC | 4 grupos + grupos do título e do rebaixamento |
| 2021/22 | 16 | 241 (241) | 510 | 0 | 1 / 0 | APR FC | pontos corridos |
| 2022/23 | 16 | 241 (241) | 571 | 158 | 1 / 0 | APR FC | pontos corridos |
| 2023/24 | 16 | 241 (241) | 518 | 60 | 1 / 0 | APR FC | pontos corridos |
| 2024/25 | 16 | 244 (244) | 499 | 0 | 1 / 0 | APR FC | pontos corridos |
| 2025/26 | 18 | 307 (307) | 654 | 0 | 1 / 0 | APR FC | pontos corridos |

## Conferência e correções, edição a edição

### 1969

- sem ocorrências

### 1971

- sem ocorrências

### 1975

- sem ocorrências

### 1980

- a página só traz os três primeiros da tabela final (jogos e pontos): "three more teams played"

### 1981

- sem ocorrências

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

### 1988

- sem ocorrências

### 1989

- sem ocorrências

### 1989/90

- A lista da RSSSF dá o Kiyovu Sports campeão, 2-1 na final contra o Panthères Noires (fonte: sports24ghana), como a Wikipédia en ("1990"); a Wikipédia fr, a pt e o ogol dão "não disputado". Entra como edição separada da de 1989, sem jogos (decisão do Guilherme, 23/12).

### 1992

- sem ocorrências

### 1993

- sem ocorrências

### 1994/95

- sem ocorrências

### 1996

- sem ocorrências

### 1997

- sem ocorrências

### 1998

- sem ocorrências

### 1999

- sem ocorrências

### 2000

- a página só traz os quatro primeiros da tabela final (jogos e pontos): "Apparently there were 12 teams in the league"

### 2001

- jogos incompletos (só o resultado que a página traz)
- a página só traz um jogo (Flash x APR, em agosto) e o topo da tabela final (o 1º ao 4º e o 8º, só os pontos dos três primeiros); "9 clubs participated"

### 2002

- jogos incompletos (só os resultados que a página traz)
- a página só traz os jogos das rodadas 22, 25 e 26 (incompletas) e o topo da tabela final (o Rayon Sports campeão com 61 pontos, o APR com 60, o Kiyovu 3º e o Les Citadins 6º); rebaixados: Ntaruka e Umutara

### 2003

- jogos incompletos (só os resultados que a página traz)
- 1ª fase em turno único (14 clubes) e dois play-offs: o do título (os 6 primeiros) e o do rebaixamento (os 8 últimos); a classificação é a das duas poules (a do rebaixamento só com o saldo e os pontos); a página só traz três jogos da 1ª fase
- W.O./pontos para o mandante — Les Citadins APR FC (2003-01-18): bt

### 2004

- jogos incompletos (só os resultados que a página traz)
- a página só traz parte dos jogos e a tabela final com as colunas incompletas (vitórias, empates e derrotas só dos três primeiros; o saldo de alguns)
- corrigido — Kigali City FC x Kiyovu Sports (None): a linha "Kigali City drw Kiyovu Sport" (data e mando desconhecidos) repete a da linha 90; o returno é o 1-1 de 2/12: fica um só
- W.O./pontos para o mandante — Rayon Sports Marines FC (2004-02-20): bt; Marines did not score; data incerta
- W.O./pontos para o mandante — Kiyovu Sports Mukura Victory Sports (2004-04-18): bt
- decidido fora de campo — Renaissance de Kigali Police FC (Ruanda) (2004-10-16): awarded 2-0, one Police player without license; data entre 16/10/2004 e 17/10/2004 (a página dá só o intervalo)
- W.O./pontos para o mandante — APR FC Mukura Victory Sports (2004-11-04): bt
- W.O./pontos para o visitante — Léopard FC de Kigali APR FC (2004-11-13): lt; inferred
- W.O./pontos para o visitante — Mukura Victory Sports Rayon Sports (2004-11-14): lt; inferred
- W.O./pontos para o visitante — La Jeunesse de Kigali Rayon Sports (2004-11-27): lt

### 2005

- A soma dos jogos lidos (151 com placar, 31 só com o vencedor) fecha com a tabela "based on known results" da página, menos um gol contra a mais do Kigali City FC, do Renaissance de Kigali e do Mukungwa FC (a página dá "[?-0]" e "also reported" em alguns jogos deles); a classificação é a "Reported Final Table", que tem mais gols (os placares que faltam).
- jogos incompletos (só os resultados que a página traz)
- a página traz 151 dos 182 jogos e duas tabelas: a da soma dos jogos conhecidos ("based on known results", sem alguns gols) e a "Reported Final Table", que é a classificação (decisão do Guilherme, 23/12)
- tabela rwan05:17 fora da conferência: tabela da soma dos jogos conhecidos ("based on known results", sem alguns gols): a classificação é a "Reported Final Table" (decisão do Guilherme, 23/12)
- tabela rwan05:372 fora da conferência: tabela da soma dos jogos conhecidos ("based on known results", repetida no fim da página): a classificação é a "Reported Final Table"
- W.O./pontos para o mandante — Gicumbi FC Flash FC de Gitarama (2005-03-05): bt; reported 0-0
- W.O./pontos para o mandante — Etincelles FC Renaissance de Kigali (2005-03-12): bt
- W.O./pontos para o mandante — Police FC (Ruanda) KIST (2005-03-12): bt
- W.O./pontos para o visitante — Etincelles FC KIST (2005-04-23): lt
- W.O./pontos para o mandante — Flash FC de Gitarama Marines FC (2005-04-24): bt
- W.O./pontos para o mandante — Renaissance de Kigali La Jeunesse de Kigali (2005-04-24): bt
- W.O./pontos para o mandante — Kiyovu Sports Gicumbi FC (2005-04-24): bt; ?-0
- W.O./pontos para o visitante — KIST Gicumbi FC (2005-05-01): lt
- W.O./pontos para o visitante — Etincelles FC Police FC (Ruanda) (2005-07-16): lt
- W.O./pontos para o visitante — Flash FC de Gitarama Kigali City FC (2005-08-10): lt
- W.O./pontos para o mandante — Mukungwa FC Gicumbi FC (2005-07-23): bt
- W.O./pontos para o mandante — Kiyovu Sports Mukungwa FC (s/d): bt; ?-0
- W.O./pontos para o visitante — Etincelles FC Flash FC de Gitarama (s/d): lt
- W.O./pontos para o mandante — Mukura Victory Sports KIST (s/d): bt
- W.O./pontos para o mandante — Rayon Sports Gicumbi FC (2005-08-04): bt; 2-?
- W.O./pontos para o mandante — KIST Kigali City FC (2005-08-14): bt
- W.O./pontos para o mandante — Mukura Victory Sports Flash FC de Gitarama (2005-08-14): bt
- W.O./pontos para o mandante — Marines FC Renaissance de Kigali (2005-10-02): bt
- W.O./pontos para o visitante — La Jeunesse de Kigali KIST (s/d): lt
- abandonado/suspenso, sem valer — APR FC La Jeunesse de Kigali (2005-09-21): abandoned at 0-0 in 84' due to darkness; replayed Oct 27
- W.O./pontos para o mandante — APR FC La Jeunesse de Kigali (2005-10-27): bt; jogo repetido (o primeiro foi suspenso)
- W.O./pontos para o visitante — La Jeunesse de Kigali Kigali City FC (s/d): lt
- decidido fora de campo — Rayon Sports Kigali City FC (2005-10-29): awarded 0-3; Rayon Sports dns

### 2006

- abandonado/suspenso, sem valer — Rayon Sports KIST (2006-05-13): abandoned in 10' due to rain
- abandonado/suspenso, sem valer — Kibuye FC Gicumbi FC (2006-05-13): abandoned due to rain

### 2006/07

- decidido fora de campo — Rayon Sports Marines FC (2007-02-17): awarded 2-0; Marines failed to present player licenses
- abandonado/suspenso, sem valer — Kibuye FC ATRACO FC (2007-02-18): abandoned at 0-1 in 45' due to rain; to replay

### 2007/08

- decidido fora de campo — Kiyovu Sports Electrogaz (2008-03-18): awarded 3-0, originally 1-1

### 2008/09

- sem ocorrências

### 2009/10

- decidido fora de campo — Rayon Sports Mukura Victory Sports (2009-11-21): awarded 3-0, forfait Mukura
- abandonado/suspenso, sem valer — ATRACO FC Police FC (Ruanda) (2010-02-21): abandoned at 1-1 in 15'
- decidido fora de campo — Marines FC Musanze FC (2010-02-27): awarded 3-0, Musanze dns
- decidido fora de campo — ATRACO FC APR FC (2010-06-15): awarded 0-3, ATRACO dns
- decidido fora de campo — Mukura Victory Sports ATRACO FC (2010-06-26): awarded 3-0, ATRACO dns

### 2010/11

- abandonado/suspenso, sem valer — Kiyovu Sports La Jeunesse de Kigali (2010-10-24): abandoned at 1-1 in 50' due to rain
- abandonado/suspenso, sem valer — APR FC Etincelles FC (2010-12-21): abandoned at 2-0 in 32'

### 2011/12

- a página só traz a tabela final (13 clubes), sem jogos; o Isonga FC (a seleção sub-20) entrou durante a temporada; o Nyanza FC caiu ("apparently because of move Rayon Sports to Nyanza")

### 2012/13

- sem ocorrências

### 2013/14

- decidido fora de campo — APR FC AS Muhanga (2014-05-04): awarded 3-0

### 2014/15

- O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Kiyovu Sports x Musanze FC, 7/3/2015, 2-0); fica o mando da RSSSF.
- O ogol tem 5 jogos sem data e sem rodada com um placar falso ("19-0", "20-0"), que ficam fora do casamento (outras_fontes); a RSSSF tem os 5. Datas do ogol diferentes em 3 jogos, casados pelo par de clubes e pelo placar.
- ogol: 176 jogos casados (edição 79706 do ogol, 177 jogos)
- data diferente no ogol — Espoir FC de Rusizi x Gicumbi FC: RSSSF 2014-12-10, ogol 2014-11-22; fica a da RSSSF
- data diferente no ogol — Kiyovu Sports x Police FC (Ruanda): RSSSF 2015-02-18, ogol 2015-02-04; fica a da RSSSF
- data diferente no ogol — Sunrise FC (Ruanda) x Marines FC: RSSSF 2015-02-18, ogol 2015-02-04; fica a da RSSSF

### 2015/16

- decidido fora de campo — Marines FC AS Kigali (2016-05-18): awarded 0-3; no ambulance
- decidido fora de campo — Gicumbi FC Kiyovu Sports (2016-06-15): awarded 0-3, Gicumbi dns

### 2016/17

- decidido fora de campo — Pepinières FC AS Kigali (2016-12-24): awarded 0-3, Pepinières dns
- decidido fora de campo — Marines FC Pepinières FC (2016-12-30): awarded 3-0, Pepinières dns

### 2017/18

- O ogol tem datas diferentes em 32 jogos (8 com "2017-02-17", um ano antes da rodada de 17 e 18/2/2018; os outros com a data marcada, antes do adiamento), casados pelo par de clubes e pelo placar; fica a data da RSSSF.
- ogol: 240 jogos casados (edição 125219 do ogol, 240 jogos)
- data diferente no ogol — APR FC x Musanze FC: RSSSF 2017-12-27, ogol 2017-12-23; fica a da RSSSF
- data diferente no ogol — Gicumbi FC x Amagaju FC: RSSSF 2017-12-27, ogol 2017-12-23; fica a da RSSSF
- data diferente no ogol — AS Kigali x Kirehe FC: RSSSF 2018-02-17, ogol 2017-02-17; fica a da RSSSF
- data diferente no ogol — Musanze FC x Gicumbi FC: RSSSF 2018-02-17, ogol 2017-02-17; fica a da RSSSF
- data diferente no ogol — Marines FC x Police FC (Ruanda): RSSSF 2018-02-17, ogol 2017-02-17; fica a da RSSSF
- data diferente no ogol — Amagaju FC x Espoir FC de Rusizi: RSSSF 2018-02-17, ogol 2017-02-17; fica a da RSSSF
- data diferente no ogol — Sunrise FC (Ruanda) x Mukura Victory Sports: RSSSF 2018-02-18, ogol 2017-02-17; fica a da RSSSF
- data diferente no ogol — Kiyovu Sports x Bugesera FC: RSSSF 2018-02-18, ogol 2017-02-17; fica a da RSSSF
- data diferente no ogol — Etincelles FC x Miroplast FC: RSSSF 2018-02-18, ogol 2017-02-17; fica a da RSSSF
- data diferente no ogol — Rayon Sports x APR FC: RSSSF 2018-02-25, ogol 2017-02-17; fica a da RSSSF
- data diferente no ogol — APR FC x Bugesera FC: RSSSF 2017-11-15, ogol 2017-11-04; fica a da RSSSF
- data diferente no ogol — Espoir FC de Rusizi x AS Kigali: RSSSF 2017-11-15, ogol 2017-11-04; fica a da RSSSF
- data diferente no ogol — Police FC (Ruanda) x Rayon Sports: RSSSF 2017-12-14, ogol 2017-11-04; fica a da RSSSF
- data diferente no ogol — Amagaju FC x Rayon Sports: RSSSF 2017-12-17, ogol 2017-11-21; fica a da RSSSF
- data diferente no ogol — Rayon Sports x Musanze FC: RSSSF 2018-02-14, ogol 2017-11-25; fica a da RSSSF
- data diferente no ogol — Musanze FC x Miroplast FC: RSSSF 2018-02-25, ogol 2017-12-19; fica a da RSSSF
- data diferente no ogol — Etincelles FC x APR FC: RSSSF 2018-03-25, ogol 2018-03-03; fica a da RSSSF
- data diferente no ogol — Sunrise FC (Ruanda) x Rayon Sports: RSSSF 2018-03-26, ogol 2018-03-07; fica a da RSSSF
- data diferente no ogol — Gicumbi FC x APR FC: RSSSF 2018-03-28, ogol 2018-03-07; fica a da RSSSF
- data diferente no ogol — APR FC x Espoir FC de Rusizi: RSSSF 2018-03-21, ogol 2018-03-10; fica a da RSSSF
- data diferente no ogol — AS Kigali x Rayon Sports: RSSSF 2018-05-30, ogol 2018-04-16; fica a da RSSSF
- data diferente no ogol — Mukura Victory Sports x Etincelles FC: RSSSF 2018-05-30, ogol 2018-04-28; fica a da RSSSF
- data diferente no ogol — Marines FC x Sunrise FC (Ruanda): RSSSF 2018-05-30, ogol 2018-05-06; fica a da RSSSF
- data diferente no ogol — Rayon Sports x Police FC (Ruanda): RSSSF 2018-06-02, ogol 2018-05-06; fica a da RSSSF
- data diferente no ogol — Etincelles FC x Marines FC: RSSSF 2018-06-03, ogol 2018-05-10; fica a da RSSSF
- data diferente no ogol — Miroplast FC x Mukura Victory Sports: RSSSF 2018-06-02, ogol 2018-05-13; fica a da RSSSF
- data diferente no ogol — Rayon Sports x Amagaju FC: RSSSF 2018-06-05, ogol 2018-05-13; fica a da RSSSF
- data diferente no ogol — AS Kigali x Marines FC: RSSSF 2018-06-06, ogol 2018-05-13; fica a da RSSSF
- data diferente no ogol — APR FC x Police FC (Ruanda): RSSSF 2018-06-10, ogol 2018-05-13; fica a da RSSSF
- data diferente no ogol — Musanze FC x Rayon Sports: RSSSF 2018-06-08, ogol 2018-05-17; fica a da RSSSF
- data diferente no ogol — Marines FC x Kiyovu Sports: RSSSF 2018-06-09, ogol 2018-05-17; fica a da RSSSF
- data diferente no ogol — Bugesera FC x Marines FC: RSSSF 2018-06-12, ogol 2018-05-20; fica a da RSSSF
- abandonado/suspenso, sem valer — Kiyovu Sports Marines FC (2017-11-25): abandoned at 0-0 in 34' due to heavy rain
- decidido fora de campo — Kiyovu Sports Kirehe FC (2018-06-18): awarded 0-3, Kiyovu forfeited

### 2018/19

- O ogol tem datas diferentes em 39 jogos (a data marcada, antes do adiamento: várias rodadas inteiras em 14/12/2018, 18/12/2018 e 30/05/2019), casados pelo par de clubes e pelo placar; fica a data da RSSSF.
- ogol: 240 jogos casados (edição 135672 do ogol, 240 jogos)
- data diferente no ogol — APR FC x Gicumbi FC: RSSSF 2018-12-28, ogol 2018-12-18; fica a da RSSSF
- data diferente no ogol — APR FC x Sunrise FC (Ruanda): RSSSF 2019-03-30, ogol 2019-03-22; fica a da RSSSF
- data diferente no ogol — AS Kigali x Rayon Sports: RSSSF 2019-03-31, ogol 2019-03-22; fica a da RSSSF
- data diferente no ogol — Marines FC x Etincelles FC: RSSSF 2019-05-14, ogol 2019-05-09; fica a da RSSSF
- data diferente no ogol — APR FC x Mukura Victory Sports: RSSSF 2019-01-03, ogol 2018-11-29; fica a da RSSSF
- data diferente no ogol — Sunrise FC (Ruanda) x APR FC: RSSSF 2019-01-23, ogol 2018-12-07; fica a da RSSSF
- data diferente no ogol — Police FC (Ruanda) x Mukura Victory Sports: RSSSF 2019-01-24, ogol 2018-12-14; fica a da RSSSF
- data diferente no ogol — Gicumbi FC x Rayon Sports: RSSSF 2019-03-05, ogol 2018-12-14; fica a da RSSSF
- data diferente no ogol — Sunrise FC (Ruanda) x Bugesera FC: RSSSF 2019-03-05, ogol 2018-12-14; fica a da RSSSF
- data diferente no ogol — APR FC x Marines FC: RSSSF 2019-03-06, ogol 2018-12-14; fica a da RSSSF
- data diferente no ogol — Mukura Victory Sports x Kiyovu Sports: RSSSF 2019-03-06, ogol 2018-12-14; fica a da RSSSF
- data diferente no ogol — Espoir FC de Rusizi x Musanze FC: RSSSF 2019-03-06, ogol 2018-12-14; fica a da RSSSF
- data diferente no ogol — Police FC (Ruanda) x Amagaju FC: RSSSF 2019-03-07, ogol 2018-12-14; fica a da RSSSF
- data diferente no ogol — Etincelles FC x AS Kigali: RSSSF 2019-03-07, ogol 2018-12-14; fica a da RSSSF
- data diferente no ogol — AS Muhanga x Kirehe FC: RSSSF 2019-03-07, ogol 2018-12-14; fica a da RSSSF
- data diferente no ogol — Mukura Victory Sports x Amagaju FC: RSSSF 2019-01-27, ogol 2018-12-18; fica a da RSSSF
- data diferente no ogol — AS Muhanga x AS Kigali: RSSSF 2018-12-29, ogol 2018-12-18; fica a da RSSSF
- data diferente no ogol — Etincelles FC x Marines FC: RSSSF 2018-12-29, ogol 2018-12-18; fica a da RSSSF
- data diferente no ogol — Mukura Victory Sports x Kirehe FC: RSSSF 2018-12-29, ogol 2018-12-18; fica a da RSSSF
- data diferente no ogol — Espoir FC de Rusizi x Kiyovu Sports: RSSSF 2018-12-29, ogol 2018-12-18; fica a da RSSSF
- data diferente no ogol — Sunrise FC (Ruanda) x Musanze FC: RSSSF 2018-12-29, ogol 2018-12-18; fica a da RSSSF
- data diferente no ogol — Rayon Sports x Amagaju FC: RSSSF 2018-12-30, ogol 2018-12-18; fica a da RSSSF
- data diferente no ogol — Police FC (Ruanda) x Bugesera FC: RSSSF 2018-12-30, ogol 2018-12-18; fica a da RSSSF
- data diferente no ogol — Musanze FC x Mukura Victory Sports: RSSSF 2019-01-30, ogol 2018-12-21; fica a da RSSSF
- data diferente no ogol — Mukura Victory Sports x Etincelles FC: RSSSF 2019-02-04, ogol 2019-01-11; fica a da RSSSF
- data diferente no ogol — Gicumbi FC x Mukura Victory Sports: RSSSF 2019-02-07, ogol 2019-01-18; fica a da RSSSF
- data diferente no ogol — Mukura Victory Sports x APR FC: RSSSF 2019-03-27, ogol 2019-03-16; fica a da RSSSF
- data diferente no ogol — Sunrise FC (Ruanda) x AS Kigali: RSSSF 2019-03-27, ogol 2019-03-16; fica a da RSSSF
- data diferente no ogol — Rayon Sports x Kiyovu Sports: RSSSF 2019-03-28, ogol 2019-03-16; fica a da RSSSF
- data diferente no ogol — AS Muhanga x Mukura Victory Sports: RSSSF 2019-04-03, ogol 2019-03-22; fica a da RSSSF
- data diferente no ogol — Kiyovu Sports x Bugesera FC: RSSSF 2019-04-03, ogol 2019-03-22; fica a da RSSSF
- data diferente no ogol — APR FC x AS Kigali: RSSSF 2019-05-03, ogol 2019-05-30; fica a da RSSSF
- data diferente no ogol — Marines FC x Gicumbi FC: RSSSF 2019-05-04, ogol 2019-05-30; fica a da RSSSF
- data diferente no ogol — AS Muhanga x Kiyovu Sports: RSSSF 2019-05-04, ogol 2019-05-30; fica a da RSSSF
- data diferente no ogol — Espoir FC de Rusizi x Bugesera FC: RSSSF 2019-05-05, ogol 2019-05-30; fica a da RSSSF
- data diferente no ogol — Mukura Victory Sports x Musanze FC: RSSSF 2019-05-05, ogol 2019-05-30; fica a da RSSSF
- data diferente no ogol — Etincelles FC x Kirehe FC: RSSSF 2019-05-05, ogol 2019-05-30; fica a da RSSSF
- data diferente no ogol — Sunrise FC (Ruanda) x Amagaju FC: RSSSF 2019-05-05, ogol 2019-05-30; fica a da RSSSF
- data diferente no ogol — Police FC (Ruanda) x Rayon Sports: RSSSF 2019-05-05, ogol 2019-05-30; fica a da RSSSF

### 2019/20

- temporada abandonada em 22/05/2020 por causa da Covid-19, com a tabela depois da 23ª rodada dada como final ("standings after round 23 considered final"), APR campeão; os 4 jogos da 24ª rodada (14/03/2020, depois anulados) ficam de fora (decisão do Guilherme, 23/12)
- ogol: 184 jogos casados (edição 160499 do ogol, 184 jogos)

### 2020/21

- a temporada começada em novembro de 2020 foi parada em 12/12 pela Covid-19 e abandonada (os 16 jogos ficam de fora: decisão do Guilherme, 23/12); a temporada refeita em maio e junho de 2021 teve 4 grupos de 4 clubes e dois play-offs de turno único (o do título e o do rebaixamento)
- ogol: 28 jogos casados (edição 164761 do ogol, 28 jogos)
- corrigido — AS Kigali x Etincelles FC (2021-05-07): a nota diz "possibly awarded 3-0", mas a tabela do grupo conta o 2-1 de campo (AS Kigali 12-7, Etincelles 7-15): fica o 2-1

### 2021/22

- ogol: 240 jogos casados (edição 166141 do ogol, 240 jogos)
- abandonado/suspenso, sem valer — APR FC Mukura Victory Sports (2022-01-31): abandoned at 0-1 due to heavy rain

### 2022/23

- ogol: 240 jogos casados (edição 184250 do ogol, 240 jogos)
- abandonado/suspenso, sem valer — Muhazi United Rayon Sports (2023-04-22): abandoned at 1-1

### 2023/24

- O ogol chama o Muhazi United de "Rwamagana City FC" (o nome antigo: "Rwamagana City FC rebranded to Muhazi United FC").
- O ogol dá 0-0 em 6 jogos que a RSSSF tem com outro placar (a rodada de 8 e 9/12/2023 e AS Kigali x APR, 15/4/2024): é o placar que o ogol põe no jogo sem resultado; fica o da RSSSF, que fecha com a tabela.
- Placar diferente no ogol em 2 jogos (Rayon Sports 2-0 Muhazi United, 6/12/2023: ogol 1-0; Etoile de l'Est 0-3 Police, 8/12/2023: ogol 0-2): fica o da RSSSF, que fecha com a tabela.
- ogol: 240 jogos casados (edição 188300 do ogol, 240 jogos)
- placar diferente no ogol — Rayon Sports x Muhazi United (2023-12-06): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Etoile de l'Est de Ngoma x Police FC (Ruanda) (2023-12-08): RSSSF 0-3, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Sunrise FC (Ruanda) x Amagaju FC (2023-12-08): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Gorilla FC x APR FC (2023-12-08): RSSSF 1-4, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Muhazi United x Bugesera FC (2023-12-09): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Kiyovu Sports x Etincelles FC (2023-12-09): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Gasogi United x Mukura Victory Sports (2023-12-09): RSSSF 2-4, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — AS Kigali x APR FC (2024-04-15): RSSSF 2-2, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Etincelles FC Musanze FC (2023-10-10): awarded 0-3, Etincelles forfeited
- abandonado/suspenso, sem valer — Sunrise FC (Ruanda) Kiyovu Sports (2023-11-25): abandoned at 0-0 in 7' due to rain

### 2024/25

- O ogol chama o Muhazi United de "Rwamagana City FC". Nos dois jogos Musanze x Muhazi, o ogol troca as datas dos dois turnos e dá 1-1 nos dois (a RSSSF: 1-1 no 1º turno, 18/8/2024, e 0-1 para o Musanze no returno, 26/4/2025); o returno fica sem par no ogol.
- Dois jogos suspensos e completados depois ("remaining 30'", "remaining 33'"): Mukura x Gorilla (suspenso em 9/3/2025 com 1-0, terminado em 10/3 com 2-0) e Bugesera x Rayon Sports (suspenso em 17/5 com 2-0, terminado em 21/5 com 2-1). O jogo suspenso fica como abandonado (não vale na tabela) e o completado com o placar final; o ogol tem só o placar da suspensão (1-0 e 2-0) e os dois ficam sem par.
- O ogol dá 0-0 em 1 jogos que a RSSSF tem com outro placar (Mukura x Muhazi United, 8/2/2025): é o placar que o ogol põe no jogo sem resultado; fica o da RSSSF, que fecha com a tabela.
- Placar diferente no ogol em 2 jogos (Musanze 1-1 Mukura, 19/10/2024: ogol 0-1; Marines 3-1 Mukura, 1/3/2025: ogol 2-1); datas do ogol diferentes em 2 jogos (Gorilla x Etincelles e Police x Rayon Sports, adiados de março para maio de 2025): fica a RSSSF, que fecha com a tabela.
- ogol: 237 jogos casados (edição 188557 do ogol, 240 jogos)
- placar diferente no ogol — Musanze FC x Mukura Victory Sports (2024-10-19): RSSSF 1-1, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Mukura Victory Sports x Muhazi United (2025-02-08): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Marines FC x Mukura Victory Sports (2025-03-01): RSSSF 3-1, ogol 2-1; fica o da RSSSF
- data diferente no ogol — Gorilla FC x Etincelles FC: RSSSF 2025-05-12, ogol 2025-03-08; fica a da RSSSF
- data diferente no ogol — Police FC (Ruanda) x Rayon Sports: RSSSF 2025-05-11, ogol 2025-03-09; fica a da RSSSF
- data diferente no ogol — Musanze FC x Muhazi United: RSSSF 2024-08-18, ogol 2025-04-26; fica a da RSSSF
- abandonado/suspenso, sem valer — Vision FC (Ruanda) Police FC (Ruanda) (2024-09-29): abandoned at 0-0 at half-time due to heavy rain
- abandonado/suspenso, sem valer — APR FC Gasogi United (2024-10-19): abandoned at 0-0 after 15' due to heavy rain
- decidido fora de campo — Gorilla FC APR FC (2024-11-03): awarded 3-0, originally 0-0; APR used 7 foreign players while at most 6 are allowed
- abandonado/suspenso, sem valer — Mukura Victory Sports Gorilla FC (2025-03-09): abandoned at 1-0 in 60' due to heavy rain
- abandonado/suspenso, sem valer — Bugesera FC Rayon Sports (2025-05-17): abandoned at 2-0 in 57' due to crowd trouble

### 2025/26

- A Wikipédia en dá o Al-Hilal de Omdurman campeão ("league champions"); a RSSSF, a Wikipédia fr e a pt dão o APR (o título nacional, decidido pela federação; o mesmo caso da Mauritânia 2024/25). O Al-Hilal e o Al-Merreikh ficam na tabela, na posição da página, sem situação; o vice é o Rayon Sports, 4º, o melhor ruandês depois do APR.
- o Al-Hilal e o Al-Merreikh (Omdurman, Sudão) entraram como convidados depois da 7ª rodada e jogaram fora da tabela de rodadas; o Al-Hilal terminou em 1º ("league champions"), mas o título nacional é do APR, 2º (decisão da federação; decisão do Guilherme, 23/12)
- ogol: 306 jogos casados (edição 205176 do ogol, 306 jogos)
- abandonado/suspenso, sem valer — AS Muhanga Police FC (Ruanda) (2026-02-28): abandoned at 1-0 in 30'
- decidido fora de campo — Rayon Sports Gasogi United (2026-03-22): awarded 3-0, Gasogi United dns

