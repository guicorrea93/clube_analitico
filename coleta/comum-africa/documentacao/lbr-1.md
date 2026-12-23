# Campeonato Liberiano (`lbr-1`) — documentação

Gerado por `python coleta/comum-africa/documentar.py` a partir do pacote `data/coleta/lbr-1/pacote/`, do código `coleta/lbr-1/` e do relatório `docs/coleta/lbr-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 55, de 1963 a 2025/26; 30 sem jogos.
- **Jogos:** 2296 (2234 com placar); **gols:** 5805; **gols com autor:** 408 (7%); **cartões:** 0.
- **Clubes:** 75; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 54 edições; **tabelas publicadas guardadas para conferência:** 311 linhas.
- **No banco:** ainda não; **último commit do pacote:** nenhum (pacote ainda não commitado).
- **Observação da competição:** Campeonato nacional da Libéria (National League, National Premiership League, First Division) de 1963 a 2025/26, como a lista de campeões da RSSSF: 52 campeões e 3 edições sem campeão (1969, anulada; 2003, abandonada pela guerra civil; 2019/20, abandonada pela Covid-19). 1956-62 (campeões desconhecidos) e os anos sem competição ficam de fora. Jogos de 2002 em diante; antes, tabelas, classificações incompletas ou só o campeão.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições do campeonato nacional da Libéria (lbr-1): de 1963 a 2025/26, como a lista de campeões da RSSSF.

Escopo (pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12, opção A em todas as decisões; registrada em
coleta/comum-africa/COMECE-AQUI.md): o campeonato nacional (National Football Championship League, National Premiership
League, First Division), como a lista da RSSSF (tablesl/liberchamp.html, "Number of (Known) Titles (52)"): 55 edições de
1963 a 2025/26, 52 com campeão e 3 sem (1969 "competition apparently annulled", 2003 "abandoned due to civil war" e
2019/20 "abandoned", pela Covid-19). Decisões do Guilherme (23/12, opção A):
- 1956-62 (campeões "not known"; da 1956/57 só um jogo) fica de fora: a liga começa em 1963;
- os anos "no competition" (1968, 1970, 1971, 1975, 1977, 1982, 1990) não são edição; a 2026/27 (em andamento) fica de
  fora;
- 1997 e 1999 com o campeão da lista da RSSSF (LPRC Oilers e Invincible Eleven; a Wikipédia dá o contrário);
- os rótulos da lista da RSSSF: o "1999" é a página 1998/99, o "2000/01" a página 1999/2000; o "2013" é o turno único
  do 1º semestre de 2013, edição separada da 2013/14;
- 1969 entra sem campeão, com os 2 jogos que a página traz;
- as edições só com o campeão (1963 a 1988, 1991, 1995, 1997, 1998) entram, com a tabela ou a classificação incompleta
  da página quando ela existe;
- 2025/26: os jogos do Jubilee FC (incluído pela CAS depois da 9ª rodada e excluído depois da 24ª, com os resultados
  anulados) ficam de fora; vale a tabela final de 14 clubes;
- os jogos: a RSSSF é a base; o ogol confere (data e placar) de 2013/14 em diante e completa os placares que a RSSSF não
  tem (OGOL_COMPLETA).
Ficam de fora as copas (FA Cup, Knockout, Petro Trade Cup, Orange Cup), a supercopa, os torneios (County Meet,
President's Cup) e as divisões de baixo.

Temporadas: ano civil até 2009 (o "1999" e o "2000/01" com os rótulos da lista); 2010/11, 2012, 2013, 2013/14, 2015, 2016,
2016/17, 2018, 2019; duas metades de 2019/20 em diante.

Fontes dos jogos por edição: a página de cada temporada da RSSSF (liber69, liber79 ... liber99, liber00 ... liber09,
liber2010 ... liber2026). trechos: [(página, linha inicial, linha final)]; linha inicial 0: logo depois do título da 1ª
divisão ("National Premiership League", "First Division 2016"); linha final None: a copa ou outra competição
(FIM_PADRAO). O ogol ("Liga Libéria") tem os jogos de 2013/14 em diante (sem 2015, 2016, 2019/20 e 2025/26): 2ª fonte,
casado em outras_fontes.
```

