# Campeonato Somali (1ª divisão) — coleta de dados

Gerado por `python coleta/som-1/importar.py`. Pacote em `data/coleta/som-1/pacote/`.

**Edições:** 48, de 1967 a 2025/26, como a lista de campeões da RSSSF (`somachamp.html`, "Number of Titles (48 (since 1967); possibly 2 missing)"): todas com campeão. Temporadas: os rótulos da lista (ano civil de 1967 a 1971, duas metades de 1971/72 a 1980/81, ano civil de 1982 a 2003, 2004/06, e de 2007 em diante como a lista). Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Decisões do Guilherme (24/12, opção A):** começa em 1967 (a era colonial italiana e a tutela da ONU ficam de fora); 2002 (sem liga "própria") entra só com o campeão Elman; 2004/06 é uma edição só, com os jogos da página e a tabela final; 2008/09 (campeão "not known") fica de fora; 2003 só com a tabela final e 2009/10 só com o campeão; o Mogadishu City Club é um clube só (Conis, Banaadir Telecom, Banaadir SC e o Mogadishu Municipality); o Heegan e o Somali Police são clubes separados; o play-off do título de 2021 entra como jogo decidido fora de campo, a favor do Horseed.

**Fora do pacote:** a era colonial (1933 a 1946/47) e a tutela da ONU (1950/51 a 1959/60); 1961-66, 1974/75 e 2008/09 (campeão desconhecido); 1991-93 e 1996-97 (não jogados); a 2026/27; os resultados soltos de 2002, de 2003 e do Feynuus em 2009/10; o amistoso do Elman de maio de 2006; as copas, a 2ª e a 3ª divisões, os torneios entre estados e regiões e as ligas de Puntland e de Jubbaland.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: 2003 só com a tabela final, 2004/06 com parte dos jogos, a temporada inteira de 2011 em diante); ogol (Liga Somália: os jogos de 2013/14, 2018, 2019, 2019/20, 2021, 2022 e 2023/24 a 2025/26, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão) e os artigos de temporada em francês (as tabelas, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/som-1/clubes_som.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1994, nos anos só com o campeão). Jogo com só o vencedor conhecido ("bt") entra sem placar; jogo dado fora de campo ("awd") entra com o placar dado.

