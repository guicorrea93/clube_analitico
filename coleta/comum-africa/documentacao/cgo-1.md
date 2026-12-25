# Campeonato Congolês (`cgo-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/cgo-1/pacote/`, do código `coleta/cgo-1/` e do relatório `docs/coleta/cgo-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 53, de 1961 a 2025; 21 sem jogos.
- **Jogos:** 3491 (3407 com placar); **gols:** 7657; **gols com autor:** 303 (4%); **cartões:** 0.
- **Clubes:** 92; **artilheiros:** 14 edições com artilheiro (16 linhas, com empates).
- **Classificação final:** 52 edições; **tabelas publicadas guardadas para conferência:** 357 linhas.
- **No banco:** sim; **último commit do pacote:** ccb16f587.
- **Observação da competição:** Campeonato nacional do Congo (Brazzaville) de 1961 a 2025, como a lista de campeões da RSSSF: 49 campeões e 4 edições sem campeão (1994, 2014 e 2015 abandonados; 2025, um torneio "ad hoc" abandonado); playoff entre os campeões regionais ou liga nacional, conforme o ano. Sem o campeonato do Moyen-Congo (1953 e 1958) e o Stanley Pool, de antes da independência.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional do Congo (Brazzaville) (cgo-1): de 1961 a 2025, como a lista de campeões da RSSSF.

Escopo (pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12; registrada em coleta/comum-africa/COMECE-AQUI.md): o
campeonato nacional desde a independência, como a lista da RSSSF (kongchamp.html, "since independence"): 49 campeões e
4 edições sem campeão (1994, abandonado pela guerra civil; 2014 e 2015, abandonados; 2025, o "ad hoc tournament"
abandonado), 53 edições. Os anos sem campeonato (1962-66, 1972, 1974, 1992-93, 1999) não são edição. Ficam de fora o
campeonato do Moyen-Congo (1953 e 1958, "prior to independence"), o Stanley Pool (1923-50), os regionais, a copa, a
supercopa e as divisões de baixo.

Formato: playoff entre os campeões regionais (1961 a 1977/78, 1995 a 2008, 2010 a 2012) ou liga nacional (1979 a 1991,
2009, 2013 em diante). Temporadas como a lista: ano civil, fora 1970/71, 1977/78, 1981/82, 1982/83, 2018/19, 2019/20,
2021/22, 2022/23 e 2023/24.

Fontes dos jogos por edição:
- trechos: [(página da RSSSF, linha inicial, linha final)]: cada página traz também a liga de Brazzaville (LIFOBRA), as
  ligas regionais, a copa e as repescagens; o trecho do campeonato nacional vai com as linhas de cada página.
- parcial: a classificação só com a ordem e os pontos ("Final Standings", 1979 a 1991; "Final Ranking" de 2002).
Pontos: como as tabelas da RSSSF contam (Edicao.pontos): 2-1-0 até 1991 (CGO1-007), 3-1-0 depois.
```

**Edições:** 53, de 1961 a 2025, como a lista de campeões da RSSSF (`kongchamp.html`, "since independence"): 49 campeões e 4 sem campeão (1994, 2014 e 2015 abandonados; 2025, o "ad hoc tournament" abandonado). Ano civil, fora 1970/71, 1977/78, 1981/82, 1982/83 e de 2018/19 a 2023/24. Pesquisa de 16/12/2026, aprovada pelo Guilherme em 16/12.

**Fontes:** RSSSF (lista de campeões, com o vice e, de 1967 a 1977/78, o 3º; página de cada temporada de 1976 em diante: jogos, tabelas, classificação só com pontos de 1979 a 1991); Wikipédia em inglês (lista de campeões, 2ª fonte); Soccerway (os jogos das poules de 2011 e 2012, que a RSSSF não traz, e a conferência dos jogos de 2013 em diante: a data que falta na RSSSF vem dele, o placar diferente vai na observação); Wikipédia fr (o artilheiro, só onde bate com o da RSSSF, D-75). O ogol não tem a liga.

**Clubes:** o nome mais usado (a RSSSF recente), com a cidade quando o nome se repete ("Inter Club de Brazzaville", "AS Cheminots de Pointe-Noire"). Regras em `coleta/cgo-1/clubes_cgo.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos); nos anos de grupos e fase final, a tabela da fase final abre a classificação. Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw", "tie") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 16.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (37): 1961, 1967, 1968, 1969, 1970/71, 1973, 1975, 1976, 1977/78, 1979, 1980, 1981/82, 1982/83, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1994, 1995, 1996, 1997, 1998, 2000, 2001, 2003, 2004, 2005, 2006, 2008, 2009, 2011, 2012.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 4 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 6 | 1 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 30 | 3% | 0% | 97% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 7 | 2 | 100% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 499 | 92% | 0% | 80% | 0% | 0% | 0% | 23% | 0.0 |
| 2010s | 11 | 2119 | 99% | 0% | 90% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 840 | 100% | 0% | 99% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1961: 2 clubes
- 1967 a 1977/78: 3 clubes
- 1979: 13 clubes
- 1980: 12 clubes
- 1981/82: 13 clubes
- 1982/83: 14 clubes
- 1983 a 1984: 10 clubes
- 1985 a 1990: 12 clubes
- 1991: 14 clubes
- 1994: 0 clubes
- 1995 a 1998: 2 clubes
- 2000: 3 clubes
- 2001: 9 clubes
- 2002: 15 clubes
- 2003: 16 clubes
- 2004: 7 clubes
- 2005 a 2006: 20 clubes
- 2007: 16 clubes
- 2008: 23 clubes
- 2009: 18 clubes
- 2010: 21 clubes
- 2011: 24 clubes
- 2012: 28 clubes
- 2013: 18 clubes
- 2014: 16 clubes
- 2015: 18 clubes
- 2016: 20 clubes
- 2017: 18 clubes
- 2018: 16 clubes
- 2018/19 a 2023/24: 14 clubes
- 2025: 21 clubes

