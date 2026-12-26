# Campeonato Serra-Leonês (1ª divisão) — coleta de dados

Gerado por `python coleta/sle-1/importar.py`. Pacote em `data/coleta/sle-1/pacote/`.

**Edições:** 38, de 1980 a 2025/26, como a lista de campeões da RSSSF (`sierchamp.html`, "Championships (37; since 1980)"): 37 com campeão e a 2020 (2019/20, abandonada pela Covid-19) sem campeão. Rótulos da lista: ano civil até 2020 (as páginas de duas metades com o rótulo de um ano: o período real vai na observação) e duas metades de 2021/22 em diante. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A):** começa em 1980 (os nacionais não oficiais de 1967/68, 1975 e 1977 e os títulos regionais do Western Area, 1923 a 1980, ficam de fora); 1986 com o Old Edwardians e 1995 com o Ports Authority, como a lista da RSSSF; a liga rebelde de 2016 e a 2002/03 (um só jogo antes do boicote) ficam de fora; os rótulos seguem a lista da RSSSF. Entram com o campeão declarado 1991 e 1996 (abandonadas), 2013 (boicote) e 2014 (ebola).

**Fora do pacote:** antes de 1980, 2002 a 2004, 2007, 2015 a 2018 (não disputadas; 2016 a liga rebelde), a 2026/27 (em andamento), os grupos de qualificação de 2000/01 e o play-off deles, a Southern Province League de 1981, as copas (FA Cup, Super Cup), a 2ª divisão e os torneios regionais.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: até 2010 parte dos jogos e das tabelas, de 1983 a 1999 quase só o campeão; a temporada inteira em 2011, 2014 e de 2019 em diante); ogol (Liga da Serra Leoa: os jogos da 2019 e de 2021/22 a 2025/26, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; a tabela do artigo da 2019, 3ª fonte; os artilheiros).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/sle-1/clubes_sle.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1994). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1980 | 2 | 1 (1) | 0 | 0 | 0 / 0 | East End Lions | jogos incompletos (só os resultados que a página traz) |
| 1981 | 4 | 2 (2) | 2 | 0 | 0 / 0 | Real Republicans de Freetown | jogos incompletos (só os resultados que a página traz) |
| 1982 | 6 | 5 (5) | 6 | 0 | 0 / 0 | FC Kallon | mata-mata |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Real Republicans de Freetown | sem jogos (só o campeão) |
| 1984 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Real Republicans de Freetown | sem jogos (só a classificação incompleta) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | East End Lions | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Old Edwardians | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | FC Kallon | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Blackpool | sem jogos (só o campeão) |
| 1989 | 2 | 0 (0) | 0 | 0 | 0 / 0 | Freetown City | sem jogos (só o campeão e o vice) |
| 1990 | 15 | 0 (0) | 0 | 0 | 0 / 0 | Old Edwardians | sem jogos (só a classificação incompleta) |
| 1991 | 3 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Blackpool | sem jogos (só a classificação incompleta) |
| 1992 | 8 | 12 (12) | 22 | 0 | 2 / 0 | East End Lions | 2 grupos |
| 1993 | 2 | 0 (0) | 0 | 0 | 0 / 0 | East End Lions | sem jogos (só a classificação incompleta) |
| 1994 | 4 | 0 (0) | 0 | 0 | 0 / 0 | East End Lions | sem jogos (só a tabela final) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Ports Authority de Freetown | sem jogos (só o campeão) |
| 1996 | 15 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Blackpool | sem jogos (só a tabela final) |
| 1997 | 1 | 0 (0) | 0 | 0 | 0 / 0 | East End Lions | sem jogos (só o campeão) |
| 1998 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mighty Blackpool | sem jogos (só o campeão) |
| 1999 | 1 | 0 (0) | 0 | 0 | 0 / 0 | East End Lions | sem jogos (só o campeão) |
| 2000 | 14 | 11 (11) | 13 | 0 | 0 / 0 | Mighty Blackpool | jogos incompletos (só os resultados que a página traz) |
| 2001 | 10 | 36 (36) | 65 | 0 | 0 / 0 | Mighty Blackpool | jogos incompletos (só os resultados que a página traz) |
| 2005 | 5 | 5 (5) | 4 | 0 | 0 / 0 | East End Lions | jogos incompletos (só os resultados que a página traz) |
| 2006 | 2 | 1 (1) | 1 | 0 | 0 / 0 | FC Kallon | jogos incompletos (só os resultados que a página traz) |
| 2008 | 14 | 100 (100) | 147 | 1 | 0 / 0 | Ports Authority de Freetown | jogos incompletos (só os resultados que a página traz) |
| 2009 | 14 | 91 (91) | 110 | 15 | 1 / 0 | East End Lions | pontos corridos |
| 2010 | 3 | 108 (108) | 175 | 19 | 0 / 0 | East End Lions | jogos incompletos (só os resultados que a página traz) |
| 2011 | 14 | 91 (91) | 149 | 137 | 1 / 0 | Ports Authority de Freetown | pontos corridos |
| 2012 | 14 | 0 (0) | 0 | 0 | 0 / 0 | Diamond Stars | sem jogos (só a tabela final) |
| 2013 | 14 | 53 (50) | 99 | 0 | 0 / 1 | Diamond Stars | pontos corridos |
| 2014 | 14 | 91 (91) | 168 | 0 | 1 / 0 | East End Lions | pontos corridos |
| 2019 | 13 | 156 (156) | 266 | 0 | 1 / 0 | East End Lions | pontos corridos |
| 2020 | 14 | 85 (85) | 144 | 0 | 1 / 0 | — | temporada não terminada |
| 2021/22 | 18 | 306 (306) | 549 | 0 | 1 / 0 | Bo Rangers | pontos corridos |
| 2022/23 | 18 | 307 (307) | 579 | 0 | 1 / 0 | Bo Rangers | pontos corridos |
| 2023/24 | 18 | 308 (308) | 579 | 0 | 1 / 0 | Bo Rangers | pontos corridos |
| 2024/25 | 18 | 308 (308) | 628 | 0 | 1 / 0 | East End Lions | pontos corridos |
| 2025/26 | 18 | 307 (307) | 624 | 0 | 1 / 0 | Bo Rangers | pontos corridos |