**Edições:** 55, de 1963 a 2025/26, como a lista de campeões da RSSSF (`liberchamp.html`, "Number of (Known) Titles (52)"): 52 com campeão e 3 sem (1969, "competition apparently annulled"; 2003, "abandoned due to civil war"; 2019/20, "abandoned", pela Covid-19). Temporadas: ano civil até 2009 (o "1999" é a página 1998/99 e o "2000/01" a página 1999/2000), 2010/11, 2012, 2013 (o turno único do 1º semestre), 2013/14, 2015, 2016, 2016/17, 2018, 2019 e duas metades de 2019/20 em diante. Pesquisa de 23/12/2026, aprovada pelo Guilherme em 23/12.

**Fontes:** RSSSF (lista de campeões, sem vice; as páginas de temporada: até 2000/01 só tabelas, classificações incompletas, participantes ou o campeão; de 2002 a 2013 parte dos jogos; a temporada inteira de 2013/14 em diante); ogol (Liga Libéria: os jogos de 2013/14 a 2024/25, sem 2015, 2016 e 2019/20, para conferir data e placar e completar o placar dos jogos que a RSSSF dá só com o vencedor); Wikipédia em inglês (a lista de campeões, 2ª fonte do campeão; a lista de artilheiros; as tabelas dos artigos de temporada, 3ª fonte).

**Clubes:** o nome de hoje ou o mais usado pela RSSSF recente; os que mudaram de nome são um só, pelas notas das páginas. Regras em `coleta/lbr-1/clubes_lbr.py`.

**Regras:** o placar é o da RSSSF. A classificação é a tabela publicada (ordem oficial e pontos) ou, sem ela, a classificação incompleta da página (os participantes sem posição vêm na ordem da página). Jogo com só o vencedor conhecido ("bt", "lt") entra sem placar, ou com o do ogol quando ele tem o mesmo vencedor; empate sem placar ("drw") entra sem placar, com o resultado especial "emp".

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 10.
- **Edições com alguma tabela divergente** (1; motivo no relatório, na edição): 2021/22.
- **Edições sem tabela para conferir** (44): 1963, 1964, 1965, 1966, 1967, 1969, 1972, 1973, 1974, 1976, 1978, 1979, 1980, 1981, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2000/01, 2002, 2003, 2004, 2005, 2006, 2007, 2008, 2009, 2010/11, 2012, 2013, 2015, 2016.
- **Edições com menos jogos que o esperado:** nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1960s | 6 | 2 | 50% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1970s | 6 | 0 | — | — | — | — | — | — | — | — |
| 1980s | 9 | 0 | — | — | — | — | — | — | — | — |
| 1990s | 9 | 0 | — | — | — | — | — | — | — | — |
| 2000s | 9 | 533 | 95% | 0% | 29% | 0% | 0% | 0% | 28% | 0.0 |
| 2010s | 10 | 758 | 98% | 0% | 93% | 0% | 0% | 0% | 5% | 0.0 |
| 2020s | 6 | 1003 | 100% | 0% | 100% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na África: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1963 a 1967: 1 clubes
- 1969: 2 clubes
- 1972 a 1978: 1 clubes
- 1979: 2 clubes
- 1980 a 1983: 1 clubes
- 1984: 8 clubes
- 1985: 1 clubes
- 1986: 12 clubes
- 1987 a 1988: 1 clubes
- 1989: 16 clubes
- 1991: 1 clubes
- 1992: 14 clubes
- 1993 a 1994: 15 clubes
- 1995: 1 clubes
- 1996: 3 clubes
- 1997 a 1998: 1 clubes
- 1999: 9 clubes
- 2000/01: 18 clubes
- 2002: 16 clubes
- 2003: 8 clubes
- 2004: 7 clubes
- 2005: 8 clubes
- 2006: 9 clubes
- 2007: 12 clubes
- 2008: 10 clubes
- 2009: 18 clubes
- 2010/11: 20 clubes
- 2012: 16 clubes
- 2013 a 2015: 12 clubes
- 2016: 11 clubes
- 2016/17: 12 clubes
- 2018: 10 clubes
- 2019 a 2021/22: 12 clubes
- 2022/23 a 2025/26: 14 clubes

