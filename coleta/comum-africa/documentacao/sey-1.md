# Campeonato Seichelense (`sey-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/sey-1/pacote/`, do código `coleta/sey-1/` e do relatório `docs/coleta/sey-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 46, de 1979 a 2025/26; 17 sem jogos.
- **Jogos:** 2708 (2672 com placar); **gols:** 8677; **gols com autor:** 580 (7%); **cartões:** 0.
- **Clubes:** 44; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 46 edições; **tabelas publicadas guardadas para conferência:** 356 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** 1ª divisão de Seicheles (First Division, Barclays League Division One, Seypearl Premier League, Premier League) de 1979 a 2025/26, como a lista de campeões da RSSSF: 46 edições, 45 com campeão (2002 com título dividido) e a 2020/21 abandonada pela Covid-19. De 1982 a 1992, a era da regionalização (times de distrito). Ficam de fora o 1976, os anos de campeão desconhecido, a temporada de transição de 2019 e o play-off de acesso.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato de Seicheles (sey-1): de 1979 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): a 1ª divisão de Seicheles desde 1979, como a lista da RSSSF (tabless/seychamp.html,
"Number of Titles (45 (of which 1 shared, so 46 winners); since 1979)") e as Wikipédias en, fr e pt (fundação em
1979): 46 edições, 45 com campeão e a 2020/21 (abandonada pela Covid-19) sem campeão. Decisões do Guilherme (24/12):
- o 1976 (Juventus Rangers, que a RSSSF não conta) fica de fora; 1941-75 e 1977-78 (campeão desconhecido; colônia até
  1976) também; 1993 não teve competição;
- a era da regionalização (1982 a 1992, times de distrito) e a "classification league" de 1994 entram como edições
  normais (a lista oficial conta esses títulos);
- 2019 (temporada de transição, "no official championship", duas mini-ligas) fica de fora;
- 2002: título dividido, La Passe campeão (1º na tabela) e St Michel United co-campeão;
- de 2020/21 a 2022/23 entram todas as fases (os grupos Mahé e Inner-Island, a fase final e os playoffs de baixo), com
  o campeão e a classificação pela fase final;
- Saint Louis (até 2006), Sunshine e Saint Louis Suns United (a fusão de 2007) separados, como na lista da RSSSF; Mont
  Fleuri (1982 e 1984) diferente do Foresters;
- os W.O. de 2019/20 (data fictícia de 30/06) entram como resultado decidido fora de campo, sem data.
Ficam de fora as copas, a 2ª e a 3ª divisão, as ligas regionais e o play-off de acesso entre o penúltimo da 1ª divisão
e o vice da 2ª ("Promotion/Relegation Playoff", pela regra da moz-1).

Temporadas: ano civil de 1979 a 2018 (sem 1993); duas metades de 2019/20 a 2025/26 (rótulos da RSSSF; a página sey2020
é a 2019/20, a sey2026 a 2025/26).