**Pontos por vitória:**

- 1961 a 1991: 2
- 1994 a 2025: 3

**Nome oficial:**

- 1961 a 2012: Championnat National
- 2013 a 2025: Ligue 1

**Formato** (fases na ordem, do edicoes.csv):

- 1961 a 1975: sem jogos (só o campeão e o vice)
- 1976: mata-mata
- 1977/78: sem jogos (só o campeão e o vice)
- 1979 a 1981/82: sem jogos (só a classificação incompleta)
- 1982/83: jogos incompletos (só os resultados que a página traz)
- 1983 a 1987: sem jogos (só a classificação incompleta)
- 1988 a 1989: jogos incompletos (só os resultados que a página traz)
- 1990: sem jogos (só a classificação incompleta)
- 1991: jogos incompletos (só os resultados que a página traz)
- 1994: temporada não terminada
- 1995 a 1997: sem jogos (só o campeão e o vice)
- 1998: pontos corridos
- 2000: jogos incompletos (só os resultados conhecidos)
- 2001: pontos corridos + jogos de classificação + mata-mata
- 2002: 4 grupos + jogos de classificação + mata-mata
- 2003: jogos incompletos (faltam 4 jogos dos grupos A e B)
- 2004: mata-mata
- 2005: 4 grupos + jogos de classificação + mata-mata
- 2006: pontos corridos + mata-mata
- 2007: 2 grupos + jogos de classificação + mata-mata
- 2008: jogos incompletos (falta o Inter Club de Brazzaville x Engouali d'Ewo da poule D)
- 2009: jogos incompletos (falta 1 jogo, de Inter Club de Nkayi x JS Bougainvillées)
- 2010: fase final + mata-mata
- 2011 a 2012: jogos incompletos (o playoff do título pela RSSSF; das poules, só os jogos do fim da temporada, pelo Soccerway; a classificação é a das tabelas da RSSSF)
- 2013: pontos corridos
- 2014 a 2015: temporada não terminada
- 2016 a 2023/24: pontos corridos
- 2025: temporada não terminada

**Fases e grupos de cada edição com mais de uma fase:**

- 2001: Primeira fase (liga); Jogos de classificação (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002: Primeira fase (grupos, 4 grupos); Jogos de classificação (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2003: Primeira fase (grupos, 4 grupos); Jogos de classificação (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004: Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005: Primeira fase (grupos, 4 grupos); Jogos de classificação (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006: Primeira fase (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007: Primeira fase (grupos, 2 grupos); Jogos de classificação (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008: Primeira fase (grupos, 8 grupos); Desempate do grupo (mata_mata, jogo_unico); Jogos de classificação (liga); Quartas de final (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2010: Fase final (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2011: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2012: Primeira fase (grupos, 2 grupos); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 35 edições
- lista de campeões da RSSSF: 11 edições
- calculada com os jogos que a página traz: 6 edições

**Observações das edições:**

- 1961: a RSSSF só traz o campeão e o vice
- 1967: a RSSSF só traz o campeão e o vice
- 1968: a RSSSF só traz o campeão e o vice
- 1969: a RSSSF só traz o campeão e o vice
- 1970/71: a RSSSF só traz o campeão e o vice
- 1973: a RSSSF só traz o campeão e o vice
- 1975: a RSSSF só traz o campeão e o vice
- 1977/78: a RSSSF só traz o campeão e o vice
- 1979: a RSSSF só traz a classificação final com os pontos
- 1980: a RSSSF só traz a classificação final com os pontos
- 1981/82: a RSSSF só traz a classificação final com os pontos
- 1982/83: a RSSSF só traz a classificação final com os pontos
- 1983: a RSSSF só traz a classificação final com os pontos
- 1984: a RSSSF só traz a classificação final com os pontos
- 1985: a RSSSF só traz a classificação final com os pontos
- 1986: a RSSSF só traz a classificação final com os pontos
- 1987: a RSSSF só traz a classificação final com os pontos
- 1988: a RSSSF só traz a classificação final com os pontos
- 1989: a RSSSF só traz a classificação final com os pontos
- 1990: a RSSSF só traz a classificação final com os pontos
- 1991: a RSSSF só traz a classificação final com os pontos
- 1994: abandonado na metade (guerra civil), sem campeão; a página traz depois um torneio de copa ("precise name and status not known") com fase final: não é o campeonato e fica fora
- 1995: a RSSSF só traz o campeão e o vice
- 1996: a RSSSF só traz o campeão e o vice
- 1997: a RSSSF só traz o campeão e o vice
- 2005: sem vice: os dois finalistas (Saint Michel de Ouenzé e Diables Noirs) foram declarados perdedores depois dos distúrbios na final (abandonada aos 87', 2-2); título dado ao AS Police, vencedor do jogo do 3º lugar (decisão D-102)
- 2014: abandonado, sem campeão
- 2015: abandonado, sem campeão
- 2025: torneio "ad hoc" em duas zonas, organizado pela comissão ad hoc do ministério dos esportes; não reconhecido pela FECOFOOT, CAF e FIFA; abandonado, sem campeão

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Etoile du Congo de Brazzaville: 11
- Diables Noirs: 7
- CARA: 6
- AS Otohô: 6
- AC Léopards de Dolisie: 5
- Patronage Sainte-Anne: 2
- V.Club Mokanda: 2
- Inter Club de Brazzaville: 2
- Munisport: 2
- AS Police de Brazzaville: 2
- Saint Michel de Ouenzé: 2
- Kotoko Mfoa: 1
- AS Cheminots de Pointe-Noire: 1
- Sem campeão: 1994, 2014, 2015, 2025

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1961 | Diables Noirs | AS Cheminots de Pointe-Noire |
| 1967 | Etoile du Congo de Brazzaville | AC Léopards de Dolisie |
| 1968 | Patronage Sainte-Anne | Abeilles |
| 1969 | CARA | Abeilles |
| 1970/71 | V.Club Mokanda | CARA |
| 1973 | CARA | V.Club Mokanda |
| 1975 | CARA | AS Cheminots de Pointe-Noire |
| 1976 | Diables Noirs | V.Club Mokanda |
| 1977/78 | Etoile du Congo de Brazzaville | AS Cheminots de Pointe-Noire |
| 1979 | Etoile du Congo de Brazzaville | CARA |
| 1980 | Etoile du Congo de Brazzaville | CARA |
| 1981/82 | CARA | AS Cheminots de Pointe-Noire |
| 1982/83 | Kotoko Mfoa | Etoile du Congo de Brazzaville |
| 1983 | Etoile du Congo de Brazzaville | Telesport |
| 1984 | CARA | Etoile du Congo de Brazzaville |
| 1985 | Etoile du Congo de Brazzaville | Inter Club de Brazzaville |
| 1986 | Patronage Sainte-Anne | Diables Noirs |
| 1987 | Etoile du Congo de Brazzaville | Diables Noirs |
| 1988 | Inter Club de Brazzaville | Patronage Sainte-Anne |
| 1989 | Etoile du Congo de Brazzaville | Inter Club de Brazzaville |
| 1990 | Inter Club de Brazzaville | Patronage Sainte-Anne |
| 1991 | Diables Noirs | Etoile du Congo de Brazzaville |
| 1994 | — | — |
| 1995 | AS Cheminots de Pointe-Noire | Patronage Sainte-Anne |
| 1996 | Munisport | AS Cheminots de Pointe-Noire |
| 1997 | Munisport | Union Sport Mbingui |
| 1998 | V.Club Mokanda | Etoile du Congo de Brazzaville |
| 2000 | Etoile du Congo de Brazzaville | CS La Mancha |
| 2001 | Etoile du Congo de Brazzaville | CS La Mancha |
| 2002 | AS Police de Brazzaville | Etoile du Congo de Brazzaville |
| 2003 | Saint Michel de Ouenzé | CS La Mancha |
| 2004 | Diables Noirs | AS Police de Brazzaville |
| 2005 | AS Police de Brazzaville | — |
| 2006 | Etoile du Congo de Brazzaville | CS La Mancha |
| 2007 | Diables Noirs | AS Ponténégrine |
| 2008 | CARA | FC Bilombé |
| 2009 | Diables Noirs | AC Léopards de Dolisie |
| 2010 | Saint Michel de Ouenzé | AC Léopards de Dolisie |
| 2011 | Diables Noirs | AC Léopards de Dolisie |
| 2012 | AC Léopards de Dolisie | Diables Noirs |
| 2013 | AC Léopards de Dolisie | Diables Noirs |
| 2014 | — | — |
| 2015 | — | — |
| 2016 | AC Léopards de Dolisie | Diables Noirs |
| 2017 | AC Léopards de Dolisie | AS Otohô |
| 2018 | AS Otohô | CS La Mancha |
| 2018/19 | AS Otohô | Etoile du Congo de Brazzaville |
| 2019/20 | AS Otohô | Diables Noirs |
| 2021 | AS Otohô | Diables Noirs |
| 2021/22 | AS Otohô | Diables Noirs |
| 2022/23 | AS Otohô | Diables Noirs |
| 2023/24 | AC Léopards de Dolisie | AS Otohô |
| 2025 | — | — |

**Rebaixados marcados na classificação:** 51 em 23 edições (só onde a tabela publicada marca a queda); quem mais caiu: AC Léopards de Dolisie (4), V.Club Mokanda (3), US Comirail (2), US Saint-Pierre (2), JS Bougainvillées (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2009: Diables Noirs -2
- 2009: AC Léopards de Dolisie -1
- 2009: Etoile du Congo de Brazzaville -1
- 2009: V.Club Mokanda -2
- 2009: AS Cheminots de Pointe-Noire -2
- 2009: Inter Club de Nkayi -1
- 2014: Diables Noirs -1
- 2015: JS Talangaï -3
- 2015: Diables Noirs -2
- 2015: Tongo FC +1
- 2015: Nico-Nicoyé -3
- 2015: FC Bilombé +2
- 2015: CARA -1
- 2015: CS La Mancha +2
- 2017: Etoile du Congo de Brazzaville -1
- 2017: Diables Noirs -1
- 2017: FC Nathaly's -1
- 2017: Jeunes Fauves de Dolisie -1
- 2017: AS Kimbonguéla de Kinkala -1
- 2018: Etoile du Congo de Brazzaville -1
- 2019/20: Etoile du Congo de Brazzaville -1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/cgo-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 15)

- **kong02 · 29:** «[datas unknown, before Nov 7]» → «[dates unknown]»: cabeçalho de data sem dia ("before Nov 7"): os dois jogos de baixo ficam sem data
- **kong03 · 23:** «[Sep ?]» → «»: cabeçalho de data sem dia e sem jogo embaixo
- **kong03 · 61:** «3  0  0  2  4-28» → «3  0  0  3  4-28»: a página erra o V+E+D do Socobois (0-0-2 em 3 jogos); os 3 jogos dela são derrotas, 4-28 (CGO1-009)
- **kong05 · 78:** «[at complexe sportif Alphonse Massamba-Débat]» → «»: local dos dois jogos de baixo (vai na observação deles), não autor do AS Police 2-0 V.Club
- **kong09 · 702:** «[tba]» → «[date?]»: "tba": data do jogo de baixo não conhecida
- **kong2015 · 22:** «Halfway Table (May 14; based on known results):» → «Final Table (season abandoned after 17 rounds, May 14; based on known results):»: a temporada foi abandonada depois do 1º turno: a tabela da metade é a final
- **kong2015 · 316:** «Halfway Table (May 14; based on known results):» → «Final Table (season abandoned after 17 rounds, May 14; based on known results):»: a temporada foi abandonada depois do 1º turno: a tabela da metade é a final
- **kong08 · 907:** «Group A» → «Group 1A»: poule A do Groupe 1 (Pointe-Noire)
- **kong08 · 917:** «Group B» → «Group 1B»: poule B do Groupe 1 (Pointe-Noire)
- **kong08 · 925:** «Group C» → «Group 1C»: poule C do Groupe 1 (Pointe-Noire)
- **kong08 · 931:** «Group D» → «Group 1D»: poule D do Groupe 1 (Pointe-Noire)
- **kong08 · 940:** «Group A» → «Group 2A»: poule A do Groupe 2 (Brazzaville)
- **kong08 · 946:** «Group B» → «Group 2B»: poule B do Groupe 2 (Brazzaville)
- **kong08 · 955:** «Group C» → «Group 2C»: poule C do Groupe 2 (Brazzaville)
- **kong08 · 961:** «Group D» → «Group 2D»: poule D do Groupe 2 (Brazzaville)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 9)

- **2008 · kong08:867:** [grupo = 1A] jogo da poule A do Groupe 1 (Pointe-Noire); CARA de Djambala não compareceu
- **2008 · kong08:881:** [grupo = 1A] jogo da poule A do Groupe 1 (Pointe-Noire)
- **2008 · kong08:894:** [grupo = 1A] jogo da poule A do Groupe 1 (Pointe-Noire)
- **2008 · kong08:923:** [fase = Desempate do grupo, grupo = ] desempate da poule B do Groupe 1 ("Pointe-Noire Poule B Playoff")
- **1989 · kong89:33:** [nota = a página escreve "Kotoko de Mfoa"; a tabela de 12 tem o CS Kahounga, não o Kotoko (rebaixado em 1988 e na repescagem de acesso de 1989): decisão D-104 c] "Kotoko de Mfoa" = CS Kahounga (D-104 c)
- **1989 · kong89:40:** [nota = a página escreve "Kotoko de Mfoa"; a tabela de 12 tem o CS Kahounga, não o Kotoko (rebaixado em 1988 e na repescagem de acesso de 1989): decisão D-104 c] "Kotoko de Mfoa" = CS Kahounga (D-104 c)
- **1989 · kong89:51:** [nota = a página escreve "Kotoko de Mfoa"; a tabela de 12 tem o CS Kahounga, não o Kotoko (rebaixado em 1988 e na repescagem de acesso de 1989): decisão D-104 c] "Kotoko de Mfoa" = CS Kahounga (D-104 c)
- **1989 · kong89:59:** [nota = a página escreve "Kotoko de Mfoa"; a tabela de 12 tem o CS Kahounga, não o Kotoko (rebaixado em 1988 e na repescagem de acesso de 1989): decisão D-104 c] "Kotoko de Mfoa" = CS Kahounga (D-104 c)
- **1991 · kong91:13:** [nota = jogo decisivo do título: a última rodada, adiada duas vezes (o Etoile seria campeão com o empate)] "Final Match": jogo da liga, não uma final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 1)

- **2011:** Pigeon Vert: os jogos do Soccerway dão 2 empates (JS Bougainvillées 0-0 e AS Ponténégrine 1-1) e a tabela da RSSSF só 1 ("22 10 1 11 28-33 31", como a da Wikipédia fr): um desses placares é diferente numa das fontes; sem 3ª fonte, ficam os dois (o jogo do Soccerway e a tabela da RSSSF, que é a classificação)

### Identidade dos clubes

Regras em `coleta/cgo-1/clubes_cgo.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes do Congo (Brazzaville): cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado (a RSSSF recente), com a cidade quando o nome se repete no país ou em outro
  ("Inter Club de Brazzaville", "Inter Club de Dolisie", "AS Cheminots de Pointe-Noire", "AS Cheminots de Dolisie",
  "CARA" (Brazzaville) e "CARA de Djambala", "AS Police de Brazzaville");
- as páginas abreviam e mudam a grafia ("Etoile", "Diables", "Patronage", "Inter", "SMO", "JSB", "ASP", "EPB", "SUCO",
  "V. Club", "Mancha"): cada grafia na regra do clube; "Inter Club B/D/N" (2009) = de Brazzaville, Dolisie, Nkayi;
- o mesmo clube com outro nome é um só (decisão D-29 a): V.Club Mokanda = Victoria Club Mokanda = Vita Club Mokanda ("[includes
  Victoria Club]" na lista); CS La Mancha = Manchester ("Cercle Sportif La Mancha (aka Manchester)"); Tongo FC = Tongo FC
  Jambon = FC Jambon; AS Ponténégrine = ASP; JS Bougainvillées = JSB; Saint Michel de Ouenzé = SMO; Union Sport Mbingui =
  Union Sport = US Mbingui; AS Jeunesse Unie de Kintélé = AS JUK; Arc-en-Ciel Morandzambé = ACM;
- AS Kondzo = FC Kondzo (decisão D-103) e TP Zala = Arc-en-Ciel Morandzambé ("renamed", kong2010), nome de época no
  nomes_fonte; o "Abeilles [Lékana]" de 2003 é o Abeilles de Lékana (D-104 a);
- ficaram separados (sem fonte que os junte): Elecsport de Bouansa (1985 a 1991) e Elecsport de Nkayi (2003, 2005)
  (decisão D-104 b); Olympic de Nkayi, de Pokola, de Mouyondzi e Olympic Vision;
- "Olympic" e "CARA" sozinhos em 2002 e 2003: vão no Edicao.nomes.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** o campeonato do Moyen-Congo (1953 e 1958) e o Stanley Pool (1923-50), de antes da independência; os anos sem campeonato (1962-66, 1972, 1974, 1992-93, 1999); as ligas regionais (a de Brazzaville, LIFOBRA, e as departamentais), a copa, a supercopa, as divisões de baixo e as repescagens.
- **Edições sem jogos** (21): 1961, 1967, 1968, 1969, 1970/71, 1973, 1975, 1977/78, 1979, 1980, 1981/82, 1983, 1984, 1985, 1986, 1987, 1990, 1994, 1995, 1996, 1997.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Edições sem jogos: 1961 a 1977/78 (fora 1976, só a final) e 1995 a 1997 (só o campeão e o vice da lista; o 3º de 1967 a 1977/78); 1979 a 1991: só a classificação final com os pontos (os jogos de 1982/83, 1988, 1989 e 1991 em parte). Fonte que resolveria: o blog gabiotahotaho (fonte das páginas da RSSSF dos anos 1980), o arquivo da FECOFOOT ou o jornal La Semaine Africaine.
- Jogos incompletos (a página não traz todos): 2000, 2002, 2003, 2008, 2009 (um jogo), 2011 e 2012 (as poules com os jogos do Soccerway, incompletos). 1994: abandonado; o torneio de copa da mesma página fica fora.
- Cada página traz também a liga de Brazzaville (LIFOBRA), as ligas regionais, a copa e as repescagens: o trecho do campeonato nacional vai com as linhas de cada página (edicoes._TRECHO); conferir quando a RSSSF mudar a página.
- Autores dos gols em parte dos jogos (sobretudo nas finais); cartões, nenhum; artilheiros em 16 temporadas (duas fontes, D-75). O ogol não tem a liga; a Wikipédia en só tem a lista de campeões.
- Identidade a conferir: AS Kondzo (2006 a 2012) = FC Kondzo (2013 em diante), D-103; Elecsport de Bouansa e de Nkayi separados; V.Club Mokanda = Victoria Club = Vita Club; CS La Mancha = Manchester; Tongo FC = FC Jambon; "Olympic" sozinho é o de Nkayi (2002, 2003) ou o de Mouyondzi (2008); o "CARA" de 2002 é o de Djambala.
- Revisão de 24/12 (CGO1-001 a 027): feita (o CGO1-017 fica como está, pela D-104 b). Ficam: 2011, Pigeon Vert (o Soccerway tem 2 empates, a RSSSF 1); 2009: autores sem o lado ("Botalé 26, Mandé 48", "Rudy Guelord Bhebey Ndey 28") só no texto dos gols; 2004: os 4 clubes de Brazzaville "assumed" fora da classificação; as 103 datas e os 13 mandos diferentes do Soccerway ficam como na RSSSF. 2025: aviso "não reconhecido pela FECOFOOT, CAF e FIFA" (D-105). Fontes novas: o Soccerway (2011 e 2012) e 14 artigos da Wikipédia fr.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/cgo-1.md`):

- CGO1-001 (alta) A vice — 2005: kong05 l.86-92: "Final [Oct 2] SMO abd Diables Noirs [abandoned at 2-2 in 87' after riots]" + "NB: both finalists declared losers of the match after both sets of supporters had engaged in major crowd disturbances. Title 
- CGO1-002 (alta) B classificação (clube que falta) — 2011; 2012: kong2011 l.25 " 3 Ajax de Ouenzé  22 9 10 3 26-19 37" e kong2012 l.30 " 8 Ajax de Ouenzé  26 10 6 10 20-24 36 Excluded": a posição sem o ponto ("3 " e não "3.") não casa com o leitor da tabela (_LINHA_TAB exige "\d+[.)]"
- CGO1-003 (alta) B rebaixados (faltam) — 1984; 1986; 1989; 2010; 2012; 2013; 2017: kong84 l.20-25 "10.US Comirail Makabana ... Relegation Playoff" + "Léopard (Dolisie) beat US Comirail Makabana"; kong86 l.22 e l.30-31 "SUCO Nkayi beat Telesport"; kong89 l.70 e l.75-76 "Kotoko de Mfoa 1-1 2-1 Kronembour
- CGO1-004 (alta) B classificação (clubes da 2ª divisão) — 2015: kong2015 l.354-359: "Promotion Playoff [Dec 13, 2015] Pigeon Vert n/p TP Mystère" + "Promoted: Pigeon Vert": é a repescagem de acesso entre clubes da 2ª divisão, depois do fim da liga; a tabela da liga (l.16-38) tem 18 c
- CGO1-005 (media) B classificação — 2007: kong07 l.84 " 3.Club 57  6 2 3 1 11- 4  9  [Brazzaville]": 3º do grupo 1 com 9 pontos. O leitor da tabela lê "Club" e toma o "57" como número (o nome com algarismo não casa), e a linha some da tabelas_publicadas (o grupo
- CGO1-006 (media) B classificação (tabela não lida) — 2015: kong2015 l.16-38 "Halfway Table (May 14; based on known results)": a ordem é a dos pontos "[p:]" ("actual number of points (reportedly) obtained"): 2.Etoile 33, 3.JS Talangaï 35 [p:32], 4.Diables Noirs 33 [p:31], 7.Tongo
- CGO1-007 (media) C pontos por vitória — 1961 a 1991 (31 edições): a Wikipédia fr de cada temporada de 1979 a 1991 diz "Victoire : 2 points"; a soma dos pontos publicados é 2 x jogos em 1980 e 1983 a 1991 (ex.: 1985 264 = 2 x 132) e fica abaixo do mínimo de 3 pontos em 1979 (298 < 312);
- CGO1-008 (media) E clube errado nos jogos — 2002: kong02 l.24, 34, 42 ("Inter dEvo 0-5 Patronage", "Socobois 5-0 Patronage", "La Mancha 10-0 Patronage") e a tabela do grupo D l.69 "3.Patronage de Impfondo 3 1 0 2 5-15 3" (5-0, 0-5 e 0-10 = 5-15: são os jogos dele); o Pa
- CGO1-009 (media) E clube errado nos jogos — 2003: kong03 l.13 "Elecsport 0-0 Inter" e a tabela do grupo A l.42 "3.Inter Club 1 0 1 0 0-0 1 [Ouesso]": é o Inter Club de Ouesso (o de Brazzaville não jogou a 2003); a Wikipédia fr 2003 põe "Inter Club Ouesso" no grupo A. So
- CGO1-010 (media) C grupos — 2008: kong08 l.898-960: "Groupe 1 (Pointe-Noire)" Poules A-D e "Groupe 2 (Brazzaville)" Poules A-D, 8 poules de 2 a 3 clubes; l.917 "Pointe-Noire Poule B Playoff" é só ASP x TP Zala | SUGESTÃO: 8 grupos ("1A" a "1D" e "2A" a "
- CGO1-011 (media) C fase — 1991: kong91 l.9-12 "Final Match [Jun 22] ... NB: this match, decisive for the championship (Etoile would have taken it with a draw) was postponed twice; it was Diables Noirs' first league win over Etoile in 5 years": é um jog
- CGO1-012 (media) B classificação (clubes que não entraram) — 2025: kong2025 l.46-51 e l.240-242: "FC Kondzo declined to enter", "Bana Nouvelle Génération declined to enter", "AS Cheminots declined to enter", "Kouilou Football Académie declined to enter", "AS Ponténégrine declined to ent
- CGO1-013 (media) B classificação (D-74) — 2010: kong2010 l.18-62: "Première Phase" com as duas poules (a de Pointe-Noire com os pontos, a de Brazzaville com os 4 primeiros e "Other participants") + Dolisie (AC Léopards); l.64 "Deuxième Phase"; a Wikipédia fr 2010 diz 
- CGO1-014 (media) E identidade (renomeado) — 2008; 2009; 2010 a 2012: kong2010 l.25 "4.Arc-en-Ciel Morandzambé ... (ACM) [*]" e l.34 "[*] TP Zala were renamed Arc-en-Ciel Morandzambé": troca só de nome, na mesma cidade (Brazzaville). Pela D-29 a, é o mesmo clube | SUGESTÃO: um cadastro (Ar
- CGO1-015 (media) E identidade (decisão) — 2006 a 2025: a RSSSF usa os dois nomes na mesma temporada: kong2011 l.30 "8.AS Kondzo" (liga) e l.86 "CARA 0-0 FC Kondzo" (copa); kong2012 l.33 "11.AS Kondzo" e l.99 "CARA 3-2 FC Kondzo"; em 2012 o AS Kondzo não é "Excluded" (fica pa
- CGO1-016 (baixa) E identidade (decisão) — 2003: kong03 l.65 "4.Abeilles 3 0 0 3 2-12 0 [Lékana]" (Plateaux), ao lado de clubes marcados pela cidade; em 2002 o "FC Abeilles" é "(Pointe Noire)" (kong02 l.48) e em 2002 o representante dos Plateaux é o "CARA Lékana (Djamb
- CGO1-017 (baixa) E identidade (decisão) — 1985 a 1991; 2003; 2005: a RSSSF dá a cidade Nkayi em 2003 (kong03 l.41 "2.Elecsport ... [Nkayi]") e 2005 (kong05 l.35 "Elec Sport de Nkayi [Bouenza]"), e Bouansa nos anos 1980 ("Elecsport Bouansa", kong84 l.22); a Wikipédia fr 2003 liga o de 20
- CGO1-018 (baixa) E identidade (decisão) — 1989: kong89 l.30, 37, 48, 56 ("Kotoko de Mfoa 3-1 AS Cheminots", "AS Kronembourg 1-1 Kotoko de Mfoa"...) contra a tabela l.21 "9.Kahounga 22 19" (12 clubes, sem o Kotoko); o Kotoko caiu em 1988 (kong88 l.30) e voltou pela rep
- CGO1-019 (baixa) C jogos que faltam (D-78/D-88) — 2011; 2012: o Soccerway tem 100 jogos das poules em 2011 e 102 em 2012 (feed da página de resultados), que o pacote não tem; nas temporadas que os dois têm (2013 a 2025) bateu 1.321 de 1.338 placares com o pacote (revisao/CGO1/sw_x_
- CGO1-020 (baixa) B ordem dos eliminados (D-02) — 2010; 2011; 2012; 2025: D-02 A (eliminados da mesma fase pela pontuação). Herdado: é o CIV1-019 / LBY1-016 (mesmo código) | SUGESTÃO: ordenar pelos pontos (depois saldo e gols pró) os eliminados de cada fase; fonte: varredura (revisao/CGO1/varr
- CGO1-021 (baixa) C resultado especial — 2001; 2003; 2004; 2005; 2007; 2009; 2015; 2018: kong03 l.30 "Diables bt Abeilles" e l.66 "NB: w/o goals Diables-Abeilles" ("without goals": placar não conhecido, não W.O.); kong05 l.20-27 "Inferred Results ... bt"; a observação do próprio pacote diz "vitória ... sem p
- CGO1-022 (baixa) D autores e notas no texto dos gols — 2002; 2003; 2005; 2008; 2009; 2013; 2018: kong08 l.981-990 (autores na l.982, escalação e árbitro depois); kong02 l.26 "[datas unknown, before Nov 7]" é cabeçalho de data; kong03 l.20 "[Sep ?]"; kong05 l.75 "[at complexe sportif Alphonse Massamba-Débat]". Herdad
- CGO1-023 (baixa) C rodada e data herdadas — 2001; 2002; 2003; 2007; 2008; 2010: kong03 l.68-86 e kong08 l.962-981: "Quarterfinals", "Semifinals", "Final" sem rodada; kong02 l.26 "[datas unknown, before Nov 7]" (a data desses 2 jogos não é conhecida). Herdado: LBY1-017 / RC5-083 (cabeçalho que não ze
- CGO1-024 (baixa) C placar, mando e data (sem 3ª fonte) — 2013 a 2025: Soccerway, 2013 a 2025: 1.338 jogos casados, 1.321 placares iguais, 1.235 datas iguais; as diferenças de placar "also reported" a própria RSSSF registra (2014 4, 2016 2, 2013 1); as tabelas da RSSSF fecham com o pacote n
- CGO1-025 (baixa) D artilheiros (D-75) — 1979; 1980; 1982/83; 1983; 1984; 1985; 1986; 1990; 1991; 2002; 2008; 2009; 2016; 2017: a RSSSF tem "Topscorer(s)" e a Wikipédia fr (infobox "meilleur buteur") dá o mesmo jogador e os mesmos gols em 14 temporadas (revisao/CGO1/artilheiros.txt): ex. 1979 Gaspard Ngouété e Joseph Wamba 16; 1982/83 Daniel Ebom
- CGO1-026 (baixa) D autores (grafia) — 2002 a 2012: grafias da própria RSSSF (kong09, kong2010, kong2012), jogo a jogo | SUGESTÃO: uma grafia por jogador (a mais completa) num dicionário de jogadores; fonte: https://www.rsssf.org/tablesk/kong09.html ; mexer em: coleta/cgo
- CGO1-027 (baixa) B classificação (participantes conhecidos) — 1976; 2004; 2005; 2006: kongchamp.html "1976 Diables Noirs bt Vita Club Mokanda — AC Léopards de Dolisie" (3º); kong04 l.13-18; kong06 l.13-39; kong05 l.31-57 (grupos A-D, 5 clubes cada) | SUGESTÃO: 1976 com o 3º da lista (como 1967 a 1977/78);

## 10. Arquivos e comandos

Código em `coleta/cgo-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional do Congo (Brazzaville) para data/coleta/cgo-1/rsssf/: a lista de |
| `baixar_wikipedia.py` | Baixa da Wikipédia em inglês (wikitexto, pela API) o artigo da liga ("Congo Ligue 1") e o de cada temporada |
| `clubes_cgo.py` | Identidade dos clubes do Congo (Brazzaville): cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional do Congo (Brazzaville) (cgo-1): de 1961 a 2025, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta da 1ª divisão do Congo (Brazzaville), edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional do Congo (Brazzaville) e grava o pacote em data/coleta/cgo-1/pacote/ e o |
| `ler_rsssf.py` | Lê os jogos de cada edição: trechos das páginas da RSSSF (data/coleta/cgo-1/rsssf/) com o leitor comum (rsssf_africa), |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN, que não tem a liga egípcia). |
| `soccerway.py` | Soccerway (2ª fonte dos jogos do Congo, 2011 a 2025): o feed de resultados embutido na página |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/cgo-1/wikipedia/en_<temporada>.txt). A |

- Fontes baixadas: `data/coleta/cgo-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`.
- Pacote: `data/coleta/cgo-1/pacote/`; relatório: `docs/coleta/cgo-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/cgo-1/baixar_rsssf.py
python coleta/cgo-1/baixar_wikipedia.py
python coleta/cgo-1/importar.py
python coleta/cgo-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py cgo-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