**Pontos por vitória:**

- 1963 a 1989: 2
- 1991 a 2025/26: 3

**Nome oficial:**

- 1963 a 2000/01: National League
- 2002: National Football Championship League
- 2003 a 2012: National Premiership League
- 2013 a 2025/26: First Division

**Formato** (fases na ordem, do edicoes.csv):

- 1963 a 1967: sem jogos (só o campeão)
- 1969: temporada não terminada (jogos incompletos (só os 2 jogos que a página traz))
- 1972 a 1978: sem jogos (só o campeão)
- 1979: sem jogos (só a classificação incompleta)
- 1980 a 1983: sem jogos (só o campeão)
- 1984: sem jogos (só a classificação incompleta)
- 1985: sem jogos (só o campeão)
- 1986: sem jogos (só a classificação incompleta)
- 1987 a 1988: sem jogos (só o campeão)
- 1989: sem jogos (só a classificação incompleta)
- 1991: sem jogos (só o campeão)
- 1992 a 1993: sem jogos (só a tabela final)
- 1994: sem jogos (só a classificação incompleta)
- 1995: sem jogos (só o campeão)
- 1996: sem jogos (só a classificação incompleta)
- 1997 a 1998: sem jogos (só o campeão)
- 1999: sem jogos (só a classificação incompleta)
- 2000/01: jogos incompletos (só 2 jogos da fase final)
- 2002: jogos incompletos (só os resultados que a página traz)
- 2003: temporada não terminada (jogos incompletos (só os resultados que a página traz))
- 2004 a 2010/11: jogos incompletos (só os resultados que a página traz)
- 2012: sem jogos (só a classificação incompleta)
- 2013: jogos incompletos (só os resultados que a página traz)
- 2013/14: pontos corridos
- 2015 a 2016: jogos incompletos (só os resultados que a página traz)
- 2016/17: pontos corridos
- 2018: 2 grupos + final
- 2019: pontos corridos
- 2019/20: temporada não terminada
- 2020/21: pontos corridos
- 2021/22: pontos corridos + desempate + grupo do rebaixamento
- 2022/23 a 2025/26: pontos corridos

**Fases e grupos de cada edição com mais de uma fase:**