| Temporada | Clubes | Jogos (esperados) | Gols | c/ autor | Tabelas ok / div. | Campeão | Formato |
|---|---|---|---|---|---|---|---|
| 1967 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Somali Police | sem jogos (só o campeão) |
| 1968 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Hoga | sem jogos (só o campeão) |
| 1969 | 1 | 0 (0) | 0 | 0 | 0 / 0 | LLPP Jeenyo | sem jogos (só o campeão) |
| 1970 | 1 | 0 (0) | 0 | 0 | 0 / 0 | LLPP Jeenyo | sem jogos (só o campeão) |
| 1971 | 1 | 0 (0) | 0 | 0 | 0 / 0 | LLPP Jeenyo | sem jogos (só o campeão) |
| 1971/72 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horseed | sem jogos (só o campeão) |
| 1972/73 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horseed | sem jogos (só o campeão) |
| 1973/74 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horseed | sem jogos (só o campeão) |
| 1975/76 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mogadishu City Club | sem jogos (só o campeão) |
| 1976/77 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horseed | sem jogos (só o campeão) |
| 1977/78 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horseed | sem jogos (só o campeão) |
| 1978/79 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horseed | sem jogos (só o campeão) |
| 1979/80 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Horseed | sem jogos (só o campeão) |
| 1980/81 | 1 | 0 (0) | 0 | 0 | 0 / 0 | LLPP Jeenyo | sem jogos (só o campeão) |
| 1982 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wagad | sem jogos (só o campeão) |
| 1983 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Madbacadda | sem jogos (só o campeão) |
| 1984 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Marine Club (Mogadíscio) | sem jogos (só o campeão) |
| 1985 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wagad | sem jogos (só o campeão) |
| 1986 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mogadishu City Club | sem jogos (só o campeão) |
| 1987 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wagad | sem jogos (só o campeão) |
| 1988 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Wagad | sem jogos (só o campeão) |
| 1989 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mogadishu City Club | sem jogos (só o campeão) |
| 1990 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Gaadiidka | sem jogos (só o campeão) |
| 1994 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Morris Supplies | sem jogos (só o campeão) |
| 1995 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Alba (Somália) | sem jogos (só o campeão) |
| 1998 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dekedda | sem jogos (só o campeão) |
| 1999 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mogadishu City Club | sem jogos (só o campeão) |
| 2000 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Elman | sem jogos (só o campeão) |
| 2001 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Elman | sem jogos (só o campeão) |
| 2002 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Elman | sem jogos (só o campeão) |
| 2003 | 8 | 0 (0) | 0 | 0 | 0 / 0 | Elman | sem jogos (só a classificação incompleta) |
| 2004/06 | 8 | 39 (39) | 98 | 4 | 1 / 0 | Mogadishu City Club | pontos corridos |
| 2007 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Dekedda | sem jogos (só o campeão) |
| 2009/10 | 1 | 0 (0) | 0 | 0 | 0 / 0 | Mogadishu City Club | sem jogos (só o campeão) |
| 2011 | 8 | 58 (58) | 145 | 0 | 1 / 0 | Elman | pontos corridos + desempate |
| 2012 | 8 | 56 (56) | 145 | 0 | 1 / 0 | Elman | pontos corridos |
| 2013/14 | 8 | 56 (56) | 185 | 0 | 1 / 0 | Mogadishu City Club | pontos corridos |
| 2014/15 | 10 | 91 (91) | 256 | 0 | 1 / 0 | Heegan | pontos corridos + desempate |
| 2015/16 | 10 | 90 (90) | 256 | 0 | 1 / 0 | Mogadishu City Club | pontos corridos |
| 2016/17 | 10 | 90 (90) | 262 | 0 | 1 / 0 | Dekedda | pontos corridos |
| 2018 | 10 | 90 (90) | 281 | 0 | 1 / 0 | Dekedda | pontos corridos |
| 2019 | 10 | 90 (90) | 252 | 0 | 1 / 0 | Dekedda | pontos corridos |
| 2019/20 | 10 | 90 (90) | 288 | 0 | 1 / 0 | Mogadishu City Club | pontos corridos |
| 2021 | 10 | 91 (91) | 244 | 0 | 1 / 0 | Horseed | pontos corridos + desempate |
| 2022 | 12 | 76 (76) | 233 | 0 | 1 / 0 | Gaadiidka | pontos corridos |
| 2023/24 | 12 | 132 (132) | 400 | 0 | 1 / 0 | Dekedda | pontos corridos |
| 2024/25 | 12 | 132 (132) | 454 | 0 | 1 / 0 | Mogadishu City Club | pontos corridos |
| 2025/26 | 12 | 132 (132) | 491 | 0 | 1 / 0 | Gaadiidka | pontos corridos |

## Conferência e correções, edição a edição

### 1967

- a RSSSF só traz o campeão (não há página da temporada)

### 1968

- a RSSSF só traz o campeão (não há página da temporada)

### 1969

- a RSSSF só traz o campeão (não há página da temporada)

### 1970

- a RSSSF só traz o campeão (não há página da temporada)

### 1971

- a RSSSF só traz o campeão (não há página da temporada)

### 1971/72

- a RSSSF só traz o campeão (não há página da temporada)

### 1972/73

- a RSSSF só traz o campeão (não há página da temporada)

### 1973/74

- a RSSSF só traz o campeão (não há página da temporada)

### 1975/76

- O ogol rotula as edições antigas com um ano de deslocamento (o seu "1974/75", com o Mogadiscio Municipality campeão, é esta 1975/76; o "1967/68" é a 1968; o "2010/11" é a 2011): o ogol não tem jogos de nenhuma delas.
- a RSSSF só traz o campeão (não há página da temporada); o mesmo título do Mogadishu Municipality é "1975" nas Wikipédias en e fr e "1974/75" no ogol (a RSSSF dá a 1974/75 como "unknown")

### 1976/77

- a RSSSF só traz o campeão (não há página da temporada)

### 1977/78

- a RSSSF só traz o campeão (não há página da temporada)

### 1978/79

- a RSSSF só traz o campeão (não há página da temporada)

### 1979/80

- a RSSSF só traz o campeão (não há página da temporada)