## Conferência e correções, edição a edição

### 1980

- jogos incompletos (só os resultados que a página traz)
- a página só traz a final ("East End Lions bt Real Republicans", sem placar), a decisão do primeiro campeonato nacional
- W.O./pontos para o mandante — East End Lions Real Republicans de Freetown (s/d): bt

### 1981

- jogos incompletos (só os resultados que a página traz)
- a página só traz a final e a disputa do 3º lugar; a Southern Province League (a qualificação provincial) fica de fora

### 1982

- mata-mata de seis clubes (as seleções distritais de Port Loko, Bo e Kenema e três clubes do Western Area); três jogos só com o vencedor ("bt")
- W.O./pontos para o mandante — Real Republicans de Freetown Kakua Warriors (1982-10-16): bt
- W.O./pontos para o mandante — FC Kallon Real Republicans de Freetown (1982-10-30): bt
- W.O./pontos para o mandante — FC Kallon Bai Bureh Warriors (1982-11-03): bt

### 1983

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1984

- a página só traz os três primeiros; o Mighty Blackpool foi suspenso por um ano depois de uma agressão ao árbitro no último jogo da temporada

### 1985

- a página só traz o campeão

### 1986

- Campeão divergente: a lista da RSSSF dá o Old Edwardians; a Wikipédia (en, fr e pt) e o ogol dão o Sierra Fisheries (FC Kallon). Não há página da temporada para desempatar; fica a RSSSF (decisão do Guilherme, 23/12, opção A), que conta 37 títulos com o Old Edwardians.
- a RSSSF não tem a página da temporada: só o campeão da lista
- campeão diferente na Wikipédia: FC Kallon (RSSSF: Old Edwardians)

### 1987

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1988

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1989

- a página só traz o campeão e o vice (Real Republicans); o Mighty Blackpool abandonou a liga e a copa ("unsatisfactory performance of the SLAFA")

### 1990

- a página só traz a tabela final com os pontos (sem jogos nem gols)

### 1991

- temporada abandonada pela guerra civil; a ordem dos três primeiros foi decidida pelo comitê interino da SLFA em novembro de 1991 (o comitê anterior tinha declarado campeão o Kamboi Eagles)

### 1992

- a 1ª rodada (as classificações provinciais) não tem jogos; a 2ª rodada em dois grupos (Makeni e Bo) com os jogos; a fase final (27 a 29 de novembro, em Freetown) só com a ordem dos quatro

### 1993

- a página só traz os dois primeiros, com os pontos

### 1994

- competição restrita ("restricted competition due to qualifying for African Nations Cup; format not clear"): só a tabela de quatro clubes, sem jogos