- 2002: Primeira fase (grupos, 2 grupos); Fase final (liga)
- 2015: Primeira fase (grupos, 2 grupos); Desempate do rebaixamento (mata_mata, jogo_unico); Final (mata_mata, ida_volta)
- 2018: Primeira fase (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2021/22: Primeira fase (liga); Desempate do rebaixamento (mata_mata, ida_volta); Grupo do rebaixamento (liga)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 32 edições
- lista de campeões da RSSSF: 22 edições

**Observações das edições:**

- 1969: competição anulada (a lista da RSSSF: "competition apparently annulled"); a página só traz dois jogos entre o Bame e o St Joseph Warriors (a fonte é o antigo site liberiansoccer.com), sem tabela
- 1979: a página só traz os dois primeiros (St Joseph Warriors e Mighty Barrolle), sem números
- 1984: a página só traz os 8 participantes e o campeão (Invincible Eleven)
- 1986: a página só traz os 12 participantes, os dois primeiros com jogos e pontos (Mighty Barrolle 22 34, Invincible Eleven 22 33) e o último (Roosters, rebaixado)
- 1989: a página só traz a tabela final com os jogos e os pontos (sem vitórias, empates e gols); a nota da página: "2 points less than expected if all teams played 15 matches"
- 1992: a página só traz as tabelas dos quatro grupos e da fase final (o Young Eagles e o Sparrow desistiram na 1ª fase), sem jogos
- 1993: a página só traz a tabela final, sem jogos
- 1994: a página só traz o campeão (NPA Anchors) e os outros 14 participantes
- 1996: a página só traz os três primeiros (Junior Professional, Mighty Barrolle e Invincible Eleven)
- 1999: a página ("Liberia 1998/99") só traz os 9 participantes, o campeão (Invincible Eleven) e os dois rebaixados (Young Eagles e St Joseph Warriors); a liber00 marca o LPRC Oilers como "champions 98/99", mas a lista e a própria página dão o Invincible Eleven
- 2000/01: a página se chama "Liberia 1999/2000" e a fase final "Championship Playoff 2000/01"; a lista da RSSSF chama a edição de 2000/01; só as tabelas dos dois grupos ("Reported Table") e a da fase final, e dois jogos
- 2002: a fase final ("Big 8") só tem a tabela depois da 5ª rodada (de 7) e o topo da tabela final (LPRC Oilers 15 pts, LISCR 14, MC Breweries 12, Mighty Barrolle 9 e o Invincible Eleven em 5º)
- 2003: temporada abandonada em setembro de 2003 pela guerra civil ("league abandoned in September 2003"); a página só traz as três primeiras rodadas (e a tabela depois delas)
- 2005: a tabela final da página não tem os gols
- 2007: a página só traz o topo da tabela final (Invincible Eleven 38 pts, Monrovia Black Star 37, LPRC Oilers 37 e, com "?", MC Breweries e Gedi & Sons); os outros pela tabela da RSSSF com os resultados conhecidos e inferidos (12 de setembro)
- 2008: turno único com 16 inscritos, mas só uns 9 jogaram (o resto desistiu ou se recusou a jogar, em conflito com a federação); a página só traz o topo da tabela final (Monrovia Black Star 27 pts, Invincible Eleven 23)
- 2010/11: turno único com 20 clubes; a página só traz uma tabela de 22 de fevereiro (depois de umas 9 rodadas), o topo em 19 de março e o campeão (LISCR); a classificação é só o campeão: as tabelas da página são do meio da temporada
- 2012: a página só traz a tabela final, sem os gols e sem jogos
- 2013: turno único de 12 clubes no 1º semestre de 2013 (a Wikipédia chama de 2012–13); a última rodada (a 11ª) não tem resultados e a tabela da página é a de antes dela
- 2015: dois grupos de 6 (só parte dos jogos), a final entre os campeões dos grupos (Nimba United x LISCR, 0-0 e 0-0, 3-2 nos pênaltis) e o play-off do rebaixamento entre os 5ºs (Keitrace 2-0 MC Breweries)
- 2016: o Invincible Eleven e o NPA Anchors ficaram sem licença; o NPA Anchors voltou em fevereiro, com 3 pontos a menos ("NPA Anchors 3 points deducted"), e o Invincible Eleven não quis jogar
- 2018: dois grupos de 5 (o FC Fassell de Sanniquellie e o Nimba FC desistiram três dias antes do começo) e a final entre os campeões dos grupos (Barrack Young Controllers 2-2 LPRC Oilers, 4-2 nos pênaltis); ninguém caiu nem subiu
- 2019/20: temporada parada pela Covid-19 e abandonada em 4 de maio de 2020 ("league suspended due to Covid-19 pandemic and abandoned on May 4")

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Invincible Eleven: 13
- Mighty Barrolle: 13
- LPRC Oilers: 7
- LISCR FC: 4
- Barrack Young Controllers: 4
- Saint Joseph Warriors: 3
- Watanga FC: 3
- NPA Anchors: 1
- Junior Professional: 1
- Monrovia Black Star: 1
- Nimba United: 1
- FC Fassell: 1
- Sem campeão: 1969, 2003, 2019/20

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1963 | Invincible Eleven | — |
| 1964 | Invincible Eleven | — |
| 1965 | Invincible Eleven | — |
| 1966 | Invincible Eleven | — |
| 1967 | Mighty Barrolle | — |
| 1969 | — | — |
| 1972 | Mighty Barrolle | — |
| 1973 | Mighty Barrolle | — |
| 1974 | Mighty Barrolle | — |
| 1976 | Saint Joseph Warriors | — |
| 1978 | Saint Joseph Warriors | — |
| 1979 | Saint Joseph Warriors | Mighty Barrolle |
| 1980 | Invincible Eleven | — |
| 1981 | Invincible Eleven | — |
| 1983 | Invincible Eleven | — |
| 1984 | Invincible Eleven | — |
| 1985 | Invincible Eleven | — |
| 1986 | Mighty Barrolle | Invincible Eleven |
| 1987 | Invincible Eleven | — |
| 1988 | Mighty Barrolle | — |
| 1989 | Mighty Barrolle | Invincible Eleven |
| 1991 | LPRC Oilers | — |
| 1992 | LPRC Oilers | FDA Foresters |
| 1993 | Mighty Barrolle | Fulani |
| 1994 | NPA Anchors | — |
| 1995 | Mighty Barrolle | — |
| 1996 | Junior Professional | Mighty Barrolle |
| 1997 | LPRC Oilers | — |
| 1998 | Invincible Eleven | — |
| 1999 | Invincible Eleven | — |
| 2000/01 | Mighty Barrolle | LPRC Oilers |
| 2002 | LPRC Oilers | LISCR FC |
| 2003 | — | — |
| 2004 | Mighty Barrolle | Invincible Eleven |
| 2005 | LPRC Oilers | NPA Anchors |
| 2006 | Mighty Barrolle | Monrovia Black Star |
| 2007 | Invincible Eleven | Monrovia Black Star |
| 2008 | Monrovia Black Star | Invincible Eleven |
| 2009 | Mighty Barrolle | LPRC Oilers |
| 2010/11 | LISCR FC | — |
| 2012 | LISCR FC | Nimba United |
| 2013 | Barrack Young Controllers | LISCR FC |
| 2013/14 | Barrack Young Controllers | LPRC Oilers |
| 2015 | Nimba United | LISCR FC |
| 2016 | Barrack Young Controllers | FC Fassell de Sanniquellie |
| 2016/17 | LISCR FC | Barrack Young Controllers |
| 2018 | Barrack Young Controllers | LPRC Oilers |
| 2019 | LPRC Oilers | LISCR FC |
| 2019/20 | — | — |
| 2020/21 | LPRC Oilers | LISCR FC |
| 2021/22 | Watanga FC | Bea Mountain |
| 2022/23 | LISCR FC | Bea Mountain |
| 2023/24 | Watanga FC | Bea Mountain |
| 2024/25 | FC Fassell | Heaven Eleven |
| 2025/26 | Watanga FC | Bea Mountain |

**Rebaixados marcados na classificação:** 42 em 16 edições (só onde a tabela publicada marca a queda); quem mais caiu: NPA Anchors (4), Invincible Eleven (3), Mighty Barrolle (3), Jubilee FC (3), Nimba United (2).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 2000/01: LISCR FC -2
- 2000/01: Exodus FC (Libéria) -3
- 2002: Young Survivors (Libéria) +5
- 2009: Jasmine Rangers +1
- 2009: Nimba United -1
- 2016: Keitrace FC -2

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/lbr-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **liber09 · 529:** «32  11 13  9  37-21  45» → «32  11 12  9  37-21  45»: 11 + 13 + 9 dá 33 jogos; com 12 empates fecham os 32 jogos e os 45 pontos da própria linha

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 5)

