# Coleta: Campeonato Neozelandês (`nzl-1`)

Gerado por `python coleta/nzl-1/importar.py`. Pacote em `data/coleta/nzl-1/pacote/`.

## Resumo

- 57 edições (1970-2026), 8079 jogos, 28661 gols, 2898 com autor.
- Escopo aprovado pelo Guilherme em 23/11/2026: começa em 1970 (1ª liga nacional); desde 1993 o campeão é o da final, com o 1º da fase de liga na observação; 2004 (finais canceladas) e 2021 (só a South Central Series) ficam de fora; as ligas regionais que classificam para a fase nacional (1993-1995, 1999, 2022-2026) entram como 1ª fase; o time reserva do Wellington Phoenix (e o do Auckland FC desde 2025) leva "Reserves" no nome; os playoffs de acesso (2024, 2026) ficam de fora.
- 2026 (acrescentado em 23/12/2026, por ordem do Guilherme): a RSSSF ainda não tem a página da temporada (nz2026 em 404); entra pela Wikipédia, conferida jogo a jogo com o soccerassociation.com, o ogol e o Ultimate NZ Soccer (`python coleta/nzl-1/conferir.py --fontes 2026`). Quando a nz2026 sair, conferir com ela.
- Classificação final: a tabela da fase de liga (ou nacional) na ordem oficial, com campeão e vice no topo; os clubes que caíram na fase regional vêm depois, pela posição no grupo, com a campanha da fase regional.

## Fontes

- **RSSSF** (`data/coleta/nzl-1/rsssf/`, baixadas por `baixar_rsssf.py`): lista de campeões (`nzchamp.html`) e uma página por temporada. 1970-1992: tabela e matriz de resultados (sem data); 1993-1995: ligas regionais (matriz) e fase nacional (rodadas, com autores; 1994 só a tabela); 1996-2007/08: rodadas com data e autores; 2008/09 em diante: rodadas com data, sem autores; 2010/11 e 2011/12: só as tabelas e o mata-mata.
- **Wikipédia em inglês** (`data/coleta/nzl-1/wikipedia/`, `baixar_wikipedia.py`): matriz de resultados das ligas regionais de 2022-2025, tabela de 1992 e segunda fonte do campeão (infobox ou status "C" na tabela). Em 2026, a base: as quatro tabelas, as matrizes das ligas regionais e da fase nacional e a final (artigo "2026 New Zealand National League Grand Final", `2026-final.wiki`).
- **ogol** (`data/coleta/nzl-1/ogol/` e cache em `data/cache/ogol-nzl-1/`, `baixar_ogol.py`): calendários de 2008/09 a 2026 (as edições anteriores do ogol só têm o campeão). Entram a fase de liga de 2010/11 e 2011/12, as ligas Central e Southern de 2025, a data de jogos da RSSSF sem data e, em 2026, a data e a rodada da fase nacional que o soccerassociation.com não tem (nomes trocados pelo ogol em 2026: `explicacoes.OGOL_NOMES`).
- **soccerassociation.com** (`baixar_soccerassociation.py`, 2022-2026): data dos jogos das matrizes da Wikipédia.
- **Ultimate NZ Soccer**: só para conferir 2026 (ligas regionais nas páginas baixadas pela nzl-2, fase nacional em `data/coleta/nzl-1/unzs/`, `baixar_unzs.py`) e os autores da final de 1994 ("National League Grand Finals", NZRepSoccer/id154.htm; `explicacoes.AUTORES`, NZL1-004).
- A ESPN não cobre a Nova Zelândia.

## Correções e decisões

