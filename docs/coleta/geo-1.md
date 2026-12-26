# Campeonato Georgiano — coleta de dados

Gerado por `python coleta/geo-1/importar.py`. Pacote em `data/coleta/geo-1/pacote/`.

**Edições:** 38, de 1990 a 2026: a liga da Geórgia, os 38 títulos "as independent championship" da RSSSF (georchamp.html): 1990, a primavera de transição de 1991, 1991/92 a 2015/16, a temporada curta de transição de 2016 e 2017 a 2026, com todas as fases de cada edição (os grupos de 1993/94 e 1999/2000; a 1ª fase e os grupos finais de 2000/01 a 2003/04 e de 2011/12 a 2013/14; o desempate de 2003/04; em 2016, os grupos Red e White, a final do título, o playoff de 3º lugar e as barragens entre clubes da 1ª divisão). Ficam de fora a liga da RSS da Geórgia (1927-1989), as barragens com a 2ª divisão (e o grupo misto de acesso e rebaixamento de 2011/12) e 2027 (escopo A, Guilherme, 23/12/2026).

**Total:** 7835 jogos (5411 com data, 5920 com rodada), 21836 gols (4590 com autor), 55 clubes. Sem a ESPN e sem o football-data (não têm a liga georgiana): os autores dos gols vêm das rodadas da RSSSF (quando a conta fecha com o placar) e das fichas da Wikipédia (o desempate de 2003/04 e os play-offs de 2016); sem cartões.