### 1995

- Campeão divergente: a RSSSF e o ogol dão o Ports Authority; a Wikipédia (en, fr e pt) dá o Mighty Blackpool (que levou a 1995/96, rotulada 1996). Fica a RSSSF (decisão do Guilherme, 23/12, opção A).
- a RSSSF não tem a página da temporada: só o campeão da lista
- campeão diferente na Wikipédia: Mighty Blackpool (RSSSF: Ports Authority de Freetown)

### 1996

- temporada 1995/96 (página sier95); liga abandonada na metade (14 jogos de cada clube) e o Mighty Blackpool declarado campeão; a tabela tem 5 gols marcados a mais que sofridos (nota da página)

### 1997

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1998

- A lista da RSSSF (e a Wikipédia e o ogol) dá o Mighty Blackpool; a página da temporada diz "Champions: East End Lions (?)", com a interrogação: fica a lista.
- a RSSSF não tem a temporada: só o campeão da lista (Mighty Blackpool); a página sier98 diz "Champions: East End Lions (?)"

### 1999

- a página só traz o campeão ("Champions: East End Lions (?)", como a lista)

### 2000

- jogos incompletos (só os resultados que a página traz)
- temporada 1999/2000 (página sier00): os dois grupos de Freetown (só as tabelas), a 2ª fase entre os quatro primeiros de cada grupo e a fase final em dois grupos com os dois clubes do interior (o torneio provincial de Bo não tem dados); não se conhece jogo entre os vencedores dos grupos: o campeão vem da lista ("given as league champions by African Soccer")
- W.O./pontos para o mandante — Ports Authority de Freetown Real Republicans de Freetown (s/d): bt
- W.O./pontos para o visitante — Old Edwardians Mighty Blackpool (s/d): lt

### 2001

- jogos incompletos (só os resultados que a página traz)
- temporada 2000/01 (página sier01): só a National Premier League (turno único de março a agosto de 2001); os grupos de qualificação (outubro a dezembro de 2000) e o play-off ficam de fora; a tabela final da página tem 2 vitórias a mais que derrotas e 4 gols a mais ("presumably 2 losses by Wellington and Republicans not added to table")
- W.O./pontos para o visitante — Golf Leopards Old Edwardians (2001-03-25): lt
- abandonado/suspenso, sem valer — Wellington People Ports Authority de Freetown (2001-06-13): abandoned at 1-2 at half-time due to waterlogged pitch
- W.O./pontos para o mandante — Real Republicans de Freetown FC Kallon (s/d): bt
- W.O./pontos para o visitante — Bo Rangers Real Republicans de Freetown (s/d): lt

### 2005

- jogos incompletos (só os resultados que a página traz)
- a página só traz cinco jogos e a final (0-0, 6-5 nos pênaltis); a fase de grupos ("Group 2": East End Lions, Kallon FC e Mighty Blackpool) não tem a tabela
- corrigido — East End Lions x FC Kallon (None): a final foi em 7 ou 14 de agosto ("[Aug 7 or 14]"): fica sem data

### 2006

- jogos incompletos (só os resultados que a página traz)
- temporada 2005/06 (página sier06): só um jogo, o campeão (Kallon FC) e o vice (East End Lions)

### 2008

- A página põe o mesmo mandante nos dois turnos em quatro pares (Mighty Blackpool x FC Kallon, Diamond Stars x East End Lions, Old Edwardians x Golf Leopards e East End Lions x Mighty Blackpool) e em Wilberforce Strikers x East End Tigers; sem outra fonte (o ogol não tem a temporada), fica o mando da página.
- jogos incompletos (só os resultados que a página traz)
- temporada 2007/08 (página sier07, de março de 2007 a abril de 2008): a tabela final só com jogos e pontos (o Old Edwardians, 9º, com 42 pontos: "[?!]")
- W.O./pontos para o mandante — Mount Aureol Nepean Stars (2007-03-31): bt
- abandonado/suspenso, sem valer — Old Edwardians East End Lions (2007-05-27): abandoned at 0-1 due to bad light, replay Jul 4
- W.O./pontos para o mandante — Golf Leopards Wusum Stars (2007-06-29): bt
- W.O./pontos para o visitante — Golden Dragons FC Kallon (2007-06-30): lt
- abandonado/suspenso, sem valer — Mighty Blackpool Ports Authority de Freetown (2007-07-01): abandoned at 0-1 due to heavy rain
- W.O./pontos para o visitante — Diamond Stars Nepean Stars (2008-01-13): lt
- W.O./pontos para o mandante — Wilberforce Strikers Diamond Stars (2008-02-02): bt; data incerta
- W.O./pontos para o visitante — Wilberforce Strikers East End Tigers (s/d): lt
- decidido fora de campo — East End Lions East End Tigers (2008-03-22): Gem Stars dns; awarded  3-0
- decidido fora de campo — Old Edwardians East End Tigers (2008-03-29): Gem Stars dns; awarded 3-0
- decidido fora de campo — East End Tigers Golden Dragons (2008-04-05): Dragon dns; awarded 3-0