- **2008 · liber08:35:** [oficial = (2, 0)] W.O. (NPA Anchors dns); a nota do alto da página: "walkovers awarded 2-0 wins"
- **2008 · liber08:50:** [oficial = (2, 0)] W.O. (Devereux FC dns); a nota do alto da página: "walkovers awarded 2-0 wins"
- **2009 · liber09:338:** [wo_v] decidido fora de campo sem placar ("awd", "PYC Jubilee dns"): vitória do Gedi & Sons, sem placar conhecido
- **2009 · liber09:433:** [wo_m] decidido fora de campo sem placar ("awd", "FC AK Liberia dns"): vitória do Barrack Young Controllers, sem placar conhecido
- **2009 · liber09:504:** [wo_m] decidido fora de campo sem placar ("awd", "Invincible Eleven dns"): vitória do Mighty Barrolle, sem placar conhecido

### Divergências entre fontes já explicadas (`EXPLICACOES`, 6)

- **2002:** Na tabela do grupo 1, a linha do Young Survivors está errada na página ("11  0  3  8  5-18  8  [3?]"; "record Young Survivors erroneous"): fica como a página traz, com os 8 pontos.
- **2016:** A RSSSF traz duas tabelas finais: a publicada ("Reported Final Table"), que é a classificação, e uma correção dela ("the above standings show a number of inconsistencies ... the correct final standings may look like this"), que fica fora: muda a campanha do Keitrace, do Mighty Dragons e do NPA Anchors, não a ordem.
- **2016/17:** A tabela de 10 de agosto ("Table at Conclusion of League") fica fora: o jogo LPRC Oilers x FC Fassell da 19ª rodada foi dado ao LPRC Oilers um mês depois do fim, e a tabela de 10 de setembro ("Final (?!) Table") é a que vale: o Mighty Barrolle cai no lugar do LPRC Oilers.
- **2021/22:** Nimba United 2-1 LPRC Oilers (6/1/2022) tem a nota "[awarded 3-0?]": a tabela da RSSSF conta o 2-1 de campo e a da Wikipédia o 3-0 dado; fica o 3-0 (a nota e a Wikipédia), e a classificação usa os números dos jogos (os pontos são os mesmos).
- **2021/22:** Dois jogos do ogol ficam sem par: Freeport 0-3 LISCR e Watanga 0-0 Mighty Barrolle, com data de março de 2023 (um ano depois); a RSSSF tem Freeport FC 3-3 LISCR FC (27/3/2022) e Watanga FC 4-1 Mighty Barrolle (3/4/2022), e a tabela fecha com eles.
- **2021/22:** Os play-offs do rebaixamento entram (só clubes da 1ª divisão): o 1º entre o 9º e o 10º (MC Breweries 0-2 Invincible Eleven e Invincible Eleven 2-3 MC Breweries, 4-3 no total: o Invincible Eleven fica) e o 2º, um triangular entre o MC Breweries e os dois últimos (Heaven Eleven e Sandi FC ficam, o MC Breweries cai).