### 1980/81

- a RSSSF só traz o campeão (não há página da temporada)

### 1982

- a RSSSF só traz o campeão (não há página da temporada)

### 1983

- a RSSSF só traz o campeão (não há página da temporada)

### 1984

- a RSSSF só traz o campeão (não há página da temporada)

### 1985

- a RSSSF só traz o campeão (não há página da temporada)

### 1986

- a RSSSF só traz o campeão (não há página da temporada)

### 1987

- a RSSSF só traz o campeão (não há página da temporada)

### 1988

- a RSSSF só traz o campeão (não há página da temporada)

### 1989

- a RSSSF só traz o campeão (não há página da temporada)

### 1990

- a RSSSF só traz o campeão (não há página da temporada)

### 1994

- a RSSSF só traz o campeão (não há página da temporada)

### 1995

- a RSSSF só traz o campeão (não há página da temporada)

### 1998

- a RSSSF só traz o campeão (não há página da temporada)

### 1999

- a RSSSF só traz o campeão (não há página da temporada); a lista anota "possibly 1999/00"

### 2000

- a RSSSF só traz o campeão (não há página da temporada); a lista avisa que os perfis de jogadores do site do Elman indicam os títulos de 1997, 1999, 2001 e 2003, e não os de 2000 a 2003

### 2001

- a RSSSF só traz o campeão (não há página da temporada); a lista avisa que os perfis de jogadores do site do Elman indicam os títulos de 1997, 1999, 2001 e 2003, e não os de 2000 a 2003

### 2002

- não houve liga "própria" ("apparently no 'proper' league was played"): a RSSSF dá o Elman campeão porque ele foi à Kagame Club Cup 2003 ("apparently won championship"); os 3 resultados soltos da página (abril, maio e julho) ficam de fora

### 2003

- a RSSSF só traz a tabela final sem os gols ("[14 11  3  0 ?]") e 6 resultados soltos, que ficam de fora (um deles "must be wrong"); a liga voltou "after 10 years of inactivity", com 8 clubes

### 2004/06

- A RSSSF trata a 2004/06 como uma temporada só, terminada e com campeão (decisão 3 do escopo, opção A). O Elman, líder na interrupção de 2004, foi à CECAFA Club Cup 2006 ("either based on their 2003 title or the fact that they topped the table when the 2004 league was suspended").
- a liga começou em setembro de 2004, foi interrompida em outubro ("abandoned after a few weeks") e só voltou em agosto de 2006; o GASCO desistiu antes de jogar ("withdrew and entered the second division 2005"); a rodada 14 talvez não tenha sido jogada ("uncertain whether played") e um jogo da rodada 13 (Super Shell x Badbaado) não tem resultado: ficam de fora, e a tabela final fecha com os 38 jogos da página; ela não traz os gols de um jogo do Banaadir Telecom e do SITT Daallo ("[*1] missing goals of 1 match": o "1-0?" da rodada 10, que a página só dá como vitória do Banaadir Telecom)
- corrigido — Elman x Dekedda (2006-11-04): data "[Nov 4?, 2006]": o "?" impedia a leitura do ano (saía 2004); o dia é incerto na página
- jogos do Gasko anulados: o GASCO desistiu antes do 1º jogo ("GASCO withdrew"; "entered the second division 2005")
- tabela soma04:88 fora da conferência: tabela da interrupção (outubro de 2004, "Table at abandonment"): não é a final
- anulado — Mogadishu City Club Gasko (2004-09-06): GASCO withdrew; o GASCO desistiu antes do 1º jogo ("GASCO withdrew"; "entered the second division 2005")
- W.O./pontos para o mandante — Mogadishu City Club Sahafi Hotel (2006-09-01): bt; 1-0?

### 2007

- a RSSSF só traz o campeão (a página da temporada, soma07, só tem a final da copa)

### 2009/10

- a página só traz os 14 resultados do Feynuus, com o mando incerto ("only results Feynuus (in order of matches played) known; home/away unclear"), que ficam de fora, e o campeão ("Champions: Banaadir Telecom")

### 2011

- todos os jogos no estádio da Somali Political Science University, em Mogadíscio; o Super Shell caiu no play-off do rebaixamento contra o Dekedda (0-3)
- abandonado/suspenso, sem valer — Dekedda Savana (2011-03-08): abandoned in 54' due to fighting outside the stadium, with stray bullets injuring one fan seriously

