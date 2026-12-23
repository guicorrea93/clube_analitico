# Campeonato Ruandês (`rwa-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/rwa-1/pacote/`, do código `coleta/rwa-1/` e do relatório `docs/coleta/rwa-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 47, de 1969 a 2025/26; 22 sem jogos.
- **Jogos:** 4239 (4185 com placar); **gols:** 9270; **gols com autor:** 615 (7%); **cartões:** 0.
- **Clubes:** 46; **artilheiros:** 6 edições com artilheiro (7 linhas, com empates).
- **Classificação final:** 47 edições; **tabelas publicadas guardadas para conferência:** 358 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional de Ruanda (Championnat National de 1ère Division, Primus National Football League, Azam Rwanda Premier League, Rwanda Premier League) de 1969 a 2025/26, os anos com campeão conhecido da lista da RSSSF: 47 campeões. A era colonial, os anos de campeão desconhecido, 1982, 1990-91 e 1994 (sem campeonato) ficam de fora. Até 1999 só o campeão; jogos de 2001 em diante (completos de 2006 em diante, menos a 2011/12, só com a tabela). Em 2025/26 o Al-Hilal e o Al-Merreikh, convidados do Sudão, jogaram a liga: o Al-Hilal terminou em 1º e o título nacional é do APR.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional de Ruanda (rwa-1): de 1969 a 2025/26, os anos com campeão conhecido da lista da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões): o campeonato nacional
(Championnat National de 1ère Division, Primus National Football League, Turbo King, Azam Rwanda Premier League, Rwanda
Premier League), como a lista de campeões da RSSSF (tablesr/rwanchamp.html, "Number of (Known) Titles": 47): 47 edições,
todas com campeão. Decisões do Guilherme (23/12, opção A em todas):
- 2025/26: os jogos do Al-Hilal e do Al-Merreikh (Omdurman, convidados do Sudão) entram e a tabela fica como a página
  (o Al-Hilal em 1º, sem situação de campeão); o campeão é o APR, 2º (FORA_DO_TITULO no importar.py);
- 1989/90 (o Kiyovu, 2-1 na final contra o Panthères Noires) entra como edição separada da de 1989, sem jogos;
- 1968 (o "Tournoi National (status unclear)") fica de fora: a edição começa em 1969;
- 2020/21: só a temporada refeita (grupos e os dois play-offs de turno único); os 16 jogos de dezembro de 2020, antes
  do abandono, ficam de fora;
- 2019/20: abandonada em 22/05/2020 com a tabela da rodada 23 dada como final (APR campeão); os 4 jogos da rodada 24
  (14/03, anulados) ficam de fora;
- os anos só com o campeão (1969 a 1999) entram sem jogos; 1980, 2000 e 2001 com o topo da tabela (parcial);
- 2005: vale a "Reported Final Table" (a oficial), com os 151 jogos conhecidos.
Ficam de fora a era colonial (1945 a 1959), os anos de campeão desconhecido (1960 a 1968, 1970, 1972 a 1974, 1976 a
1979), 1982 e 1990-91 ("not held"), 1994 (o genocídio; a lista emenda na 1994/95), a 2026/27 (em andamento), as copas
(Amahoro Cup / Coupe de la Paix, Supercopa e torneios) e a 2ª e a 3ª divisões.

