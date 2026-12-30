# Campeonato Neozelandês (`nzl-1`) — documentação

Gerado por `python coleta/comum-oceania/documentar.py` a partir do pacote `data/coleta/nzl-1/pacote/`, do código `coleta/nzl-1/` e do relatório `docs/coleta/nzl-1.md` (que tem o detalhe edição a edição).

## 1. O que temos

- **Edições:** 57, de 1970 a 2026; 0 sem jogos.
- **Jogos:** 8079 (8077 com placar); **gols:** 28661; **gols com autor:** 2898 (10%); **cartões:** 0.
- **Clubes:** 106; **artilheiros:** 2 edições com artilheiro (2 linhas, com empates).
- **Classificação final:** 57 edições; **tabelas publicadas guardadas para conferência:** 865 linhas.
- **No banco:** sim; **último commit do pacote:** e3b124fb2.
- **Observação da competição:** 1ª divisão da Nova Zelândia de 1970 a 2026, uma edição por título, como na lista de campeões nacionais da RSSSF: National Soccer League (1970-1992, pontos corridos), Superclub (1993-1995: ligas regionais, fase nacional e mata-mata), Summer Soccer League (1996-1997/98), North e South Island League com final (1999), National League (2000-2003), NZFC/Premiership (2004/05 a 2020/21, liga e mata-mata) e National League (2022-2026: ligas regionais, fase nacional e final). Desde 1993 o campeão é o da final; 2004 e 2021 não tiveram campeão. Sem jogos só a fase nacional de 1994.

## 2. Edições, fontes e regras

**Como as edições foram definidas** (docstring de `edicoes.py`):

```
Edições da 1ª divisão neozelandesa (nzl-1): uma por título, como na lista de campeões nacionais da RSSSF (nzchamp.html),
de 1970 a 2026. Escopo aprovado pelo Guilherme em 23/11/2026 (2026 acrescentado em 23/12/2026):
- começa em 1970, com a primeira liga nacional (os campeonatos das províncias, 1892-1969, ficam de fora);
- campeão = o da lista oficial: 1970-1992 o 1º da liga; desde 1993 o vencedor da final (Grand Final), com o 1º da fase de
  liga na observação; 2019/20 parou pela covid e o Auckland City foi declarado campeão sem final;
- 2004 (finais canceladas, só ligas regionais) fica de fora; 2021 (fase nacional cancelada, só a "South Central Series",
  sem título) entra só com a fase regional e sem campeão (D-304 do Guilherme, 30/12/2026);
- as ligas regionais que classificam para a fase nacional (1993-1995, 1999 e 2022-2026) entram como 1ª fase da edição,
  um grupo por região; os playoffs de acesso à liga seguinte (2024 na Northern League, 2026) ficam de fora;
- o time reserva do Wellington Phoenix (e o do Auckland FC, 2025) leva "Reserves" no nome.

Eras (o que a RSSSF traz):
- 1970-1992 National Soccer League: tabela final e matriz de resultados (sem data nem autor); 1987 também as rodadas 1-14;
- 1993-1995 Superclub: ligas regionais (tabela e matriz), fase nacional (rodadas; 1994 só a tabela) e mata-mata;
- 1996, 1996/97, 1997/98 Summer Soccer League: rodadas e mata-mata (placar com o do intervalo entre parênteses; empate decidido
  nos pênaltis valendo ponto extra em 1996 e 1996/97);
- 1999: North Island e South Island Soccer League e a final entre os campeões;
- 2000-2003 National Club Championship / National League: rodadas (com data e autores) e mata-mata dos 4 primeiros;
- 2004/05-2020/21 NZFC / Premiership: rodadas e mata-mata (2010/11 e 2011/12: a RSSSF só tem as tabelas e o mata-mata;
  os jogos da fase de liga vêm do ogol);
- 2022-2025 National League: ligas regionais (só as tabelas na RSSSF), fase nacional (rodadas) e final;
- 2026 National League: sem página na RSSSF (nz2026 em 404 em 23/12/2026); tudo pela Wikipédia (Edicao.wiki).

Cada trecho é (página da RSSSF, linha inicial, linha final, fase, grupo), em linhas do texto puro (rsssf_oce.texto). O trecho
termina antes da Chatham Cup (copa) e dos playoffs de acesso.
```

## 3. Conferência

Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a lista de campeões da Wikipédia.

- **Edições em que todas as tabelas fecham com os jogos:** 48.
- **Edições com alguma tabela divergente** (9; motivo no relatório, na edição): 1973, 1982, 1988, 1990, 1991, 1992, 1993, 2024, 2025.
- **Edições sem tabela para conferir** (0): nenhuma.
- **Edições com menos jogos que o esperado:** 1994 (274 de 302).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início da edição.

