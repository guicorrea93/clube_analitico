# Campeonato Somali (`som-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/som-1/pacote/`, do código `coleta/som-1/` e do relatório `docs/coleta/som-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 48, de 1967 a 2025/26; 33 sem jogos.
- **Jogos:** 1313 (1304 com placar); **gols:** 3990; **gols com autor:** 4 (0%); **cartões:** 0.
- **Clubes:** 33; **artilheiros:** 0 edições com artilheiro (0 linhas, com empates).
- **Classificação final:** 48 edições; **tabelas publicadas guardadas para conferência:** 146 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional da Somália (First Division, Somali Football League, Somali Premier League) de 1967 a 2025/26, como a lista de campeões da RSSSF: 48 campeões. A era colonial italiana e a tutela da ONU (1933 a 1959/60) e os anos sem campeão conhecido (1961-66, 1974/75, 2008/09) ficam de fora. De 1967 a 2002, em 2007 e em 2009/10 só o campeão; 2003 só com a tabela final; os jogos vão de 2004/06 (incompleta) e de 2011 em diante.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato da Somália (som-1): de 1967 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional desde a independência (First Division, Somali Football League,
Somali Premier League), como a lista da RSSSF (tabless/somachamp.html, "Number of Titles (48 (since 1967); possibly 2
missing)"): 48 edições, todas com campeão. Decisões do Guilherme (24/12, opção A):
- a era colonial italiana (1933 a 1946/47) e a tutela da ONU (1950/51 a 1959/60) ficam de fora: começa em 1967;
- 2002 (sem liga "própria") entra só com o campeão, o Elman (a página deduz o título pela vaga na Kagame Club Cup 2003);
- 2004/06 (a liga começou em setembro de 2004, parou em outubro e só voltou em agosto de 2006) é uma edição só, com os
  jogos da página (incompleta) e a tabela final;
- 2008/09 (campeão "not known" na RSSSF) fica de fora;
- 2003 entra só com a tabela final (os 6 resultados soltos ficam de fora: um deles "must be wrong") e 2009/10 só com o
  campeão (os 14 resultados do Feynuus, com o mando incerto, ficam de fora);
- o play-off do título de 2021 entra como jogo decidido fora de campo, a favor do Horseed (o MCC não entrou em campo).
Ficam de fora também 1961-66 e 1974/75 (campeão desconhecido), 1991-93 e 1996-97 (não jogados), a 2026/27, as copas, a
2ª e a 3ª divisões, o Inter-State Championship, o Regional State Championship 2023/24, a Regional Football League
2016/17, o torneio de Garoowe de 2009/10 e as ligas de Puntland e de Jubbaland.

Temporadas: os rótulos da lista da RSSSF (ano civil de 1967 a 1971; 1971/72 a 1980/81 em duas metades, sem a 1974/75;
ano civil de 1982 a 2003; "2004-06" vira 2004/06; 2007, 2009/10, 2011, 2012, 2013/14 a 2016/17, 2018, 2019, 2019/20,
2021, 2022, 2023/24 a 2025/26).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (soma04, soma2011 ... soma2026; de 1967 a 2001 não há
página). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("First
Division", "Somali Premier League"); linha final None: a copa ou outra competição (FIM_SEMPRE / FIM_PADRAO). O ogol ("Liga
Somália") tem os jogos de 2013/14, 2018, 2019, 2019/20, 2021, 2022 e 2023/24 a 2025/26: 2ª fonte (data e placar), casado
em outras_fontes.
```

**Edições:** 48, de 1967 a 2025/26, como a lista de campeões da RSSSF (`somachamp.html`, "Number of Titles (48 (since 1967); possibly 2 missing)"): todas com campeão. Temporadas: os rótulos da lista (ano civil de 1967 a 1971, duas metades de 1971/72 a 1980/81, ano civil de 1982 a 2003, 2004/06, e de 2007 em diante como a lista). Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: 2003 só com a tabela final, 2004/06 com parte dos jogos, a temporada inteira de 2011 em diante); ogol (Liga Somália: os jogos de 2013/14, 2018, 2019, 2019/20, 2021, 2022 e 2023/24 a 2025/26, para conferir data e placar); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão) e os artigos de temporada em francês (as tabelas, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pela lista de títulos e pelas notas das páginas. Regras em `coleta/som-1/clubes_som.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1994, nos anos só com o campeão). Jogo com só o vencedor conhecido ("bt") entra sem placar; jogo dado fora de campo ("awd") entra com o placar dado.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 15.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (33): 1967, 1968, 1969, 1970, 1971, 1971/72, 1972/73, 1973/74, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1994, 1995, 1998, 1999, 2000, 2001, 2002, 2003, 2007, 2009/10.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 3 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 5 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 7 | 39 | 90% | 0% | 100% | 0% | 0% | 0% | 4% | 0.0 |
| 2010s | 9 | 711 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 5 | 563 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1967 a 2002: 1 clubes
- 2003 a 2004/06: 8 clubes
- 2007 a 2009/10: 1 clubes
- 2011 a 2013/14: 8 clubes
- 2014/15 a 2021: 10 clubes
- 2022 a 2025/26: 12 clubes