**Fontes:**
- ogol (zerozero, "liga-georgiana"): base dos jogos desde 2005/06, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada; as edições de 1991 a 2004/05 vêm vazias e o ogol não tem 1990 nem 2016; calendários em `data/cache/ogol-geo-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1990 a 2004/05 e de 2016, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, bônus, notas); as fichas do desempate de 2003/04 e dos play-offs de 2016 (data, hora, autores dos gols, estádio, público e árbitro). As matrizes de 1990 a 1993/94 citam o globalsportsarchive, jogo a jogo;
- RSSSF: a página de cada temporada (tablesg/geor90.html a geor09.html, geor2010.html a geor2016.html, geor2016a.html, geor2017.html a geor2026.html, umas em UTF-16): as tabelas; de 1990 a 1995/96, as matrizes ("Crosstable"), como 3ª fonte dos placares da matriz da Wikipédia (`casar_cruzada`; "3-0*" é o jogo não disputado); de 1995/96 a 2004/05 e em 2016, os jogos rodada a rodada (a rodada, a data e os autores dos gols dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas: `casar_rsssf`, um a um e, quando não basta, a fase inteira); desde 2005/06, o voto na conferência do ogol, os resultados dados fora de campo ("awd") e os autores dos gols; a lista de campeões (georchamp.html). Não há lista de artilheiros da liga.
- transfermarkt (fonte nova, 26/12/2026; só tem a liga desde 2017): o calendário de cada temporada (gesamtspielplan, GE1N), lido das páginas que a revisão baixou (`data/cache/revisao/GEO1/`) e guardado em `data/coleta/geo-1/transfermarkt/geo1_<ano>.json`: a data do jogo quando ele e a RSSSF concordam contra o ogol (GEO1-001);
- Wikipédia ru (3ª fonte da ex-URSS, 26/12/2026): a matriz de resultados das páginas de temporada (linha = mandante), copiada do cache da revisão para `data/coleta/geo-1/wikipedia_ru/`: o 3º voto no mando de 1990 e de 1991/92 a 1993/94 (GEO1-003); os clubes casados pelos números das tabelas.

**Regras:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); a troca em que a matriz e a RSSSF concordam contra o ogol fica quando não piora a conferência. Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas; o mando que só a RSSSF inverte (o mesmo placar no campo do outro clube, centenas de jogos de 1990 a 1993/94) fica o da RSSSF quando a matriz da Wikipédia ru dá o mesmo (os dois jogos do par no campo do outro clube nas duas: 2 fontes contra 1, GEO1-003); senão, o da Wikipédia en. Data do ogol diferente da do transfermarkt e da RSSSF, que concordam: fica a delas (o ogol dá a data da rodada; GEO1-001). Intervalo de datas da RSSSF ("[Aug 14-16]"): sem data, com a nota "data entre ... (a página dá só o intervalo)" (D-228); dia com "?": o dia, com a nota "data incerta" (D-246). W.O. ("awd", "+:-", "3-0*", e a nota "Match awarded" da matriz): o 3-0, sem os gols nas tabelas quando elas não os contam; W.O. duplo: derrota para os dois, 0-3 para cada um (as tabelas contam os 3 gols, menos em 1994/95). Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda), e só na zona de queda (a marca da Wikipédia; em 2011/12, o grupo de acesso e rebaixamento: `ZONA_QUEDA`): fora dela, sem o motivo, o importador para. Pontos: 3 por vitória desde 1990.

**Formatos:** pontos corridos na maior parte das edições. 1991: turno único de 20 clubes. 1993/94: grupos Leste (11) e Oeste (8) e depois o grupo do título (10) e o de rebaixamento (9), que recomeçam do zero (a classificação final usa as tabelas publicadas dos grupos finais: `ULTIMA_FASE`, D-74; também em 1999/2000 a 2003/04 e 2011/12). 1999/2000: grupos A e B (8 cada) e depois o grupo do título e o de rebaixamento (8 cada). 2000/01 a 2003/04: 1ª fase de 12 (22 rodadas) e os grupos do título e de rebaixamento (6 cada, mais 10 rodadas); de 1999/2000 a 2003/04, cada clube leva para o grupo final a metade dos pontos da 1ª fase, arredondada para cima (a classificação final traz a tabela do grupo final e o bônus em ajuste_pontos). 2003/04: desempate pelo título, Sioni 0-2 WIT Georgia (30/05/2004). 2004/05 e 2009/10 a 2010/11: 10 clubes em 4 turnos; 2008/09: 11 clubes em 3 turnos. 2011/12: 1ª fase de 12 e o grupo do título com os 8 primeiros, que leva os jogos da 1ª fase entre eles; o grupo misto com a Pirveli Liga fica fora (a classificação final traz a tabela de 28 jogos do grupo do título; os 4 últimos, os 22 jogos da 1ª fase). 2012/13 e 2013/14: 1ª fase de 12 e os grupos do título e de rebaixamento (6 cada), com os pontos da 1ª fase. 2016: grupos Red e White (7 cada), final do título em dois jogos (Samtredia), playoff de 3º lugar e barragens de rebaixamento entre clubes da 1ª divisão (a classificação: os eliminados na fase de grupos pela D-02 e pela D-247, pontos por jogo; os números somam os grupos, a final e o playoff de 3º lugar, sem as barragens: GEO1-002). 2017 a 2026: 10 clubes em 4 turnos (36 rodadas); 2020, 18 rodadas (a covid).

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 43 tabelas, confronto direto em 11, número de vitórias em 4).

| Temporada | Clubes | Jogos | Gols | Gols c/ autor | Tabelas ok / div. | Campeão | Punições |
|---|---|---|---|---|---|---|---|
| 1990 | 18 | 306 | 882 | 0 | 0 / 2 | Dinamo Tbilisi | — |
| 1991 | 20 | 190 | 577 | 0 | 2 / 0 | Dinamo Tbilisi | — |
| 1991/92 | 20 | 380 | 1206 | 0 | 2 / 0 | Dinamo Tbilisi | — |
| 1992/93 | 17 | 272 | 943 | 0 | 0 / 2 | Dinamo Tbilisi | — |
| 1993/94 | 19 | 328 | 1200 | 0 | 8 / 0 | Dinamo Tbilisi | — |
| 1994/95 | 16 | 240 | 807 | 0 | 1 / 1 | Dinamo Tbilisi | — |
| 1995/96 | 16 | 240 | 901 | 0 | 2 / 0 | Dinamo Tbilisi | — |
| 1996/97 | 16 | 240 | 758 | 0 | 2 / 0 | Dinamo Tbilisi | Samtredia -5 pontos; Kakheti Telavi -5 pontos |
| 1997/98 | 16 | 240 | 648 | 0 | 2 / 0 | Dinamo Tbilisi | Dinamo Tbilisi -5 pontos; Tbilisi -7 pontos; Sioni Bolnisi -5 pontos |
| 1998/99 | 16 | 240 | 678 | 0 | 2 / 0 | Dinamo Tbilisi | WIT Georgia -3 pontos |
| 1999/00 | 16 | 224 | 570 | 398 | 7 / 1 | Torpedo Kutaisi | — |
| 2000/01 | 12 | 192 | 444 | 152 | 6 / 0 | Torpedo Kutaisi | Tbilisi -3 pontos; Sioni Bolnisi -3 pontos |
| 2001/02 | 12 | 192 | 488 | 484 | 6 / 0 | Torpedo Kutaisi | — |
| 2002/03 | 12 | 192 | 466 | 443 | 6 / 0 | Dinamo Tbilisi | — |
| 2003/04 | 12 | 193 | 483 | 251 | 6 / 0 | WIT Georgia | — |
| 2004/05 | 10 | 180 | 445 | 440 | 2 / 0 | Dinamo Tbilisi | — |
| 2005/06 | 16 | 240 | 599 | 485 | 2 / 0 | Sioni Bolnisi | — |
| 2006/07 | 14 | 182 | 470 | 0 | 2 / 0 | Metalurgi Rustavi | — |
| 2007/08 | 14 | 182 | 449 | 0 | 2 / 0 | Dinamo Tbilisi | — |
| 2008/09 | 11 | 165 | 411 | 0 | 2 / 0 | WIT Georgia | — |
| 2009/10 | 10 | 180 | 429 | 0 | 2 / 0 | Metalurgi Rustavi | Metalurgi Rustavi -3 pontos |
| 2010/11 | 10 | 180 | 392 | 0 | 2 / 0 | Zestaponi | — |
| 2011/12 | 12 | 188 | 476 | 0 | 3 / 1 | Zestaponi | — |
| 2012/13 | 12 | 192 | 497 | 0 | 6 / 0 | Dinamo Tbilisi | — |
| 2013/14 | 12 | 192 | 486 | 0 | 6 / 0 | Dinamo Tbilisi | — |
| 2014/15 | 16 | 240 | 593 | 0 | 1 / 1 | Dila Gori | — |
| 2015/16 | 16 | 240 | 668 | 0 | 2 / 0 | Dinamo Tbilisi | — |
| 2016 | 14 | 95 | 229 | 23 | 4 / 0 | Samtredia | — |
| 2017 | 10 | 180 | 506 | 0 | 2 / 0 | Torpedo Kutaisi | — |
| 2018 | 10 | 180 | 486 | 0 | 2 / 0 | Iberia 1999 | Kolkheti-1913 Poti -6 pontos |
| 2019 | 10 | 180 | 472 | 0 | 2 / 0 | Dinamo Tbilisi | — |
| 2020 | 10 | 90 | 225 | 0 | 2 / 0 | Dinamo Tbilisi | — |
| 2021 | 10 | 180 | 457 | 0 | 2 / 0 | Dinamo Batumi | — |
| 2022 | 10 | 180 | 493 | 429 | 2 / 0 | Dinamo Tbilisi | — |
| 2023 | 10 | 180 | 567 | 537 | 2 / 0 | Dinamo Batumi | Shukura Kobuleti -6 pontos |
| 2024 | 10 | 180 | 465 | 231 | 2 / 0 | Iberia 1999 | — |
| 2025 | 10 | 180 | 485 | 356 | 2 / 0 | Iberia 1999 | — |
| 2026 | 10 | 180 | 485 | 361 | 2 / 0 | Dinamo Batumi | — |

## Conferência e ocorrências, temporada a temporada

### 1990

- matriz da RSSSF como 3ª fonte: 306 jogos, 222 iguais aos da Wikipédia, 0 placares trocados, 0 jogos que só ela tem; 6 W.O. (jogo não disputado, "*" na matriz da RSSSF)
- 83 jogos da matriz da RSSSF com o mando invertido em relação à da Wikipédia (o mesmo placar no campo do outro clube): a matriz da Wikipédia ru decide (mando_ru)
- 6 W.O. pela nota da matriz da Wikipédia ("Match awarded"): marca "awd", com o placar da matriz, que as tabelas contam
- mando pela matriz da RSSSF e pela da Wikipédia ru (2 fontes contra 1, GEO1-003): 41 pares (82 jogos) com os dois jogos no campo do outro clube nas duas, contra a matriz da Wikipédia en: fica o mando delas; 99 pares em que as três concordam; outro/troca 1 (RSSSF/ru: "outro" = sem os dois jogos do par ou com outro placar; fica a en)
- tabela da Wikipédia x jogos — Iveria Khashuri tabela [34, 11, 5, 18, 33, 61, 38] jogos [34, 11, 5, 18, 34, 62, 38]
- tabela da RSSSF x jogos — Iveria Khashuri tabela [34, 11, 5, 18, 33, 61, 38] jogos [34, 11, 5, 18, 34, 62, 38]
- os jogos da matriz não fecham com as tabelas publicadas em 1 clubes: a classificação final fica com os números publicados (observação na linha)
- Tskhinvali não está na temporada seguinte, mas não caiu: o Liakhvi desistiu depois da 24ª rodada, pela guerra da Ossétia do Sul, e os jogos restantes foram dados por 0-3 contra ele (Wikipédia: "Liakhvi Tskhinvali withdrew after Round 24 due to South Ossetia War"; RSSSF, geor90.html: "* - match no played")
- rebaixados (—) diferentes da marca da Wikipédia (Tskhinvali)

### 1991

- matriz da RSSSF como 3ª fonte: 380 jogos, 190 iguais aos da Wikipédia, 0 placares trocados, 0 jogos que só ela tem; 3 W.O. (jogo não disputado, "*" na matriz da RSSSF)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 3 posições (ex.: ['Mertskhali', 'Mziuri Gali'])

### 1991/92

- 4 resultados anulados e dados como W.O. (RSSSF, geor92.html, "Annuled results": "FC Kutaisi - Iberia Dinamo Tbilisi 1-2", "Margveti Zestafoni - Tskhumi Sukhumi 1-0", "Samtredia Tskhaltubo - Kolheti Hobi 2-0" (o Samgurali) e "Sulori Vani - Shevardeni 1906 Tbilisi 1-0"; na matriz da RSSSF, "+:-"/"-:+"; na da Wikipédia, "Match awarded"): ficam com o placar dado fora de campo, como nas tabelas oficiais, e o de campo nesta nota
- matriz da RSSSF como 3ª fonte: 380 jogos, 200 iguais aos da Wikipédia, 0 placares trocados, 0 jogos que só ela tem; 3 W.O. (jogo não disputado, "*" na matriz da RSSSF)
- 180 jogos da matriz da RSSSF com o mando invertido em relação à da Wikipédia (o mesmo placar no campo do outro clube): a matriz da Wikipédia ru decide (mando_ru)
- 6 W.O. pela nota da matriz da Wikipédia ("Match awarded"): marca "awd", com o placar da matriz, que as tabelas contam
- mando pela matriz da RSSSF e pela da Wikipédia ru (2 fontes contra 1, GEO1-003): 90 pares (180 jogos) com os dois jogos no campo do outro clube nas duas, contra a matriz da Wikipédia en: fica o mando delas; 93 pares em que as três concordam; nenhum par com as duas em desacordo (RSSSF/ru: "outro" = sem os dois jogos do par ou com outro placar; fica a en)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (vitorias) difere em 2 posições (ex.: ['Kolkheti Khobi', 'Samtredia'])
- Mziuri Gali não está na temporada seguinte, mas não caiu: desistiu antes de 1992/93, pela guerra da Abecásia (Wikipédia, 1991/92: "Apparently withdrew due to War in Abkhazia"; RSSSF, geor93.html: "Withdrew: Kolheti Hobi, Amirani Ochamchira, and Mziuri Gali")
- Kolkheti Khobi não está na temporada seguinte, mas não caiu: desistiu antes de 1992/93 (Wikipédia, 1991/92: "Apparently withdrew"; RSSSF, geor93.html: "Withdrew: Kolheti Hobi, Amirani Ochamchira, and Mziuri Gali")
- Amirani Ochamchire não está na temporada seguinte, mas não caiu: desistiu antes de 1992/93, pela guerra da Abecásia (Wikipédia, 1991/92: "Apparently withdrew due to War in Abkhazia"; RSSSF, geor93.html: "Withdrew: Kolheti Hobi, Amirani Ochamchira, and Mziuri Gali")
- rebaixados (Mertskhali, Sulori Vani) diferentes da marca da Wikipédia (Amirani Ochamchire, Kolkheti Khobi, Mertskhali, Mziuri Gali, Sulori Vani)

### 1992/93

- o Kolkheti Khobi, o Amirani Ochamchire e o Mziuri Gali desistiram antes do começo, pela guerra da Abecásia, e não estão nas tabelas (RSSSF, geor93.html: "Withdrew: Kolheti Hobi, Amirani Ochamchira, and Mziuri Gali"); a liga teve 17 clubes
- Dinamo Batumi x Mretebi Tbilisi: fica 3-0 (W.O.) pela matriz da RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-3
- matriz da RSSSF como 3ª fonte: 272 jogos, 147 iguais aos da Wikipédia, 1 placares trocados, 0 jogos que só ela tem
- 124 jogos da matriz da RSSSF com o mando invertido em relação à da Wikipédia (o mesmo placar no campo do outro clube): a matriz da Wikipédia ru decide (mando_ru)
- 5 W.O. pela nota da matriz da Wikipédia ("Match awarded"): marca "awd", com o placar da matriz, que as tabelas contam
- mando pela matriz da RSSSF e pela da Wikipédia ru (2 fontes contra 1, GEO1-003): 62 pares (124 jogos) com os dois jogos no campo do outro clube nas duas, contra a matriz da Wikipédia en: fica o mando delas; 73 pares em que as três concordam; en/outro 1 (RSSSF/ru: "outro" = sem os dois jogos do par ou com outro placar; fica a en)
- tabela da Wikipédia x jogos — Torpedo Kutaisi tabela [32, 16, 4, 12, 66, 53, 52] jogos [32, 16, 4, 12, 70, 54, 52]
- tabela da Wikipédia x jogos — Dinamo Batumi tabela [32, 11, 6, 15, 56, 56, 39] jogos [32, 11, 6, 15, 53, 56, 39]
- tabela da Wikipédia x jogos — Guria Lanchkhuti tabela [32, 12, 2, 18, 37, 57, 38] jogos [32, 12, 2, 18, 38, 58, 38]
- tabela da Wikipédia x jogos — Dinamo Zugdidi tabela [32, 11, 3, 18, 52, 64, 36] jogos [32, 11, 3, 18, 52, 68, 36]
- tabela da Wikipédia x jogos — Iveria Khashuri tabela [32, 10, 4, 18, 38, 63, 34] jogos [32, 10, 4, 18, 38, 62, 34]
- tabela da Wikipédia x jogos — Mretebi Tbilisi tabela [32, 10, 3, 19, 38, 64, 33] jogos [32, 10, 3, 19, 38, 61, 33]
- tabela da RSSSF x jogos — Torpedo Kutaisi tabela [32, 16, 4, 12, 66, 53, 52] jogos [32, 16, 4, 12, 70, 54, 52]
- tabela da RSSSF x jogos — Dinamo Batumi tabela [32, 11, 6, 15, 56, 56, 39] jogos [32, 11, 6, 15, 53, 56, 39]
- tabela da RSSSF x jogos — Guria Lanchkhuti tabela [32, 12, 2, 18, 37, 57, 38] jogos [32, 12, 2, 18, 38, 58, 38]
- tabela da RSSSF x jogos — Dinamo Zugdidi tabela [32, 11, 3, 18, 52, 64, 36] jogos [32, 11, 3, 18, 52, 68, 36]
- tabela da RSSSF x jogos — Iveria Khashuri tabela [32, 10, 4, 18, 38, 63, 34] jogos [32, 10, 4, 18, 38, 62, 34]
- tabela da RSSSF x jogos — Mretebi Tbilisi tabela [32, 10, 3, 19, 38, 64, 33] jogos [32, 10, 3, 19, 38, 61, 33]
- os jogos da matriz não fecham com as tabelas publicadas em 6 clubes: a classificação final fica com os números publicados (observação na linha)
- Tskhumi Sokhumi não está na temporada seguinte, mas não caiu: desistiu, pela situação da Abecásia (Wikipédia, 1992/93: "Apparently withdrew due to Abkhazia status", com a marca "Withdrew from the league"; RSSSF, geor94.html: "(Tskhumi Sukhumi, Mziuri Gali, and Amirani Ochamchira withdrew.)")
- rebaixados (—) diferentes da marca da Wikipédia (Tskhumi Sokhumi)

### 1993/94

- o Tskhumi Sokhumi, o Mziuri Gali e o Amirani Ochamchire, da Abecásia, desistiram e não estão nas tabelas do grupo Oeste (RSSSF, geor94.html: "(Tskhumi Sukhumi, Mziuri Gali, and Amirani Ochamchira withdrew.)"); o grupo teve 8 clubes
- matriz da RSSSF como 3ª fonte: 328 jogos, 281 iguais aos da Wikipédia, 0 placares trocados, 0 jogos que só ela tem; 11 W.O. (jogo não disputado, "*" na matriz da RSSSF)
- 46 jogos da matriz da RSSSF com o mando invertido em relação à da Wikipédia (o mesmo placar no campo do outro clube): a matriz da Wikipédia ru decide (mando_ru)
- 3 W.O. pela nota da matriz da Wikipédia ("Match awarded"): marca "awd", com o placar da matriz, que as tabelas contam
- mando pela matriz da RSSSF e pela da Wikipédia ru (2 fontes contra 1, GEO1-003): 13 pares (26 jogos) com os dois jogos no campo do outro clube nas duas, contra a matriz da Wikipédia en: fica o mando delas; 94 pares em que as três concordam; outro/en 1, outro/outro 10 (RSSSF/ru: "outro" = sem os dois jogos do par ou com outro placar; fica a en)
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos (D-74)

### 1994/95

- matriz da RSSSF como 3ª fonte: 238 jogos, 238 iguais aos da Wikipédia, 0 placares trocados, 0 jogos que só ela tem; 11 W.O. (jogo não disputado, "*" na matriz da RSSSF)
- 2 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 2 com derrota para os dois (Kolkheti-1913 Poti x Samgurali Tskaltubo; Torpedo Kutaisi x Sapovnela Terjola)
- tabela da Wikipédia x jogos — Iveria Khashuri tabela [30, 9, 4, 17, 31, 58, 31] jogos [30, 9, 4, 17, 42, 58, 31] (a tabela da RSSSF fecha com os jogos)

### 1995/96

- placar diferente na RSSSF — Iveria Khashuri x Guria Lanchkhuti (rodada 23): matriz 2-1, RSSSF 2-2 (fica a matriz, que fecha melhor com as tabelas)
- Shevardeni-1906 Tbilisi x Samtredia (rodada 11): fica 1-4 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 4-1
- Metalurgi Rustavi x Margveti Zestaponi (rodada 30): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-0
- RSSSF rodada a rodada: 237 de 240 jogos da matriz com a rodada (237 com a data); 3 jogos da RSSSF sem par na matriz (ex.: Egrisi 0-3 D Tbilisi, rodada 1)
- matriz da RSSSF como 3ª fonte: 240 jogos, 238 iguais aos da Wikipédia, 0 placares trocados, 0 jogos que só ela tem; 2 W.O. (jogo não disputado, "*" na matriz da RSSSF)
- Shevardeni-1906 Tbilisi não está na temporada seguinte, mas não caiu: fundiu-se com o Universiteti Tbilisi e jogou a temporada seguinte como TSU Tbilisi (Wikipédia, 1995/96: "Shevardeni were merged with Universiteti Tbilisi and from the following season played as TSU Tbilisi"), que a Wikipédia não liga ao mesmo artigo; o TSU Tbilisi é outro clube (D-240, Guilherme, 26/12/2026)

### 1996/97

- Sioni Bolnisi x Iveria Khashuri (rodada 3): fica 3-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 3-1
- Sioni Bolnisi x Samgurali Tskaltubo (rodada 17): fica 1-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- RSSSF rodada a rodada: 238 de 240 jogos da matriz com a rodada (80 com a data); 2 jogos da RSSSF sem par na matriz (ex.: Dinamo Tb 3-1 TSU, rodada 27)
- 1 W.O. pela nota da matriz da Wikipédia ("Match awarded"): marca "awd", com o placar da matriz, que as tabelas contam

### 1997/98

- WIT Georgia x Dinamo Zugdidi (rodada 4): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 1-1
- WIT Georgia x Kolkheti-1913 Poti (rodada 6): fica 2-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 2-3
- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (0 com a data)

### 1998/99

- RSSSF rodada a rodada: 240 de 240 jogos da matriz com a rodada (69 com a data)

### 1999/00

- RSSSF rodada a rodada: 223 de 224 jogos da matriz com a rodada (105 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Dinamo Bt 0-0 Dinamo Tb, rodada 10)
- tabela (grupo A) da RSSSF x jogos — Norchi Dinamoeli tabela [14, 3, 3, 8, 21, 31, 13] jogos [14, 3, 4, 7, 21, 31, 13] (a tabela da Wikipédia fecha com os jogos)
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos (D-74); o bônus da metade dos pontos da 1ª fase fica em ajuste_pontos

### 2000/01

- Tbilisi x Torpedo Kutaisi (rodada 8): fica 0-1 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-0
- Tbilisi x Dinamo Tbilisi (rodada 2): fica 0-0 pela RSSSF (com os outros 1 placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá 1-0
- Tbilisi x Locomotive Tbilisi (rodada 6): fica 1-0 pela RSSSF (com os outros 1 placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá 0-1
- RSSSF rodada a rodada: 190 de 192 jogos da matriz com a rodada (187 com a data); 4 jogos da RSSSF sem par na matriz (ex.: Merani 91 0-3 Kolkheti, rodada 5)
- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 1 com derrota para os dois (Tbilisi x Kolkheti-1913 Poti)
- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 1 com derrota para os dois (Metalurgi Rustavi x Sioni Bolnisi)
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos (D-74); o bônus da metade dos pontos da 1ª fase fica em ajuste_pontos
- Tbilisi: -3 pontos, descontados do bônus da 1ª fase no grupo final (Wikipédia: "Merani were docked 3 points due to match fixing accusations for the match against Kolkheti"; o bônus é 13, a metade de 32 menos 3)
- Sioni Bolnisi: -3 pontos, descontados do bônus da 1ª fase no grupo final (Wikipédia: "Sioni were docked 3 points due to match fixing accusations for the match against Gorda"; o bônus é 10, a metade de 26 menos 3)

### 2001/02

- RSSSF rodada a rodada: 192 de 192 jogos da matriz com a rodada (192 com a data)
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos (D-74); o bônus da metade dos pontos da 1ª fase fica em ajuste_pontos

### 2002/03

- Dinamo Tbilisi x Torpedo Kutaisi (rodada 19): fica 0-0 pela RSSSF, que fecha com as tabelas; a matriz da Wikipédia dá 0-1
- RSSSF rodada a rodada: 190 de 192 jogos da matriz com a rodada (190 com a data); 3 jogos da RSSSF sem par na matriz (ex.: Merani 91 0-3 Gorda, rodada 1)
- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 1 com derrota para os dois (Tbilisi x Metalurgi Rustavi)
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos (D-74); o bônus da metade dos pontos da 1ª fase fica em ajuste_pontos

### 2003/04

- desempate pelo título: Sioni Bolnisi 0-2 WIT Georgia (2004-05-30; Wikipédia, ficha), na fase "Desempate"
- Tbilisi x WIT Georgia (rodada 2): fica 1-0 pela RSSSF (com os outros 7 placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá 0-1
- Locomotive Tbilisi x Sioni Bolnisi (rodada 3): fica 0-1 pela RSSSF (com os outros 7 placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá 0-0
- Dila Gori x Sioni Bolnisi (rodada 4): fica 0-4 pela RSSSF (com os outros 7 placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá 1-2
- Locomotive Tbilisi x Dinamo Tbilisi (rodada 6): fica 0-0 pela RSSSF (com os outros 7 placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá 0-1
- Tbilisi x Dinamo Tbilisi (rodada 8): fica 0-2 pela RSSSF (com os outros 7 placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá 1-0
- Dila Gori x WIT Georgia (rodada 8): fica 0-1 pela RSSSF (com os outros 7 placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá 0-4
- Dila Gori x Dinamo Tbilisi (rodada 10): fica 1-2 pela RSSSF (com os outros 7 placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá 0-1
- Tbilisi x Sioni Bolnisi (rodada 10): fica 0-1 pela RSSSF (com os outros 7 placares dela na fase, as tabelas fecham); a matriz da Wikipédia dá 0-2
- RSSSF rodada a rodada: 192 de 192 jogos da matriz com a rodada (192 com a data)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (saldo) difere em 2 posições (ex.: ['WIT Georgia', 'Sioni Bolnisi'])
- a classificação final traz os números das tabelas publicadas (grupo do título, grupo de rebaixamento), não a soma dos jogos (D-74); o bônus da metade dos pontos da 1ª fase fica em ajuste_pontos

### 2004/05

- o FK Kobuleti e o FC Rustavi foram excluídos pouco antes do começo e não estão nas tabelas (RSSSF, geor05.html: "FK Kobuleti and FC Rustavi excluded shortly before start of season")
- RSSSF rodada a rodada: 179 de 180 jogos da matriz com a rodada (179 com a data); 1 jogos da RSSSF sem par na matriz (ex.: Torpedo 0-3 FC Tbilisi, rodada 36)
- 1 W.O. sem placar na matriz da Wikipédia ("–", com a nota de resultado dado fora de campo): 0 com o vencedor pelas tabelas, 1 com derrota para os dois (Torpedo Kutaisi x Tbilisi)

### 2005/06

- 238 jogos do ogol com a hora (de Brasília) depois da meia-noite na hora local, no dia seguinte (a hora que o ogol dá ao jogo sem horário): ficam sem hora, com a data do ogol, que pode estar um dia antes
- Kakheti Telavi x Sioni Bolnisi: placar corrigido para 1-2 (o ogol e a matriz da Wikipédia dão Kakheti 0-2 Sioni (21ª rodada); a RSSSF (geor06.html, 21ª rodada: "Kakheti 1-2 Sioni", com os autores dos gols) dá 1-2, que fecha com as tabelas da Wikipédia e da RSSSF (o Kakheti com 33 gols e o Sioni com 17 sofridos))
- Dinamo Sokhumi x Locomotive Tbilisi (2005-09-25): fica Locomotive Tbilisi 1-0 Dinamo Sokhumi (mando da matriz da Wikipédia); o ogol dá Dinamo Sokhumi 0-1 Locomotive Tbilisi
- Zestaponi x Tbilisi (2006-02-22): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-2
- Ameri Tbilisi x Torpedo Kutaisi (2006-02-22): fica 5-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-5, que fecha pior com as tabelas
- Tskhinvali x Dinamo Sokhumi (2006-02-23): fica 4-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-4, que fecha pior com as tabelas
- Tbilisi x Spartaki Tbilisi (2006-03-29): fica 1-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- autores dos gols pela RSSSF (rodada a rodada) em 183 jogos
- placar diferente na matriz da Wikipédia — Kakheti Telavi x Sioni Bolnisi: ogol 1-2; Wikipédia 0-2
- placar diferente na matriz da Wikipédia — Sioni Bolnisi x Tbilisi: ogol 1-0; Wikipédia 4-0
- placar diferente na matriz da Wikipédia — Sioni Bolnisi x Spartaki Tbilisi: ogol 4-0; Wikipédia 1-0
- RSSSF — Kolkheti-1913 Poti x Dila Gori: ogol 2-1, RSSSF 2-0
- Kolkheti-1913 Poti não está na temporada seguinte, mas não caiu: desistiu antes de 2006/07, sem o apoio do governo regional, que as novas regras da liga proibiam (RSSSF, geor07.html: "Kolkheti 1913 Poti and FC Tskhinvali withdrew after they did not longer obtain support from their regional government"; Wikipédia: "Kolkheti-1913 Poti were originally staying up, but were relegated due to financial irregularities")
- Tbilisi não está na temporada seguinte, mas não caiu: o FC Tbilisi fundiu-se com o Olimpi e foi para Rustavi como Olimpi Rustavi (RSSSF, geor07.html: "FC Tbilisi were renamed Olimpi (officially, they merged with Olimpi Tbilisi ...) and moved to Rustavi"; Wikipédia: "After the season, FC Tbilisi were merged with FC Rustavi and in the following season they were competed as Olimpi Rustavi"), que a Wikipédia liga ao Metalurgi Rustavi
- Tskhinvali não está na temporada seguinte, mas não caiu: desistiu antes de 2006/07, sem o apoio do governo regional (RSSSF, geor07.html: "Kolkheti 1913 Poti and FC Tskhinvali withdrew after they did not longer obtain support from their regional government"; Wikipédia: "Tskhinvali were relegated due to financial reasons despite winning the relegation playoffs")
- rebaixados (Dinamo Sokhumi, Spartaki Tbilisi) diferentes da marca da Wikipédia (Dinamo Sokhumi, Kolkheti-1913 Poti, Spartaki Tbilisi, Tskhinvali)

### 2006/07

- o Kolkheti 1913 Poti e o FC Tskhinvali desistiram antes do começo (RSSSF, geor07.html: "withdrew after they did not longer obtain support from their regional government"); a liga teve 14 clubes
- Dila Gori (13º) tem a marca de rebaixado na Wikipédia, mas jogou 2007/08 no lugar do Torpedo Kutaisi e do Chikhura, rebaixados por não juntar o capital de participação (RSSSF, geor08.html: "their places were taken by Dila Gori (relegated 2006/07) and Spartaki Tskhinvali"): pela regra, não caiu
- Merani Tbilisi x Dinamo Tbilisi (2006-10-21): fica 1-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-2, que fecha pior com as tabelas
- Sioni Bolnisi x Dinamo Batumi (2007-03-17): fica 1-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-1, que fecha pior com as tabelas
- Dinamo Tbilisi x WIT Georgia (2007-05-12): fica 1-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-0, que fecha pior com as tabelas
- RSSSF — Ameri Tbilisi x Merani Tbilisi: ogol 6-0, RSSSF 4-0
- RSSSF — Merani Tbilisi x Ameri Tbilisi: ogol 0-4, RSSSF 0-6
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 2 posições (ex.: ['Ameri Tbilisi', 'Zestaponi'])
- Torpedo Kutaisi não está na temporada seguinte, mas não caiu: rebaixado à 2ª divisão por não juntar o capital de participação (RSSSF, geor08.html: "Torpedo Kutaisi and Chikhura Sachkhere demoted to second level for failure to raise participation capital")
- Chikhura Sachkhere não está na temporada seguinte, mas não caiu: rebaixado à 2ª divisão por não juntar o capital de participação (RSSSF, geor08.html: "Torpedo Kutaisi and Chikhura Sachkhere demoted to second level for failure to raise participation capital")
- rebaixados (Kakheti Telavi) diferentes da marca da Wikipédia (Chikhura Sachkhere, Dila Gori, Kakheti Telavi, Torpedo Kutaisi)

### 2007/08

- Ameri Tbilisi x WIT Georgia (2007-12-05): fica 0-3 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas
- Dila Gori x Locomotive Tbilisi (2008-03-29): fica 1-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 1-0, que fecha pior com as tabelas
- Ameri Tbilisi x WIT Georgia (2007-12-05): resultado dado fora de campo: 0-3 (RSSSF, rodada 11: "awarded 0-3; abandoned at 0-1 in 55'"); em campo 0-1
- Tskhinvali x Dila Gori (2008-05-11): resultado dado fora de campo: 3-0 (RSSSF, rodada 25: "awarded 3-0")

### 2008/09

- o Ameri Tbilisi desistiu antes do começo, por razões financeiras, e fica fora (a linha zerada da tabela da Wikipédia: "Ameri Tbilisi voluntarily withdrew their participation before the start of the season due to financial reasons"; RSSSF, geor09.html: "Ameri Tbilisi withdrew for financial reasons")
- Dinamo Zugdidi (o Mglebi Zugdidi, 7º) tem a marca de rebaixado na Wikipédia ("Mglebi withdrew from the league. The club was merged with FC Baia Zugdidi"), mas o Baia Zugdidi, que a Wikipédia liga ao mesmo artigo (FC Zugdidi, o Dinamo Zugdidi), jogou 2009/10 (RSSSF, geor09.html: "Mglebi (Zugdidi) and Meskheti (Akhaltsikhe) withdrew or were excluded for 2009/10 and were replaced by Samtredia and Baia (Zugdidi)"): pela regra, não caiu
- Metalurgi Rustavi x Sioni Bolnisi: placar corrigido para 0-1 (o ogol dá Olimpi 0-0 Sioni (33ª rodada); a RSSSF (geor09.html, 33ª rodada: "Olimpi 0-1 Sioni") e a matriz da Wikipédia (3º turno) dão 0-1, que fecha com as tabelas)
- Metalurgi Rustavi x Gagra (2009-02-14): fica 3-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-1, que fecha pior com as tabelas
- Locomotive Tbilisi x Tskhinvali (2009-02-14): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-0, que fecha pior com as tabelas
- Meskheti Akhaltsikhe não está na temporada seguinte, mas não caiu: desistiu depois da temporada, por razões financeiras (Wikipédia: "Meskheti withdrew from the league after the season concluded due to financial reasons"; RSSSF, geor09.html: "apparently Meskheti Akhaltsikhe were disqualified or withdrew")
- rebaixados (Borjomi) diferentes da marca da Wikipédia (Borjomi, Dinamo Zugdidi, Meskheti Akhaltsikhe)

### 2009/10

- Zestaponi 1-1 Metalurgi Rustavi (2010-03-20): derrota para os dois (Zestaponi x Olimpi, interrompido em 1-1 e dado como 0-3 para os dois (RSSSF, geor2010.html, 26ª rodada: "awarded 0-3 against both; abandoned at 1-1" e "2 more losses than wins and overall goal difference of -6 due to award of one match as 0-3 loss against both clubs"))
- Gagra x Zestaponi: placar corrigido para 0-0 (o ogol dá Gagra 0-1 Zestaponi (30ª rodada); a RSSSF (geor2010.html, 30ª rodada: "Gagra 0-0 Zestaponi") e a matriz da Wikipédia (2ª metade) dão 0-0, que fecha com as tabelas)
- Metalurgi Rustavi x Dinamo Zugdidi (2009-08-01): fica Dinamo Zugdidi 1-2 Metalurgi Rustavi (mando da matriz da Wikipédia); o ogol dá Metalurgi Rustavi 2-1 Dinamo Zugdidi
- Dinamo Zugdidi x Metalurgi Rustavi (2009-10-04): fica Metalurgi Rustavi 2-0 Dinamo Zugdidi (mando da matriz da Wikipédia); o ogol dá Dinamo Zugdidi 0-2 Metalurgi Rustavi
- Dinamo Zugdidi x Dinamo Tbilisi (2009-09-19): fica 0-6 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-5, que fecha pior com as tabelas
- Samtredia x Tskhinvali (2009-11-22): fica 2-1 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-0, que fecha pior com as tabelas
- RSSSF — Zestaponi x Metalurgi Rustavi: ogol 2-2, RSSSF 0-3

### 2010/11

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol

### 2011/12

- Merani Martvili: o ogol dá o Merani Martvili com o código e o nome do Merani Tbilisi (1909, "Merani Tbilisi"); a Wikipédia e a RSSSF têm o Merani Martvili na temporada, e o Merani Tbilisi foi dissolvido em 2009
- Torpedo Kutaisi 0-1 Kolkheti-1913 Poti (2012-03-21): fica Kolkheti-1913 Poti 1-0 Torpedo Kutaisi (o ogol põe os dois jogos do par no grupo do título no campo do Torpedo; a matriz da Wikipédia e a da RSSSF (geor2012.html, "Championship Playoff", "Cross-Table") dão Kolkheti 1-0 Torpedo, e com ele a tabela da RSSSF fecha)
- jogos da página da RSSSF fora da conferência: só 4 de 21 batem com o ogol (a página mistura outras competições ou a leitura falhou)
- Merani Martvili x Dila Gori (2011-09-17): fica 2-2 pela matriz da Wikipédia; o ogol dá 2-1, que fecha pior com as tabelas
- tabela da Wikipédia x jogos — Torpedo Kutaisi tabela [28, 14, 6, 8, 33, 25, 48] jogos [28, 14, 6, 8, 34, 25, 48] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Kolkheti-1913 Poti tabela [28, 7, 8, 13, 25, 39, 29] jogos [28, 8, 8, 12, 25, 39, 32] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — Dinamo Zugdidi tabela [28, 5, 7, 16, 25, 48, 22] jogos [28, 5, 7, 16, 25, 49, 22] (a tabela da RSSSF fecha com os jogos)
- Torpedo Kutaisi: a classificação final traz os números da tabela da RSSSF (grupo do título), que fecha com os jogos; a da Wikipédia não fecha
- Kolkheti-1913 Poti: a classificação final traz os números da tabela da RSSSF (grupo do título), que fecha com os jogos; a da Wikipédia não fecha
- Dinamo Zugdidi: a classificação final traz os números da tabela da RSSSF (grupo do título), que fecha com os jogos; a da Wikipédia não fecha
- a classificação final traz os números das tabelas publicadas (grupo do título), não a soma dos jogos (D-74)

### 2012/13

- Merani Martvili: o ogol dá o Merani Martvili com o código e o nome do Merani Tbilisi (1909, "Merani Tbilisi"); a Wikipédia e a RSSSF têm o Merani Martvili na temporada, e o Merani Tbilisi foi dissolvido em 2009
- Dinamo Batumi 2-2 Sioni Bolnisi (2012-08-10): fica Sioni Bolnisi 2-2 Dinamo Batumi (a RSSSF (geor2013.html, 1ª rodada, 10/08/2012: "Sioni 2-2 Dinamo Bt") e a matriz da Wikipédia dão o Sioni como mandante; o ogol dá Dinamo Batumi 2-2 Sioni)

### 2013/14

- Merani Martvili: o ogol dá o Merani Martvili com o código e o nome do Merani Tbilisi (1909, "Merani Tbilisi"); a Wikipédia e a RSSSF têm o Merani Martvili na temporada, e o Merani Tbilisi foi dissolvido em 2009
- Zestaponi x Dila Gori: data corrigida para 2013-09-13 (o ogol dá 21/09/2013, o dia da 6ª rodada, em que o Zestaponi e o Dila também jogaram; a RSSSF (geor2014.html: "Round 5 [Sep 13]", "Zestaponi 2-0 Dila") dá a 5ª rodada, 13/09)
- WIT Georgia 4-1 Torpedo Kutaisi (2013-09-30): fica Torpedo Kutaisi 4-1 WIT Georgia (a RSSSF (geor2014.html, 7ª rodada, 30/09/2013: "Torpedo 4-1 WIT Georgia") e a matriz da Wikipédia dão o Torpedo como mandante; o ogol dá WIT Georgia 4-1 Torpedo)
- Merani Martvili x Sioni Bolnisi (2013-09-21): fica 2-0 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 3-1, que fecha pior com as tabelas
- Torpedo Kutaisi x Dinamo Tbilisi (2014-03-09): resultado dado fora de campo: 0-3 (RSSSF, rodada 21: "awarded 0-3")
- placar diferente na matriz da Wikipédia — Dinamo Tbilisi x Merani Martvili: ogol 4-2; Wikipédia 4-1

### 2014/15

- Zestaponi x Dila Gori (2015-04-19): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Merani Martvili x Zestaponi (2015-04-25): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Zestaponi x WIT Georgia (2015-05-02): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Tskhinvali x Zestaponi (2015-05-09): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Zestaponi x Torpedo Kutaisi (2015-05-13): DA no ogol; fica 0-3 pela matriz da Wikipédia
- Dinamo Batumi x Zestaponi (2015-05-17): DA no ogol; fica 3-0 pela matriz da Wikipédia
- Zestaponi x Dinamo Zugdidi (2015-05-22): DA no ogol; fica 0-3 pela matriz da Wikipédia
- 7 W.O. ("DA" no ogol) sem data: não houve jogo, e a data do ogol (a marcada) fica na observação
- Shukura Kobuleti x Dila Gori (2014-10-11): resultado dado fora de campo: 3-0 (RSSSF, rodada 10: "awarded 3-0")
- tabela da Wikipédia x jogos — Dila Gori tabela [30, 19, 7, 4, 50, 23, 64] jogos [30, 19, 7, 4, 50, 21, 64] (a tabela da RSSSF fecha com os jogos)
- tabela da Wikipédia x jogos — WIT Georgia tabela [30, 7, 5, 18, 29, 40, 26] jogos [30, 7, 5, 18, 27, 40, 26] (a tabela da RSSSF fecha com os jogos)
- nenhum critério calculado reproduz a ordem oficial; o mais próximo (confronto) difere em 3 posições (ex.: ['Metalurgi Rustavi', 'WIT Georgia'])
- Zestaponi não está na temporada seguinte, mas não caiu: desistiu no meio da temporada, com os jogos restantes dados por 0-3 contra ele (RSSSF, geor2015.html: "Zestaponi withdrew and had all remaining matches awarded 0-3 losses against them"; Wikipédia: "Zestaponi were officially withdrawn from the league on 20 April 2015")
- rebaixados (Metalurgi Rustavi, WIT Georgia) diferentes da marca da Wikipédia (Metalurgi Rustavi, WIT Georgia, Zestaponi)

### 2015/16

- Sapovnela Terjola x Dila Gori (2015-11-07): fica 1-5 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 2-1, que fecha pior com as tabelas
- Sioni Bolnisi x Torpedo Kutaisi (2015-11-08): fica 6-2 pela matriz da Wikipédia (igual à RSSSF); o ogol dá 0-1, que fecha pior com as tabelas

### 2016

- semifinal do playoff de 3º lugar: Torpedo Kutaisi 2-1 Dinamo Batumi (2016-11-30; Wikipédia, ficha), na fase "Semifinal do 3º lugar"
- semifinal do playoff de 3º lugar: Dinamo Batumi 1-0 Torpedo Kutaisi (2016-12-04; Wikipédia, ficha), na fase "Semifinal do 3º lugar"
- semifinal do playoff de 3º lugar: Iberia 1999 0-0 Dinamo Tbilisi (2016-11-30; Wikipédia, ficha), na fase "Semifinal do 3º lugar"
- semifinal do playoff de 3º lugar: Dinamo Tbilisi 1-0 Iberia 1999 (2016-12-04; Wikipédia, ficha), na fase "Semifinal do 3º lugar"
- final do playoff de 3º lugar: Dinamo Batumi 1-0 Dinamo Tbilisi (2016-12-10; Wikipédia, ficha), na fase "Disputa do 3º lugar"
- barragem de rebaixamento entre clubes da 1ª divisão: Guria Lanchkhuti 0-2 Dila Gori (2016-12-01; Wikipédia, ficha), na fase "Desempate do rebaixamento"
- barragem de rebaixamento entre clubes da 1ª divisão: Dila Gori 0-0 Guria Lanchkhuti (2016-12-06; Wikipédia, ficha), na fase "Desempate do rebaixamento"
- barragem de rebaixamento entre clubes da 1ª divisão: Sioni Bolnisi 4-3 Shukura Kobuleti (2016-12-01; Wikipédia, ficha), na fase "Desempate do rebaixamento"
- barragem de rebaixamento entre clubes da 1ª divisão: Shukura Kobuleti 2-0 Sioni Bolnisi (2016-12-06; Wikipédia, ficha), na fase "Desempate do rebaixamento"
- final do título: Samtredia 2-0 Chikhura Sachkhere (2016-12-03; Wikipédia, ficha), na fase "Final"
- final do título: Chikhura Sachkhere 2-2 Samtredia (2016-12-11; Wikipédia, ficha), na fase "Final"
- RSSSF rodada a rodada: 84 de 84 jogos da matriz com a rodada (84 com a data)
- os números da classificação somam os jogos da fase de grupos, da final do título e do playoff de 3º lugar (D-02); as barragens de rebaixamento ficam fora (plano 2.2)

### 2017

- Locomotive Tbilisi x Torpedo Kutaisi (2017-08-11): SUSP no ogol; fica 2-0 pela matriz da Wikipédia
- Kolkheti-1913 Poti x Shukura Kobuleti (2017-10-23): DA no ogol; fica 0-3 pela matriz da Wikipédia
- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- 1 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (GEO1-001): Samtredia x Dila Gori: 2017-11-26 -> 2017-11-25
- placar diferente na matriz da Wikipédia — Samtredia x Chikhura Sachkhere: ogol 0-1, 3-0; Wikipédia 0-1

### 2018

- Rustavi: o ogol dá o FC Rustavi com o código e o nome do Metalurgi Rustavi (9454, "FC Metalurgi Rustavi"); a Wikipédia liga o "Rustavi" da temporada ao artigo FC Rustavi, que não tem ligação legal com o Metalurgi ("Rustavi have no legal connections with any of the football clubs previously existing in the city")
- 8 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (GEO1-001): Rustavi x Torpedo Kutaisi: 2018-03-11 -> 2018-03-10; Kolkheti-1913 Poti x Locomotive Tbilisi: 2018-04-22 -> 2018-04-20; Samtredia x Rustavi: 2018-04-29 -> 2018-04-26; Locomotive Tbilisi x Dila Gori: 2018-04-29 -> 2018-04-26; Iberia 1999 x Kolkheti-1913 Poti: 2018-05-13 -> 2018-05-11; Iberia 1999 x Rustavi: 2018-05-27 -> 2018-05-24; Sioni Bolnisi x Dila Gori: 2018-05-27 -> 2018-05-25; Torpedo Kutaisi x Dinamo Tbilisi: 2018-05-27 -> 2018-05-25

### 2019

- Rustavi: o ogol dá o FC Rustavi com o código e o nome do Metalurgi Rustavi (9454, "FC Metalurgi Rustavi"); a Wikipédia liga o "Rustavi" da temporada ao artigo FC Rustavi, que não tem ligação legal com o Metalurgi ("Rustavi have no legal connections with any of the football clubs previously existing in the city")
- 1 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (GEO1-001): Dinamo Tbilisi x Dila Gori: 2019-08-31 -> 2019-08-29

### 2020

- sem ocorrências

### 2021

- sem ocorrências

### 2022

- Torpedo Kutaisi x Dinamo Tbilisi (2022-04-29): SUSP no ogol; fica 0-3 pela matriz da Wikipédia
- autores dos gols pela RSSSF (rodada a rodada) em 135 jogos
- placar diferente na matriz da Wikipédia — Dinamo Batumi x Torpedo Kutaisi: ogol 2-2, 4-0; Wikipédia 4-0, 5-2

### 2023

- Telavi x Dinamo Batumi (2023-09-16): SUSP no ogol; fica 2-1 pela matriz da Wikipédia
- autores dos gols pela RSSSF (rodada a rodada) em 152 jogos

### 2024

- as trocas pela matriz da Wikipédia (mando e placar) não melhoram a conferência com a tabela dela: ficam os placares do ogol
- autores dos gols pela RSSSF (rodada a rodada) em 85 jogos

### 2025

- Dinamo Tbilisi x Gagra: a matriz da Wikipédia põe no campo do outro clube o 1-1 da 15ª rodada (Gagra mandante) e o 2-4 da 33ª (Dinamo mandante); fica o mando do ogol, que é o da RSSSF (geor2025.html, com as datas e os autores dos gols), e as tabelas fecham
- Gagra x Dinamo Tbilisi: data corrigida para 2025-09-13 (o ogol repete na 24ª rodada (16/05/2025) o Gagra 1-1 Dinamo Tbilisi da 15ª; a RSSSF (geor2025.html, 24ª rodada, 13/09/2025: "Dinamo Tb 0-1 Gagra GU", com o autor do gol) dá Dinamo Tbilisi 0-1 Gagra, e com ele as tabelas da Wikipédia e da RSSSF fecham)
- Gagra 1-1 Dinamo Tbilisi (2025-09-13): fica Dinamo Tbilisi 0-1 Gagra (o ogol repete na 24ª rodada (16/05/2025) o Gagra 1-1 Dinamo Tbilisi da 15ª; a RSSSF (geor2025.html, 24ª rodada, 13/09/2025: "Dinamo Tb 0-1 Gagra GU", com o autor do gol) dá Dinamo Tbilisi 0-1 Gagra, e com ele as tabelas da Wikipédia e da RSSSF fecham)
- autores dos gols pela RSSSF (rodada a rodada) em 123 jogos
- 3 datas do transfermarkt e da RSSSF (de acordo) no lugar das do ogol, que dá a data da rodada (GEO1-001): Gagra x Torpedo Kutaisi: 2025-04-24 -> 2025-03-01; Torpedo Kutaisi x Gagra: 2025-04-25 -> 2025-04-24; Dinamo Batumi x Dinamo Tbilisi: 2025-08-02 -> 2025-08-04
- placar diferente na matriz da Wikipédia — Dinamo Tbilisi x Gagra: ogol 0-1, 2-4; Wikipédia 1-1, 0-1
- placar diferente na matriz da Wikipédia — Gagra x Dinamo Tbilisi: ogol 0-4, 1-1; Wikipédia 0-4, 4-2

### 2026

- Rustavi: o ogol dá o FC Rustavi com o código e o nome do Metalurgi Rustavi (9454, "FC Metalurgi Rustavi"); a Wikipédia liga o "Rustavi" da temporada ao artigo FC Rustavi, que não tem ligação legal com o Metalurgi ("Rustavi have no legal connections with any of the football clubs previously existing in the city")
- autores dos gols pela RSSSF (rodada a rodada) em 119 jogos

## Identidade dos clubes

- Cadastro em `coleta/comum-europa/clubes_geo.py` (identidade 1, Guilherme, 23/12/2026): um clube por artigo da Wikipédia (em inglês), seguindo os redirecionamentos de 23/12/2026: o Iberia Tbilisi (1990, 1991) e o Iberia-Dinamo (1991/92) com o Dinamo Tbilisi; o FC Kutaisi com o Torpedo Kutaisi; o FC Batumi com o Dinamo Batumi; o Gorda, o Metalurgi e o Olimpi Rustavi num artigo só (FC Metalurgi Rustavi), e o FC Rustavi (2018, 2019 e 2026) à parte, sem ligação legal com eles; o Saburtalo com o Iberia 1999; o Odishi, o Dinamo Odishi, o Mglebi, o Baia e o FC Zugdidi com o Dinamo Zugdidi; o Sanavardo, o Lokomotivi e o Iberia Samtredia com o FC Samtredia; o Liakhvi, o Spartaki e o FC Tskhinvali num artigo só; o Merani-91 / Merani-Olimpi (1996/97 a 2002/03) é o FC Tbilisi (troca de nome: D-241, Guilherme, 26/12/2026, pela RSSSF e pela Wikipédia ru), e o Merani Tbilisi de 2006/07 e 2007/08, o Merani Tbilisi (2015) e o Merani Martvili são outros clubes; o Margveti Zestaponi, o FC Zestaponi e o Metalurgi Zestafoni distintos; o FC Tbilisi de 1999/2000 (o Norchi Dinamoeli) e o de 2003/04 a 2005/06 (o FC Tbilisi) separados; o TSU Tbilisi (link vermelho) com a chave do nome, à parte do Shevardeni-1906 (D-240, Guilherme, 26/12/2026: a Wikipédia en fala em fusão com o Universiteti e a ru tem dois artigos).
- Nas fontes sem link (ogol, RSSSF), o código do ogol e os padrões do cadastro (`OGOL`, `PADROES`, com as grafias da RSSSF: "Kolheti Hobi", "Merzhali Osurgeti", "Samgulari", "Dinamo Tb", "Lokomotivi", "Georgia" para o WIT Georgia); os nomes curtos das rodadas da RSSSF entre os clubes da temporada (`nome_rs_curto`); os apelidos que só valem numa temporada (`RSSSF_APELIDOS_T`: o Shevardeni 1906 de 1996/97 é o TSU Tbilisi; o Metalurgi de 2001/02 e 2002/03 é o de Zestafoni).
- Os nomes de cada fonte, com as temporadas, estão em `nomes_fonte` do `clubes.csv`; os nomes de época (D-03), pelas tabelas da Wikipédia, também ("epoca:").

## O que não deu para coletar

- **Datas de 1990 a 1994/95 e de 1997/98:** o ogol não tem os jogos, a matriz da Wikipédia não tem datas e a RSSSF só tem as matrizes (até 1994/95) ou as rodadas sem datas (1997/98); de 1995/96 a 2004/05, a RSSSF dá a data de parte dos jogos (a da rodada ou a do jogo); a rodada com o intervalo ("[Aug 14-16]") fica sem data, com a nota (D-228).
- **Mando de 1990 a 1993/94:** a matriz da Wikipédia en (globalsportsarchive) e a da RSSSF divergem em centenas de jogos (o mesmo placar no campo do outro clube); a matriz da Wikipédia ru dá sempre o mesmo que a RSSSF, e fica o delas (GEO1-003); em 1991 (turno único) a ru não dá o mando, e fica o da en. Note: as duas podem ter a mesma origem; a 3ª opinião independente seria uma fonte de jornal.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores só em parte das temporadas (de 1999/2000 a 2005/06 e de 2022 a 2026, quando a conta fecha com o placar; de 2006/07 a 2021 quase nunca); sem cartões.
- **Matrizes que não fecham com as tabelas (1990 e 1992/93):** sem rodadas da RSSSF, e com a matriz da RSSSF de acordo com a da Wikipédia nos placares, a classificação final fica com os números publicados nos clubes em que a soma dos jogos não fecha (o Iveria Khashuri em 1990, por um gol; 6 clubes em 1992/93, nos gols; observação na linha).