### 2012

- sem ocorrências

### 2013/14

- O ogol dá outra data em 20 jogos (de novembro de 2013 a abril de 2014): em geral a mesma data para todos os jogos da rodada, uns 4 dias antes da RSSSF, que dá um jogo por dia; fica a data da RSSSF.
- Placares diferentes no ogol em 3 jogos (Mogadishu City Club x Heegan, Dekedda x Savana e LLPP Jeenyo x Elman): a tabela final da RSSSF fecha com os placares da RSSSF; fica a RSSSF.
- ninguém caiu: "eventually no clubs were relegated and the top level extended to 10 clubs"
- ogol: 56 jogos casados (edição 78516 do ogol, 56 jogos)
- data diferente no ogol — Elman x Mogadishu City Club: RSSSF 2013-11-12, ogol 2013-11-08; fica a da RSSSF
- data diferente no ogol — Horseed x Mogadishu City Club: RSSSF 2013-11-18, ogol 2013-11-14; fica a da RSSSF
- data diferente no ogol — Gaadiidka x Elman: RSSSF 2014-01-06, ogol 2014-01-02; fica a da RSSSF
- data diferente no ogol — Horseed x LLPP Jeenyo: RSSSF 2014-01-07, ogol 2014-01-02; fica a da RSSSF
- placar diferente no ogol — Mogadishu City Club x Heegan (2014-01-09): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Dekedda x LLPP Jeenyo: RSSSF 2014-01-13, ogol 2014-01-09; fica a da RSSSF
- data diferente no ogol — Gaadiidka x Horseed: RSSSF 2014-01-14, ogol 2014-01-09; fica a da RSSSF
- data diferente no ogol — Savana x Horseed: RSSSF 2014-01-20, ogol 2014-01-16; fica a da RSSSF
- data diferente no ogol — Dekedda x Gaadiidka: RSSSF 2014-01-21, ogol 2014-01-16; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x Gaadiidka: RSSSF 2014-01-27, ogol 2014-01-23; fica a da RSSSF
- data diferente no ogol — Savana x Dekedda: RSSSF 2014-01-28, ogol 2014-01-23; fica a da RSSSF
- data diferente no ogol — Elman x Dekedda: RSSSF 2014-02-03, ogol 2014-01-30; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x Savana: RSSSF 2014-02-04, ogol 2014-01-30; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x Elman: RSSSF 2014-02-21, ogol 2014-02-17; fica a da RSSSF
- data diferente no ogol — Elman x LLPP Jeenyo: RSSSF 2014-02-28, ogol 2014-02-24; fica a da RSSSF
- data diferente no ogol — LLPP Jeenyo x Horseed: RSSSF 2014-03-07, ogol 2014-03-03; fica a da RSSSF
- data diferente no ogol — Horseed x Gaadiidka: RSSSF 2014-03-14, ogol 2014-03-10; fica a da RSSSF
- data diferente no ogol — Elman x Heegan: RSSSF 2014-03-20, ogol 2014-03-24; fica a da RSSSF
- data diferente no ogol — Gaadiidka x Mogadishu City Club: RSSSF 2014-03-31, ogol 2014-03-27; fica a da RSSSF
- placar diferente no ogol — Dekedda x Savana (2014-04-01): RSSSF 1-2, ogol 0-3; fica o da RSSSF
- data diferente no ogol — Dekedda x Savana: RSSSF 2014-04-01, ogol 2014-03-27; fica a da RSSSF
- placar diferente no ogol — LLPP Jeenyo x Elman (2014-01-01): RSSSF 0-2, ogol 0-1; fica o da RSSSF
- data diferente no ogol — LLPP Jeenyo x Elman: RSSSF 2014-01-01, ogol 2013-11-14; fica a da RSSSF

### 2014/15

- o jogo Gaadiidka x SomaliFruit da 6ª rodada (3-1) foi anulado e não foi refeito ("both clubs fielded ineligible players"): os dois ficam com 17 jogos; o SomaliFruit caiu no play-off do rebaixamento contra o Horseed
- anulado — Gaadiidka 3-1 SomaliFruit (2015-02-09): annulled as both clubs fielded ineligible players; match declared void and not replayed

