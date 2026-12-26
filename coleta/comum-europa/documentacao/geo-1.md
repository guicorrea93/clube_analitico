# Campeonato Georgiano (`geo-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/geo-1/pacote/` e do importador `coleta/geo-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/geo-1.md`.

## 1. O que temos

- **Edições:** 38, de 1990 a 2026.
- **Jogos:** 7835; **gols:** 21836; **gols com autor:** 4590 (21%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 55; **artilheiros:** 0 temporadas com artilheiro (0 linhas, com empates).
- **Classificação final:** 38 temporadas; **rodada a rodada:** 26 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1240 linhas, de 76 tabelas.
- **Observação da competição:** A liga da Geórgia, desde 1990 (Umaglesi Liga até 2016, Erovnuli Liga desde 2017): ano civil em 1990 e na primavera de transição de 1991, outono-primavera de 1991/92 a 2015/16, a temporada curta de transição de 2016 (agosto a dezembro) e ano civil desde 2017.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-georgiana"): base dos jogos desde 2005/06, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada; as edições de 1991 a 2004/05 vêm vazias e o ogol não tem 1990 nem 2016; calendários em `data/cache/ogol-geo-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1990 a 2004/05 e de 2016, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, bônus, notas); as fichas do desempate de 2003/04 e dos play-offs de 2016 (data, hora, autores dos gols, estádio, público e árbitro). As matrizes de 1990 a 1993/94 citam o globalsportsarchive, jogo a jogo;
- RSSSF: a página de cada temporada (tablesg/geor90.html a geor09.html, geor2010.html a geor2016.html, geor2016a.html, geor2017.html a geor2026.html, umas em UTF-16): as tabelas; de 1990 a 1995/96, as matrizes ("Crosstable"), como 3ª fonte dos placares da matriz da Wikipédia (`casar_cruzada`; "3-0*" é o jogo não disputado); de 1995/96 a 2004/05 e em 2016, os jogos rodada a rodada (a rodada, a data e os autores dos gols dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas: `casar_rsssf`, um a um e, quando não basta, a fase inteira); desde 2005/06, o voto na conferência do ogol, os resultados dados fora de campo ("awd") e os autores dos gols; a lista de campeões (georchamp.html). Não há lista de artilheiros da liga.
- transfermarkt (fonte nova, 26/12/2026; só tem a liga desde 2017): o calendário de cada temporada (gesamtspielplan, GE1N), lido das páginas que a revisão baixou (`data/cache/revisao/GEO1/`) e guardado em `data/coleta/geo-1/transfermarkt/geo1_<ano>.json`: a data do jogo quando ele e a RSSSF concordam contra o ogol (GEO1-001);
- Wikipédia ru (3ª fonte da ex-URSS, 26/12/2026): a matriz de resultados das páginas de temporada (linha = mandante), copiada do cache da revisão para `data/coleta/geo-1/wikipedia_ru/`: o 3º voto no mando de 1990 e de 1991/92 a 1993/94 (GEO1-003); os clubes casados pelos números das tabelas.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); a troca em que a matriz e a RSSSF concordam contra o ogol fica quando não piora a conferência. Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas; o mando que só a RSSSF inverte (o mesmo placar no campo do outro clube, centenas de jogos de 1990 a 1993/94) fica o da RSSSF quando a matriz da Wikipédia ru dá o mesmo (os dois jogos do par no campo do outro clube nas duas: 2 fontes contra 1, GEO1-003); senão, o da Wikipédia en. Data do ogol diferente da do transfermarkt e da RSSSF, que concordam: fica a delas (o ogol dá a data da rodada; GEO1-001). Intervalo de datas da RSSSF ("[Aug 14-16]"): sem data, com a nota "data entre ... (a página dá só o intervalo)" (D-228); dia com "?": o dia, com a nota "data incerta" (D-246). W.O. ("awd", "+:-", "3-0*", e a nota "Match awarded" da matriz): o 3-0, sem os gols nas tabelas quando elas não os contam; W.O. duplo: derrota para os dois, 0-3 para cada um (as tabelas contam os 3 gols, menos em 1994/95). Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda), e só na zona de queda (a marca da Wikipédia; em 2011/12, o grupo de acesso e rebaixamento: `ZONA_QUEDA`): fora dela, sem o motivo, o importador para. Pontos: 3 por vitória desde 1990.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 43 tabelas, confronto direto em 11, número de vitórias em 4).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 108 tabelas fecham com os jogos e 8 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1990, 1992/93.
- Temporadas com alguma tabela divergente: 1990, 1992/93, 1994/95, 1999/00, 2011/12, 2014/15.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 2900 | 17% | 0% | 41% | 0% | 0% | 0% | 0% | 4% | 0.0 |
| 2000s | 1898 | 100% | 19% | 100% | 0% | 0% | 0% | 0% | 48% | 0.0 |
| 2010s | 1867 | 100% | 85% | 90% | 1% | 1% | 1% | 0% | 0% | 0.0 |
| 2020s | 1170 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 60% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1990: 18 clubes
- 1991 a 1991/92: 20 clubes
- 1992/93: 17 clubes
- 1993/94: 19 clubes
- 1994/95 a 1999/00: 16 clubes
- 2000/01 a 2003/04: 12 clubes
- 2004/05: 10 clubes
- 2005/06: 16 clubes
- 2006/07 a 2007/08: 14 clubes
- 2008/09: 11 clubes
- 2009/10 a 2010/11: 10 clubes
- 2011/12 a 2013/14: 12 clubes
- 2014/15 a 2015/16: 16 clubes
- 2016: 14 clubes
- 2017 a 2026: 10 clubes

