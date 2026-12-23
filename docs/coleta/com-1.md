# Campeonato Comorense (1ª divisão) — coleta de dados

Gerado por `python coleta/com-1/importar.py`. Pacote em `data/coleta/com-1/pacote/`.

**Edições:** 34, de 1979/80 a 2025/26, os títulos conhecidos da lista de campeões da RSSSF (`comochamp.html`, "Number of Known Titles (34)"): todas com campeão. Rótulos como a lista: duas metades até 2003/04, ano civil de 2005 a 2019 e duas metades de 2019/20 em diante (as páginas de 2020 a 2026 dizem "Championnat des Comores 2020" ... "2026"). Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12 (opção A em todas as decisões).

**Decisões do Guilherme (23/12, opção A em todas):** os anos com o campeão "not known" ficam de fora; 1997/98 fica de fora, como na RSSSF (a Wikipédia en, fr e pt e o ogol dão a US Zilimadjou); 2003/04: Belle Lumière campeã, como a lista da RSSSF (a página como04, a Wikipédia en e o ogol dão o Elan Club); 1992/93 entra com a US Zilimadjou, com a nota da RSSSF ("unclear whether 1993 title was official"); 2005 entra só com o campeão (Coin Nord), sem a "Coupe de Champions 2005"; só a fase nacional (o torneio entre os campeões das ilhas), sem as ligas das ilhas; a tabela "Championnat des Comores 1999/00" fica de fora; 2006 entra com o único jogo (a final), como incompleta; 2018: a dedução de 3 pontos e o desempate dado 0-3 ao Volcan entram; rótulos como a lista da RSSSF.

**Fora do pacote:** 1980/81 a 1984/85, 1986/87 a 1988/89, 1993/94, 1996/97, 1997/98, 1999/00 e 2002/03 (campeão "not known"), 2026/27 (em andamento), as ligas das ilhas, a Coupe des Comores, as copas das ilhas e os torneios.

**Fontes:** RSSSF (lista de campeões, com o vice só em 1992/93; a fase nacional das páginas de temporada: de 1979/80 a 1998/99 não há página, de 2000/01 a 2005 só o campeão, 2006 só a final, de 2007 em diante todos os jogos); ogol (Campeonato das Ilhas Comores: os jogos de 2016 a 2022/23, para conferir data e placar); Wikipédia (a lista de campeões em inglês, 2ª fonte do campeão; o palmarès em francês, 3ª fonte; as tabelas dos artigos de temporada em inglês de 2016 a 2019, 3ª fonte da tabela).