### 2015/16

- o Badbaado jogou como Muqdisho FC ("Badbaado were renamed Muqdisho FC")

### 2016/17

- sem ocorrências

### 2018

- O ogol dá outra data em 22 jogos (de janeiro a maio; o ogol põe 5 jogos da 17ª rodada, de 26/04 a 06/05, em 20/05/2018): em geral a mesma data para todos os jogos da rodada, uns 4 dias antes da RSSSF, que dá um jogo por dia; fica a data da RSSSF.
- ogol: 90 jogos casados (edição 125161 do ogol, 90 jogos)
- data diferente no ogol — Horseed x Mogadishu City Club: RSSSF 2018-01-26, ogol 2018-01-22; fica a da RSSSF
- data diferente no ogol — Madbacadda x Horseed: RSSSF 2018-02-02, ogol 2018-01-29; fica a da RSSSF
- data diferente no ogol — Heegan x Madbacadda: RSSSF 2018-02-09, ogol 2018-02-05; fica a da RSSSF
- data diferente no ogol — Batroolka x Heegan: RSSSF 2018-02-16, ogol 2018-02-12; fica a da RSSSF
- data diferente no ogol — Waxool x Batroolka: RSSSF 2018-02-23, ogol 2018-02-19; fica a da RSSSF
- data diferente no ogol — Gaadiidka x Waxool: RSSSF 2018-03-02, ogol 2018-02-26; fica a da RSSSF
- data diferente no ogol — Elman x Gaadiidka: RSSSF 2018-03-09, ogol 2018-03-05; fica a da RSSSF
- data diferente no ogol — LLPP Jeenyo x Elman: RSSSF 2018-03-16, ogol 2018-03-12; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x LLPP Jeenyo: RSSSF 2018-03-23, ogol 2018-03-19; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x Horseed: RSSSF 2018-03-30, ogol 2018-03-26; fica a da RSSSF
- data diferente no ogol — Elman x Dekedda: RSSSF 2018-04-05, ogol 2018-04-09; fica a da RSSSF
- data diferente no ogol — Batroolka x Elman: RSSSF 2018-04-27, ogol 2018-04-23; fica a da RSSSF
- data diferente no ogol — Waxool x Gaadiidka: RSSSF 2018-05-03, ogol 2018-04-23; fica a da RSSSF
- data diferente no ogol — Batroolka x Mogadishu City Club: RSSSF 2018-04-24, ogol 2018-04-29; fica a da RSSSF
- data diferente no ogol — Waxool x LLPP Jeenyo: RSSSF 2018-04-25, ogol 2018-04-29; fica a da RSSSF
- data diferente no ogol — Madbacadda x Dekedda: RSSSF 2018-05-05, ogol 2018-04-29; fica a da RSSSF
- data diferente no ogol — LLPP Jeenyo x Mogadishu City Club: RSSSF 2018-04-28, ogol 2018-05-09; fica a da RSSSF
- data diferente no ogol — Gaadiidka x Mogadishu City Club: RSSSF 2018-04-26, ogol 2018-05-20; fica a da RSSSF
- data diferente no ogol — Batroolka x Madbacadda: RSSSF 2018-05-01, ogol 2018-05-20; fica a da RSSSF
- data diferente no ogol — Dekedda x Heegan: RSSSF 2018-05-02, ogol 2018-05-20; fica a da RSSSF
- data diferente no ogol — Elman x LLPP Jeenyo: RSSSF 2018-05-04, ogol 2018-05-20; fica a da RSSSF
- data diferente no ogol — Waxool x Horseed: RSSSF 2018-05-06, ogol 2018-05-20; fica a da RSSSF

### 2019