### 2009

- página sier09 (título 2008/09); turno único de março a julho de 2009; a tabela da página não conta os gols dos jogos que só têm o vencedor ("[*i] missing goals i matches")
- decidido fora de campo — Bo Rangers Golden Dragons (2009-04-20): awarded 0-3; originally 0-1
- W.O./pontos para o visitante — Kamboi Eagles FC Kallon (2009-05-29): lt
- W.O./pontos para o mandante — Ports Authority de Freetown Wusum Stars (2009-05-29): bt
- W.O./pontos para o mandante — Diamond Stars Golden Dragons (2009-05-29): bt
- W.O./pontos para o mandante — East End Lions Wilberforce Strikers (2009-05-31): bt
- W.O./pontos para o mandante — Mighty Blackpool Bo Rangers (s/d): bt; May/27-Jun/9 (dias incertos)
- W.O./pontos para o mandante — Mighty Blackpool Mount Aureol (s/d): bt; May/27-Jun/9 (dias incertos)
- W.O./pontos para o visitante — Real Republicans de Freetown Mighty Blackpool (2009-06-10): lt
- W.O./pontos para o mandante — Wilberforce Strikers Ports Authority de Freetown (s/d): bt; inferred
- W.O./pontos para o visitante — Wilberforce Strikers Bo Rangers (s/d): lt; inferred; or draw?
- W.O./pontos para o mandante — Ports Authority de Freetown Nepean Stars (s/d): bt; inferred
- W.O./pontos para o mandante — Golden Dragons Real Republicans de Freetown (s/d): bt; inferred; or draw?

### 2010

- A página (só com parte dos jogos, de notícias) põe o mesmo mandante duas vezes em oito pares, com placares diferentes (Wilberforce Strikers x Golden Dragons, Ports Authority x East End Lions, Ports Authority x Wilberforce Strikers, Old Edwardians x Wilberforce Strikers, East End Lions x FC Kallon, Bo Rangers x Old Edwardians, Bo Rangers x Ports Authority, Kamboi Eagles x East End Lions); sem outra fonte, ficam os dois. Quatro jogos escritos duas vezes com o mesmo placar saem (CORRIGE).
- jogos incompletos (só os resultados que a página traz)
- temporada 2009/10 (página sier2010, de outubro de 2009 a julho de 2010): só os três primeiros da tabela final; rebaixados o Golden Dragons e o Gem Stars
- corrigido — Bo Rangers x Nepean Stars (2010-03-17): o mesmo jogo escrito duas vezes na página (mesmo mandante, mesmo placar, 1-0, em 17 de março como Kakua Rangers); fica o primeiro (linha 196, 12 de março, como Bo Rangers), numa liga de turno e returno em que cada clube recebe o outro uma vez
- corrigido — Wilberforce Strikers x FC Kallon (None): o mesmo jogo escrito duas vezes na página (mesmo mandante, mesmo placar, 1-2, sem data); fica o primeiro (linha 116, dezembro de 2009), numa liga de turno e returno em que cada clube recebe o outro uma vez
- corrigido — Freetown City x FC Kallon (2010-05-16): o mesmo jogo escrito duas vezes na página (mesmo mandante, mesmo placar, 0-0, em 16 de maio); fica o primeiro (linha 296, 9 de maio), numa liga de turno e returno em que cada clube recebe o outro uma vez
- corrigido — Nepean Stars x Mighty Blackpool (2010-05-17): o mesmo jogo escrito duas vezes na página (mesmo mandante, mesmo placar, 0-1, em 17 de maio); fica o primeiro (linha 303, 14 de maio), numa liga de turno e returno em que cada clube recebe o outro uma vez
- W.O./pontos para o mandante — East End Tigers Freetown City (2009-10-30): bt
- W.O./pontos para o visitante — Nepean Stars Wusum Stars (2009-10-30): lt
- W.O./pontos para o mandante — Nepean Stars East End Tigers (2009-11-06): bt
- W.O./pontos para o mandante — Ports Authority de Freetown East End Lions (s/d): bt
- W.O./pontos para o visitante — Kamboi Eagles Wusum Stars (s/d): lt
- W.O./pontos para o mandante — Ports Authority de Freetown Wilberforce Strikers (s/d): bt
- W.O./pontos para o visitante — Real Republicans de Freetown Diamond Stars (s/d): lt
- abandonado/suspenso, sem valer — Nepean Stars Wilberforce Strikers (2010-04-09): abandoned due to rain
- não jogado — Wusum Stars Diamond Stars (2010-04-11): Wusum dns
- abandonado/suspenso, sem valer — Bo Rangers Wilberforce Strikers (2010-05-22)