Temporadas: os rótulos da lista. Ano civil em 1969, 1971, 1975, 1980, 1981, 1983 a 1989, 1992, 1993 e 1996 a 2006; duas
metades em 1989/90, 1994/95 e de 2006/07 a 2025/26. O nome do arquivo da página usa o ano do fim (rwan2010 é a 2009/10).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (rwan01 ... rwan09, rwan2010 ... rwan2026). trechos:
[(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª divisão ("Championnat National de
1ère Division", "Azam Rwanda Premier League", "Rwanda Premier League"); linha final None: a copa ou outra competição
(FIM_PADRAO). O ogol ("Liga Ruanda") tem os jogos de 2014/15 e de 2017/18 a 2025/26: 2ª fonte (data e placar), casado
em outras_fontes.
```

**Edições:** 47, de 1969 a 2025/26, os anos com campeão conhecido da lista de campeões da RSSSF (`rwanchamp.html`, "Number of (Known) Titles": 47): todas com campeão. Temporadas como os rótulos da lista: ano civil em 1969, 1971, 1975, 1980, 1981, de 1983 a 1989, 1992, 1993 e de 1996 a 2006; duas metades em 1989/90, 1994/95 e de 2006/07 a 2025/26. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12.

**Fontes:** RSSSF (lista de campeões, com o vice só em 1989/90 e 1993 e na NB de 1992, 1998 e 1999; as páginas de temporada: o topo da tabela em 1980, 2000 e 2001, parte dos jogos de 2001 a 2005, a temporada inteira de 2006 em diante, menos a 2011/12, só com a tabela); ogol (Liga Ruanda: os jogos de 2014/15 e de 2017/18 a 2025/26, para conferir data e placar); Wikipédia (a lista de campeões do artigo fr, 2ª fonte do campeão, com o 1989/90 pela do en; a lista de artilheiros do en; as tabelas dos artigos de temporada em inglês, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas. Regras em `coleta/rwa-1/clubes_rwa.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1993). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols).

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 20.
- **Edições com alguma tabela divergente** (0; motivo no relatório, na edição): nenhuma.
- **Edições sem tabela para conferir** (27): 1969, 1971, 1975, 1980, 1981, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1989/90, 1992, 1993, 1994/95, 1996, 1997, 1998, 1999, 2000, 2001, 2002, 2003, 2004, 2005, 2011/12.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1970s | 2 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 7 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 11 | 1036 | 97% | 0% | 98% | 0% | 0% | 0% | 16% | 0.0 |
| 2010s | 10 | 1825 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 6 | 1378 | 100% | 0% | 98% | 0% | 0% | 0% | 7% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1969 a 1975: 1 clubes
- 1980: 3 clubes
- 1981 a 1989: 1 clubes
- 1989/90 a 1993: 2 clubes
- 1994/95 a 1997: 1 clubes
- 1998 a 1999: 2 clubes
- 2000: 4 clubes
- 2001: 5 clubes
- 2002: 4 clubes
- 2003 a 2006/07: 14 clubes
- 2007/08 a 2010/11: 12 clubes
- 2011/12: 13 clubes
- 2012/13 a 2014/15: 14 clubes
- 2015/16 a 2024/25: 16 clubes
- 2025/26: 18 clubes

**Pontos por vitória:**

- 1969 a 1993: 2
- 1994/95 a 2025/26: 3

**Nome oficial:**

- 1969 a 2004: Championnat National de 1ère Division
- 2005 a 2012/13: Primus National Football League
- 2013/14 a 2014/15: Turbo King National Football League
- 2015/16 a 2019/20: Azam Rwanda Premier League
- 2020/21 a 2025/26: Rwanda Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1969 a 1975: sem jogos (só o campeão)
- 1980: sem jogos (só a classificação incompleta)
- 1981 a 1989: sem jogos (só o campeão)
- 1989/90 a 1993: sem jogos (só o campeão e o vice)
- 1994/95 a 1997: sem jogos (só o campeão)
- 1998 a 1999: sem jogos (só o campeão e o vice)
- 2000: sem jogos (só a classificação incompleta)
- 2001: jogos incompletos (só o resultado que a página traz)
- 2002 a 2005: jogos incompletos (só os resultados que a página traz)
- 2006 a 2010/11: pontos corridos
- 2011/12: sem jogos (só a tabela final)
- 2012/13 a 2019/20: pontos corridos
- 2020/21: 4 grupos + grupos do título e do rebaixamento
- 2021/22 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2020/21: Primeira fase (grupos, 4 grupos); Grupo do rebaixamento (liga); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 28 edições
- lista de campeões da RSSSF: 19 edições

**Observações das edições:**

- 1980: a página só traz os três primeiros da tabela final (jogos e pontos): "three more teams played"
- 2000: a página só traz os quatro primeiros da tabela final (jogos e pontos): "Apparently there were 12 teams in the league"
- 2001: a página só traz um jogo (Flash x APR, em agosto) e o topo da tabela final (o 1º ao 4º e o 8º, só os pontos dos três primeiros); "9 clubs participated"
- 2002: a página só traz os jogos das rodadas 22, 25 e 26 (incompletas) e o topo da tabela final (o Rayon Sports campeão com 61 pontos, o APR com 60, o Kiyovu 3º e o Les Citadins 6º); rebaixados: Ntaruka e Umutara
- 2003: 1ª fase em turno único (14 clubes) e dois play-offs: o do título (os 6 primeiros) e o do rebaixamento (os 8 últimos); a classificação é a das duas poules (a do rebaixamento só com o saldo e os pontos); a página só traz três jogos da 1ª fase
- 2004: a página só traz parte dos jogos e a tabela final com as colunas incompletas (vitórias, empates e derrotas só dos três primeiros; o saldo de alguns)
- 2005: a página traz 151 dos 182 jogos e duas tabelas: a da soma dos jogos conhecidos ("based on known results", sem alguns gols) e a "Reported Final Table", que é a classificação (decisão do Guilherme, 23/12)
- 2011/12: a página só traz a tabela final (13 clubes), sem jogos; o Isonga FC (a seleção sub-20) entrou durante a temporada; o Nyanza FC caiu ("apparently because of move Rayon Sports to Nyanza")
- 2019/20: temporada abandonada em 22/05/2020 por causa da Covid-19, com a tabela depois da 23ª rodada dada como final ("standings after round 23 considered final"), APR campeão; os 4 jogos da 24ª rodada (14/03/2020, depois anulados) ficam de fora (decisão do Guilherme, 23/12)
- 2020/21: a temporada começada em novembro de 2020 foi parada em 12/12 pela Covid-19 e abandonada (os 16 jogos ficam de fora: decisão do Guilherme, 23/12); a temporada refeita em maio e junho de 2021 teve 4 grupos de 4 clubes e dois play-offs de turno único (o do título e o do rebaixamento)
- 2025/26: o Al-Hilal e o Al-Merreikh (Omdurman, Sudão) entraram como convidados depois da 7ª rodada e jogaram fora da tabela de rodadas; o Al-Hilal terminou em 1º ("league champions"), mas o título nacional é do APR, 2º (decisão da federação; decisão do Guilherme, 23/12)

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- APR FC: 24
- Rayon Sports: 9
- Kiyovu Sports: 6
- Panthères Noires: 5
- Mukungwa FC: 2
- ATRACO FC: 1

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1969 | Kiyovu Sports | — |
| 1971 | Kiyovu Sports | — |
| 1975 | Rayon Sports | — |
| 1980 | Panthères Noires | Rayon Sports |
| 1981 | Rayon Sports | — |
| 1983 | Kiyovu Sports | — |
| 1984 | Panthères Noires | — |
| 1985 | Panthères Noires | — |
| 1986 | Panthères Noires | — |
| 1987 | Panthères Noires | — |
| 1988 | Mukungwa FC | — |
| 1989 | Mukungwa FC | — |
| 1989/90 | Kiyovu Sports | Panthères Noires |
| 1992 | Kiyovu Sports | Mukura Victory Sports |
| 1993 | Kiyovu Sports | Mukura Victory Sports |
| 1994/95 | APR FC | — |
| 1996 | APR FC | — |
| 1997 | Rayon Sports | — |
| 1998 | Rayon Sports | Mukura Victory Sports |
| 1999 | APR FC | Mukura Victory Sports |
| 2000 | APR FC | Rayon Sports |
| 2001 | APR FC | Rayon Sports |
| 2002 | Rayon Sports | APR FC |
| 2003 | APR FC | Kiyovu Sports |
| 2004 | Rayon Sports | APR FC |
| 2005 | APR FC | Rayon Sports |
| 2006 | APR FC | ATRACO FC |
| 2006/07 | APR FC | Rayon Sports |
| 2007/08 | ATRACO FC | APR FC |
| 2008/09 | APR FC | ATRACO FC |
| 2009/10 | APR FC | ATRACO FC |
| 2010/11 | APR FC | Kiyovu Sports |
| 2011/12 | APR FC | Police FC (Ruanda) |
| 2012/13 | Rayon Sports | Police FC (Ruanda) |
| 2013/14 | APR FC | Rayon Sports |
| 2014/15 | APR FC | AS Kigali |
| 2015/16 | APR FC | Rayon Sports |
| 2016/17 | Rayon Sports | Police FC (Ruanda) |
| 2017/18 | APR FC | AS Kigali |
| 2018/19 | Rayon Sports | APR FC |
| 2019/20 | APR FC | Rayon Sports |
| 2020/21 | APR FC | AS Kigali |
| 2021/22 | APR FC | Kiyovu Sports |
| 2022/23 | APR FC | Kiyovu Sports |
| 2023/24 | APR FC | Rayon Sports |
| 2024/25 | APR FC | Rayon Sports |
| 2025/26 | APR FC | Rayon Sports |

**Rebaixados marcados na classificação:** 43 em 23 edições (só onde a tabela publicada marca a queda); quem mais caiu: AS Muhanga (5), Espoir FC de Rusizi (3), Gicumbi FC (3), Nyanza FC (2), Flash FC de Gitarama (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2014/15: Rayon Sports -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/rwa-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 7)

- **rwan2021 · 329:** «Championship Playoff» → «Relegation Playoff»: o título do play-off do rebaixamento repete "Championship Playoff" (a tabela de baixo tem os 3º e 4º dos grupos e os rebaixados)
- **rwan07 · 144:** «[date?; before Jul 8]» → «[date?]»: o título de data "[date?; before Jul 8]" era lido como os autores do jogo de cima (o jogo de baixo, Jeunesse x AS Kigali, fica sem data: antes de 8/7/2007)
- **rwan08 · 182:** «64pen,» → «64pen, Mbuyu Twite 15, 58, 67, Elias Uzamukunda 34, 43, Kabange Twite 38, Hegman Ngoma 71, Sadou Boubakary 80]»: os autores do 13-0 vêm em três linhas: juntados numa (o leitor só junta uma linha)
- **rwan08 · 183:** «Mbuyu Twite 15, 58, 67, Elias Uzamukunda 34, 43,» → «»: continuação juntada na linha 182
- **rwan08 · 184:** «Kabange Twite 38, Hegman Ngoma 71, Sadou Boubakary 80]» → «»: continuação juntada na linha 182
- **rwan2019 · 311:** «Round 9» → «Round 19»: a rodada entre a 18ª e a 20ª vem como "Round 9" (a 9ª já está na linha 154)
- **rwan2020 · 142:** «Rund 9» → «Round 9»: "Rund 9": o título da 9ª rodada sem o "o"

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2004 · rwan04:101:** [descartado] a linha "Kigali City drw Kiyovu Sport" (data e mando desconhecidos) repete a da linha 90; o returno é o 1-1 de 2/12: fica um só
- **2020/21 · rwan2021:174:** [oficial = None] a nota diz "possibly awarded 3-0", mas a tabela do grupo conta o 2-1 de campo (AS Kigali 12-7, Etincelles 7-15): fica o 2-1