Fontes dos jogos por edição: a página de cada temporada da RSSSF (sey88, sey90, sey94 ... sey99, sey00 ... sey09,
sey2010 ... sey2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª
divisão ("First Division", "Barclays League Division One", "Seypearl Premier League", "Premier League"; até 2006 a
página começa direto na tabela); linha final None: a copa, o play-off de acesso ou outra competição (FIM_SEMPRE). De
1979 a 1996 a RSSSF não tem jogos (1988, 1990, 1994 e 1995 só com a tabela). O ogol ("Liga Seicheles") tem os jogos de
2010 a 2013, 2017, 2018, 2019/20, 2021/22 (só a fase final) e 2022/23 (só a fase final): 2ª fonte (data e placar),
casado em outras_fontes.
```

**Edições:** 46, de 1979 a 2025/26, como a lista de campeões da RSSSF (`seychamp.html`, "Number of Titles (45 (of which 1 shared, so 46 winners); since 1979)") e as Wikipédias en, fr e pt (fundação em 1979): 45 com campeão (2002 com título dividido) e a 2020/21 sem campeão (abandonada pela Covid-19). Temporadas: ano civil de 1979 a 2018 (sem 1993, que não teve competição); duas metades de 2019/20 a 2025/26. Pesquisa de 24/12/2026, aprovada pelo Guilherme em 24/12 (opção A em todas as decisões).

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: de 1988 a 1995 só tabelas, de 1997 a 2003 parte dos jogos, a temporada inteira de 2000 e de 2002 em diante, menos 2003 e 2016); ogol (Liga Seicheles: os jogos de 2010 a 2013, 2017, 2018, 2019/20 e das fases finais de 2021/22 e 2022/23, para conferir data e placar); Wikipédia (a lista de campeões em francês, 2ª fonte do campeão, conferida também com a inglesa e a portuguesa; as tabelas dos artigos de temporada em francês, 3ª fonte; a lista de artilheiros em inglês).

**Clubes:** o nome da lista da RSSSF ou o mais usado pelas tabelas recentes; os que mudaram de nome são um só, pelas notas das páginas; nome genérico ou repetido leva a cidade (ou o país). Regras em `coleta/sey-1/clubes_sey.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos; 2 pontos por vitória até 1994). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar; empate sem placar ("drw") entra sem placar, com o resultado especial "emp" (a conferência conta o empate, sem gols). De 2020/21 a 2022/23, abaixo da fase final, os clubes vêm pela posição no playoff de baixo (ou no grupo) e pelos pontos, como nas outras ligas com grupos.

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 22.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2000.
- **Edições sem tabela para conferir** (23): 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1994, 1995, 1996, 1997, 1998, 1999, 2001, 2003, 2016.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 1 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 10 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 9 | 105 | 86% | 0% | 1% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 10 | 931 | 97% | 0% | 71% | 0% | 0% | 0% | 18% | 0.0 |
| 2010s | 10 | 1043 | 97% | 0% | 92% | 0% | 0% | 0% | 2% | 0.0 |
| 2020s | 6 | 629 | 100% | 0% | 98% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1979 a 1987: 1 clubes
- 1988: 10 clubes
- 1989: 1 clubes
- 1990: 9 clubes
- 1991 a 1992: 1 clubes
- 1994 a 1995: 12 clubes
- 1996: 1 clubes
- 1997: 10 clubes
- 1998: 9 clubes
- 1999: 8 clubes
- 2000: 9 clubes
- 2001: 8 clubes
- 2002: 9 clubes
- 2003 a 2006: 10 clubes
- 2007: 9 clubes
- 2008 a 2010: 8 clubes
- 2011 a 2015: 10 clubes
- 2016 a 2020/21: 12 clubes
- 2021/22: 14 clubes
- 2022/23: 18 clubes
- 2023/24 a 2025/26: 10 clubes

**Pontos por vitória:**

- 1979 a 1994: 2
- 1995 a 2025/26: 3

**Nome oficial:**

- 1979 a 2007: First Division
- 2008 a 2018: Barclays League Division One
- 2019/20 a 2020/21: Seypearl Premier League
- 2021/22 a 2025/26: Premier League

**Formato** (fases na ordem, do edicoes.csv):