### 2011

- sem ocorrências

### 2012

- temporada 2011/12 (página sier2012): só a tabela final, sem jogos

### 2013

- A tabela da página é a de 22 de setembro: os três jogos de depois (Diamond Stars 1-1 FC Johansen "[?!]" e RSLAF 3-0 FC Kallon em 25 de setembro e Diamond Stars 2-1 RSLAF em 20 de outubro, o jogo do título) não estão nela; por isso as linhas do RSLAF, do Diamond Stars, do FC Johansen e do FC Kallon têm 1 ou 2 jogos a menos que a soma. A classificação é a tabela da página, com o campeão em cima e sem vice.
- O Diamond Stars x FC Johansen aparece duas vezes com o mesmo mando (0-0 em 22/09 e 1-1 em 25/09, este com "[?!]" na página): ficam os dois.
- liga parada pelo boicote de 10 dos 14 clubes (protesto contra a exclusão de cinco candidatos às eleições da SLFA); retomada em 14 de setembro com a maior parte dos jogos cancelada; o Diamond Stars campeão ("title decided in final league match (possibly a playoff)", 2-1 no RSLAF em 20 de outubro); sem rebaixamento
- tabela publicada x jogos — sier2013:102: RSLAF tabela [10, 5, 3, 2, 18, 12] jogos [12, 6, 3, 3, 22, 14] — sobram 2 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — sier2013:102: Diamond Stars tabela [7, 4, 2, 1, 6, 2] jogos [9, 5, 3, 1, 9, 4] — sobram 2 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — sier2013:102: FC Johansen tabela [9, 3, 2, 4, 5, 9] jogos [10, 3, 3, 4, 6, 10] — sobram 1 jogo(s) do clube na fonte dos jogos
- tabela publicada x jogos — sier2013:102: FC Kallon tabela [6, 2, 3, 1, 10, 7] jogos [7, 2, 3, 2, 10, 10] — sobram 1 jogo(s) do clube na fonte dos jogos
- decidido fora de campo — Diamond Stars Ports Authority de Freetown (2013-07-17): awarded 3-0, Ports Authority dns

### 2014

- liga suspensa pelo surto de ebola depois do turno e abandonada; o East End Lions declarado campeão

### 2019

- O ogol põe a temporada um ano depois (janeiro a julho de 2020; a RSSSF e a Wikipédia: 2019): as datas do ogol são lidas com o ano corrigido (outras_fontes.DESLOCA_ANO).
- O ogol tem Mighty Blackpool 0-0 RSLAF em 21 de julho; a RSSSF diz que o jogo não foi jogado ("RSLAF dns", 26 de junho, "apparently not refixtured") e a tabela conta 23 jogos do Mighty Blackpool: fica a RSSSF.
- A página e o ogol põem o East End Lions como mandante nos dois jogos com o Freetown City (0-0 em 21/03 e 4-0 em 06/07); a tabela fecha com os dois: fica o mando da página.
- a primeira competição oficial depois de mais de quatro anos; o FC Johansen não se inscreveu; o Mighty Blackpool x RSLAF não foi jogado; ninguém caiu nem subiu
- ogol: 155 jogos casados (edição 154180 do ogol, 156 jogos)
- jogo do ogol sem par na RSSSF — Mighty Blackpool 0-0 RSLAF (2019-07-21, ogol:7963647)
- decidido fora de campo — Bo Rangers Freetown City (2019-03-17): awarded 0-3; abandoned at 1-1 in 2nd half due to crowd trouble
- não jogado — Mighty Blackpool RSLAF (2019-06-26): RSLAF dns