- O ogol dá outra data em 29 jogos (de fevereiro a junho): em geral a mesma data para todos os jogos da rodada, uns 4 dias antes da RSSSF, que dá um jogo por dia; fica a data da RSSSF.
- ogol: 90 jogos casados (edição 141466 do ogol, 90 jogos)
- data diferente no ogol — Heegan x Madbacadda: RSSSF 2019-02-11, ogol 2019-02-07; fica a da RSSSF
- data diferente no ogol — Jazeera SC x Midnimo: RSSSF 2019-02-12, ogol 2019-02-07; fica a da RSSSF
- data diferente no ogol — Horseed x Elman: RSSSF 2019-02-13, ogol 2019-02-07; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x Midnimo: RSSSF 2019-02-18, ogol 2019-02-14; fica a da RSSSF
- data diferente no ogol — Heegan x Elman: RSSSF 2019-02-19, ogol 2019-02-14; fica a da RSSSF
- data diferente no ogol — Jazeera SC x Horseed: RSSSF 2019-02-20, ogol 2019-02-14; fica a da RSSSF
- data diferente no ogol — Gaadiidka x Elman: RSSSF 2019-02-25, ogol 2019-02-21; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x Horseed: RSSSF 2019-02-26, ogol 2019-02-21; fica a da RSSSF
- data diferente no ogol — Heegan x Jazeera SC: RSSSF 2019-02-27, ogol 2019-02-21; fica a da RSSSF
- data diferente no ogol — LLPP Jeenyo x Horseed: RSSSF 2019-03-04, ogol 2019-02-28; fica a da RSSSF
- data diferente no ogol — Gaadiidka x Jazeera SC: RSSSF 2019-03-05, ogol 2019-02-28; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x Heegan: RSSSF 2019-03-06, ogol 2019-02-28; fica a da RSSSF
- data diferente no ogol — Madbacadda x Jazeera SC: RSSSF 2019-03-11, ogol 2019-03-07; fica a da RSSSF
- data diferente no ogol — LLPP Jeenyo x Heegan: RSSSF 2019-03-12, ogol 2019-03-07; fica a da RSSSF
- data diferente no ogol — Gaadiidka x Mogadishu City Club: RSSSF 2019-03-13, ogol 2019-03-07; fica a da RSSSF
- data diferente no ogol — Midnimo x Heegan: RSSSF 2019-03-18, ogol 2019-03-14; fica a da RSSSF
- data diferente no ogol — Madbacadda x Mogadishu City Club: RSSSF 2019-03-19, ogol 2019-03-14; fica a da RSSSF
- data diferente no ogol — LLPP Jeenyo x Gaadiidka: RSSSF 2019-03-20, ogol 2019-03-14; fica a da RSSSF
- data diferente no ogol — Elman x Mogadishu City Club: RSSSF 2019-03-25, ogol 2019-03-21; fica a da RSSSF
- data diferente no ogol — Midnimo x Gaadiidka: RSSSF 2019-03-26, ogol 2019-03-21; fica a da RSSSF
- data diferente no ogol — Madbacadda x LLPP Jeenyo: RSSSF 2019-03-27, ogol 2019-03-21; fica a da RSSSF
- data diferente no ogol — Horseed x Gaadiidka: RSSSF 2019-04-01, ogol 2019-03-28; fica a da RSSSF
- data diferente no ogol — Elman x LLPP Jeenyo: RSSSF 2019-04-02, ogol 2019-03-28; fica a da RSSSF
- data diferente no ogol — Midnimo x Madbacadda: RSSSF 2019-04-03, ogol 2019-03-28; fica a da RSSSF
- data diferente no ogol — Jazeera SC x LLPP Jeenyo: RSSSF 2019-04-08, ogol 2019-04-04; fica a da RSSSF
- data diferente no ogol — Horseed x Madbacadda: RSSSF 2019-04-09, ogol 2019-04-04; fica a da RSSSF
- data diferente no ogol — Elman x Midnimo: RSSSF 2019-04-10, ogol 2019-04-04; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x Gaadiidka: RSSSF 2019-06-19, ogol 2019-06-15; fica a da RSSSF
- data diferente no ogol — LLPP Jeenyo x Madbacadda: RSSSF 2019-06-28, ogol 2019-06-24; fica a da RSSSF

### 2019/20

- ogol: 90 jogos casados (edição 164766 do ogol, 90 jogos)

### 2021

- o Horseed e o Mogadishu City Club terminaram empatados em 38 pontos; o título saiu do play-off, dado ao Horseed porque o MCC não entrou em campo ("awarded to Horseed, MCC dns")
- ogol: 90 jogos casados (edição 164767 do ogol, 90 jogos)
- W.O./pontos para o mandante — Horseed Mogadishu City Club (2021-08-02): awarded to Horseed, MCC dns MCC had two players suspended due to red cards in an earlier match and were refused permission to field them; they then declined to play