- `nz89`, linha 35: "4-0*2-1" -> "3-0 2-1": Christchurch United x Manurewa: a matriz traz 4-0 com a nota "other sources give Christchurch vs Manurewa as 3-0"; a tabela da página (e a da Wikipédia) conta 3-0 (o asterisco colado também impedia a leitura da matriz).
- `nz93 / 224`: data da final na linha de cima ("Oct 17, McKinlay Park, Auckland").
- `nz96 / 273`: data da final no aviso de cima ("Next week - Sunday 19 May 1996").
- `nz98 / 230`: a página não dá a data; ultimatenzsoccer ("1998 Grand Final", Jeremy Ruane): "Grand Final at Park Island on April 18" (a de 1994 não está em nenhuma fonte achada).
- `nz97 / 406`: data da final no título ("6 April 1997 - Grand Final").
- `nz01 / 326`: data da final no título ("Final [8 Sep, 2:45 pm]").
- `nz03 / 349`: data da final na linha de cima ("(June 15, 14:00, North Harbour Stadium...)").
- `nz96 / 248`: data das semifinais no título ("Semi Finals - 5 May 1996").
- `nz96 / 255`: data das semifinais no título ("Semi Finals - 5 May 1996").
- `nz96 / 263`: data no título ("Preliminary Final - 12 May 1996").
- `nz97 / 387`: data no título ("22 March 1997 - Major Semi Final").
- `nz97 / 394`: a página não dá a data; a Wikipédia en ("1996–97 National Summer Soccer League", que só cita a RSSSF) põe 22/03/1997, o dia da outra semifinal.
- `nz97 / 399`: data no título ("28 March 1997 - Preliminary Final").
- `nz06 / 312`: a Wikipédia en ("2005–06 New Zealand Football Championship", Round 3) dá "April-15th".
- `nz03 / 342`: data na linha "[Jun 8]", acima do título do jogo; o ultimatenzsoccer também dá 8/6.
- `nz00 / 137`: a página põe "Metro 0-4 Manawatu", mas os quatro autores (Patrick, George, Longley, Bernard) são do Miramar Rangers, e assim Manawatu e Miramar ficam com os 18 jogos da tabela.
- `nz97 / 224`: Napier City Rovers 3-2 Waitakere City na página, sem autor dos gols do Waitakere; a tabela da mesma página conta 3-0 (gols do Waitakere e sofridos do Napier 2 a menos).
- `nz78 / 34 / Hamilton / Woolston`: a matriz traz Hamilton 3-3 Woolston, mas a tabela da página (igual à da Wikipédia) dá derrota do Hamilton e vitória do Woolston, com um gol a menos do Hamilton: 2-3 (o outro jogo entre os dois, 0-3, não explica a diferença).
- `nz82 / 38 / Napier City Rovers / Manurewa`: 1-1 em campo; o resultado virou 0-1 para o Manurewa porque o Napier escalou jogador sem registro (Wikipédia, citando Hilton 1991); a tabela da página já conta assim.
- `nz87 / 172 / Mt Maunganui / Christchurch Utd`: a matriz traz 0-1; a lista da 5ª rodada, na mesma página, traz 0-2, e é o que a tabela conta (60 gols do Christchurch United).
- `wikipedia / 2024 / Birkenhead United / Auckland City`: a matriz da Wikipédia traz Birkenhead 3-1 Auckland City; a tabela da RSSSF e a da própria Wikipédia contam vitória do Auckland City por 3-1 (placar invertido na matriz); o soccerassociation.com também dá 1-3, em 07/08/2024 (a data).
- `nz07 / 72`: vitória dada ao Waitakere United sem gols ("awarded 0-0 win"); em campo, 0-1 (o Auckland City escalou jogador irregular).
- `wikipedia / 2023 / Petone / Wellington Olympic`: a matriz da Wikipédia traz 0-0; o soccerassociation.com dá 4-0, e assim Petone e Wellington Olympic fecham com a tabela da RSSSF.
- `wikipedia / 2023 / Stop Out / Wellington Olympic`: a matriz da Wikipédia traz 3-3; o soccerassociation.com dá 3-2, e assim Stop Out e Wellington Olympic fecham com a tabela da RSSSF.
- `wikipedia / 2023 / Wellington Olympic / Western Suburbs`: a matriz da Wikipédia traz 0-2; o soccerassociation.com dá 8-3, e assim Wellington Olympic e Western Suburbs fecham com a tabela da RSSSF.
- `wikipedia / 2024 / FC Twenty 11 / Ferrymead Bays`: a matriz da Wikipédia traz 1-5; o soccerassociation.com dá 1-4, e assim FC Twenty 11 e Ferrymead Bays fecham com a tabela da RSSSF.
- `wikipedia / 2021 / Bay Olympic / Northern Rovers`: a matriz da Wikipédia traz 6-2; o Ultimate NZ Soccer dá 3-1, e assim os dois fecham com a tabela da Wikipédia.
- `wikipedia / 2021 / Manukau United / Melville United`: a matriz da Wikipédia traz 3-5 (o placar do outro jogo); o Ultimate NZ Soccer dá 0-1, e assim os dois fecham com a tabela da Wikipédia.
- `wikipedia / 2021 / Melville United / Manukau United`: a matriz da Wikipédia traz 0-1 (o placar do outro jogo); o Ultimate NZ Soccer dá 5-3, e assim os dois fecham com a tabela da Wikipédia.
- `wikipedia / 2026 / Auckland FC Reserves / Birkenhead United`: a Wikipédia (nota da matriz) e o Ultimate NZ Soccer dão o Auckland FC Reserves como mandante, num jogo "played at Birkenhead United's home ground of Shepherds Park on 6 June 2026"; o soccerassociation.com e o ogol trazem os dois jogos como Birkenhead United 2-0 Auckland FC Reserves (06/04 e 06/06). Fica o mando da Wikipédia, com a data da nota.
- `wikipedia / 2026 / Birkenhead United / Auckland FC Reserves`: o outro Birkenhead United 2-0 Auckland FC Reserves do soccerassociation.com e do ogol (rodada 4, 06/04; o de 06/06 é o jogo do Auckland FC Reserves como mandante).
- `wikipedia / 2026 / Cashmere Technical / Wānaka`: jogo adiado da 13ª rodada, depois do fim da Southern League; o soccerassociation.com não tem; a data é a do ogol (12/09) e a do infobox da Southern League na Wikipédia ("12 September").
- 2025 (Southern League): a matriz da Southern League 2025 na Wikipédia tem só 9 dos 10 clubes da tabela (falta o University of Canterbury); entram os jogos do ogol.
- 2025 (Central League): a matriz da Central League 2025 na Wikipédia foi preenchida no começo da temporada ("update=12 April 2025") e não fecha nem com a tabela da própria página: 8 dos 10 clubes divergem.