**Clubes:** o nome mais usado pela RSSSF recente, com a cidade nos nomes genéricos ou repetidos ("Coin Nord de Mitsamiouli", "Etoile d'Or de Mirontsy"); a região é a ilha. Regras em `coleta/com-1/clubes_com.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos, com a dedução de 2018); nos anos de mata-mata (2006 a 2008 e 2013), calculada (fase alcançada), com o campeão da lista em 1º e o finalista em 2º.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1979/80 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Coin Nord de Mitsamiouli | sem jogos (só o campeão) |
| 1985/86 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Coin Nord de Mitsamiouli | sem jogos (só o campeão) |
| 1989/90 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Coin Nord de Mitsamiouli | sem jogos (só o campeão) |
| 1990/91 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Etoile du Sud de Foumbouni | sem jogos (só o campeão) |
| 1991/92 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Etoile du Sud de Foumbouni | sem jogos (só o campeão) |
| 1992/93 | 2 | 0 (0) | 0 | 0 | 0 / 0 | US Zilimadjou | sem jogos (só o campeão e o vice) |
| 1994/95 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Elan Club de Mitsoudjé | sem jogos (só o campeão) |
| 1995/96 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Elan Club de Mitsoudjé | sem jogos (só o campeão) |
| 1998/99 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Volcan Club de Moroni | sem jogos (só o campeão) |
| 2000/01 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Coin Nord de Mitsamiouli | sem jogos (só o campeão) |
| 2001/02 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Fomboni FC | sem jogos (só o campeão) |
| 2003/04 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Belle Lumière de Djoiezi | sem jogos (só o campeão) |
| 2005 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Coin Nord de Mitsamiouli | sem jogos (só o campeão) |
| 2006 | 2 | 1 (1) | 3 | 0 | 0 / 0 | AJSM Mutsamudu | só a final (a página não traz outros jogos da fase nacional) |
| 2007 | 4 | 4 (4) | 12 | 0 | 0 / 0 | Coin Nord de Mitsamiouli | mata-mata |
| 2008 | 4 | 3 (3) | 7 | 0 | 0 / 0 | Etoile d'Or de Mirontsy | mata-mata |
| 2009 | 3 | 6 (6) | 22 | 14 | 1 / 0 | Apaches Club de Mitsamiouli | pontos corridos |
| 2010 | 3 | 6 (6) | 18 | 14 | 1 / 0 | Elan Club de Mitsoudjé | pontos corridos |
| 2011 | 3 | 6 (6) | 8 | 5 | 1 / 0 | Coin Nord de Mitsamiouli | pontos corridos |
| 2012 | 3 | 6 (6) | 16 | 3 | 1 / 0 | Djabal FC | pontos corridos |
| 2013 | 2 | 2 (2) | 3 | 3 | 0 / 0 | Komorozine de Domoni | mata-mata |
| 2014 | 3 | 6 (6) | 17 | 0 | 1 / 0 | Fomboni FC | pontos corridos |
| 2015 | 3 | 6 (6) | 12 | 0 | 1 / 0 | Volcan Club de Moroni | pontos corridos |
| 2016 | 3 | 6 (6) | 13 | 0 | 1 / 0 | Ngaya Club | pontos corridos |
| 2017 | 3 | 6 (6) | 16 | 0 | 1 / 0 | Ngaya Club | pontos corridos |
| 2018 | 3 | 7 (7) | 16 | 2 | 1 / 0 | Volcan Club de Moroni | pontos corridos + desempate |
| 2019 | 3 | 3 (3) | 10 | 0 | 1 / 0 | Fomboni FC | pontos corridos |
| 2019/20 | 3 | 3 (3) | 6 | 0 | 1 / 0 | US Zilimadjou | pontos corridos |
| 2020/21 | 3 | 3 (3) | 10 | 10 | 1 / 0 | US Zilimadjou | pontos corridos |
| 2021/22 | 3 | 3 (3) | 4 | 2 | 1 / 0 | Volcan Club de Moroni | pontos corridos |
| 2022/23 | 3 | 3 (3) | 9 | 0 | 1 / 0 | Djabal FC | pontos corridos |
| 2023/24 | 3 | 3 (3) | 9 | 2 | 1 / 0 | US Zilimadjou | pontos corridos |
| 2024/25 | 3 | 3 (3) | 8 | 0 | 1 / 0 | US Zilimadjou | pontos corridos |
| 2025/26 | 3 | 3 (3) | 5 | 0 | 1 / 0 | Fomboni FC | pontos corridos |

## Conferência e correções, edição a edição

### 1979/80

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1985/86

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1989/90

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1990/91

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1991/92

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1992/93

- Campeão: US Zilimadjou, como a lista da RSSSF (que conta o título entre os 34 conhecidos), a Wikipédia en e fr e o ogol; a própria RSSSF diz "unclear whether 1993 title was official" (decisão do Guilherme, 23/12: entra, com a nota). A Wikipédia pt não dá campeão.
- a RSSSF não tem a página da temporada: só o campeão (US Zilimadjou) e o vice (Faigaffe Club) da lista; a RSSSF diz "unclear whether 1993 title was official" e "US Zilimadjou reportedly won the national title for the first time in 2020"

### 1994/95

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1995/96

- a RSSSF não tem a página da temporada: só o campeão da lista

### 1998/99

- Campeão: Volcan Club, como a lista da RSSSF, a Wikipédia en e o ogol; a Wikipédia fr ("1998-2000 Inconnu") e a pt não dão campeão.
- a RSSSF não tem a página da temporada: só o campeão da lista
- a Wikipédia fr não dá o campeão (RSSSF: Volcan Club de Moroni)

### 2000/01

- a página só dá o campeão ("Champions 2000/01: Coin Nord"), sem jogos da fase nacional (as copas e os torneios da página ficam de fora)

### 2001/02

- a página só dá os participantes da fase nacional (Fomboni Club, Volcan Club e Citadelle FC) e o campeão ("Winners: Fomboni Club"), sem jogos

### 2003/04

- Divergência de campeão que fica: a lista da RSSSF dá a Belle Lumière ("other source: Elan Club"), como a Wikipédia fr; a página como04 da própria RSSSF ("Champions: Elan Club (other source: Belle Lumière)"), a Wikipédia en e o ogol dão o Elan Club; a pt não dá campeão. Fica a lista da RSSSF (decisão do Guilherme, 23/12), que diz também que o Elan "won the above 3 championships and no others" (1994/95, 1995/96 e 2010).
- os três campeões das ilhas (Elan Club, Belle Lumière e Etoile d'Or) jogaram em Moroni no fim de julho de 2004, sem jogos na página; campeão: Belle Lumière, como a lista da RSSSF
- campeão diferente na Wikipédia: Elan Club de Mitsoudjé (RSSSF: Belle Lumière de Djoiezi)

### 2005

- Campeão: Coin Nord, como a lista da RSSSF, a Wikipédia en, fr e pt e o ogol; a página dá "other sources: Elan Club or Chirazienne". A "Coupe de Champions 2005" entre os campeões das ilhas (Djoiezi, 23 a 27/12/2005: Belle Lumière x Chirazienne, Volcan Club 1-0 Belle Lumière e a final Chirazienne 1-0 Volcan) fica de fora (decisão do Guilherme, 23/12): o Volcan aparece como campeão de Ngazidja "[??]" (pela lista das ilhas, foi o Coin Nord) e a nota diz que o torneio também foi dado como final da Coupe des Comores.
- a página só dá o campeão ("Winners: Coin Nord [other sources: Elan Club or Chirazienne]"); a "Coupe de Champions 2005" da página (Djoiezi, dezembro de 2005, vencida pela Chirazienne) fica de fora

### 2006

- só a final (a página não traz outros jogos da fase nacional)
- a página só traz a final (AJSM 2-1 Fomboni Club, 11/11/2006); o Elan Club, campeão de Ngazidja, é citado como participante mas não aparece jogando

### 2007

- Disputa do 3º lugar: Fomboni Club 1-0 Ngazi Sport em campo, mas o jogo foi dado ao Ngazi (o Fomboni usou jogador irregular): entra como W.O. para o Ngazi, sem placar dado (a página não traz).
- corrigido — Fomboni FC x Ngazi Sport de Mirontsy (2007-11-28): o jogo foi dado ao Ngazi ("awarded to Ngazi; originally 1-0 but Fomboni used ineligible player"): pontos para o Ngazi Sport, sem placar dado; o 1-0 de campo fica na observação
- W.O./pontos para o visitante — Fomboni FC Ngazi Sport de Mirontsy (2007-11-28): awarded to Ngazi; originally 1-0 but Fomboni used ineligible player

### 2008

- Sem disputa do 3º lugar: a ordem do 3º (Fomboni FC, empate na semifinal, eliminado nos pênaltis) e do 4º (Ouragan Club de Bangoma, derrota na semifinal) é a calculada.
- o Mwali, como sede, teve dois clubes: o Fomboni Club (campeão da ilha) e o Ouragan de Bangoma (vice)

### 2009

- sem ocorrências

### 2010

- sem ocorrências

### 2011

- sem ocorrências

### 2012

- sem ocorrências

### 2013

- a liga do Mwali foi abandonada depois de duas rodadas e a ilha não teve representante: a fase nacional foi só a ida e a volta entre AS Komorozine e Enfants des Comores

### 2014

- sem ocorrências

### 2015

- sem ocorrências

### 2016

- o jogo Fomboni Club x Steal Nouvel (13/11) não foi jogado ("n/p"); a tabela da página conta 5 jogos
- ogol: 5 jogos casados (edição 102736 do ogol, 5 jogos)
- não jogado — Fomboni FC Steal Nouvel de Sima (2016-11-13)

### 2017

- o Ngaya Club entrou como campeão de Ngazidja de 2016 (o título de 2017 da ilha não foi dado)
- ogol: 6 jogos casados (edição 120651 do ogol, 6 jogos)

### 2018

- A tabela publicada põe o Fomboni FC em 1º e o Volcan Club sem posição, os dois com 5 pontos (8 menos 3): o título foi decidido no desempate (Fomboni 0-3 Volcan, dado: o Fomboni não apareceu), e o Volcan fica em 1º e o Fomboni em 2º. A Wikipédia en tem a mesma tabela, com a dedução.
- o Fomboni FC e o Volcan Club perderam 3 pontos cada por feitiçaria ("witchcraft practices") e empataram no 1º lugar; o desempate (17/10) foi dado 0-3 ao Volcan (o Fomboni não apareceu)
- ogol: 7 jogos casados (edição 127875 do ogol, 7 jogos)
- decidido fora de campo — Fomboni FC Volcan Club de Moroni (2018-10-17): awarded 0-3, Fomboni dns

### 2019

- ogol: 3 jogos casados (edição 140262 do ogol, 3 jogos)

### 2019/20

- ogol: 3 jogos casados (edição 154082 do ogol, 3 jogos)

### 2020/21

- ogol: 3 jogos casados (edição 162536 do ogol, 3 jogos)

### 2021/22

- ogol: 3 jogos casados (edição 166118 do ogol, 3 jogos)

### 2022/23

- ogol: 3 jogos casados (edição 184181 do ogol, 3 jogos)

### 2023/24

- sem ocorrências

### 2024/25

- sem ocorrências

### 2025/26

- sem ocorrências