**Pontos por vitória:**

- 1967 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1967 a 2002: First Division
- 2003 a 2004/06: Somali Football League
- 2007 a 2016/17: First Division
- 2018 a 2025/26: Somali Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1967 a 2002: sem jogos (só o campeão)
- 2003: sem jogos (só a classificação incompleta)
- 2004/06: pontos corridos
- 2007 a 2009/10: sem jogos (só o campeão)
- 2011: pontos corridos + desempate
- 2012 a 2013/14: pontos corridos
- 2014/15: pontos corridos + desempate
- 2015/16 a 2019/20: pontos corridos
- 2021: pontos corridos + desempate
- 2022 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2011: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2014/15: Primeira fase (liga); Desempate do rebaixamento (mata_mata, jogo_unico)
- 2021: Primeira fase (liga); Desempate do título (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- lista de campeões da RSSSF: 32 edições
- RSSSF: 16 edições

**Observações das edições:**

- 1967: a RSSSF só traz o campeão (não há página da temporada)
- 1968: a RSSSF só traz o campeão (não há página da temporada)
- 1969: a RSSSF só traz o campeão (não há página da temporada)
- 1970: a RSSSF só traz o campeão (não há página da temporada)
- 1971: a RSSSF só traz o campeão (não há página da temporada)
- 1971/72: a RSSSF só traz o campeão (não há página da temporada)
- 1972/73: a RSSSF só traz o campeão (não há página da temporada)
- 1973/74: a RSSSF só traz o campeão (não há página da temporada)
- 1975/76: a RSSSF só traz o campeão (não há página da temporada); o mesmo título do Mogadishu Municipality é "1975" nas Wikipédias en e fr e "1974/75" no ogol (a RSSSF dá a 1974/75 como "unknown")
- 1976/77: a RSSSF só traz o campeão (não há página da temporada)
- 1977/78: a RSSSF só traz o campeão (não há página da temporada)
- 1978/79: a RSSSF só traz o campeão (não há página da temporada)
- 1979/80: a RSSSF só traz o campeão (não há página da temporada)
- 1980/81: a RSSSF só traz o campeão (não há página da temporada)
- 1982: a RSSSF só traz o campeão (não há página da temporada)
- 1983: a RSSSF só traz o campeão (não há página da temporada)
- 1984: a RSSSF só traz o campeão (não há página da temporada)
- 1985: a RSSSF só traz o campeão (não há página da temporada)
- 1986: a RSSSF só traz o campeão (não há página da temporada)
- 1987: a RSSSF só traz o campeão (não há página da temporada)
- 1988: a RSSSF só traz o campeão (não há página da temporada)
- 1989: a RSSSF só traz o campeão (não há página da temporada)
- 1990: a RSSSF só traz o campeão (não há página da temporada)
- 1994: a RSSSF só traz o campeão (não há página da temporada)
- 1995: a RSSSF só traz o campeão (não há página da temporada)
- 1998: a RSSSF só traz o campeão (não há página da temporada)
- 1999: a RSSSF só traz o campeão (não há página da temporada); a lista anota "possibly 1999/00"
- 2000: a RSSSF só traz o campeão (não há página da temporada); a lista avisa que os perfis de jogadores do site do Elman indicam os títulos de 1997, 1999, 2001 e 2003, e não os de 2000 a 2003
- 2001: a RSSSF só traz o campeão (não há página da temporada); a lista avisa que os perfis de jogadores do site do Elman indicam os títulos de 1997, 1999, 2001 e 2003, e não os de 2000 a 2003
- 2002: não houve liga "própria" ("apparently no 'proper' league was played"): a RSSSF dá o Elman campeão porque ele foi à Kagame Club Cup 2003 ("apparently won championship"); os 3 resultados soltos da página (abril, maio e julho) ficam de fora
- 2003: a RSSSF só traz a tabela final sem os gols ("[14 11  3  0 ?]") e 6 resultados soltos, que ficam de fora (um deles "must be wrong"); a liga voltou "after 10 years of inactivity", com 8 clubes
- 2004/06: a liga começou em setembro de 2004, foi interrompida em outubro ("abandoned after a few weeks") e só voltou em agosto de 2006; o GASCO desistiu antes de jogar ("withdrew and entered the second division 2005"); a rodada 14 talvez não tenha sido jogada ("uncertain whether played") e um jogo da rodada 13 (Super Shell x Badbaado) não tem resultado: ficam de fora, e a tabela final fecha com os 38 jogos da página; ela não traz os gols de um jogo do Banaadir Telecom e do SITT Daallo ("[*1] missing goals of 1 match": o "1-0?" da rodada 10, que a página só dá como vitória do Banaadir Telecom)
- 2007: a RSSSF só traz o campeão (a página da temporada, soma07, só tem a final da copa)
- 2009/10: a página só traz os 14 resultados do Feynuus, com o mando incerto ("only results Feynuus (in order of matches played) known; home/away unclear"), que ficam de fora, e o campeão ("Champions: Banaadir Telecom")
- 2011: todos os jogos no estádio da Somali Political Science University, em Mogadíscio; o Super Shell caiu no play-off do rebaixamento contra o Dekedda (0-3)
- 2013/14: ninguém caiu: "eventually no clubs were relegated and the top level extended to 10 clubs"
- 2014/15: o jogo Gaadiidka x SomaliFruit da 6ª rodada (3-1) foi anulado e não foi refeito ("both clubs fielded ineligible players"): os dois ficam com 17 jogos; o SomaliFruit caiu no play-off do rebaixamento contra o Horseed
- 2015/16: o Badbaado jogou como Muqdisho FC ("Badbaado were renamed Muqdisho FC")
- 2021: o Horseed e o Mogadishu City Club terminaram empatados em 38 pontos; o título saiu do play-off, dado ao Horseed porque o MCC não entrou em campo ("awarded to Horseed, MCC dns")
- 2022: o Raadsan e o Jeenyo desistiram antes de jogar e o Midnimo depois de um jogo (anulado): a tabela fica com 9 clubes e 72 jogos

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Mogadishu City Club: 10
- Horseed: 8
- Dekedda: 6
- Elman: 6
- LLPP Jeenyo: 4
- Wagad: 4
- Gaadiidka: 3
- Somali Police: 1
- Hoga: 1
- Madbacadda: 1
- Marine Club (Mogadíscio): 1
- Morris Supplies: 1
- Alba (Somália): 1
- Heegan: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1967 | Somali Police | — |
| 1968 | Hoga | — |
| 1969 | LLPP Jeenyo | — |
| 1970 | LLPP Jeenyo | — |
| 1971 | LLPP Jeenyo | — |
| 1971/72 | Horseed | — |
| 1972/73 | Horseed | — |
| 1973/74 | Horseed | — |
| 1975/76 | Mogadishu City Club | — |
| 1976/77 | Horseed | — |
| 1977/78 | Horseed | — |
| 1978/79 | Horseed | — |
| 1979/80 | Horseed | — |
| 1980/81 | LLPP Jeenyo | — |
| 1982 | Wagad | — |
| 1983 | Madbacadda | — |
| 1984 | Marine Club (Mogadíscio) | — |
| 1985 | Wagad | — |
| 1986 | Mogadishu City Club | — |
| 1987 | Wagad | — |
| 1988 | Wagad | — |
| 1989 | Mogadishu City Club | — |
| 1990 | Gaadiidka | — |
| 1994 | Morris Supplies | — |
| 1995 | Alba (Somália) | — |
| 1998 | Dekedda | — |
| 1999 | Mogadishu City Club | — |
| 2000 | Elman | — |
| 2001 | Elman | — |
| 2002 | Elman | — |
| 2003 | Elman | Dekedda |
| 2004/06 | Mogadishu City Club | Elman |
| 2007 | Dekedda | — |
| 2009/10 | Mogadishu City Club | — |
| 2011 | Elman | Sahafi Hotel |
| 2012 | Elman | Heegan |
| 2013/14 | Mogadishu City Club | Elman |
| 2014/15 | Heegan | Mogadishu City Club |
| 2015/16 | Mogadishu City Club | Dekedda |
| 2016/17 | Dekedda | Mogadishu City Club |
| 2018 | Dekedda | Mogadishu City Club |
| 2019 | Dekedda | Horseed |
| 2019/20 | Mogadishu City Club | Dekedda |
| 2021 | Horseed | Mogadishu City Club |
| 2022 | Gaadiidka | Heegan |
| 2023/24 | Dekedda | Horseed |
| 2024/25 | Mogadishu City Club | Heegan |
| 2025/26 | Gaadiidka | Heegan |

**Rebaixados marcados na classificação:** 25 em 12 edições (só onde a tabela publicada marca a queda); quem mais caiu: Sahafi Hotel (3), Savana (2), Badbaado (2), Jazeera SC (2), Madbacadda (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- nenhum

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/som-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 11)

- **soma04 · 66:** «[date? (2004)]» → «[date?]»: o "(2004)" do cabeçalho sem data virava nota dos jogos
- **soma04 · 73:** «[dates? (2004)]» → «[dates?]»: o "(2004)" do cabeçalho sem data virava nota dos jogos
- **soma04 · 81:** «[dates? (2004)]» → «[dates?]»: o "(2004)" do cabeçalho sem data virava nota dos jogos
- **soma2018 · 169:** «[Mar 30}» → «[Mar 30]»: chave no lugar do colchete de fechamento
- **soma2026 · 313:** «[Feb 20]» → «[Jul 20]»: a rodada 20 está entre 18/07 e 06/08 ("Feb" no lugar de "Jul"); o ogol dá os mesmos jogos em julho
- **soma2026 · 316:** «[Feb 21]» → «[Jul 21]»: a rodada 20 está entre 18/07 e 06/08 ("Feb" no lugar de "Jul"); o ogol dá os mesmos jogos em julho
- **soma2026 · 319:** «[Feb 22]» → «[Jul 22]»: a rodada 20 está entre 18/07 e 06/08 ("Feb" no lugar de "Jul"); o ogol dá os mesmos jogos em julho
- **soma2021 · 282:** «earlier match and» → «earlier match and were refused permission to field them; they then declined to play]»: a nota do W.O. continuava na linha de baixo
- **soma2021 · 283:** «were refused permission to field them; they then declined to play]» → «»: a nota do W.O. continuava na linha de baixo (juntada à de cima)
- **soma2021 · 23:** «Mogadishu City Club» → «2.Mogadishu City Club»: a linha do empatado em 1º vinha sem o número da posição (o play-off deu o título ao Horseed)
- **soma2021 · 267:** «Mogadishu City Club» → «2.Mogadishu City Club»: a linha do empatado em 1º vinha sem o número da posição (o play-off deu o título ao Horseed)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2004/06 · soma04:181:** [data = 2006-11-04] data "[Nov 4?, 2006]": o "?" impedia a leitura do ano (saía 2004); o dia é incerto na página
- **2022 · soma2022:47:** [oficial = None] o 3-0 dado ao Jeenyo (o Raadsan não entrou em campo) foi anulado ("later annulled as Jeenyo withdrew as well")

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **2004/06 · soma04:88:** tabela da interrupção (outubro de 2004, "Table at abandonment"): não é a final