### 2020

- temporada 2019/20 (página sier2020) suspensa em 18 de março de 2020 pela Covid-19 e abandonada em 15 de julho: sem campeão, sem rebaixamento
- decidido fora de campo — Kamboi Eagles Mighty Blackpool (2020-01-12): awarded 3-0; abandoned at 2-0, Mighty Blackpool walked off
- decidido fora de campo — Bo Rangers FC Kallon (2020-01-19): awarded 3-0; originally 1-1, Kallon fielded ineligible player
- abandonado/suspenso, sem valer — Kamboi Eagles East End Lions (2020-02-01): abandoned at 1-0 in 78' due to crowd trouble

### 2021/22

- O ogol põe o turno (de abril a dezembro de 2021, antes e depois da parada pela Covid-19) em 2022: 75 jogos com o mesmo dia e mês e o ano 2022; a RSSSF lista os jogos em ordem, de 23 de abril de 2021 a 29 de maio de 2022 (a liga de 2021 começou depois da Division One de março de 2021, que dava o acesso a ela): fica a data da RSSSF (ler_rsssf.ANO_SEQUENCIAL). As rodadas "R1" e "R2" do ogol nesses jogos não valem (importar.OGOL_SEM_RODADA).
- Dois jogos do ogol ficam sem par: Bai Bureh Warriors 3-0 East End Lions e Kallon FC 3-0 Bo Rangers, os placares dados fora de campo (a RSSSF: abandonados em 0-1 e 2-0, "awarded 3-0"), com o ano 2022 no lugar de 2021.
- A página e o ogol põem o mesmo mandante nos dois jogos de Sierra Leone Police x Old Edwardians e de RSLAF x Sierra Leone Police; a tabela fecha com eles: fica o mando da página.
- ogol: 304 jogos casados (edição 166147 do ogol, 306 jogos)
- jogo do ogol sem par na RSSSF — Bai Bureh Warriors 3-0 East End Lions (2022-05-01, ogol:8750774)
- jogo do ogol sem par na RSSSF — Kallon FC 3-0 Bo Rangers (2022-06-09, ogol:8750831)
- data diferente no ogol — 75 jogos com o mesmo dia e mês e o ano 2022 no ogol (2021 na RSSSF); fica a da RSSSF
- decidido fora de campo — Bai Bureh Warriors East End Lions (2021-05-01): awarded 3-0; abandoned at 0-1 in 85' due to crowd trouble
- decidido fora de campo — FC Kallon Bo Rangers (2021-06-09): awarded 3-0; abandoned at 2-0 in 88' due to crowd trouble
- decidido fora de campo — Diamond Stars FC Kallon (2022-02-14): awarded 0-3; originally 2-1
- decidido fora de campo — Bo Rangers Ports Authority de Freetown (2022-03-05): awarded 3-0; originally 1-0, Ports Authority used ineligible player
- decidido fora de campo — Bo Rangers FC Kallon (2022-03-27): awarded 3-0; abandoned at 0-0 in 72' due to crowd trouble
- decidido fora de campo — Bai Bureh Warriors Ports Authority de Freetown (2022-04-02): awarded 3-0; originally 1-0

### 2022/23

- ogol: 306 jogos casados (edição 184231 do ogol, 306 jogos)
- decidido fora de campo — Ports Authority de Freetown Mighty Blackpool (2022-12-18): awarded 3-0, originally 1-1
- decidido fora de campo — Freetonians SLIFA Bai Bureh Warriors (2023-01-08): awarded 3-0, originally 1-2
- decidido fora de campo — FC Kallon Old Edwardians (2023-02-19): awarded 3-0; abandoned at 1-1 in second half after crowd attacked linesman
- decidido fora de campo — Luawa Kamboi Eagles (2023-05-07): awarded 3-0, originally 0-0
- abandonado/suspenso, sem valer — FC Kallon Wilberforce Strikers (2023-05-14): abandoned at 4-3 in second half due to crowd trouble
- decidido fora de campo — FC Kallon Wilberforce Strikers (2023-07-18): awarded 0-3, Kallon dns to play remaining minutes of May 14; jogo repetido (o primeiro foi suspenso)
- decidido fora de campo — Freetonians SLIFA Ports Authority de Freetown (2023-05-29): awarded 3-0; originally 0-2
- decidido fora de campo — Wilberforce Strikers Freetonians SLIFA (2023-07-08): awarded 3-0; originally 2-2, SLIFA fielded two unregistered players
- decidido fora de campo — Real Republicans de Freetown Mighty Blackpool (2023-07-10): awarded 3-0; abandoned at 0-0 due to violence against referees
- decidido fora de campo — FC Kallon Freetonians SLIFA (2023-07-22): awarded 0-3, Kallon dns