**Pontos por vitória:**

- 1990 a 2026: 3

**Nome oficial:**

- 1990 a 2016: Umaglesi Liga
- 2017 a 2026: Erovnuli Liga

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1993/94: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1999/00: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2000/01: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2001/02: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2002/03: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2003/04: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2011/12: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos)
- 2012/13: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2013/14: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016: Primeira fase (grupos, pontos_corridos); Semifinal do 3º lugar (mata_mata, ida_volta); Desempate do rebaixamento (mata_mata, ida_volta); Disputa do 3º lugar (mata_mata, jogo_unico); Final (mata_mata, ida_volta)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 35 temporadas
- pontos, confronto direto, saldo de gols: 11 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 5 temporadas
- pontos, número de vitórias, saldo de gols: 4 temporadas
- soma dos placares; empate, gols fora: 3 temporadas
- jogo único; empate, jogo extra: 2 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1996/97: punições: Samtredia -5 pontos; Kakheti Telavi -5 pontos
- 1997/98: punições: Dinamo Tbilisi -5 pontos; Tbilisi -7 pontos; Sioni Bolnisi -5 pontos
- 1998/99: punições: WIT Georgia -3 pontos
- 1999/00: pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
- 2000/01: punições: Tbilisi -3 pontos; Sioni Bolnisi -3 pontos; pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
- 2001/02: pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
- 2002/03: pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
- 2003/04: pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
- 2009/10: punições: Metalurgi Rustavi -3 pontos
- 2011/12: pontos oficiais da RSSSF: Kolkheti-1913 Poti, 32 (pontos da RSSSF (geor2012.html, grupo do título: "Kolkheti (Poti) 28 8 8 12 25-39 32", como os jogos); a tabela da Wikipédia dá 7 vitórias e 29 pontos)
- 2018: punições: Kolkheti-1913 Poti -6 pontos
- 2023: punições: Shukura Kobuleti -6 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Dinamo Tbilisi: 19
- Torpedo Kutaisi: 4
- Iberia 1999: 3
- Dinamo Batumi: 3
- WIT Georgia: 2
- Metalurgi Rustavi: 2
- Zestaponi: 2
- Sioni Bolnisi: 1
- Dila Gori: 1
- Samtredia: 1