### Divergências entre fontes já explicadas (`EXPLICACOES`, 14)

- **1975/76:** O ogol rotula as edições antigas com um ano de deslocamento (o seu "1974/75", com o Mogadiscio Municipality campeão, é esta 1975/76; o "1967/68" é a 1968; o "2010/11" é a 2011): o ogol não tem jogos de nenhuma delas.
- **2004/06:** A RSSSF trata a 2004/06 como uma temporada só, terminada e com campeão (decisão 3 do escopo, opção A). O Elman, líder na interrupção de 2004, foi à CECAFA Club Cup 2006 ("either based on their 2003 title or the fact that they topped the table when the 2004 league was suspended").
- **2013/14:** O ogol dá outra data em 20 jogos (de novembro de 2013 a abril de 2014): em geral a mesma data para todos os jogos da rodada, uns 4 dias antes da RSSSF, que dá um jogo por dia; fica a data da RSSSF.
- **2013/14:** Placares diferentes no ogol em 3 jogos (Mogadishu City Club x Heegan, Dekedda x Savana e LLPP Jeenyo x Elman): a tabela final da RSSSF fecha com os placares da RSSSF; fica a RSSSF.
- **2018:** O ogol dá outra data em 22 jogos (de janeiro a maio; o ogol põe 5 jogos da 17ª rodada, de 26/04 a 06/05, em 20/05/2018): em geral a mesma data para todos os jogos da rodada, uns 4 dias antes da RSSSF, que dá um jogo por dia; fica a data da RSSSF.
- **2019:** O ogol dá outra data em 29 jogos (de fevereiro a junho): em geral a mesma data para todos os jogos da rodada, uns 4 dias antes da RSSSF, que dá um jogo por dia; fica a data da RSSSF.
- **2023/24:** Placares diferentes no ogol em 29 jogos do returno (de 31/05 a 07/08/2024), vários impossíveis (Elman 11-0 Heegan, LLPP Jeenyo 0-11 Gaadiidka, Jazeera SC 6-5 Sahafi Hotel, Badbaado 4-7 Dekedda) e outros com 0-0 de jogo não preenchido: a tabela final da RSSSF fecha com os placares da RSSSF; fica a RSSSF.
- **2023/24:** O ogol dá outra data em 3 jogos (em julho de 2024): em geral a mesma data para todos os jogos da rodada, uns 4 dias antes da RSSSF, que dá um jogo por dia; fica a data da RSSSF.
- **2024/25:** O ogol põe os jogos da 2024/25 um ano antes (de dezembro de 2023 a abril de 2024, com o mesmo dia e mês da RSSSF; só a última rodada em maio de 2025): o casamento soma um ano às datas do ogol (outras_fontes.OGOL_ANO_A_MAIS); fica a data da RSSSF.
- **2024/25:** O ogol troca o mandante e o visitante (mesma data e placar invertido) em 1 jogo (Madbacadda 0-3 Heegan, em 04/02/2025; o ogol põe os dois jogos do par com o Heegan em casa); fica o mando da RSSSF.
- **2024/25:** Placar diferente no ogol em 1 jogo (Madbacadda x Badbaado, 15/04/2025: RSSSF 0-3, ogol 2-5): a tabela final da RSSSF fecha com o 0-3; fica a RSSSF.
- **2025/26:** O ogol troca o mandante e o visitante (mesma data e placar invertido) em 1 jogo (Jubba FC 1-7 Heegan, em 16/06/2026); fica o mando da RSSSF.
- **2025/26:** Placar invertido no ogol em 1 jogo (Gaadiidka x Mogadishu City Club, 09/08/2026: RSSSF 3-1, ogol 1-3): a tabela final da RSSSF fecha com o 3-1 (o Gaadiidka campeão por 1 ponto); fica a RSSSF.
- **2025/26:** Datas da rodada 20 consertadas na página ("Feb" no lugar de "Jul": CONSERTA_TEXTO); com elas, o ogol casa os 6 jogos da rodada.