- 1979 a 1987: sem jogos (só o campeão)
- 1988: sem jogos (só a classificação incompleta)
- 1989: sem jogos (só o campeão)
- 1990: sem jogos (só a classificação incompleta)
- 1991 a 1992: sem jogos (só o campeão)
- 1994: sem jogos (só a tabela final)
- 1995: sem jogos (só a classificação incompleta)
- 1996: sem jogos (só o campeão)
- 1997 a 1999: jogos incompletos (só os resultados que a página traz)
- 2000: pontos corridos
- 2001: jogos incompletos (só os resultados que a página traz)
- 2002: pontos corridos
- 2003: jogos incompletos (só os resultados que a página traz)
- 2004 a 2008: pontos corridos
- 2009: pontos corridos + grupos do título e do rebaixamento
- 2010 a 2015: pontos corridos
- 2016: jogos incompletos (só os resultados que a página traz)
- 2017 a 2019/20: pontos corridos
- 2020/21: temporada não terminada
- 2021/22: 2 grupos + grupos do título e do rebaixamento
- 2022/23: 3 grupos + grupos do título e do rebaixamento
- 2023/24 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2009: Primeira fase (liga); Grupo do rebaixamento (liga); Fase final (liga)
- 2021/22: Primeira fase (grupos, 2 grupos); Grupo do rebaixamento (grupos, 2 grupos); Fase final (liga)
- 2022/23: Primeira fase (grupos, 3 grupos); Grupo do rebaixamento (grupos, 2 grupos); Fase final (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 33 edições
- lista de campeões da RSSSF: 13 edições

**Observações das edições:**

- 1979: a RSSSF só traz o campeão (não há página da temporada)
- 1980: a RSSSF só traz o campeão (não há página da temporada)
- 1981: a RSSSF só traz o campeão (não há página da temporada)
- 1982: era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)
- 1983: era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)
- 1984: era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)
- 1985: era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)
- 1986: era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)
- 1987: era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)
- 1988: era da regionalização ("time of regionalisation"): times de distrito; a tabela final da RSSSF só traz jogos, gols e pontos, e a página avisa que ela não fecha ("2 points less than fits; total goal difference -3")
- 1989: era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)
- 1990: era da regionalização ("time of regionalisation"): times de distrito; a tabela final da RSSSF tem 10 times, mas o 10º vem sem nome ("[unknown]", 18 jogos, saldo -38, 4 pontos) e fica de fora
- 1991: era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)
- 1992: era da regionalização ("time of regionalisation"): a liga era disputada por times de distrito; a RSSSF só traz o campeão (não há página da temporada)
- 1994: "classification league" de 21 times, depois da volta dos clubes; a página só traz a parte de cima da tabela (12 times; os outros 9, "with far worse records", caíram: Mont Buxton, Mont Fleuri, Anse Royale, Grande Anse, Western Tigers, Foresters, Anse-aux-Pins, Bel Ombre e La Passe); a página não sabe por que o Beau Vallon tem 31 pontos ("[33?]") nem por que o Plaisance está em 9º, e não em 7º
- 1995: a RSSSF só traz a tabela final ("Reported Final Table"), que não fecha ("total GD -15"; o Falcons com a nota "[5 9 7 24?]"); a linha do St. Louis também não fecha (14 vitórias, 2 empates e 7 derrotas em 22 jogos) e fica só com os jogos, os gols e os pontos
- 1996: a página da RSSSF só traz o campeão (Saint Michel United) e o play-off de acesso (Bel Air x Ascot, fora da coleta)
- 1997: a página só traz a tabela final e três resultados (dois deles só com o vencedor); a linha do Western Tigers não fecha (5 vitórias, 3 empates e 8 derrotas em 18 jogos; a página: "2 more losses than wins"), e a classificação é a da página, com os jogos e os pontos dele
- 1998: a página só traz a tabela final e 18 resultados
- 1999: a página traz a tabela final e 84 dos 112 resultados
- 2001: a página traz a tabela final e 77 dos 112 resultados
- 2002: título dividido: a federação declarou campeões o La Passe e o St Michel United ("[shared]"), depois que o Anse Réunion x St Michel não foi jogado; o La Passe, 1º na tabela, fica como campeão e o St Michel como co-campeão
- 2003: a página traz a tabela final e 90 resultados, alguns sem os gols
- 2015: a página traz 84 dos 90 jogos e a tabela deles (17 das 18 rodadas): "unclear whether any of the remaining matches were played"; ninguém caiu (a liga passou a 12 clubes em 2016)
- 2016: a tabela da página é "based on known results": faltam 7 jogos ("tba") e os 10 jogos do Plaisance no returno, dados 0-2 contra ele depois da exclusão ("indicated as byes for their opponents"), que a página não lista (sem o mando, ficam de fora); a classificação é a tabela da página
- 2020/21: temporada abandonada em 25/02/2021 pela Covid-19 ("abandoned"), sem campeão: ficam as tabelas dos dois grupos na interrupção, e o playoff final foi cancelado

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Saint Louis FC: 13
- Saint Michel United: 12
- La Passe FC: 5
- Côte d'Or FC: 4
- Foresters: 3
- Mont Fleuri: 2
- Red Star de Anse-aux-Pins: 2
- Saint Louis Suns United: 2
- Sunshine SC: 1
- Anse Réunion FC: 1
- Sem campeão: 2020/21

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1979 | Saint Louis FC | — |
| 1980 | Saint Louis FC | — |
| 1981 | Saint Louis FC | — |
| 1982 | Mont Fleuri | — |
| 1983 | Saint Louis FC | — |
| 1984 | Mont Fleuri | — |
| 1985 | Saint Louis FC | — |
| 1986 | Saint Louis FC | — |
| 1987 | Saint Louis FC | — |
| 1988 | Saint Louis FC | Plaisance FC |
| 1989 | Saint Louis FC | — |
| 1990 | Saint Louis FC | Mont Buxton |
| 1991 | Saint Louis FC | — |
| 1992 | Saint Louis FC | — |
| 1994 | Saint Louis FC | Red Star de Anse-aux-Pins |
| 1995 | Sunshine SC | Saint Michel United |
| 1996 | Saint Michel United | — |
| 1997 | Saint Michel United | Sunshine SC |
| 1998 | Red Star de Anse-aux-Pins | Saint Michel United |
| 1999 | Saint Michel United | Red Star de Anse-aux-Pins |
| 2000 | Saint Michel United | Red Star de Anse-aux-Pins |
| 2001 | Red Star de Anse-aux-Pins | Saint Michel United |
| 2002 | La Passe FC | — |
| 2003 | Saint Michel United | Anse Réunion FC |
| 2004 | La Passe FC | Saint Louis FC |
| 2005 | La Passe FC | Saint Louis FC |
| 2006 | Anse Réunion FC | Saint Michel United |
| 2007 | Saint Michel United | Super Magic Brothers |
| 2008 | Saint Michel United | La Passe FC |
| 2009 | La Passe FC | Saint Michel United |
| 2010 | Saint Michel United | La Passe FC |
| 2011 | Saint Michel United | La Passe FC |
| 2012 | Saint Michel United | La Passe FC |
| 2013 | Côte d'Or FC | La Passe FC |
| 2014 | Saint Michel United | La Passe FC |
| 2015 | Saint Michel United | Saint Louis Suns United |
| 2016 | Côte d'Or FC | Saint Michel United |
| 2017 | Saint Louis Suns United | Côte d'Or FC |
| 2018 | Côte d'Or FC | Red Star Defence Forces |
| 2019/20 | Foresters | Côte d'Or FC |
| 2020/21 | — | — |
| 2021/22 | La Passe FC | Saint Michel United |
| 2022/23 | Foresters | Côte d'Or FC |
| 2023/24 | Saint Louis Suns United | Foresters |
| 2024/25 | Côte d'Or FC | Anse Réunion FC |
| 2025/26 | Foresters | Côte d'Or FC |