### Identidade dos clubes

Regras em `coleta/lbr-1/clubes_lbr.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Libéria: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("LISCR FC", "Barrack Young Controllers", "LPRC
  Oilers", "Mighty Barrolle"); os genéricos e os que já existem em outro pacote levam a cidade ("Young Eagles de Monrovia", "Cedar United de
  Monrovia": há um Cedar United na dma-1) ou, sem cidade nas fontes, o país ("Exodus FC (Libéria)": há um Exodus FC na
  dma-1; "Liverpool (Libéria)", "Olympic FC (Libéria)", "Alliance FC (Libéria)", "St Anthony FC (Libéria)").
- Cidade: a das listas da RSSSF ("Bame Monrovia", "Lamco Enforcers Yakepa", "Nimba United (Sanniquellie)", "[Harbel]"
  ao lado do Mighty Blue Angels em 2007, "USA FC Invaders (Gardnersville)", "Fatu FC (Kakata)") e a da tabela de clubes
  da Wikipédia en (2024/25: Bea Mountain em Robertsport, Heaven Eleven em Yekepa, Watanga e FC Kallon-Liberia em
  Paynesville, Discoveries em Gardnersville, Shaita em Careysburg); sem fonte, fica em branco.
- Os que mudaram de nome são um só, pelas notas da RSSSF:
  LISCR FC = Barcelona ("known as Barcelona until 2001", lista de campeões; "Barcelona were renamed LISCR", 2002); Nimba
  United = Adorence FC ("known as Adorence FC until 2010"; "Adorence FC were renamed Nimba United", 2010/11); Shoes FC =
  BUSA (Bosco United Sports Association; "Shoes FC formerly Mighty BUSA", 2004); Red Lions FC = Fatu FC ("Fatu FC were
  renamed Red Lions FC during the season", 2013/14); Ganta Black Stars = International Black Star ("Ganta Black Stars were
  formerly known as International Black Star", 2013/14); Borough FC = Global Pharma FC ("Global Pharma FC were renamed
  Borough FC", 2025/26); FC Fassell = FC Kallon-Liberia = Muscat FC ("Muscat FC were renamed FC Kallon-Liberia", 2023/24;
  "FC Kallon-Liberia were renamed FC Fassell", 2024/25); MC Breweries = Monrovia Club Breweries = Monrovia Breweries
  International (1994, 1998/99; o mesmo lugar na 1ª divisão em 2000/01, "MC=Monrovia C.") = "Club Beer" (o apelido, na
  tabela de 2010/11); Coca Cola Marines = Coca Cola Baccus Marine = Baccus Marine; LEC Current = Liberia Electricity
  Company Current; Lamco Enforcers = Enforcers (1992); Mark Professionals = Mark Pros; USA Invaders = USA FC = United
  Soccer Ambassadors ("USA FC Invaders (Gardnersville)", 2007); FC AK Liberia = FC Azziz Kara; Monrovia Black Star =
  Black Star(s) até 2012 (o campeão de 2008; "L. Black Star" na tabela de 2010/11).
- Unidos sem nota explícita (pendência para a revisão): Roots FC (2005 a 2008) = UMC Roots (2009 a 2012): o Roots FC é
  um dos 16 inscritos de 2008 e o UMC Roots aparece entre os 17 de 2009 sem ter subido; Jubilee FC = PYC Jubilee (o PYC
  Jubilee sobe em 2008, joga a de 2009, e o "Jubilee" segue de 2010/11 em diante).
- Separados: o FC Fassell de Sanniquellie (2012 a 2019, "FC Fassell (Sanniquellie)", 2013/14) e o FC Fassell de hoje (o
  ex-Muscat FC, campeão de 2024/25): os dois se enfrentam na copa de 2019/20 ("Muscat FC 0-0 FC Fassell") e jogam a 2ª
  divisão de 2020/21; o de Sanniquellie desiste em 2021/22 ("FC Fassell withdrew"); o Ganta Black Stars e o Monrovia
  Black Star; o Nimba United, o Nimba FC e o Nimba Kwado; o Mark Professionals e o Junior Professional.
- Nomes do ogol: "BYC FC", "BEA Mountain", "Nimba Utd", "Nimba Kwadoe", "Elwa United"; em 2019 o "Nimba Kwadoe" do
  ogol é o Nimba FC da RSSSF (o Nimba Kwado jogava a 2ª divisão e subiu no fim do ano).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
```