### 2022

- o Raadsan e o Jeenyo desistiram antes de jogar e o Midnimo depois de um jogo (anulado): a tabela fica com 9 clubes e 72 jogos
- ogol: 72 jogos casados (edição 184200 do ogol, 72 jogos)
- corrigido — LLPP Jeenyo x Raadsan (2022-07-09): o 3-0 dado ao Jeenyo (o Raadsan não entrou em campo) foi anulado ("later annulled as Jeenyo withdrew as well")
- jogos do Midnimo anulados: o Midnimo desistiu depois de um jogo ("withdrew after playing one match (annulled)")
- jogos do Raadsan anulados: o Raadsan desistiu antes de jogar ("withdrew before playing a match")
- jogos do LLPP Jeenyo anulados: o Jeenyo desistiu antes de jogar ("withdrew before playing a match")
- anulado — LLPP Jeenyo Raadsan (2022-07-09): Raadsan dns; awarded 3-0 but later annulled as Jeenyo withdrew as well; o Raadsan desistiu antes de jogar ("withdrew before playing a match"); o Jeenyo desistiu antes de jogar ("withdrew before playing a match")
- anulado — Sahafi Hotel 1-0 Midnimo (2022-07-10): annulled; o Midnimo desistiu depois de um jogo ("withdrew after playing one match (annulled)")
- anulado — Badbaado Midnimo (2022-08-05): o Midnimo desistiu depois de um jogo ("withdrew after playing one match (annulled)")
- anulado — LLPP Jeenyo Heegan (2022-08-06): o Jeenyo desistiu antes de jogar ("withdrew before playing a match")

### 2023/24

- Placares diferentes no ogol em 29 jogos do returno (de 31/05 a 07/08/2024), vários impossíveis (Elman 11-0 Heegan, LLPP Jeenyo 0-11 Gaadiidka, Jazeera SC 6-5 Sahafi Hotel, Badbaado 4-7 Dekedda) e outros com 0-0 de jogo não preenchido: a tabela final da RSSSF fecha com os placares da RSSSF; fica a RSSSF.
- O ogol dá outra data em 3 jogos (em julho de 2024): em geral a mesma data para todos os jogos da rodada, uns 4 dias antes da RSSSF, que dá um jogo por dia; fica a data da RSSSF.
- ogol: 132 jogos casados (edição 187295 do ogol, 132 jogos)
- placar diferente no ogol — Badbaado x Jazeera SC (2024-05-31): RSSSF 3-3, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Dekedda x Gaadiidka (2024-06-01): RSSSF 2-2, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Jazeera SC x Dekedda (2024-06-06): RSSSF 0-2, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Raadsan x Badbaado (2024-06-07): RSSSF 1-1, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Heegan x Gaadiidka (2024-06-08): RSSSF 2-0, ogol 1-0; fica o da RSSSF
- placar diferente no ogol — Raadsan x Jazeera SC (2024-06-12): RSSSF 2-1, ogol 0-2; fica o da RSSSF
- placar diferente no ogol — Badbaado x Sahafi Hotel (2024-06-14): RSSSF 3-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Gaadiidka x Elman (2024-06-17): RSSSF 0-1, ogol 6-1; fica o da RSSSF
- placar diferente no ogol — Heegan x Jazeera SC (2024-06-20): RSSSF 1-3, ogol 0-3; fica o da RSSSF
- placar diferente no ogol — Elman x Dekedda (2024-06-22): RSSSF 1-1, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Horseed x Badbaado (2024-06-23): RSSSF 1-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — LLPP Jeenyo x Gaadiidka (2024-06-24): RSSSF 0-3, ogol 0-11; fica o da RSSSF
- placar diferente no ogol — Mogadishu City Club x Midnimo (2024-06-25): RSSSF 1-0, ogol 2-0; fica o da RSSSF
- placar diferente no ogol — Jazeera SC x Sahafi Hotel (2024-06-28): RSSSF 5-1, ogol 6-5; fica o da RSSSF
- placar diferente no ogol — Elman x Heegan (2024-06-29): RSSSF 1-0, ogol 11-0; fica o da RSSSF
- placar diferente no ogol — Raadsan x Horseed (2024-06-30): RSSSF 1-4, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Dekedda x LLPP Jeenyo (2024-07-02): RSSSF 3-1, ogol 0-1; fica o da RSSSF
- placar diferente no ogol — Badbaado x Mogadishu City Club (2024-07-02): RSSSF 2-0, ogol 0-0; fica o da RSSSF
- data diferente no ogol — Raadsan x Gaadiidka: RSSSF 2024-07-20, ogol 2024-07-12; fica a da RSSSF
- placar diferente no ogol — Badbaado x Dekedda (2024-07-20): RSSSF 0-1, ogol 4-7; fica o da RSSSF
- data diferente no ogol — Badbaado x Dekedda: RSSSF 2024-07-20, ogol 2024-07-13; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x Horseed: RSSSF 2024-07-21, ogol 2024-07-15; fica a da RSSSF
- placar diferente no ogol — Horseed x Gaadiidka (2024-07-26): RSSSF 1-2, ogol 1-1; fica o da RSSSF
- placar diferente no ogol — Elman x Badbaado (2024-07-26): RSSSF 2-1, ogol 3-1; fica o da RSSSF
- placar diferente no ogol — Dekedda x Sahafi Hotel (2024-07-27): RSSSF 4-0, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Raadsan x Heegan (2024-07-27): RSSSF 1-2, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Elman x Raadsan (2024-07-31): RSSSF 4-3, ogol 3-2; fica o da RSSSF
- placar diferente no ogol — Badbaado x Midnimo (2024-08-02): RSSSF 1-5, ogol 0-0; fica o da RSSSF
- placar diferente no ogol — Sahafi Hotel x Elman (2024-08-07): RSSSF 0-7, ogol 0-0; fica o da RSSSF