## Divergências que ficam (erro da própria fonte)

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

## Edição a edição

| Temporada | Formato | Jogos | Esperados | Gols | Com autor | Campeão | Vice | Fontes | Observação |
|---|---|---|---|---|---|---|---|---|---|
| 1970 | pontos corridos (8 clubes) | 56 | 56 | 237 | 0 | Blockhouse Bay | Eastern Suburbs | RSSSF |  |
| 1971 | pontos corridos (10 clubes) | 90 | 90 | 337 | 0 | Eastern Suburbs | Mount Wellington | RSSSF |  |
| 1972 | pontos corridos (10 clubes) | 90 | 90 | 316 | 0 | Mount Wellington | Blockhouse Bay | RSSSF |  |
| 1973 | pontos corridos (10 clubes) | 90 | 90 | 280 | 0 | Christchurch United | Mount Wellington | RSSSF | 2 divergência(s) com a tabela |
| 1974 | pontos corridos (10 clubes) | 90 | 90 | 288 | 0 | Mount Wellington | Christchurch United | RSSSF |  |
| 1975 | pontos corridos (10 clubes) | 90 | 90 | 232 | 0 | Christchurch United | North Shore United | RSSSF |  |
| 1976 | pontos corridos (10 clubes) | 90 | 90 | 285 | 0 | Wellington United | Mount Wellington | RSSSF |  |
| 1977 | pontos corridos (12 clubes) | 132 | 132 | 351 | 0 | North Shore United | Stop Out | RSSSF |  |
| 1978 | pontos corridos (12 clubes) | 132 | 132 | 384 | 0 | Christchurch United | Mount Wellington | RSSSF |  |
| 1979 | pontos corridos (12 clubes) | 132 | 132 | 416 | 0 | Mount Wellington | Christchurch United | RSSSF |  |
| 1980 | pontos corridos (12 clubes) | 132 | 132 | 411 | 0 | Mount Wellington | Gisborne City | RSSSF |  |
| 1981 | pontos corridos (12 clubes) | 132 | 132 | 381 | 0 | Wellington United | Dunedin City | RSSSF |  |
| 1982 | pontos corridos (12 clubes) | 132 | 132 | 381 | 0 | Mount Wellington | North Shore United | RSSSF | 2 divergência(s) com a tabela |
| 1983 | pontos corridos (12 clubes) | 132 | 132 | 377 | 0 | Manurewa | North Shore United | RSSSF |  |
| 1984 | pontos corridos (12 clubes) | 132 | 132 | 426 | 0 | Gisborne City | Papatoetoe | RSSSF |  |
| 1985 | pontos corridos (12 clubes) | 132 | 132 | 438 | 0 | Wellington United | Gisborne City | RSSSF |  |
| 1986 | pontos corridos (12 clubes) | 132 | 132 | 443 | 0 | Mount Wellington | Miramar Rangers | RSSSF |  |
| 1987 | pontos corridos (14 clubes) | 182 | 182 | 592 | 0 | Christchurch United | Gisborne City | RSSSF |  |
| 1988 | pontos corridos (14 clubes) | 182 | 182 | 597 | 0 | Christchurch United | Mount Wellington | RSSSF | 4 divergência(s) com a tabela |
| 1989 | pontos corridos (14 clubes) | 182 | 182 | 583 | 0 | Napier City Rovers | Mount Maunganui | RSSSF |  |
| 1990 | pontos corridos (14 clubes) | 182 | 182 | 535 | 0 | Waitakere City | Mount Wellington | RSSSF | 4 divergência(s) com a tabela |
| 1991 | pontos corridos (14 clubes) | 182 | 182 | 547 | 0 | Christchurch United | Miramar Rangers | RSSSF | 2 divergência(s) com a tabela |
| 1992 | pontos corridos (14 clubes) | 182 | 182 | 574 | 0 | Waitakere City | Waikato United | RSSSF | 7 divergência(s) com a tabela |
| 1993 | ligas regionais (3 grupos, 30 clubes) + fase nacional (8 clubes) + semifinais + final preliminar + final | 302 | 302 | 1056 | 105 | Napier City Rovers | Waitakere City | RSSSF | 2 divergência(s) com a tabela |
| 1994 | jogos incompletos: ligas regionais (3 grupos, 30 clubes) + fase nacional (8 clubes) + semifinais + final preliminar + final | 274 | 302 | 957 | 4 | North Shore United | Napier City Rovers | RSSSF | a fase nacional só tem a tabela final na RSSSF (os 28 jogos ficam de fora) |
| 1995 | ligas regionais (3 grupos, 31 clubes) + fase nacional (8 clubes) + semifinais + final preliminar + final | 322 | 322 | 1204 | 104 | Waitakere City | Waikato United | RSSSF |  |
| 1996 | fase de liga (10 clubes) + semifinais + final preliminar + final | 94 | 94 | 367 | 10 | Waitakere City | Miramar Rangers | RSSSF |  |
| 1996/97 | fase de liga (10 clubes) + semifinais + final preliminar + final | 94 | 94 | 335 | 328 | Waitakere City | Napier City Rovers | RSSSF |  |
| 1997/98 | fase de liga (11 clubes) + semifinais + final | 112 | 112 | 503 | 0 | Napier City Rovers | Central United | RSSSF |  |
| 1999 | ligas regionais (2 grupos, 20 clubes) + final | 189 | 189 | 796 | 4 | Central United | Dunedin Technical | RSSSF |  |
| 2000 | fase de liga (10 clubes) + semifinais + final | 94 | 94 | 317 | 317 | Napier City Rovers | Mount Wellington | RSSSF |  |
| 2001 | fase de liga (10 clubes) + semifinais + final preliminar + final | 94 | 94 | 374 | 374 | Central United | Miramar Rangers | RSSSF |  |
| 2002 | fase de liga (10 clubes) + semifinais + final preliminar + final | 94 | 94 | 332 | 325 | Miramar Rangers | Napier City Rovers | RSSSF |  |
| 2003 | fase de liga (10 clubes) + semifinais + final preliminar + final | 94 | 94 | 331 | 331 | Miramar Rangers | East Auckland | RSSSF |  |
| 2004/05 | fase de liga (8 clubes) + semifinais + final | 86 | 86 | 286 | 286 | Auckland City | Waitakere United | RSSSF |  |
| 2005/06 | fase de liga (8 clubes) + rodada eliminatória + semifinais + final preliminar + final | 90 | 90 | 326 | 326 | Auckland City | Canterbury United | RSSSF |  |
| 2006/07 | fase de liga (8 clubes) + semifinais + final | 86 | 86 | 301 | 296 | Auckland City | Waitakere United | RSSSF |  |
| 2007/08 | fase de liga (8 clubes) + semifinais + final | 86 | 86 | 275 | 84 | Waitakere United | Team Wellington | RSSSF |  |
| 2008/09 | fase de liga (8 clubes) + semifinais + final | 61 | 61 | 193 | 0 | Auckland City | Waitakere United | RSSSF |  |
| 2009/10 | fase de liga (8 clubes) + semifinais + final | 61 | 61 | 199 | 0 | Waitakere United | Canterbury United | RSSSF |  |
| 2010/11 | fase de liga (8 clubes) + semifinais + final | 61 | 61 | 211 | 0 | Waitakere United | Auckland City | RSSSF + ogol |  |
| 2011/12 | fase de liga (8 clubes) + semifinais + final | 61 | 61 | 248 | 0 | Waitakere United | Team Wellington | RSSSF + ogol |  |
| 2012/13 | fase de liga (8 clubes) + semifinais + final | 61 | 61 | 258 | 0 | Waitakere United | Auckland City | RSSSF |  |
| 2013/14 | fase de liga (8 clubes) + semifinais + final | 61 | 61 | 234 | 1 | Auckland City | Team Wellington | RSSSF |  |
| 2014/15 | fase de liga (9 clubes) + semifinais + final | 77 | 77 | 282 | 0 | Auckland City | Hawke's Bay United | RSSSF |  |
| 2015/16 | fase de liga (8 clubes) + semifinais + final | 59 | 59 | 236 | 0 | Team Wellington | Auckland City | RSSSF |  |
| 2016/17 | fase de liga (10 clubes) + semifinais + final | 93 | 93 | 337 | 0 | Team Wellington | Auckland City | RSSSF |  |
| 2017/18 | fase de liga (10 clubes) + semifinais + final | 93 | 93 | 321 | 0 | Auckland City | Team Wellington | RSSSF |  |
| 2018/19 | fase de liga (10 clubes) + semifinais + final | 94 | 94 | 353 | 3 | Eastern Suburbs | Team Wellington | RSSSF |  |
| 2019/20 | fase de liga (10 clubes) | 80 | 80 | 303 | 0 | Auckland City | Team Wellington | RSSSF |  |
| 2020/21 | fase de liga (8 clubes) + semifinais + final | 59 | 59 | 208 | 0 | Team Wellington | Auckland City | RSSSF |  |
| 2021 | ligas regionais (3 grupos, 30 clubes) | 230 | 230 | 978 | 0 | None | None | Wikipédia + soccerassociation.com + ogol (data e rodada) + RSSSF (lista de campeões) |  |
| 2022 | ligas regionais (3 grupos, 32 clubes) + fase nacional (10 clubes) + final | 358 | 358 | 1435 | 0 | Auckland City | Wellington Olympic | RSSSF + Wikipédia + soccerassociation.com |  |
| 2023 | ligas regionais (3 grupos, 32 clubes) + fase nacional (10 clubes) + final | 358 | 358 | 1480 | 0 | Wellington Olympic | Auckland City | RSSSF + Wikipédia + soccerassociation.com |  |
| 2024 | ligas regionais (3 grupos, 32 clubes) + fase nacional (10 clubes) + final | 357 | 357 | 1470 | 0 | Auckland City | Birkenhead United | RSSSF + Wikipédia + soccerassociation.com | 4 divergência(s) com a tabela |
| 2025 | jogos incompletos: ligas regionais (3 grupos, 32 clubes) + fase nacional (11 clubes) + final | 368 | 368 | 1428 | 0 | Auckland City | Wellington Olympic | RSSSF + Wikipédia + ogol + soccerassociation.com | 2 divergência(s) com a tabela; Central League e Southern League pelo ogol: falta 1 jogo da Central (Petone x Wellington Phoenix Reserves) e, na Southern, Coastal Spirit e Dunedin City Royals têm um jogo a mais e Nelson Suburbs e Wanaka um a menos do que na tabela da RSSSF |
| 2026 | ligas regionais (3 grupos, 32 clubes) + fase nacional (11 clubes) + final | 368 | 368 | 1316 | 0 | Wellington Olympic | Auckland City | Wikipédia + soccerassociation.com + ogol (data e rodada) + RSSSF (lista de campeões) |  |

## O que não deu para coletar

- Fase nacional de 1994 (28 jogos): a RSSSF e a Wikipédia só têm a tabela.
- Autores dos gols de 1970-1992, de 1994, de 1997/98 e de 2008/09 em diante (a RSSSF não traz; o ogol tem só na página de cada jogo).
- Data dos jogos de 1970-1995 (matrizes) e das ligas regionais de 2022-2024 (matriz da Wikipédia).
- Hora, estádio, público e cartões: nenhuma fonte aberta para a liga inteira (em 2026, só o estádio da final).
- Playoff de acesso à liga de 2027 (3 jogos em setembro de 2026: Christchurch United 3-0 Western Suburbs, Western Suburbs 1-1 Western Springs, Western Springs 2-0 Christchurch United; Western Springs promovido): fora, como os playoffs de acesso dos outros anos.
- Artilheiros: só 1996/97 e 2000, com duas fontes que fecham (D-75: a lista da RSSSF, a da Wikipédia e a soma dos autores); 2001 sem a lista da liga nacional, de 2011/12 a 2025 só a Wikipédia e 2026 com a Wikipédia contra ela mesma (a tabela, copiada do Ultimate NZ Soccer, dá 12 ao Garbhan Coughlan; a caixa da página, 10).