**Rebaixamentos:** 75 no total; quem mais caiu: Samtredia (6), Shukura Kobuleti (4), Samgurali Tskaltubo (3), Guria Lanchkhuti (3), Dinamo Batumi (3).

**Punições em pontos:**

- 1996/97: Samtredia -5
- 1996/97: Kakheti Telavi -5
- 1997/98: Dinamo Tbilisi -5
- 1997/98: Tbilisi -7
- 1997/98: Sioni Bolnisi -5
- 1998/99: WIT Georgia -3
- 2000/01: Tbilisi -3
- 2000/01: Sioni Bolnisi -3
- 2009/10: Metalurgi Rustavi -3
- 2018: Kolkheti-1913 Poti -6
- 2023: Shukura Kobuleti -6

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/geo-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1990 · Tskhinvali:** o Liakhvi desistiu depois da 24ª rodada, pela guerra da Ossétia do Sul, e os jogos restantes foram dados por 0-3 contra ele (Wikipédia: "Liakhvi Tskhinvali withdrew after Round 24 due to South Ossetia War"; RSSSF, geor90.html: "* - match no played")
- **1991/92 · Mziuri Gali:** desistiu antes de 1992/93, pela guerra da Abecásia (Wikipédia, 1991/92: "Apparently withdrew due to War in Abkhazia"; RSSSF, geor93.html: "Withdrew: Kolheti Hobi, Amirani Ochamchira, and Mziuri Gali")
- **1991/92 · Amirani Ochamchire:** desistiu antes de 1992/93, pela guerra da Abecásia (Wikipédia, 1991/92: "Apparently withdrew due to War in Abkhazia"; RSSSF, geor93.html: "Withdrew: Kolheti Hobi, Amirani Ochamchira, and Mziuri Gali")
- **1991/92 · Kolkheti Khobi:** desistiu antes de 1992/93 (Wikipédia, 1991/92: "Apparently withdrew"; RSSSF, geor93.html: "Withdrew: Kolheti Hobi, Amirani Ochamchira, and Mziuri Gali")
- **1992/93 · Tskhumi Sokhumi:** desistiu, pela situação da Abecásia (Wikipédia, 1992/93: "Apparently withdrew due to Abkhazia status", com a marca "Withdrew from the league"; RSSSF, geor94.html: "(Tskhumi Sukhumi, Mziuri Gali, and Amirani Ochamchira withdrew.)")
- **2005/06 · Tbilisi:** o FC Tbilisi fundiu-se com o Olimpi e foi para Rustavi como Olimpi Rustavi (RSSSF, geor07.html: "FC Tbilisi were renamed Olimpi (officially, they merged with Olimpi Tbilisi ...) and moved to Rustavi"; Wikipédia: "After the season, FC Tbilisi were merged with FC Rustavi and in the following season they were competed as Olimpi Rustavi"), que a Wikipédia liga ao Metalurgi Rustavi
- **2005/06 · Kolkheti-1913 Poti:** desistiu antes de 2006/07, sem o apoio do governo regional, que as novas regras da liga proibiam (RSSSF, geor07.html: "Kolkheti 1913 Poti and FC Tskhinvali withdrew after they did not longer obtain support from their regional government"; Wikipédia: "Kolkheti-1913 Poti were originally staying up, but were relegated due to financial irregularities")
- **2005/06 · Tskhinvali:** desistiu antes de 2006/07, sem o apoio do governo regional (RSSSF, geor07.html: "Kolkheti 1913 Poti and FC Tskhinvali withdrew after they did not longer obtain support from their regional government"; Wikipédia: "Tskhinvali were relegated due to financial reasons despite winning the relegation playoffs")
- **2006/07 · Torpedo Kutaisi:** rebaixado à 2ª divisão por não juntar o capital de participação (RSSSF, geor08.html: "Torpedo Kutaisi and Chikhura Sachkhere demoted to second level for failure to raise participation capital")
- **2006/07 · Chikhura Sachkhere:** rebaixado à 2ª divisão por não juntar o capital de participação (RSSSF, geor08.html: "Torpedo Kutaisi and Chikhura Sachkhere demoted to second level for failure to raise participation capital")
- **2008/09 · Meskheti Akhaltsikhe:** desistiu depois da temporada, por razões financeiras (Wikipédia: "Meskheti withdrew from the league after the season concluded due to financial reasons"; RSSSF, geor09.html: "apparently Meskheti Akhaltsikhe were disqualified or withdrew")
- **2014/15 · Zestaponi:** desistiu no meio da temporada, com os jogos restantes dados por 0-3 contra ele (RSSSF, geor2015.html: "Zestaponi withdrew and had all remaining matches awarded 0-3 losses against them"; Wikipédia: "Zestaponi were officially withdrawn from the league on 20 April 2015")
- **1995/96 · Shevardeni-1906 Tbilisi:** fundiu-se com o Universiteti Tbilisi e jogou a temporada seguinte como TSU Tbilisi (Wikipédia, 1995/96: "Shevardeni were merged with Universiteti Tbilisi and from the following season played as TSU Tbilisi"), que a Wikipédia não liga ao mesmo artigo; o TSU Tbilisi é outro clube (D-240, Guilherme, 26/12/2026)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **2025:** Dinamo Tbilisi x Gagra: a matriz da Wikipédia põe no campo do outro clube o 1-1 da 15ª rodada (Gagra mandante) e o 2-4 da 33ª (Dinamo mandante); fica o mando do ogol, que é o da RSSSF (geor2025.html, com as datas e os autores dos gols), e as tabelas fecham
- **1991/92:** 4 resultados anulados e dados como W.O. (RSSSF, geor92.html, "Annuled results": "FC Kutaisi - Iberia Dinamo Tbilisi 1-2", "Margveti Zestafoni - Tskhumi Sukhumi 1-0", "Samtredia Tskhaltubo - Kolheti Hobi 2-0" (o Samgurali) e "Sulori Vani - Shevardeni 1906 Tbilisi 1-0"; na matriz da RSSSF, "+:-"/"-:+"; na da Wikipédia, "Match awarded"): ficam com o placar dado fora de campo, como nas tabelas oficiais, e o de campo nesta nota
- **1992/93:** o Kolkheti Khobi, o Amirani Ochamchire e o Mziuri Gali desistiram antes do começo, pela guerra da Abecásia, e não estão nas tabelas (RSSSF, geor93.html: "Withdrew: Kolheti Hobi, Amirani Ochamchira, and Mziuri Gali"); a liga teve 17 clubes
- **1993/94:** o Tskhumi Sokhumi, o Mziuri Gali e o Amirani Ochamchire, da Abecásia, desistiram e não estão nas tabelas do grupo Oeste (RSSSF, geor94.html: "(Tskhumi Sukhumi, Mziuri Gali, and Amirani Ochamchira withdrew.)"); o grupo teve 8 clubes
- **2004/05:** o FK Kobuleti e o FC Rustavi foram excluídos pouco antes do começo e não estão nas tabelas (RSSSF, geor05.html: "FK Kobuleti and FC Rustavi excluded shortly before start of season")
- **2006/07:** o Kolkheti 1913 Poti e o FC Tskhinvali desistiram antes do começo (RSSSF, geor07.html: "withdrew after they did not longer obtain support from their regional government"); a liga teve 14 clubes / Dila Gori (13º) tem a marca de rebaixado na Wikipédia, mas jogou 2007/08 no lugar do Torpedo Kutaisi e do Chikhura, rebaixados por não juntar o capital de participação (RSSSF, geor08.html: "their places were taken by Dila Gori (relegated 2006/07) and Spartaki Tskhinvali"): pela regra, não caiu
- **2008/09:** o Ameri Tbilisi desistiu antes do começo, por razões financeiras, e fica fora (a linha zerada da tabela da Wikipédia: "Ameri Tbilisi voluntarily withdrew their participation before the start of the season due to financial reasons"; RSSSF, geor09.html: "Ameri Tbilisi withdrew for financial reasons") / Dinamo Zugdidi (o Mglebi Zugdidi, 7º) tem a marca de rebaixado na Wikipédia ("Mglebi withdrew from the league. The club was merged with FC Baia Zugdidi"), mas o Baia Zugdidi, que a Wikipédia liga ao mesmo artigo (FC Zugdidi, o Dinamo Zugdidi), jogou 2009/10 (RSSSF, geor09.html: "Mglebi (Zugdidi) and Meskheti (Akhaltsikhe) withdrew or were excluded for 2009/10 and were replaced by Samtredia and Baia (Zugdidi)"): pela regra, não caiu