### 2023/24

- O ogol tem 0-0 em 4 jogos em que a RSSSF tem outro placar (jogos sem o resultado no ogol); a tabela da RSSSF fecha com os placares da RSSSF: ficam eles. No Diamond Stars x Bhantal (12/11/2023) a RSSSF tem 0-0 e o ogol 1-1; a tabela fecha com o 0-0.
- ogol: 306 jogos casados (edição 188365 do ogol, 306 jogos)
- placar diferente no ogol — Diamond Stars x Bhantal (2023-11-12): RSSSF 0-0, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — East End Lions x Freetown City (2023-12-24): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Luawa x Freetown City (2024-05-22): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Ports Authority de Freetown x Bai Bureh Warriors (2024-06-07): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Luawa x Bo Rangers (2024-06-08): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- decidido fora de campo — Wilberforce Strikers FC Kallon (2023-11-12): awarded 0-2; abandoned at 1-1 in 72' due to pitch invasion
- decidido fora de campo — Kahunla Rangers East End Lions (2023-12-31): awarded 0-2; originally 1-0; Kahunla fielded ineligible player
- decidido fora de campo — Bai Bureh Warriors Bullom Stars (2024-03-23): awarded 2-0; abandoned at 0-0 due to a dispute on whether a penalty should be retaken
- decidido fora de campo — Bai Bureh Warriors Wilberforce Strikers (2024-03-31): awarded 0-2; originally 1-1; award may have been revoked in July
- decidido fora de campo — Bai Bureh Warriors Freetown City (2024-04-14): awarded 2-0; originally 0-0; award may have been revoked in July
- abandonado/suspenso, sem valer — Freetown City Mighty Blackpool (2024-04-21): abandoned at 0-1 in 54' due to power cut
- decidido fora de campo — East End Lions Kahunla Rangers (2024-05-12): awarded 2-0, Kahunla dns
- decidido fora de campo — Freetonians SLIFA Kahunla Rangers (2024-06-12): awarded 2-0, Kahunla dns
- decidido fora de campo — FC Kallon Kholifa Stars (2024-06-22): awarded 2-0, Kholifa dns
- não jogado — Kholifa Stars Kahunla Rangers (2024-06-29): both forfeited; match declared void
- abandonado/suspenso, sem valer — Wilberforce Strikers Freetown City (2024-06-29): abandoned at 0-1 in 48' after City fan attacked referee

### 2024/25