**Rebaixados marcados na classificação:** 30 em 21 edições (só onde a tabela publicada marca a queda); quem mais caiu: Plaisance FC (3), The Lions de Cascade (3), Northern Dynamo (2), Saint John Bosco (2), Revengers (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1994: Beau Vallon -2
- 2008: Anse Réunion FC -3
- 2009: La Passe FC +13
- 2009: Saint Michel United +17
- 2009: Anse Réunion FC +11
- 2009: Saint Louis Suns United +10
- 2009: Light Stars +8
- 2009: Northern Dynamo +6
- 2009: Super Magic Brothers +7
- 2009: Foresters +2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/sey-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 3)

- **sey99 · 65:** «May 24[?]» → «[May 24?]»: o colchete no lugar errado ("May 24[?]") escondia a data dos três jogos de baixo
- **sey99 · 178:** «[Oct]» → «[Oct ?]»: cabeçalho só com o mês ("[Oct]"): o jogo de baixo fica sem data
- **sey2022 · 479:** «{Jun 15]» → «[Jun 15]»: chave no lugar do colchete ("{Jun 15]")

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 2)

- **2016 · sey2016:174:** [oficial = (0, 2)] o Plaisance não compareceu (o 2º W.O., que o excluiu: "excluded after second failure to show"); a tabela conta o jogo como 0-2
- **2008 · sey08:34:** [oficial = None] a nota diz "later awarded 2-0?" (com interrogação), mas a tabela da página fecha com o 2-1 de campo; só os números "reported" da página ([77-14], [28-59]) fecham com o 2-0

### Divergências entre fontes já explicadas (`EXPLICACOES`, 18)