## 8. O que não deu para coletar

- **Datas de 1990 a 1994/95 e de 1997/98:** o ogol não tem os jogos, a matriz da Wikipédia não tem datas e a RSSSF só tem as matrizes (até 1994/95) ou as rodadas sem datas (1997/98); de 1995/96 a 2004/05, a RSSSF dá a data de parte dos jogos (a da rodada ou a do jogo); a rodada com o intervalo ("[Aug 14-16]") fica sem data, com a nota (D-228).
- **Mando de 1990 a 1993/94:** a matriz da Wikipédia en (globalsportsarchive) e a da RSSSF divergem em centenas de jogos (o mesmo placar no campo do outro clube); a matriz da Wikipédia ru dá sempre o mesmo que a RSSSF, e fica o delas (GEO1-003); em 1991 (turno único) a ru não dá o mando, e fica o da en. Note: as duas podem ter a mesma origem; a 3ª opinião independente seria uma fonte de jornal.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores só em parte das temporadas (de 1999/2000 a 2005/06 e de 2022 a 2026, quando a conta fecha com o placar; de 2006/07 a 2021 quase nunca); sem cartões.
- **Matrizes que não fecham com as tabelas (1990 e 1992/93):** sem rodadas da RSSSF, e com a matriz da RSSSF de acordo com a da Wikipédia nos placares, a classificação final fica com os números publicados nos clubes em que a soma dos jogos não fecha (o Iveria Khashuri em 1990, por um gol; 6 clubes em 1992/93, nos gols; observação na linha).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1990 a 1994/95 nem em 1997/98. Antes de 2005/06 o ogol não tem os jogos: as edições de 1991 a 2004/05 vêm vazias, e não há 1990 nem 2016. A matriz da Wikipédia não tem datas, e a RSSSF só tem as matrizes até 1994/95 e as rodadas sem os dias em 1997/98. De 1995/96 a 2004/05 e em 2016, a data é a da rodada ou a do jogo na RSSSF, só em parte dos jogos de 1996/97 e de 1998/99 a 2000/01. Quando a rodada dá só o intervalo ("[Aug 14-16]"), o jogo fica sem data, com "data entre ... (a página dá só o intervalo)" (D-228: 159 jogos, 16 em 1996/97, 78 em 1998/99, 62 em 1999/2000 e 3 em 2000/01). O dia marcado com "?" fica, com "data incerta" (D-246: 1 jogo em 1999/2000). Desde 2017, quando o transfermarkt e a RSSSF concordam num dia diferente do do ogol (o ogol dá a data da rodada), fica o deles, sem a hora (13 jogos de 2017, 2018, 2019 e 2025: GEO1-001). A hora é a do ogol, convertida do horário de Brasília para o de Tbilisi, e a das fichas da Wikipédia nos play-offs de 2016. Em 2005/06, a hora do ogol cai depois da meia-noite local, é a do jogo sem horário, e fica sem hora (só 2 jogos a têm). Na prática, a hora existe desde 2006/07.
- Autores dos gols só onde a RSSSF os traz e a conta fecha com o placar: de 1999/2000 a 2005/06 (em parte em 2000/01 e 2003/04) e de 2022 a 2026 (metade em 2024). Também há os do desempate de 2003/04 e dos play-offs de 2016, pelas fichas da Wikipédia. De 2006/07 a 2021 quase não há autores. Não há cartões, porque a ESPN e o football-data não têm a liga, e a RSSSF não tem a lista de artilheiros da liga.
- De 1990 a 1993/94, a matriz da Wikipédia en (que cita o globalsportsarchive) e a da RSSSF divergem no mando de centenas de jogos (o mesmo placar no campo do outro clube). A matriz da Wikipédia ru dá sempre o mesmo que a RSSSF. Nos 206 pares em que as duas põem os dois jogos no campo do outro clube, fica o mando delas, e as tabelas não mudam (2 contra 1, GEO1-003). São 412 jogos: 82 em 1990, 180 em 1991/92, 124 em 1992/93 e 26 em 1993/94. Em 1991 (turno único) a ru só dá o triângulo da matriz, sem o mando, e fica o da en. A RSSSF e a ru podem ter a mesma origem. Em 1990 (o Iveria Khashuri, por um gol) e em 1992/93 (6 clubes, nos gols), a matriz não fecha com as tabelas, que concordam entre si, e a classificação fica com os números publicados nesses clubes. Nas outras divergências (1994/95, 1999/2000, 2011/12 e 2014/15), uma das tabelas tem erro de digitação e a outra fecha com os jogos.
- Fora do escopo (decisão do Guilherme, 23/12/2026): a liga da RSS da Geórgia (1927 a 1989), as barragens com a 2ª divisão, o grupo misto de acesso e rebaixamento de 2011/12 e 2027.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: desde 2005/06, o ogol, conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF, que dão o voto, os autores dos gols e os resultados "awd". As edições de 1991 a 2004/05 do ogol vêm vazias, e ele não tem 1990 nem 2016. Antes de 2005/06, e em 2016, a base é a matriz da Wikipédia, com a rodada, a data, os autores e o 3º placar das rodadas da RSSSF (casar_rsssf, de 1995/96 a 2004/05 e em 2016). Quando trocar um jogo só não basta, o casar_rsssf agora testa a fase inteira, como nos 8 jogos do grupo do título de 2003/04. De 1990 a 1995/96 entram também as matrizes da RSSSF (casar_cruzada), lidas pela coluna do cabeçalho, com "3-0*" como jogo não disputado e o turno único de 1991 tratado à parte. Pontos: 3 por vitória desde 1990.
- Formatos: 1991 em turno único. 1993/94 em grupos Leste e Oeste e depois o grupo do título e o de rebaixamento, que recomeçam do zero. 1999/2000 em grupos A e B e depois os grupos finais. De 2000/01 a 2003/04 e de 2011/12 a 2013/14, 1ª fase e grupos finais. De 1999/2000 a 2003/04, cada clube leva para o grupo final a metade dos pontos da 1ª fase, arredondada para cima (METADE). Em 2000/01, as punições do Merani (o FC Tbilisi) e do Sioni saem desse bônus (PUNICAO_NO_BONUS). Em 2011/12, o grupo do título leva os jogos da 1ª fase entre os 8 clubes dele (LEVA_SO_DO_GRUPO), e o grupo misto com a Pirveli Liga fica fora. A classificação final traz a tabela publicada da última fase (D-74, ULTIMA_FASE) em 1993/94, de 1999/2000 a 2003/04 (o bônus fica em ajuste_pontos) e em 2011/12. Nessa última, a tabela é a de 28 jogos, com o Kolkheti pela linha da RSSSF, e os 4 que foram para o grupo de acesso ficam com os 22 jogos da 1ª fase. O desempate de 2003/04 e os play-offs de 2016 vêm das fichas da Wikipédia (fichas_wiki), com os autores dos gols, o estádio, o público e o árbitro. Em 2016, depois dos play-offs, os eliminados na fase de grupos vão pelos pontos por jogo (D-02 e D-247, GEO1-002), e os números somam os grupos, a final e o playoff de 3º, sem as barragens. No W.O. duplo, a derrota para os dois conta 0-3 para cada um, com os 3 gols nas tabelas, menos em 1994/95 (DOIS_SEM_GOLS); no ogol, o de 2009/10 (DOIS_OGOL).
- Corrigido com fonte: o clube trocado no ogol, que dá o FC Rustavi de 2018, 2019 e 2026 com o código do Metalurgi e o Merani Martvili de 2011/12 a 2013/14 com o do Merani Tbilisi. Também: 4 mandos (2011/12, 2012/13, 2013/14 e 2025); 3 placares e 2 datas do ogol (2005/06, 2008/09, 2009/10, 2013/14 e 2025); os 7 W.O. do Zestaponi em 2014/15; e os pontos do Kolkheti em 2011/12, pela RSSSF. Na revisão de 26/12/2026 entraram: os 412 mandos de 1990 a 1993/94 pela RSSSF e pela Wikipédia ru; as 13 datas do transfermarkt e da RSSSF no lugar das do ogol; os 21 W.O. com a nota "Match awarded" da matriz, que ficaram com "awd"; e o autor "Imedadze (" de 2000/01. Não caíram: o Liakhvi em 1990; o Mziuri, o Amirani e o Kolkheti Khobi em 1991/92; o Tskhumi em 1992/93; o Shevardeni em 1995/96; o FC Tbilisi, o Kolkheti Poti e o Tskhinvali em 2005/06; o Torpedo e o Chikhura em 2006/07; o Meskheti em 2008/09; e o Zestaponi em 2014/15. Uma trava (D-18) para o importador se alguém sair fora da zona de queda sem motivo. Em 2011/12, a zona é o grupo de acesso e rebaixamento (ZONA_QUEDA).
- Identidade 1 (23/12/2026): 55 clubes. O FC Rustavi fica separado do Metalurgi Rustavi, que inclui o Gorda e o Olimpi. O Merani Tbilisi (2015) leva o ano na chave. O TSU Tbilisi, link vermelho, tem a chave do nome e fica à parte do Shevardeni-1906 (D-240, 26/12/2026). O Merani-91 / Merani-Olimpi (1996/97 a 2002/03) é o FC Tbilisi, com troca de nome (D-241, 26/12/2026, pela RSSSF e pela Wikipédia ru), e o Merani Tbilisi é só o de 2006/07 e 2007/08. Os nomes de época saem do epocas.py comum (GEO1-004): Batumi, Kutaisi, Iberia, Sanavardo, Lokomotivi, Liakhvi, Spartaki Tskhinvali, Magharoeli, Merani-91 e outros. Os redirecionamentos e as exceções estão explicados em clubes_geo.py, e os apelidos de temporada da RSSSF em RSSSF_APELIDOS_T.
- Revisão de 26/12/2026 (parecer do lote 1 da ex-URSS: 11 achados GEO1, nenhum alto; D-240 e D-241). Fontes novas: o transfermarkt (só tem a liga desde 2017; calendários em data/coleta/geo-1/transfermarkt/) e a Wikipédia ru (páginas de temporada em data/coleta/geo-1/wikipedia_ru/). As duas vieram do cache da revisão. A ru é o 3º voto no mando de 1990 a 1993/94, e os clubes dela são casados pelos números das tabelas. O '2 contra 1' do ogol agora tenta a troca de mando antes da de placar (datas.corrigir_par); nada mudou na geo-1. O W.O. pela nota da matriz passa pelo fora_de_campo.ler. As datas da RSSSF seguem a D-228 e a D-246 (intervalos.py). A trava de ordem (testar_carga --estrito) não acusa nada. Artilheiros: a RSSSF não tem a lista da liga, e o pacote segue sem eles (D-75).

## 10. Arquivos

- Código: `coleta/geo-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_geo.py`.
- Fontes baixadas: `data/coleta/geo-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-geo-1/`.
- Pacote: `data/coleta/geo-1/pacote/`; relatório: `docs/coleta/geo-1.md`.
- Refazer do zero: `python coleta/geo-1/baixar.py ...` (ver o docstring), `python coleta/geo-1/importar.py`, `python coleta/comum-europa/testar_carga.py geo-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