- O ogol tem 0-0 em 11 jogos em que a RSSSF tem outro placar (jogos sem o resultado no ogol); a tabela da RSSSF fecha com os placares da RSSSF: ficam eles.
- Seis jogos de abril de 2025 têm no ogol a data marcada antes do adiamento (13 dias antes; em um, 26 dias): fica a da RSSSF.
- O ogol tem Old Edwardians 0-0 Abacha City em 1º de março: é o jogo abandonado com 1-0 aos 77 minutos e completado no dia seguinte (1-0, "[remaining 13']"), que a RSSSF traz nas duas linhas.
- ogol: 305 jogos casados (edição 193740 do ogol, 306 jogos)
- jogo do ogol sem par na RSSSF — Old Edwardians 0-0 Abacha City (2025-03-01, ogol:10820351)
- placar diferente no ogol — Ports Authority de Freetown x FC Kallon (2025-01-18): RSSSF 0-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Mighty Blackpool x Bo Rangers (2025-01-19): RSSSF 1-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Star Sport Academy x Bo Rangers (2025-01-26): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Mighty Blackpool x Star Sport Academy (2025-02-01): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Diamond Stars x Abacha City (2025-02-23): RSSSF 4-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Wilberforce Strikers x Old Edwardians (2025-02-23): RSSSF 0-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Luawa x East End Lions (2025-03-01): RSSSF 0-3, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Bai Bureh Warriors x Freetonians SLIFA (2025-03-01): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Wusum Stars x Freetown City (2025-03-02): RSSSF 2-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — FC Kallon x Bhantal (2025-03-15): RSSSF 0-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Wilberforce Strikers x Wusum Stars (2025-05-11): RSSSF 2-1, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Wilberforce Strikers x FC Kallon: RSSSF 2025-04-17, ogol 2025-03-22; fica a da RSSSF
- data diferente no ogol — Old Edwardians x Freetonians SLIFA: RSSSF 2025-04-18, ogol 2025-04-05; fica a da RSSSF
- data diferente no ogol — Ports Authority de Freetown x Mighty Blackpool: RSSSF 2025-04-18, ogol 2025-04-05; fica a da RSSSF
- data diferente no ogol — Bo Rangers x Bai Bureh Warriors: RSSSF 2025-04-19, ogol 2025-04-06; fica a da RSSSF
- data diferente no ogol — Abacha City x East End Lions: RSSSF 2025-04-19, ogol 2025-04-06; fica a da RSSSF
- data diferente no ogol — Star Sport Academy x Wusum Stars: RSSSF 2025-04-19, ogol 2025-04-06; fica a da RSSSF
- decidido fora de campo — Freetonians SLIFA FC Kallon (2025-01-05): awarded 0-2; abandoned at 1-0 due to pitch invasion by SLIFA manager
- decidido fora de campo — Diamond Stars Luawa (2025-01-19): awarded 2-0; abandoned at 2-0 at half-time, Luawa walked off
- decidido fora de campo — Star Sport Academy FC Kallon (2025-02-16): awarded 0-2, originally 3-3
- abandonado/suspenso, sem valer — Old Edwardians Abacha City (2025-03-01): abandoned at 1-0 in 77' after second power cut
- decidido fora de campo — Wilberforce Strikers Star Sport Academy (2025-03-08): awarded 0-2, originally 1-0
- decidido fora de campo — Freetonians SLIFA Diamond Stars (2025-04-01): awarded 2-0; originally 1-1, Diamond Stars fielded suspended player
- decidido fora de campo — Diamond Stars Star Sport Academy (2025-05-11): awarded 0-2; originally 1-0, Diamond Stars fielded four ineligible players
- decidido fora de campo — Luawa Diamond Stars (2025-05-18): awarded 2-0; originally 0-0, Diamond Stars fielded suspended player
- abandonado/suspenso, sem valer — Freetown City Diamond Stars (2025-07-23): abandoned at 1-1 early in second half due to heavy rain
- decidido fora de campo — Diamond Stars Mighty Blackpool (2025-07-31): awarded 0-2 (on Aug 21); originally 2-0
- decidido fora de campo — Wusum Stars FC Kallon (2025-07-31): awarded 2-0; abandoned at 0-0 at half-time due to heavy rain

### 2025/26

- Seis jogos do ogol ficam sem par: os adiados ("ADI", sem placar) de 4 e 6 de julho de 2026, que a RSSSF traz jogados nas datas novas.
- Bai Bureh Warriors x Kamboi Eagles (22/11/2025): a RSSSF tem 2-0 e o ogol 2-1; a tabela da RSSSF fecha com o 2-0. O East End Lions x Bullom Stars tem no ogol a data de 4 de julho (adiado) e na RSSSF a de 16 de julho.
- ogol: 300 jogos casados (edição 209733 do ogol, 306 jogos)
- jogo do ogol sem par na RSSSF — Star Sport Academy ADI Wusum Stars (2026-07-04, ogol:12023059)
- jogo do ogol sem par na RSSSF — Old Edwardians ADI Mount Aureol SLIFA (2026-07-04, ogol:12023060)
- jogo do ogol sem par na RSSSF — Bhantal ADI Kamboi Eagles (2026-07-04, ogol:12023063)
- jogo do ogol sem par na RSSSF — Bo Rangers ADI Mighty Blackpool (2026-07-04, ogol:12023064)
- jogo do ogol sem par na RSSSF — Kallon FC ADI Abacha City (2026-07-04, ogol:12023065)
- jogo do ogol sem par na RSSSF — Bai Bureh Warriors ADI Diamond Stars (2026-07-06, ogol:12023061)
- placar diferente no ogol — Bai Bureh Warriors x Kamboi Eagles (2025-11-22): RSSSF 2-0, ogol 2-1; fica o da RSSSF
- data diferente no ogol — East End Lions x Bullom Stars: RSSSF 2026-07-16, ogol 2026-07-04; fica a da RSSSF
- abandonado/suspenso, sem valer — Wusum Stars Bullom Stars (2026-05-21): abandoned at 0-1 at half-time due to torrential rain