### Tabelas da página que não são da edição (`TABELAS_FORA`, 2)

- **2005 · rwan05:17:** tabela da soma dos jogos conhecidos ("based on known results", sem alguns gols): a classificação é a "Reported Final Table" (decisão do Guilherme, 23/12)
- **2005 · rwan05:372:** tabela da soma dos jogos conhecidos ("based on known results", repetida no fim da página): a classificação é a "Reported Final Table"

### Divergências entre fontes já explicadas (`EXPLICACOES`, 14)

- **1989/90:** A lista da RSSSF dá o Kiyovu Sports campeão, 2-1 na final contra o Panthères Noires (fonte: sports24ghana), como a Wikipédia en ("1990"); a Wikipédia fr, a pt e o ogol dão "não disputado". Entra como edição separada da de 1989, sem jogos (decisão do Guilherme, 23/12).
- **2005:** A soma dos jogos lidos (151 com placar, 31 só com o vencedor) fecha com a tabela "based on known results" da página, menos um gol contra a mais do Kigali City FC, do Renaissance de Kigali e do Mukungwa FC (a página dá "[?-0]" e "also reported" em alguns jogos deles); a classificação é a "Reported Final Table", que tem mais gols (os placares que faltam).
- **2014/15:** O ogol troca o mandante e o visitante (mesma data e mesmo placar) em 1 jogo (Kiyovu Sports x Musanze FC, 7/3/2015, 2-0); fica o mando da RSSSF.
- **2014/15:** O ogol tem 5 jogos sem data e sem rodada com um placar falso ("19-0", "20-0"), que ficam fora do casamento (outras_fontes); a RSSSF tem os 5. Datas do ogol diferentes em 3 jogos, casados pelo par de clubes e pelo placar.
- **2017/18:** O ogol tem datas diferentes em 32 jogos (8 com "2017-02-17", um ano antes da rodada de 17 e 18/2/2018; os outros com a data marcada, antes do adiamento), casados pelo par de clubes e pelo placar; fica a data da RSSSF.
- **2018/19:** O ogol tem datas diferentes em 39 jogos (a data marcada, antes do adiamento: várias rodadas inteiras em 14/12/2018, 18/12/2018 e 30/05/2019), casados pelo par de clubes e pelo placar; fica a data da RSSSF.
- **2023/24:** O ogol chama o Muhazi United de "Rwamagana City FC" (o nome antigo: "Rwamagana City FC rebranded to Muhazi United FC").
- **2023/24:** O ogol dá 0-0 em 6 jogos que a RSSSF tem com outro placar (a rodada de 8 e 9/12/2023 e AS Kigali x APR, 15/4/2024): é o placar que o ogol põe no jogo sem resultado; fica o da RSSSF, que fecha com a tabela.
- **2023/24:** Placar diferente no ogol em 2 jogos (Rayon Sports 2-0 Muhazi United, 6/12/2023: ogol 1-0; Etoile de l'Est 0-3 Police, 8/12/2023: ogol 0-2): fica o da RSSSF, que fecha com a tabela.
- **2024/25:** O ogol chama o Muhazi United de "Rwamagana City FC". Nos dois jogos Musanze x Muhazi, o ogol troca as datas dos dois turnos e dá 1-1 nos dois (a RSSSF: 1-1 no 1º turno, 18/8/2024, e 0-1 para o Musanze no returno, 26/4/2025); o returno fica sem par no ogol.
- **2024/25:** Dois jogos suspensos e completados depois ("remaining 30'", "remaining 33'"): Mukura x Gorilla (suspenso em 9/3/2025 com 1-0, terminado em 10/3 com 2-0) e Bugesera x Rayon Sports (suspenso em 17/5 com 2-0, terminado em 21/5 com 2-1). O jogo suspenso fica como abandonado (não vale na tabela) e o completado com o placar final; o ogol tem só o placar da suspensão (1-0 e 2-0) e os dois ficam sem par.
- **2024/25:** O ogol dá 0-0 em 1 jogos que a RSSSF tem com outro placar (Mukura x Muhazi United, 8/2/2025): é o placar que o ogol põe no jogo sem resultado; fica o da RSSSF, que fecha com a tabela.
- **2024/25:** Placar diferente no ogol em 2 jogos (Musanze 1-1 Mukura, 19/10/2024: ogol 0-1; Marines 3-1 Mukura, 1/3/2025: ogol 2-1); datas do ogol diferentes em 2 jogos (Gorilla x Etincelles e Police x Rayon Sports, adiados de março para maio de 2025): fica a RSSSF, que fecha com a tabela.
- **2025/26:** A Wikipédia en dá o Al-Hilal de Omdurman campeão ("league champions"); a RSSSF, a Wikipédia fr e a pt dão o APR (o título nacional, decidido pela federação; o mesmo caso da Mauritânia 2024/25). O Al-Hilal e o Al-Merreikh ficam na tabela, na posição da página, sem situação; o vice é o Rayon Sports, 4º, o melhor ruandês depois do APR.

### Identidade dos clubes

Regras em `coleta/rwa-1/clubes_rwa.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Ruanda: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("APR FC", "Rayon Sports", "Kiyovu Sports",
  "Mukura Victory Sports"); a cidade é a de hoje (Huye é a antiga Butare, Rubavu a Gisenyi, Musanze a Ruhengeri,
  Muhanga a Gitarama, Ngoma a Kibungo, Rusizi a Cyangugu, Karongi a Kibuye, Nyamagabe a Gikongoro, Gicumbi a Byumba).
- Os que mudaram de nome são um só, pelas notas das páginas da RSSSF:
  Gicumbi FC = Zèbres FC de Byumba ("Zebra FC (Byumba) ... [now called Gicumbi FC]", 2000); Umurabyo de Rwamagana =
  Nyamata FC = Bugesera ("Nyamata FC were renamed and relocated and play 2007 as Umuraybo (Rwamagana)", 2006; "[*] new
  name for Bugesera", 2006/07); Muhazi United = Rwamagana City FC ("Rwamagana City FC rebranded to Muhazi United FC",
  2023/24; o ogol ainda o chama de "Rwamagana City FC" em 2023/24 e 2024/25); Gorilla FC = SEC Academy ("SEC Academy renamed Gorilla FC", 2019/20); Mukungwa FC (o
  "Muhungwa (Ruhengeri)" da lista de campeões de 1988 e 1989; "Mukungwa" nas páginas e nas Wikipédias).
- Separados (sem nota que os ligue): o Umurabyo (2006/07) e o Bugesera FC (de 2015/16 em diante); o Panthères Noires
  (o clube do exército antes do genocídio) e o APR FC (o de depois: a NB da lista de campeões); o Les Citadins (2001 a
  2003), o Kigali City FC (2004 e 2005) e o AS Kigali (de 2006 em diante); o Mukungwa FC e o Musanze FC (em 2006 os dois
  jogam a 2ª divisão em grupos diferentes); o Flash FC de Gitarama (até 2006) e o AS Muhanga (de 2010/11 em diante).
- Nomes curtos que dependem do ano: "Kigali" e "Kigali FC" são o Kigali City FC em 2004 e 2005 e o AS Kigali de 2006 em
  diante.
- Nomes genéricos levam a cidade ou o país (outros pacotes, e as outras ligas da África coletadas ao mesmo tempo, têm
  clubes com o mesmo nome): Police FC (Ruanda), Espoir FC de Rusizi, Simba (Ruanda), Military Police (Ruanda), Heroes
  FC (Ruanda), Vision FC (Ruanda), Sunrise FC (Ruanda; de Nyagatare, em 2024/25 em Rwamagana), La Jeunesse de Kigali,
  Renaissance de Kigali, Léopard FC de Kigali, Espérance de Kigali, Etoile de l'Est de Ngoma, Flash FC de Gitarama.
- Convidados de fora (2025/26): o Al-Hilal e o Al-Merreikh de Omdurman levam o nome e o país do pacote do Sudão (sdn-1),
  para serem o mesmo clube: "Al-Hilal de Omdurman" e "Al-Merreikh".

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** a era colonial (1945 a 1959), os anos de campeão desconhecido (1960 a 1968, 1970, 1972 a 1974, 1976 a 1979), 1982 e 1990-91 ("not held"), 1994 (o genocídio), a 2026/27 (em andamento), a Amahoro Cup (Coupe de la Paix), a Supercopa, os torneios de fim de temporada e a 2ª e a 3ª divisões.
- **Edições sem jogos** (22): 1969, 1971, 1975, 1980, 1981, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1989/90, 1992, 1993, 1994/95, 1996, 1997, 1998, 1999, 2000, 2011/12.
- **Décadas com menos da metade dos gols com autor:** 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- 1969 a 1999 só com o campeão (a RSSSF não tem página desses anos, menos o texto de 1975 e os três primeiros de 1980); o vice só em 1989/90 e 1993 (a final da lista) e em 1992, 1998 e 1999 (a NB da lista). 2000 e 2001 só com o topo da tabela; 2001 a 2005 com parte dos jogos (2005: 151 de 182 com placar); 2011/12 só com a tabela final. Fonte que resolveria: o arquivo da FERWAFA ou a imprensa de Kigali (The New Times, Imvaho Nshya).
- Decisões do Guilherme (23/12, opção A em todas): 2025/26 com o Al-Hilal e o Al-Merreikh (convidados do Sudão) na tabela, o Al-Hilal em 1º sem situação e o APR campeão; 1989/90 (Kiyovu) separado de 1989, sem jogos; 1968 fora; 2020/21 só com a temporada refeita (sem os 16 jogos de dezembro de 2020); 2019/20 com a tabela da 23ª rodada; 1969 a 1999 só com o campeão; 2005 com a "Reported Final Table".
- 2 pontos por vitória até 1993 (só a tabela de 1980 confirma) e 3 de 1994/95 em diante. 2005: a soma dos jogos fecha com a tabela "based on known results" menos um gol contra do Kigali City, do Renaissance e do Mukungwa. A Wikipédia en dá o Al-Hilal campeão em 2025/26 e põe o Kiyovu em 1968, 1970 e 1973; o fr, o pt e o ogol dão 1989/90 não disputado.
- Artilheiros com duas fontes em 6 anos (COD1-009; 2001 e 2008/09 ficam de fora: a RSSSF é a contagem do meio da temporada); autores dos gols só de 2006/07 a 2010/11 e em algumas rodadas de 2018/19, 2022/23 e 2023/24; cartões, nenhum.
- Identidade a conferir: Gicumbi FC = Zèbres de Byumba; Muhazi United = Rwamagana City; Umurabyo = Nyamata (o Bugesera de 2006; o Bugesera FC de 2015/16 separado); Gorilla FC = SEC Academy; Mukungwa FC = o "Muhungwa" da lista. Separados: Panthères Noires x APR, Les Citadins x Kigali City FC x AS Kigali, Mukungwa x Musanze, Flash FC x AS Muhanga. O ogol chama o Muhazi United de "Rwamagana City FC" em 2023/24 e 2024/25, tem datas erradas em 2017/18 e 2018/19 e troca o mando em 1 jogo de 2014/15.

## 10. Arquivos e comandos

Código em `coleta/rwa-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato de Ruanda no ogol ("Liga Ruanda", id 2899) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional de Ruanda para data/coleta/rwa-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Ruanda, em inglês ("Rwanda Premier League"), em |
| `clubes_rwa.py` | Identidade dos clubes de Ruanda: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato nacional de Ruanda (rwa-1): de 1969 a 2025/26, os anos com campeão conhecido da lista da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional de Ruanda, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional de Ruanda e grava o pacote em data/coleta/rwa-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato de Ruanda: trechos das páginas da RSSSF (data/coleta/rwa-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (2ª fonte do campeonato de Ruanda; o 3º passo do casamento veio da tog-1). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/rwa-1/wikipedia/en_<temporada>.txt). A |

- Fontes baixadas: `data/coleta/rwa-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-rwa-1/`.
- Pacote: `data/coleta/rwa-1/pacote/`; relatório: `docs/coleta/rwa-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/rwa-1/baixar_ogol.py
python coleta/rwa-1/baixar_rsssf.py
python coleta/rwa-1/baixar_wikipedia.py
python coleta/rwa-1/importar.py
python coleta/rwa-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py rwa-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