- **1982:** Campeão Mont Fleuri (time de distrito, "Mont Fleuri (Victoria)" na lista da RSSSF): separado do Foresters (Mont Fleuri) e do Mont Fleuri FC de 2022/23, como a lista da RSSSF conta os títulos (a Wikipédia en liga o Mont Fleuri ao Foresters; decisão do Guilherme, 24/12).
- **1984:** Campeão Mont Fleuri (time de distrito): separado do Foresters, como em 1982.
- **1994:** Classificação: a tabela parcial da página (os 12 primeiros dos 21); o St. Louis e o Red Star empatam com 36 pontos, e a página põe o St. Louis em 1º (é o campeão da lista).
- **1999:** A tabela do meio da temporada ("Table:", só com os pontos) fica de fora; o "Ascot - St. Michel" de 3/9 vem sem resultado e o "St Louis 2-0 [?]" de 24/10, sem o adversário: os dois ficam de fora.
- **2000:** Divergência que fica (sem terceira fonte: a tabela da Wikipédia fr é a da RSSSF): o Saint Louis e o Ascot têm, cada um, um gol a mais de pró e um a mais de contra na tabela do que nos jogos; qualquer um dos quatro jogos entre os dois fecharia a conta com um gol a mais para cada lado. Nenhum placar foi mudado.
- **2002:** O Anse Réunion x St Michel do returno foi jogado (4-1), anulado e mandado repetir; a repetição (17/12) não foi jogada, e a federação deu o título aos dois líderes: os dois jogos entram como não jogados, e a tabela (St Michel e Anse Réunion com 31 jogos) fecha assim.
- **2008:** A página dá a tabela com os gols contados pelos jogos e, entre colchetes, os números "reported" ([77-14] do St Michel, [34-33] do Anse Réunion, [28-59] do Foresters, [23-79] do Plaisance): a classificação é a tabela da página, que fecha com os jogos.
- **2009:** Depois de 14 rodadas, os 4 primeiros jogam o "Championship Playoff" e os 4 últimos o "Relegation Playoff" (turno e returno), com os pontos da fase regular divididos por dois; a classificação é a dos dois playoffs, com esses pontos (o ajuste de pontos das linhas é a metade levada da fase regular). O St Michel protestou contra a divisão dos pontos ("claiming regulations state a win should count for 3"), sem efeito na página.
- **2010:** Ninguém caiu ("as top level was later extended to 10 clubs for 2011, no club was relegated"): o Saint Roch United, último, fica sem a situação de rebaixado.
- **2012:** O ogol não tem a 3ª rodada da RSSSF (29 a 31/03) e traz, como "R10" (7 a 9/06), cinco jogos que a RSSSF não tem e que repetem confrontos de outras rodadas (La Passe 7-2 Quincy, Saint Michel 3-2 Lightstars, Anse Réunion 2-1 Northern Dynamo, Côte d'Or 4-0 St. Roch, Saint Louis 2-0 St. Francis): ficam sem par; fica a RSSSF, cuja tabela fecha com os 90 jogos.
- **2013:** O ogol repete a 13ª rodada como 14ª (os mesmos cinco jogos, uma semana depois) e não tem a 14ª rodada da RSSSF (17 a 19/10): os cinco jogos repetidos ficam sem par.
- **2019/20:** O Victoria City foi excluído em dezembro ("struck off the list of SFF members and excluded from the league"), com o resto dos jogos dado 0-2 contra ele; a tabela da página o põe no fim, sem posição ("Excluded"), e ele fica em 12º. Depois da parada da Covid-19, Saint Michel, Northern Dynamo, Red Star Defence Forces e Au Cap não voltaram, e os jogos que faltavam deles foram dados 0-2 (o Saint Michel x Au Cap, derrota para os dois); a página os põe na data fictícia de 30/06, e eles ficam sem data (decisão do Guilherme).
- **2019/20:** O ogol dá 11-2 no Northern Dynamo x Lightstars de 30/08/2019 (a RSSSF: 0-2; a tabela fecha com o 0-2).
- **2020/21:** Abandonada com 4 rodadas (o Championship Playoff e o Relegation Playoff foram cancelados): a classificação junta as duas tabelas da interrupção (Mahé e Inner-Island) pela posição no grupo e pelos pontos, sem campeão nem rebaixados.
- **2021/22:** O "Promotion/Relegation Playoff" (Mont Fleuri x Real Maldives, no meio dos playoffs de baixo) foi cancelado e fica de fora; ninguém caiu da 1ª divisão ("both Real Maldives and PTL Bazar Brothers remained at top level", com a seção de Mahé aumentada para 12): o PTL Bazar Brothers fica sem a situação de rebaixado que a tabela dá.
- **2021/22:** Classificação: o Championship Playoff (os 3 primeiros de cada grupo) dá do 1º ao 6º; abaixo, os clubes dos playoffs de baixo (as tabelas deles somam os jogos do grupo) pela posição e pelos pontos.
- **2022/23:** O Anse Royale foi desclassificado depois de dois W.O. ("all matches were awarded 0-2 losses against them"), e a página o põe no fim do Mahé Bottom Playoff, sem posição: fica em 7º dele. No Inner-Island Bottom Playoff, dois jogos do Santos foram adiados e não foram jogados ("ppd"), e o Revengers x Santos de 12/01 foi abandonado (3-0) e não repetido: a tabela da página conta 8 e 7 jogos.
- **2022/23:** Classificação: a National Champions League dá do 1º ao 8º; abaixo, os clubes dos playoffs de baixo (Mahé e Inner-Island) pela posição e pelos pontos. O Mont Fleuri FC (promovido em 2022) é separado do Mont Fleuri dos anos 1980 e do Foresters (decisão do Guilherme).

### Identidade dos clubes

Regras em `coleta/sey-1/clubes_sey.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes de Seicheles: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o da lista de campeões da RSSSF (seychamp.html) ou o mais usado pelas tabelas recentes da RSSSF
  ("Saint Michel United", "Côte d'Or FC", "Saint Louis Suns United"); nome genérico ou que já existe em outro país leva a
  cidade ("Red Star de Anse-aux-Pins", "The Lions de Cascade", "Santos de Baie Sainte Anne") ou, sem cidade conhecida,
  o país ("Rovers (Seicheles)", "Falcons (Seicheles)").
- Separados, como na lista da RSSSF e na decisão do Guilherme (24/12, opção A): o Saint Louis (até 2006), o Sunshine e o
  Saint Louis Suns United ("Saint Louis and Sunshine merged into Saint Louis Suns United before the start of the 2007
  season"); o Mont Fleuri dos títulos de 1982 e 1984 (time de distrito; também 1988 e 1990), o Foresters (Mont Fleuri) e
  o Mont Fleuri FC de 2022/23; o time de distrito de Anse-aux-Pins (1988 e 1990) e os dois clubes em que ele se partiu no
  fim de 1993 (o Red Star e o Saint Michel United, nota da lista).
- Um só, pelas notas das páginas: Super Magic Brothers = Seychelles Marketing Board = SMB ("Seychelles Marketing Board
  were renamed Super Magic Brothers", 2009); Red Star Defence Forces = RSDF = Red Star DF = Defence Forces FC ("after
  promotion, SPDF merged with third level Red Star into RSDF (Red Star Defence Forces)", 2016; "Red Star Defence Forces
  were renamed Defence Forces FC", 2022/23) — separado do Red Star de Anse-aux-Pins (1994 a 2007), porque a nota fala de
  um Red Star da 3ª divisão; Saint John Bosco = Bosco FC (Pointe La Rue; "Saint John Bosco promoted", 2019/20, e "Bosco
  FC (Pointe La Rue)" em 2020/21); Light Stars = Lightstars (Grande Anse); Saint Michel United = Saint Michel FC (o mesmo
  clube de Anse-aux-Pins: a página troca o nome em 2017); Ascot = Ascot United; Rivière Anglaise = English River ("[aka
  English River]", 1999); Northern Dynamo = Northern Dynamos; Baie Sainte Anne 96ers = BSA 96ers = Ste Anne 96ers.
- Os times de distrito da era da regionalização (1982 a 1992) com o mesmo nome de um clube depois de 1993 (Saint Louis,
  Plaisance, Bel Air, Beau Vallon, Rivière Anglaise, Anse Royale) são o mesmo: a lista da RSSSF conta os títulos do Saint
  Louis de 1979 a 1994 juntos. O Mont Fleuri é a exceção (decisão do Guilherme).
- Nomes do ogol: "Saint Louis FC" de 2010 em diante é o Saint Louis Suns United; "Red Star Anse" de 2017 em diante é o
  Red Star Defence Forces; "Saint Michel" e "Saint John Bosco" (o Bosco FC de 2021/22).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1941 a 1978 (campeão desconhecido, menos o 1976, que fica de fora por decisão), 1993 (sem competição), 2019, 2026/27 (em andamento), o play-off de acesso entre o penúltimo da 1ª divisão e o vice da 2ª ("Promotion/Relegation Playoff"), as copas (Seychelles Cup, Airtel Cup, President's Cup e as outras), o "Premier League Tournament" de 2025/26 e as divisões de baixo.
- **Edições sem jogos** (17): 1979, 1980, 1981, 1982, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1990, 1991, 1992, 1994, 1995, 1996.
- **Décadas com menos da metade dos gols com autor:** 1990s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- De 1979 a 1996 não há jogos: de 1979 a 1987, em 1989, 1991, 1992 e 1996 só o campeão. 1988, 1990 e 1995 só com a classificação incompleta da página: 1988 sem vitórias, empates e derrotas; 1990 sem o 10º, "[unknown]"; 1995 com a linha do St. Louis que não fecha. 1994 só com os 12 primeiros dos 21 da "classification league". De 1997 a 2003 (menos 2000 e 2002) e em 2016, jogos incompletos. Fonte que resolveria: o arquivo da Seychelles Football Federation ou o Seychelles Nation.
- Decisões do Guilherme (24/12, opção A em todas): começa em 1979, com o 1976 fora; a era da regionalização (1982 a 1992) e a "classification league" de 1994 entram; 2019 (transição não oficial) fica fora; 2002 com o La Passe campeão e o St Michel United co-campeão (coluna co_campeao); de 2020/21 a 2022/23 entram os grupos, a fase final e os playoffs de baixo; os W.O. de 2019/20 ficam sem data. Fora também o play-off de acesso de todos os anos.
- 2000 com uma divergência pequena, sem terceira fonte: Saint Louis e Ascot com um gol a mais de cada lado na tabela. 2008: o St Michel x Foresters ("later awarded 2-0?") fica no 2-1, com que a tabela fecha. 2016: a tabela é "based on known results"; faltam 7 jogos e os 10 W.O. do Plaisance no returno, que vêm sem o mando. 2021/22 e 2022/23: a ordem abaixo da fase final sai da posição no playoff de baixo e dos pontos.
- Artilheiros com duas fontes em 2 anos (2006 e 2008; COD1-009); autores dos gols só em 2008, 2009, 2010 e em uns jogos de 2017; cartões, nenhum.
- Identidade a conferir: os times de distrito dos anos 1980 estão juntos aos clubes de mesmo nome (Saint Louis, Plaisance, Bel Air, Beau Vallon, Rivière Anglaise, Anse Royale); a exceção é o Mont Fleuri, separado do Foresters e do Mont Fleuri FC. Saint Louis FC, Sunshine SC e Saint Louis Suns United separados. Red Star de Anse-aux-Pins separado do Red Star Defence Forces (= Defence Forces FC). Super Magic Brothers = SMB; Saint John Bosco = Bosco FC. O ogol troca o mando em 22 jogos (2012 e 2013), não tem a 3ª rodada de 2012 e repete a 13ª de 2013.

## 10. Arquivos e comandos

Código em `coleta/sey-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato de Seicheles no ogol ("Liga Seicheles", competição 1833) para |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato de Seicheles para data/coleta/sey-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga de Seicheles, em inglês ("Seychelles Premier League"), |
| `clubes_sey.py` | Identidade dos clubes de Seicheles: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição: nomes reconhecidos e soma dos jogos x tabelas publicadas pela RSSSF. |
| `edicoes.py` | Edições do campeonato de Seicheles (sey-1): de 1979 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato de Seicheles, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato de Seicheles e grava o pacote em data/coleta/sey-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato de Seicheles: trechos das páginas da RSSSF (data/coleta/sey-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF com o ogol (copiado de coleta/moz-1/outras_fontes.py, que veio da chi-1). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Wikipédia do campeonato de Seicheles (data/coleta/sey-1/wikipedia/). |

- Fontes baixadas: `data/coleta/sey-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-sey-1/`.
- Pacote: `data/coleta/sey-1/pacote/`; relatório: `docs/coleta/sey-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/sey-1/baixar_ogol.py
python coleta/sey-1/baixar_rsssf.py
python coleta/sey-1/baixar_wikipedia.py
python coleta/sey-1/importar.py
python coleta/sey-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py sey-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