| Década | Edições | Jogos | data | hora | rodada | estádio | cidade | público | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1970s | 10 | 992 | 0% | 0% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 1980s | 10 | 1470 | 0% | 0% | 5% | 0% | 0% | 0% | 0% | 0.0 |
| 1990s | 10 | 1933 | 18% | 0% | 28% | 0% | 0% | 0% | 8% | 0.0 |
| 2000s | 10 | 846 | 100% | 0% | 96% | 0% | 0% | 0% | 80% | 0.0 |
| 2010s | 10 | 740 | 100% | 0% | 95% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 7 | 2098 | 89% | 0% | 23% | 0% | 0% | 0% | 0% | 0.0 |

Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na Oceania: nenhuma fonte em lote tem.

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1970: 8 clubes
- 1971 a 1976: 10 clubes
- 1977 a 1986: 12 clubes
- 1987 a 1992: 14 clubes
- 1993 a 1994: 30 clubes
- 1995: 31 clubes
- 1996 a 1996/97: 10 clubes
- 1997/98: 11 clubes
- 1999: 20 clubes
- 2000 a 2003: 10 clubes
- 2004/05 a 2013/14: 8 clubes
- 2014/15: 9 clubes
- 2015/16: 8 clubes
- 2016/17 a 2019/20: 10 clubes
- 2020/21: 8 clubes
- 2021: 30 clubes
- 2022 a 2026: 32 clubes

**Pontos por vitória:**

- 1970 a 1982: 2
- 1983 a 1995: 3
- 1996 a 1996/97: 4
- 1997/98 a 2026: 3

**Nome oficial:**

- 1970 a 1992: National Soccer League <ano>
- 1993 a 1995: Superclub Competition <ano> (National Championship)
- 1996: Summer Soccer League <ano>
- 1996/97 a 1997/98: National Summer Soccer League <ano>
- 1999: National Club Championship <ano>
- 2000: Ansett National Club Championship <ano>
- 2001 a 2003: National League <ano>
- 2004/05 a 2015/16: New Zealand Football Championship <ano>
- 2016/17 a 2020/21: Premiership <ano>
- 2021 a 2026: National League <ano>

**Formato** (fases na ordem, do edicoes.csv):

- 1970: pontos corridos (8 clubes)
- 1971 a 1976: pontos corridos (10 clubes)
- 1977 a 1986: pontos corridos (12 clubes)
- 1987 a 1992: pontos corridos (14 clubes)
- 1993: ligas regionais (3 grupos, 30 clubes) + fase nacional (8 clubes) + semifinais + final preliminar + final
- 1994: jogos incompletos: ligas regionais (3 grupos, 30 clubes) + fase nacional (8 clubes) + semifinais + final preliminar + final
- 1995: ligas regionais (3 grupos, 31 clubes) + fase nacional (8 clubes) + semifinais + final preliminar + final
- 1996 a 1996/97: fase de liga (10 clubes) + semifinais + final preliminar + final
- 1997/98: fase de liga (11 clubes) + semifinais + final
- 1999: ligas regionais (2 grupos, 20 clubes) + final
- 2000: fase de liga (10 clubes) + semifinais + final
- 2001 a 2003: fase de liga (10 clubes) + semifinais + final preliminar + final
- 2004/05: fase de liga (8 clubes) + semifinais + final
- 2005/06: fase de liga (8 clubes) + rodada eliminatória + semifinais + final preliminar + final
- 2006/07 a 2013/14: fase de liga (8 clubes) + semifinais + final
- 2014/15: fase de liga (9 clubes) + semifinais + final
- 2015/16: fase de liga (8 clubes) + semifinais + final
- 2016/17 a 2018/19: fase de liga (10 clubes) + semifinais + final
- 2019/20: fase de liga (10 clubes)
- 2020/21: fase de liga (8 clubes) + semifinais + final
- 2021: ligas regionais (3 grupos, 30 clubes)
- 2022 a 2024: ligas regionais (3 grupos, 32 clubes) + fase nacional (10 clubes) + final
- 2025: jogos incompletos: ligas regionais (3 grupos, 32 clubes) + fase nacional (11 clubes) + final
- 2026: ligas regionais (3 grupos, 32 clubes) + fase nacional (11 clubes) + final

**Fases e grupos de cada edição com mais de uma fase:**