### Identidade dos clubes

Regras em `coleta/som-1/clubes_som.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Somália: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Mogadishu City Club", "Dekedda", "Elman").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (somachamp.html: "includes ...", "aka ...", "formerly
  called", "now called") e pelas notas das páginas ("were renamed", "returned to their former denomination", "reverted to
  their former name"), e pelas decisões do Guilherme (24/12/2026, opção A):
  Mogadishu City Club = Conis = Banaadir Telecom = Banaadir Sports Club = Banaadir SC = Muqdisho City Club, com o
  Mogadishu Municipality (Muqdisho) dos títulos de 1975/76, 1986 e 1989 ("10 Mogadishu City Club [includes Mogadishu
  Municipality, Banaadir Telecom; formerly called Conis]"; "Banaadir Telecom were renamed Banaadir Sports Club", 2012;
  "Banaadir SC were renamed Mogadishu City Club", 2019); Dekedda = Ports Authority = Dekedaha = Dekadaha = Ports FC ("aka
  Dekedaha Naadiga, Dekedda or Dekadda", "Dekedda were renamed Ports FC", 2012; "Ports FC returned to their former
  denomination Dekedda", 2013/14); Sahafi Hotel = SITT = SITT Daallo = Sahafi FC = Saxafi Hotel ("SITT were renamed
  Sahafi Hotel", 2012); LLPP Jeenyo = Lavori Publici = Jeenyo United = Jeenyo FC ("Lavori Publici [now called LLPP
  Jeenyo]"; "founded in 1947 as Lavori Publici"); Gasko = GASCO = Kesco = Gesco ("GASCO [aka Kesco, Gesco]", 2004/06);
  Badbaado = Muqdisho FC = FC Badbaado ("Badbaado were renamed Muqdisho FC", 2015/16; "[=Security]", 2004/06); Jazeera
  SC = Mogadishu United = KIGS SC ("promoted side Mogadishu United were renamed Jazeera SC", 2019; "Jazeera were renamed
  KIGS SC", 2023/24; "KIGS reverted to their former name Jazeera", 2024/25); Feynuus = Fanuus = Faynuus; Bariga Dhexe =
  Barige Dhexe; Savana = Savaana; Singjet = Signjet (a grafia da tabela de 2015/16).
- Madbacadda = National Printing Agency, o campeão de 1983 ("National Printing Agency [aka Madbacadda Qaranka]"): o
  Madbacadda FC promovido em 2016/17 tem o mesmo nome somali, o ogol o chama de "Madbacadda Qaranka" e a Wikipédia en liga
  o "Madbacada FC" ao artigo "National Printing Agency FC" (a RSSSF não diz que é o mesmo clube; fica a conferir).
- Separados: o Heegan e o Somali Police (decisão do Guilherme: a RSSSF só diz "may be related"); o Marine Club, campeão
  de 1984 ("aka Badda; related to Dekadaha?"), e o Dekedda (a contagem da RSSSF os separa); o Dalsan de 2003 ("[Horseed?]")
  e o Horseed; o Gaadiidka e o Autoparco da tutela da ONU (fora do escopo: "does not include titles as Autoparco"). O
  "Muqdisho FC" de 2015/16 é o Badbaado, não o Mogadishu City Club.
- Nomes do ogol: "Dekedaha", "LLPP Jeenyo" (o Jeenyo FC de 2018 em diante), "Mogadishu United" (2019 e 2023/24: o Jazeera
  SC), "Madbacadda Qaranka", "Gantalaaha FC", "FC Midnimo", "Gasco FC", "Savaana FC". Nomes da Wikipédia en: "Lavori
  Pubblici", "Mogadiscio Municipality", "Gaadiikdka" (2022 e 2025/26).
- Nomes de exibição com a cidade ou o país, para não confundir com clubes de outros países: Marine Club (Mogadíscio) e
  Alba (Somália), o campeão de 1995 (a RSSSF não dá a cidade).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial (1933 a 1946/47) e a tutela da ONU (1950/51 a 1959/60); 1961-66, 1974/75 e 2008/09 (campeão desconhecido); 1991-93 e 1996-97 (não jogados); a 2026/27; os resultados soltos de 2002, de 2003 e do Feynuus em 2009/10; o amistoso do Elman de maio de 2006; as copas, a 2ª e a 3ª divisões, os torneios entre estados e regiões e as ligas de Puntland e de Jubbaland.
- **Edições sem jogos** (33): 1967, 1968, 1969, 1970, 1971, 1971/72, 1972/73, 1973/74, 1975/76, 1976/77, 1977/78, 1978/79, 1979/80, 1980/81, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1994, 1995, 1998, 1999, 2000, 2001, 2002, 2003, 2007, 2009/10.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1967 a 2002, 2007 e 2009/10 só com o campeão da lista da RSSSF: de 1967 a 2001 não há página de temporada; 2002 não teve liga "própria" (o Elman é campeão pela vaga na Kagame Cup); 2007 e 2009/10 só têm copas ou os resultados do Feynuus. 2003 só com a tabela final, sem os gols. Fonte que resolveria: o arquivo da Somali Football Federation (SFF) ou a imprensa de Mogadíscio (Hiiraan Online, Goobjoog).
- Decisões do Guilherme (24/12, opção A em todas): ficam fora a era colonial (1933 a 1946/47) e a tutela da ONU (1950/51 a 1959/60). 2002 entra só com o campeão. 2004/06 é uma edição só (38 jogos e a tabela final). 2008/09 ("not known") fica fora. 2003 entra só com a tabela e 2009/10 só com o campeão. O Mogadishu City Club inclui o Mogadishu Municipality; o Heegan e o Somali Police ficam separados; o play-off do título de 2021 é W.O. do Horseed.
- 2022: o Midnimo, o Raadsan e o Jeenyo desistiram (jogos anulados; ficam no fim da classificação). O ogol diverge da RSSSF em três pontos: 29 placares do returno de 2023/24 (vários impossíveis), a 2024/25 com as datas um ano antes e o mando trocado em 2 jogos (2024/25 e 2025/26). Fica a RSSSF, que fecha com as tabelas.
- Sem artilheiros: a Wikipédia en só tem 2023/24 e 2024/25, sem 2ª fonte (COD1-009). Autores dos gols só em 2 jogos de 2004/06; nenhum cartão; nenhum vice de 1967 a 2002.
- Identidade a conferir: Mogadishu City Club = Conis = Banaadir Telecom = Banaadir SC = Mogadishu Municipality; Dekedda = Ports Authority = Ports FC (o Marine Club de 1984, "related to Dekadaha?", fica separado); Sahafi Hotel = SITT Daallo = Sahafi FC; LLPP Jeenyo = Lavori Publici = Jeenyo United; Gasko = GASCO = Kesco; Badbaado = Muqdisho FC; Jazeera SC = Mogadishu United = KIGS SC. Madbacadda = National Printing Agency vem do nome somali, do ogol e da Wikipédia en (a RSSSF não liga os dois). O Dalsan de 2003 ("[Horseed?]") fica separado do Horseed.

## 10. Arquivos e comandos

Código em `coleta/som-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário das edições do campeonato da Somália no ogol ("Liga Somália", ogol.com.br/competicao/liga-somalia/ |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato da Somália para data/coleta/som-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Somália, em inglês ("Somali First Division") e em |
| `clubes_som.py` | Identidade dos clubes da Somália: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato da Somália (som-1): de 1967 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato da Somália, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato da Somália e grava o pacote em data/coleta/som-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato da Somália: trechos das páginas da RSSSF (data/coleta/som-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py; sem a ESPN, que não tem a liga somali). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia (data/coleta/som-1/wikipedia/en_<temporada>.txt; sem tabela |

- Fontes baixadas: `data/coleta/som-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-som-1/`.
- Pacote: `data/coleta/som-1/pacote/`; relatório: `docs/coleta/som-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/som-1/baixar_ogol.py
python coleta/som-1/baixar_rsssf.py
python coleta/som-1/baixar_wikipedia.py
python coleta/som-1/importar.py
python coleta/som-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py som-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