## 8. O que não deu para coletar

- **Fora do pacote:** 1956-62, os anos sem competição (1968, 1970, 1971, 1975, 1977, 1982 e 1990), a 2026/27 (em andamento), as copas (FA Cup, Knockout, Petro Trade Cup, Orange Cup), a supercopa, os torneios (County Meet, President's Cup) e as divisões de baixo.
- **Edições sem jogos** (30): 1963, 1964, 1965, 1966, 1967, 1972, 1973, 1974, 1976, 1978, 1979, 1980, 1981, 1983, 1984, 1985, 1986, 1987, 1988, 1989, 1991, 1992, 1993, 1994, 1995, 1996, 1997, 1998, 1999, 2012.
- **Décadas com menos da metade dos gols com autor:** 1960s, 2000s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1960s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- De 1963 a 2000/01, a RSSSF não tem jogos, fora os 2 de 1969 e os 2 de 2000/01: 20 anos só com o campeão; em 1979, 1984, 1986, 1989, 1994, 1996 e 1999, só a ordem, os pontos, o topo ou os participantes; em 1992 e 1993, só as tabelas. De 2002 a 2016, só parte dos jogos (2012 sem nenhum; 2010/11 só com o campeão na classificação). Fonte que resolveria: o arquivo da Liberia Football Association ou a imprensa de Monrovia (Daily Observer, The New Dawn).
- Decisões do Guilherme (23/12, opção A em todas): 1956-62 fora; 1997 e 1999 com o campeão da lista da RSSSF (a Wikipédia dá o contrário); os rótulos da lista ("1999", "2000/01", "2013"); 1969 sem campeão, com os 2 jogos; as edições só com o campeão entram; 2025/26 sem os jogos do Jubilee FC; a RSSSF é a base e o ogol confere.
- 2 pontos por vitória até 1989: a soma da tabela de 1989 confirma; antes de 1989 é presumido. 1991 não tem dados e ficou com 3. Em 2016 vale a tabela publicada (a correção da RSSSF fica fora); em 2016/17, a de 10/9; em 2021/22, o "awarded 3-0?" de Nimba United x LPRC Oilers (a tabela da RSSSF conta o 2-1; fica o 3-0, como na Wikipédia).
- Artilheiros com duas fontes em 2 anos (COD1-009): 2018 e 2020/21. Divergem ou só têm uma fonte: 1993 (RSSSF: Anthony Papie Sumo, 22; Wikipédia: "Mariconino", 23), 2002 (só a RSSSF) e 2011-12, 2012-13 e 2021-22 a 2023-24 (só a Wikipédia). Autores dos gols só em uns poucos jogos (2007, 2008, 2009, 2016, 2018); cartões, nenhum.
- Identidade a conferir: Roots FC = UMC Roots e Jubilee FC = PYC Jubilee (unidos sem nota explícita); o FC Fassell de hoje (ex-Muscat, ex-FC Kallon-Liberia) separado do FC Fassell de Sanniquellie, de 2012 a 2019 (a Wikipédia en trata os dois como um só); MC Breweries = Monrovia Breweries International; Monrovia Black Star = os "Black Stars" de 1989 a 1994 e o "L. Black Star" de 2010/11. O ogol chama o Nimba FC de 2019 de "Nimba Kwadoe" e troca o mando em 6 jogos (2022/23 e 2023/24).

## 10. Arquivos e comandos

Código em `coleta/lbr-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Autores dos gols como a RSSSF escreve -> lista de gols por lado. |
| `baixar_ogol.py` | Baixa o calendário de cada edição do campeonato da Libéria no ogol ("Liga Libéria", ogol.com.br/competicao/liga-liberia/ |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF do campeonato nacional da Libéria para data/coleta/lbr-1/rsssf/: a lista de campeões |
| `baixar_wikipedia.py` | Baixa da Wikipédia (wikitexto, pela API) os artigos da liga da Libéria, em inglês ("LFA First Division"), em francês |
| `clubes_lbr.py` | Identidade dos clubes da Libéria: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição. |
| `conferir.py` | Conferência de cada edição do campeonato da Libéria: nomes reconhecidos e soma dos jogos x tabelas publicadas pela |
| `edicoes.py` | Edições do campeonato nacional da Libéria (lbr-1): de 1963 a 2025/26, como a lista de campeões da RSSSF. |
| `explicacoes.py` | Correções e explicações da coleta do campeonato nacional da Libéria, edição a edição (entram no relatório). |
| `importar.py` | Junta as fontes do campeonato nacional da Libéria e grava o pacote em data/coleta/lbr-1/pacote/ e o relatório em |
| `ler_rsssf.py` | Lê os jogos de cada edição do campeonato da Libéria: trechos das páginas da RSSSF (data/coleta/lbr-1/rsssf/) com o |
| `outras_fontes.py` | Casa os jogos da RSSSF do campeonato da Libéria com o ogol (copiado de coleta/chi-1/outras_fontes.py, sem a ESPN). |
| `ver.py` | Ajuda da conferência: mostra os jogos entre dois clubes numa edição, com a linha da página e o texto em volta. |
| `wiki_tabelas.py` | Tabelas finais dos artigos de temporada da Wikipédia em inglês (data/coleta/lbr-1/wikipedia/en_<temporada>.txt: os |

- Fontes baixadas: `data/coleta/lbr-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-africa/`, do ogol em `data/cache/ogol-lbr-1/`.
- Pacote: `data/coleta/lbr-1/pacote/`; relatório: `docs/coleta/lbr-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/lbr-1/baixar_ogol.py
python coleta/lbr-1/baixar_rsssf.py
python coleta/lbr-1/baixar_wikipedia.py
python coleta/lbr-1/importar.py
python coleta/lbr-1/conferir.py [-v temporada]   # divergências
python coleta/comum-africa/testar_carga.py lbr-1 <scratchpad>
python coleta/comum-africa/documentar.py
```