- 1993: Fase regional (grupos, 3 grupos); Fase nacional (liga); Semifinal (mata_mata, jogo_unico); Final preliminar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1994: Fase regional (grupos, 3 grupos); Fase nacional (liga); Semifinal (mata_mata, jogo_unico); Final preliminar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1995: Fase regional (grupos, 3 grupos); Fase nacional (liga); Semifinal (mata_mata, jogo_unico); Final preliminar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1996: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final preliminar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1996/97: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final preliminar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1997/98: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 1999: Fase regional (grupos, 2 grupos); Final (mata_mata, jogo_unico)
- 2000: Fase de liga (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2001: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final preliminar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2002: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final preliminar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2003: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final preliminar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2004/05: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2005/06: Fase de liga (liga); Rodada eliminatória (mata_mata, jogo_unico); Semifinal (mata_mata, jogo_unico); Final preliminar (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2006/07: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2007/08: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2008/09: Fase de liga (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2009/10: Fase de liga (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2010/11: Fase de liga (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2011/12: Fase de liga (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2012/13: Fase de liga (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2013/14: Fase de liga (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2014/15: Fase de liga (liga); Semifinal (mata_mata, ida_volta); Final (mata_mata, jogo_unico)
- 2015/16: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2016/17: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2017/18: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2018/19: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2020/21: Fase de liga (liga); Semifinal (mata_mata, jogo_unico); Final (mata_mata, jogo_unico)
- 2022: Fase regional (grupos, 3 grupos); Fase nacional (liga); Final (mata_mata, jogo_unico)
- 2023: Fase regional (grupos, 3 grupos); Fase nacional (liga); Final (mata_mata, jogo_unico)
- 2024: Fase regional (grupos, 3 grupos); Fase nacional (liga); Final (mata_mata, jogo_unico)
- 2025: Fase regional (grupos, 3 grupos); Fase nacional (liga); Final (mata_mata, jogo_unico)
- 2026: Fase regional (grupos, 3 grupos); Fase nacional (liga); Final (mata_mata, jogo_unico)

**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.

- RSSSF: 54 edições
- Wikipédia: 3 edições

**Observações das edições:**

- 1993: 1º da fase nacional: Waitakere City
- 1994: a fase nacional só tem a tabela final na RSSSF (os 28 jogos ficam de fora); 1º da fase nacional: Waitakere City
- 1996: temporada de transição (janeiro a maio); 4 pontos por vitória e, no empate, 1 ponto para cada um e disputa de pênaltis valendo 1 ponto extra; 1º da fase de liga: Miramar Rangers
- 1996/97: 4 pontos por vitória e, no empate, 1 ponto para cada um e disputa de pênaltis valendo 1 ponto extra; 1º da fase de liga: Napier City Rovers
- 1999: North Island Soccer League e South Island Soccer League; o título se decide na final entre os dois campeões
- 2000: ponto extra por 4 ou mais gols num jogo; 1º da fase de liga: Mount Wellington
- 2001: 1º da fase de liga: Miramar Rangers
- 2002: 1º da fase de liga: Napier City Rovers
- 2006/07: 1º da fase de liga: Waitakere United
- 2008/09: 1º da fase de liga: Waitakere United
- 2009/10: 1º da fase de liga: Auckland City
- 2011/12: 1º da fase de liga: Auckland City
- 2015/16: 1º da fase de liga: Auckland City
- 2016/17: 1º da fase de liga: Auckland City
- 2018/19: 1º da fase de liga: Auckland City
- 2019/20: temporada interrompida em 18 de março de 2020 pela covid-19; sem mata-mata, o Auckland City (1º da tabela) foi declarado campeão
- 2020/21: 1º da fase de liga: Auckland City
- 2021: edição sem campeão: fase nacional cancelada; só a fase regional (Northern League encurtada, 1º Auckland City; Central League, 1º Wellington Olympic; Southern League, 1º Cashmere Technical), pela Wikipédia en; a South Central Series, que substituiu a fase nacional, fica de fora; os jogos ficam sem data (a matriz não dá o dia); 4 casas da matriz da Northern League pelo Ultimate NZ Soccer (explicacoes.CORRIGE)
- 2024: 1º da fase nacional: Birkenhead United
- 2025: Central League e Southern League pelo ogol: falta 1 jogo da Central (Petone x Wellington Phoenix Reserves) e, na Southern, Coastal Spirit e Dunedin City Royals têm um jogo a mais e Nelson Suburbs e Wanaka um a menos do que na tabela da RSSSF; 1º da fase nacional: Wellington Olympic
- 2026: a RSSSF ainda não tem a página da temporada (nz2026, 23/12/2026): jogos e tabelas pela Wikipédia en, conferidos com o soccerassociation.com, o ogol e o Ultimate NZ Soccer; o playoff de acesso à liga de 2027 (Christchurch United, Western Suburbs e Western Springs, 3 jogos em setembro; Western Springs promovido) fica de fora; 1º da fase nacional: Auckland City

## 6. Campeões, rebaixados e ajustes de pontos

**Títulos:**

- Auckland City: 11
- Mount Wellington: 6
- Christchurch United: 6
- Waitakere City: 5
- Waitakere United: 5
- Napier City Rovers: 4
- Wellington United: 3
- Team Wellington: 3
- Eastern Suburbs: 2
- North Shore United: 2
- Central United: 2
- Miramar Rangers: 2
- Wellington Olympic: 2
- Blockhouse Bay: 1
- Manurewa: 1
- Gisborne City: 1
- Sem campeão: 2021

**Campeão e vice de cada edição:**

| Edição | Campeão | Vice |
|---|---|---|
| 1970 | Blockhouse Bay | Eastern Suburbs |
| 1971 | Eastern Suburbs | Mount Wellington |
| 1972 | Mount Wellington | Blockhouse Bay |
| 1973 | Christchurch United | Mount Wellington |
| 1974 | Mount Wellington | Christchurch United |
| 1975 | Christchurch United | North Shore United |
| 1976 | Wellington United | Mount Wellington |
| 1977 | North Shore United | Stop Out |
| 1978 | Christchurch United | Mount Wellington |
| 1979 | Mount Wellington | Christchurch United |
| 1980 | Mount Wellington | Gisborne City |
| 1981 | Wellington United | Dunedin City |
| 1982 | Mount Wellington | North Shore United |
| 1983 | Manurewa | North Shore United |
| 1984 | Gisborne City | Papatoetoe |
| 1985 | Wellington United | Gisborne City |
| 1986 | Mount Wellington | Miramar Rangers |
| 1987 | Christchurch United | Gisborne City |
| 1988 | Christchurch United | Mount Wellington |
| 1989 | Napier City Rovers | Mount Maunganui |
| 1990 | Waitakere City | Mount Wellington |
| 1991 | Christchurch United | Miramar Rangers |
| 1992 | Waitakere City | Waikato United |
| 1993 | Napier City Rovers | Waitakere City |
| 1994 | North Shore United | Napier City Rovers |
| 1995 | Waitakere City | Waikato United |
| 1996 | Waitakere City | Miramar Rangers |
| 1996/97 | Waitakere City | Napier City Rovers |
| 1997/98 | Napier City Rovers | Central United |
| 1999 | Central United | Dunedin Technical |
| 2000 | Napier City Rovers | Mount Wellington |
| 2001 | Central United | Miramar Rangers |
| 2002 | Miramar Rangers | Napier City Rovers |
| 2003 | Miramar Rangers | East Auckland |
| 2004/05 | Auckland City | Waitakere United |
| 2005/06 | Auckland City | Canterbury United |
| 2006/07 | Auckland City | Waitakere United |
| 2007/08 | Waitakere United | Team Wellington |
| 2008/09 | Auckland City | Waitakere United |
| 2009/10 | Waitakere United | Canterbury United |
| 2010/11 | Waitakere United | Auckland City |
| 2011/12 | Waitakere United | Team Wellington |
| 2012/13 | Waitakere United | Auckland City |
| 2013/14 | Auckland City | Team Wellington |
| 2014/15 | Auckland City | Hawke's Bay United |
| 2015/16 | Team Wellington | Auckland City |
| 2016/17 | Team Wellington | Auckland City |
| 2017/18 | Auckland City | Team Wellington |
| 2018/19 | Eastern Suburbs | Team Wellington |
| 2019/20 | Auckland City | Team Wellington |
| 2020/21 | Team Wellington | Auckland City |
| 2021 | — | — |
| 2022 | Auckland City | Wellington Olympic |
| 2023 | Wellington Olympic | Auckland City |
| 2024 | Auckland City | Birkenhead United |
| 2025 | Auckland City | Wellington Olympic |
| 2026 | Wellington Olympic | Auckland City |

**Rebaixados marcados na classificação:** 25 em 8 edições (só onde a tabela publicada marca a queda); quem mais caiu: Manurewa (2), Mount Maunganui (1), Waterside Karori (1), Western AFC (1), Oratia United (1).

**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de pênaltis):

- 1996: Waitakere City +2
- 1996: North Shore United +3
- 1996: Wellington United +3
- 1996: Napier City Rovers +2
- 1996: Central United +4
- 1996: Mount Maunganui +1
- 1996/97: Waitakere City +1
- 1996/97: Central United +1
- 1996/97: North Shore United +3
- 1996/97: Miramar Rangers +4
- 1996/97: Melville United +2
- 1996/97: Woolston +2
- 1996/97: Mount Maunganui +3
- 2000: Napier City Rovers +4
- 2000: Mount Wellington +2
- 2000: Dunedin Technical +2
- 2000: Manawatu AFC +1
- 2000: Waitakere City +2
- 2000: Central United +3
- 2000: Nelson Suburbs +2
- 2000: Miramar Rangers +1
- 2000: Christchurch City +1
- 2000: Metro FC +1

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/nzl-1/explicacoes.py`; cada uma também aparece no relatório, na edição.

### Erros de digitação da página da RSSSF corrigidos antes da leitura (`CONSERTA_TEXTO`, 1)

- **nz89 · 35:** «4-0*2-1» → «3-0 2-1»: Christchurch United x Manurewa: a matriz traz 4-0 com a nota "other sources give Christchurch vs Manurewa as 3-0"; a tabela da página (e a da Wikipédia) conta 3-0 (o asterisco colado também impedia a leitura da matriz)

### Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados) (`CORRIGE`, 34)

- **nz01 · 322:** None
- **nz93 · 224:** ({'data': '1993-10-17'}, 'data da final na linha de cima ("Oct 17, McKinlay Park, Auckland")')
- **nz96 · 273:** ({'data': '1996-05-19'}, 'data da final no aviso de cima ("Next week - Sunday 19 May 1996")')
- **nz98 · 230:** ({'data': '1998-04-18'}, 'a página não dá a data; ultimatenzsoccer ("1998 Grand Final", Jeremy Ruane): "Grand Final at Park Island on April 18" (a de 1994 não está em nenhuma fonte achada)')
- **nz97 · 406:** ({'data': '1997-04-06'}, 'data da final no título ("6 April 1997 - Grand Final")')
- **nz01 · 326:** ({'data': '2001-09-08'}, 'data da final no título ("Final [8 Sep, 2:45 pm]")')
- **nz03 · 349:** ({'data': '2003-06-15'}, 'data da final na linha de cima ("(June 15, 14:00, North Harbour Stadium...)")')
- **nz96 · 248:** ({'data': '1996-05-05'}, 'data das semifinais no título ("Semi Finals - 5 May 1996")')
- **nz96 · 255:** ({'data': '1996-05-05', 'nota': '9-8 pens.; o ultimatenzsoccer dá 2-2 (também 9-8 nos pênaltis); vale o 0-0 da RSSSF e da Wikipédia en'}, 'data das semifinais no título ("Semi Finals - 5 May 1996")')
- **nz96 · 263:** ({'data': '1996-05-12'}, 'data no título ("Preliminary Final - 12 May 1996")')
- **nz97 · 387:** ({'data': '1997-03-22'}, 'data no título ("22 March 1997 - Major Semi Final")')
- **nz97 · 394:** ({'data': '1997-03-22', 'nota': 'data aproximada (Wikipédia en)'}, 'a página não dá a data; a Wikipédia en ("1996–97 National Summer Soccer League", que só cita a RSSSF) põe 22/03/1997, o dia da outra semifinal')
- **nz97 · 399:** ({'data': '1997-03-28'}, 'data no título ("28 March 1997 - Preliminary Final")')
- **nz06 · 312:** ({'data': '2006-04-15', 'nota': 'winner goes to the Final; data entre 15 e 16/04 (a página dá só o intervalo; dia da Wikipédia)'}, 'a Wikipédia en ("2005–06 New Zealand Football Championship", Round 3) dá "April-15th"')
- **nz03 · 342:** ({'data': '2003-06-08'}, 'data na linha "[Jun 8]", acima do título do jogo; o ultimatenzsoccer também dá 8/6')
- **nz00 · 137:** ({'visitante': 'Miramar'}, 'a página põe "Metro 0-4 Manawatu", mas os quatro autores (Patrick, George, Longley, Bernard) são do Miramar Rangers, e assim Manawatu e Miramar ficam com os 18 jogos da tabela')
- **nz97 · 224:** ({'gv': 0}, 'Napier City Rovers 3-2 Waitakere City na página, sem autor dos gols do Waitakere; a tabela da mesma página conta 3-0 (gols do Waitakere e sofridos do Napier 2 a menos)')
- **nz78 · 34 · Hamilton · Woolston:** ({'gm': 2}, 'a matriz traz Hamilton 3-3 Woolston, mas a tabela da página (igual à da Wikipédia) dá derrota do Hamilton e vitória do Woolston, com um gol a menos do Hamilton: 2-3 (o outro jogo entre os dois, 0-3, não explica a diferença)')
- **nz82 · 38 · Napier City Rovers · Manurewa:** ({'gm_of': 0, 'gv_of': 1, 'especial': 'awd'}, '1-1 em campo; o resultado virou 0-1 para o Manurewa porque o Napier escalou jogador sem registro (Wikipédia, citando Hilton 1991); a tabela da página já conta assim')
- **nz87 · 172 · Mt Maunganui · Christchurch Utd:** ({'gv': 2}, 'a matriz traz 0-1; a lista da 5ª rodada, na mesma página, traz 0-2, e é o que a tabela conta (60 gols do Christchurch United)')
- **wikipedia · 2024 · Birkenhead United · Auckland City:** ({'gm': 1, 'gv': 3, 'data': '2024-08-07', 'nota': ''}, 'a matriz da Wikipédia traz Birkenhead 3-1 Auckland City; a tabela da RSSSF e a da própria Wikipédia contam vitória do Auckland City por 3-1 (placar invertido na matriz); o soccerassociation.com também dá 1-3, em 07/08/2024 (a data)')
- **nz07 · 72:** ({'especial': 'wo_m', 'gm': 0, 'gv': 1}, 'vitória dada ao Waitakere United sem gols ("awarded 0-0 win"); em campo, 0-1 (o Auckland City escalou jogador irregular)')
- **wikipedia · 2023 · Petone · Wellington Olympic:** ({'gm': 4, 'gv': 0, 'nota': ''}, 'a matriz da Wikipédia traz 0-0; o soccerassociation.com dá 4-0, e assim Petone e Wellington Olympic fecham com a tabela da RSSSF')
- **wikipedia · 2023 · Stop Out · Wellington Olympic:** ({'gm': 3, 'gv': 2, 'nota': ''}, 'a matriz da Wikipédia traz 3-3; o soccerassociation.com dá 3-2, e assim Stop Out e Wellington Olympic fecham com a tabela da RSSSF')
- **wikipedia · 2023 · Wellington Olympic · Western Suburbs:** ({'gm': 8, 'gv': 3, 'nota': ''}, 'a matriz da Wikipédia traz 0-2; o soccerassociation.com dá 8-3, e assim Wellington Olympic e Western Suburbs fecham com a tabela da RSSSF')
- **wikipedia · 2024 · FC Twenty 11 · Ferrymead Bays:** ({'gm': 1, 'gv': 4, 'nota': ''}, 'a matriz da Wikipédia traz 1-5; o soccerassociation.com dá 1-4, e assim FC Twenty 11 e Ferrymead Bays fecham com a tabela da RSSSF')
- **ogol · 11141189:** None
- **wikipedia · 2021 · Auckland United · Birkenhead United:** None
- **wikipedia · 2021 · Bay Olympic · Northern Rovers:** ({'gm': 3, 'gv': 1, 'nota': ''}, 'a matriz da Wikipédia traz 6-2; o Ultimate NZ Soccer dá 3-1, e assim os dois fecham com a tabela da Wikipédia')
- **wikipedia · 2021 · Manukau United · Melville United:** ({'gm': 0, 'gv': 1, 'nota': ''}, 'a matriz da Wikipédia traz 3-5 (o placar do outro jogo); o Ultimate NZ Soccer dá 0-1, e assim os dois fecham com a tabela da Wikipédia')
- **wikipedia · 2021 · Melville United · Manukau United:** ({'gm': 5, 'gv': 3, 'nota': ''}, 'a matriz da Wikipédia traz 0-1 (o placar do outro jogo); o Ultimate NZ Soccer dá 5-3, e assim os dois fecham com a tabela da Wikipédia')
- **wikipedia · 2026 · Auckland FC Reserves · Birkenhead United:** ({'data': '2026-06-06', 'nota': 'jogado no campo do Birkenhead United (Shepherds Park)'}, 'a Wikipédia (nota da matriz) e o Ultimate NZ Soccer dão o Auckland FC Reserves como mandante, num jogo "played at Birkenhead United\'s home ground of Shepherds Park on 6 June 2026"; o soccerassociation.com e o ogol trazem os dois jogos como Birkenhead United 2-0 Auckland FC Reserves (06/04 e 06/06). Fica o mando da Wikipédia, com a data da nota')
- **wikipedia · 2026 · Birkenhead United · Auckland FC Reserves:** ({'data': '2026-04-06'}, 'o outro Birkenhead United 2-0 Auckland FC Reserves do soccerassociation.com e do ogol (rodada 4, 06/04; o de 06/06 é o jogo do Auckland FC Reserves como mandante)')
- **wikipedia · 2026 · Cashmere Technical · Wānaka:** ({'data': '2026-09-12'}, 'jogo adiado da 13ª rodada, depois do fim da Southern League; o soccerassociation.com não tem; a data é a do ogol (12/09) e a do infobox da Southern League na Wikipédia ("12 September")')

### Tabelas da página que não são da edição (`TABELAS_FORA`, 1)

- **nz2021 · 95:** tabela do meio da temporada (Halfway Table)

### Divergências entre fontes já explicadas (`EXPLICACOES`, 10)

- **1973:** um gol de diferença entre a matriz de resultados e a tabela da mesma página (a tabela é igual à da Wikipédia): o Wellington United tem um gol a mais contra o Eastern Suburbs (3-1 e 1-4); não dá para saber em qual dos jogos. Ficam os placares da matriz; a classificação é a tabela
- **1982:** um gol de diferença entre a matriz de resultados e a tabela da mesma página (a tabela é igual à da Wikipédia): o Miramar Rangers tem um gol a mais contra o Christchurch United (0-2 e 1-3); não dá para saber em qual dos jogos. Ficam os placares da matriz; a classificação é a tabela
- **1988:** um gol de diferença entre a matriz de resultados e a tabela da mesma página (a tabela é igual à da Wikipédia): um gol do Miramar Rangers aparece como do Manawatu United nos jogos entre os dois (1-2 e 2-3); não dá para saber em qual dos jogos. Ficam os placares da matriz; a classificação é a tabela
- **1990:** um gol de diferença entre a matriz de resultados e a tabela da mesma página (a tabela é igual à da Wikipédia): o Waikato United tem um gol a mais contra o Waitakere City, e o Wellington United dois a mais a favor e dois a mais contra; não dá para saber em qual dos jogos. Ficam os placares da matriz; a classificação é a tabela
- **1991:** um gol de diferença entre a matriz de resultados e a tabela da mesma página (a tabela é igual à da Wikipédia): o Manurewa tem um gol a mais contra o New Plymouth Rangers (2-0 e 1-1); não dá para saber em qual dos jogos. Ficam os placares da matriz; a classificação é a tabela
- **1992:** a tabela da RSSSF não fecha consigo mesma (581 gols pró x 580 contra) e erra os gols de 5 clubes; a da Wikipédia fecha com os jogos da matriz e é a usada na classificação
- **1993:** fase nacional: a página traz Wellington Olympic 3-0 Christchurch Rangers e a tabela conta um gol do Rangers (3-1?); fica o placar da página
- **2024:** Central League: Wellington Phoenix Reserves x Waterside Karori (2-2 e 2-1 na matriz da Wikipédia e no soccerassociation.com) com 2 gols a menos para cada lado do que nas tabelas da RSSSF e da Wikipédia. Ficam os jogos das fontes e a classificação é a tabela da RSSSF
- **2025:** Southern League pelo ogol e pelo soccerassociation.com (a matriz da Wikipédia não serve): Wanaka 0-5 Nelson Suburbs no soccerassociation, e a tabela da RSSSF dá um gol a mais ao Wanaka; a classificação é a tabela da RSSSF
- **2026:** sem a página da RSSSF, pela Wikipédia (conferir.py --fontes): os 367 placares das ligas regionais e da fase nacional são os mesmos no Ultimate NZ Soccer, e nenhum diverge no soccerassociation.com (356 jogos; faltam as rodadas 10 e 11 da fase nacional e o Cashmere Technical x Wānaka adiado) nem no ogol (367); os dois trazem o Auckland FC Reserves x Birkenhead United com o mando trocado (ver as correções); as quatro tabelas da Wikipédia fecham com os jogos, e as três regionais são iguais às do Ultimate NZ Soccer. A tabela da fase nacional do Ultimate NZ Soccer dá ao Napier City Rovers 20 gols pró e 26 contra (Wikipédia: 18 e 25), mas a matriz da mesma página tem os 55 placares da Wikipédia: vale a tabela da Wikipédia. Datas: o soccerassociation.com e o ogol divergem em 8 jogos (o ogol um dia antes): vale a do soccerassociation.com, como em 2022-2025; as rodadas 10 e 11 da fase nacional têm só a data do ogol. Final: Wikipédia (artigo próprio), Ultimate NZ Soccer e lista de campeões da RSSSF dão o mesmo placar e os mesmos pênaltis (o infobox do artigo da final escreve 2025 na data: vale o 13/12/2026 do football box)

### Identidade dos clubes

Regras em `coleta/nzl-1/clubes_nzl.py` (docstring abaixo; os nomes de cada fonte estão na coluna `nomes_fonte` do clubes.csv).

```
Identidade dos clubes da Nova Zelândia (nzl-1): cada grafia da RSSSF e do ogol vira um clube, com cidade e região.

Decisões (critério: o mesmo clube com outro nome é um clube só; fusão ou franquia nova é outro clube):
- "Auckland City" de 1972 é o Mt Albert-Ponsonby com outro nome (voltou ao nome antigo depois); o Auckland City de 2004 em
  diante é a franquia da NZFC, outro clube;
- Wellington Diamond United (1973-1984) e Wellington United (fusão com o Wellington City em 1985) são um clube só, como na
  contagem de títulos da RSSSF ("Wellington United 3", com 1976 e 1981);
- University-Mount Wellington (fusão do Mount Wellington com a Auckland University em 2000) entra como Mount Wellington, como
  na contagem da RSSSF ("Uni - Mt Wellington 6, includes Mt Wellington");
- Trans Tours United (1977) é o Christchurch United com nome de patrocinador; o "Rangers" da RSSSF é o de Christchurch
  ("Christchurch Rangers", porque "Rangers" é o da Escócia); o Courier Rangers (1978-1979) é outro clube, o de Auckland
  (Otahuhu; campeão da Northern League de 1977, "Courier Rangers [aka Otahuhu Courier]" na RSSSF de 1979), que jogava
  a Northern League enquanto o Christchurch Rangers jogava a Southern (corrigido em 22/12/2026, por ordem do Guilherme;
  antes os dois eram um clube só);
- Otago United (2004-2012) mudou de nome para Southern United em 2013: um clube só, "Southern United";
- Waikato FC (2004-2013), WaiBOP United (2014-2015) e Hamilton Wanderers (2016 em diante) são franquias diferentes, uma no
  lugar da outra: três clubes;
- Waitakere City (clube, até 2003) e Waitakere United (franquia, 2004 em diante) são dois clubes, como na RSSSF;
- Christchurch City (2000-2001) é a fusão de Woolston e Christchurch Technical: outro clube; Cashmere Technical (2022 em
  diante) é outra fusão (Cashmere Wanderers e Christchurch Technical, 2014): outro clube;
- o time reserva do Wellington Phoenix ("Wellington Phoenix", "Wellington Phoenix U-20") é "Wellington Phoenix Reserves", e
  o do Auckland FC (2025) é "Auckland FC Reserves" (os times principais jogam a A-League, com o agente da Ásia);
- Wanderers SC (2013/14 e 2014/15) é o time sub-20 da federação.
- Woolston WMC / Woolston Working Mens Club (1969-2006) é o Woolston: o mesmo clube antes e depois do Christchurch
  City de 2000-2001 (RSSSF nz01: "replaced by founding clubs Christchurch Technical and Woolston WMC"; corrigido em
  23/12/2026, por ordem do Guilherme);
- Tauranga City United (2000-2003) é o Tauranga City (fundado em 1964, Tauranga City United de 2000 a 2017) e Takapuna City
  (1981) é o Takapuna (fundado como Takapuna City AFC em 1964): troca só de nome, na mesma cidade (Wikipédia en; decisão D-66 e
  do Guilherme, 09/12/2026; revisão de 03/12, NZL1-001 e NZL1-002).

Uso: clube(nome, ano) -> nome de exibição (ou None). ano = ano de início da temporada.
```

## 8. O que não deu para coletar

- **Edições sem jogos** (0): nenhuma.
- **Décadas com menos da metade dos gols com autor:** 1970s, 1980s, 1990s, 2010s, 2020s.
- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): 1970s, 1980s, 1990s, 2000s, 2010s, 2020s.
- Árbitro e estatísticas de jogo: nenhuma fonte em lote.

## 9. Pendências e próximos passos

- Fase nacional de 1994 sem jogos (28): a RSSSF e a Wikipédia só têm a tabela.
- Autores dos gols só de 1993-2007/08 (parte); de 2008/09 em diante só a página de cada jogo do ogol tem (não baixada).
- Ligas regionais de 2022-2025: as tabelas da RSSSF fecham com os jogos, salvo 2024 (Phoenix Reserves x Waterside Karori, 2 gols de cada lado) e 2025 (um gol do Wanaka): explicadas na conferência.
- Artilheiros: não coletados (a RSSSF lista só em algumas temporadas; a Wikipédia tem nas temporadas recentes).
- Datas: sem data em 1970-1995 (matrizes); 2 jogos regionais de 2023 (Auckland City x Eastern Suburbs, Birkenhead x Takapuna: o soccerassociation.com põe os dois jogos do par na casa do outro clube); o mata-mata de 1994 (semifinais, final preliminar e final), uma semifinal de 1997/98 e 2 jogos de 1999 (a RSSSF dá só "[May ?]" e "[Aug ?]") sem data (nenhuma fonte achada; o Papers Past, com o The Press até 1995, só à mão).
- Datas das ligas regionais de 2022-2025: do soccerassociation.com (jogo único com o mesmo mando e placar, ou só com o mesmo mando, e então o placar dele vai na observação), senão do ogol; quando diferem em um dia, vale o soccerassociation (na fase nacional de 2025 ele bate com a RSSSF e o ogol não).
- Fase nacional de 1994: o ultimatenzsoccer tem os 28 placares numa matriz sem mando de campo e sem data (só Central 1-8 Napier, 24/07/1994): ficam de fora.

**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/nzl-1.md`):

- RC5-545 (baixa) C edição que falta (D-304) — 2021: Em 2021 a fase nacional foi cancelada e as ligas regionais foram jogadas (Northern encurtada, campeão Auckland City; Central, Wellington Olympic; Southern, Cashmere Technical). D-304 (Guilherme, 30/12, IR4-D1): entram no

## 10. Arquivos e comandos

Código em `coleta/nzl-1/`:

| Arquivo | O que faz |
|---|---|
| `autores.py` | Separa os autores dos gols do texto da RSSSF ("Mark Elrick 78', 95' - Jeremy Seales 1'") em gols, um por linha. |
| `baixar_ogol.py` | Baixa os calendários do ogol da liga neozelandesa (2004/05 a 2026) para data/cache/ogol-nzl-1/ e grava o resumo dos jogos |
| `baixar_rsssf.py` | Baixa as páginas da RSSSF da Nova Zelândia para data/coleta/nzl-1/rsssf/ (lista de campeões, histórico e uma página |
| `baixar_soccerassociation.py` | Baixa do soccerassociation.com os resultados da liga neozelandesa de 2022 a 2026 (ligas regionais e fase nacional), com a |
| `baixar_unzs.py` | Baixa do Ultimate New Zealand Soccer a página da fase nacional da liga neozelandesa para data/coleta/nzl-1/unzs/, para |
| `baixar_wikipedia.py` | Baixa o wikitexto das páginas da Wikipédia em inglês das temporadas da liga neozelandesa para data/coleta/nzl-1/wikipedia/. |
| `clubes_nzl.py` | Identidade dos clubes da Nova Zelândia (nzl-1): cada grafia da RSSSF e do ogol vira um clube, com cidade e região. |
| `conferir.py` | Confere a soma dos jogos de cada fase (e grupo) com as tabelas publicadas pela RSSSF no mesmo trecho. |
| `edicoes.py` | Edições da 1ª divisão neozelandesa (nzl-1): uma por título, como na lista de campeões nacionais da RSSSF (nzchamp.html), |
| `explicacoes.py` | Correções e decisões da coleta da Nova Zelândia (nzl-1), sempre com o motivo. |
| `importar.py` | Junta as fontes da 1ª divisão neozelandesa e grava o pacote em data/coleta/nzl-1/pacote/ e o relatório em docs/coleta/nzl-1.md. |
| `ler.py` | Lê os jogos e as tabelas de cada edição nas páginas da RSSSF (data/coleta/nzl-1/rsssf/), trecho a trecho (edicoes.py). |
| `wikipedia_nz.py` | Tabelas ("Sports table") e matrizes de resultados ("Sports results") das páginas da Wikipédia em inglês das temporadas |

- Fontes baixadas: `data/coleta/nzl-1/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); cache da ESPN em `data/cache/espn-oceania/`, do ogol em `data/cache/ogol-nzl-1/`.
- Pacote: `data/coleta/nzl-1/pacote/`; relatório: `docs/coleta/nzl-1.md`.
- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):

```
python coleta/nzl-1/baixar_ogol.py
python coleta/nzl-1/baixar_rsssf.py
python coleta/nzl-1/baixar_soccerassociation.py
python coleta/nzl-1/baixar_unzs.py
python coleta/nzl-1/baixar_wikipedia.py
python coleta/nzl-1/importar.py
python coleta/nzl-1/conferir.py [-v temporada]   # divergências
python coleta/comum-oceania/testar_carga.py nzl-1 <scratchpad>
python coleta/comum-oceania/documentar.py
```