### 2024/25

- O ogol põe os jogos da 2024/25 um ano antes (de dezembro de 2023 a abril de 2024, com o mesmo dia e mês da RSSSF; só a última rodada em maio de 2025): o casamento soma um ano às datas do ogol (outras_fontes.OGOL_ANO_A_MAIS); fica a data da RSSSF.
- O ogol troca o mandante e o visitante (mesma data e placar invertido) em 1 jogo (Madbacadda 0-3 Heegan, em 04/02/2025; o ogol põe os dois jogos do par com o Heegan em casa); fica o mando da RSSSF.
- Placar diferente no ogol em 1 jogo (Madbacadda x Badbaado, 15/04/2025: RSSSF 0-3, ogol 2-5): a tabela final da RSSSF fecha com o 0-3; fica a RSSSF.
- ogol: 131 jogos casados (edição 193069 do ogol, 132 jogos)
- placar diferente no ogol — Madbacadda x Badbaado (2025-04-15): RSSSF 0-3, ogol 2-5; fica o da RSSSF

### 2025/26

- O ogol troca o mandante e o visitante (mesma data e placar invertido) em 1 jogo (Jubba FC 1-7 Heegan, em 16/06/2026); fica o mando da RSSSF.
- Placar invertido no ogol em 1 jogo (Gaadiidka x Mogadishu City Club, 09/08/2026: RSSSF 3-1, ogol 1-3): a tabela final da RSSSF fecha com o 3-1 (o Gaadiidka campeão por 1 ponto); fica a RSSSF.
- Datas da rodada 20 consertadas na página ("Feb" no lugar de "Jul": CONSERTA_TEXTO); com elas, o ogol casa os 6 jogos da rodada.
- ogol: 131 jogos casados (edição 213376 do ogol, 132 jogos)
- data diferente no ogol — Gaadiidka x Jazeera SC: RSSSF 2026-05-19, ogol 2026-05-15; fica a da RSSSF
- data diferente no ogol — Mogadishu City Club x Gantaalaha Afgooye: RSSSF 2026-05-20, ogol 2026-05-15; fica a da RSSSF
- placar diferente no ogol — Gaadiidka x Mogadishu City Club (2026-08-09): RSSSF 3-1, ogol 1-3; fica o da RSSSF
- decidido fora de campo — Horseed Elman (2026-05-02): awarded 0-3, Horseed dns

