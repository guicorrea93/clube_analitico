# Campeonato Cazaque (`kaz-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/kaz-1/pacote/` e do importador `coleta/kaz-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/kaz-1.md`.

## 1. O que temos

- **Edições:** 35, de 1992 a 2026.
- **Jogos:** 7958; **gols:** 20140; **gols com autor:** 5347 (27%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 41; **artilheiros:** 0 temporadas com artilheiro (0 linhas, com empates).
- **Classificação final:** 35 temporadas; **rodada a rodada:** 24 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1289 linhas, de 69 tabelas.
- **Observação da competição:** A liga do Cazaquistão independente, desde 1992 (a Super Liga de 2002 a 2007 e a Premier Liga desde 2008), sempre no ano civil. 1992 e 1993 em dois grupos e depois os grupos do título e do rebaixamento; 2002, 2010, 2011 e 2013 a 2016 com uma 1ª fase e os grupos finais.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-cazaque"): base dos jogos desde 2007, com data, hora (a que o ogol dá, sem converter o fuso) e rodada (as edições de 1992 a 2006 vêm vazias); calendários em `data/cache/ogol-kaz-1/`. 2020: os jogos "ANU" (a tabela cancelada pela covid e os 2 do Ertis) ficam fora; 2024: os 26 "ANU" do FK Aksu, que não jogou, também (`ANU_FORA`);
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2006, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); as fichas dos jogos de ouro; em 2010 e 2011, a tabela da 2ª fase vem inteira, com a linha que separa os grupos ("split6"), e o importador a divide nos dois grupos;
- RSSSF: a página de cada temporada (tablesk/kaz92.html a kaz09.html, kaz2010.html a kaz2026.html, umas em UTF-16): as tabelas; de 1992 a 1994, as matrizes ("Crosstable"), como 3ª fonte dos placares da matriz da Wikipédia (`casar_cruzada`); de 1997 a 2006, os jogos rodada a rodada (a rodada e a data dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas: `casar_rsssf`); desde 2007, o voto na conferência do ogol e os resultados dados fora de campo ("awd", "Technical result"); a lista de campeões (kazchamp.html). Não há lista de artilheiros da liga.

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); a troca de placar ou de mando em que a matriz e a RSSSF concordam contra o ogol fica quando não piora a conferência (2 fontes contra 1: 2009). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda). Clube com os resultados anulados (o Batyr em 2000, o Ertis em 2020): os jogos ficam fora e ele no fim da classificação, sem números. Pontos: 2 por vitória de 1992 a 1994, 3 desde 1995.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 30 tabelas, confronto direto em 14, número de vitórias em 11).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 80 tabelas fecham com os jogos e 29 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1994, 1996, 1999, 2006, 2007.
- Temporadas com alguma tabela divergente: 1992, 1993, 1994, 1996, 1998, 1999, 2002, 2006, 2007, 2011, 2012, 2013, 2014.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 2364 | 0% | 0% | 18% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2432 | 74% | 14% | 82% | 0% | 0% | 0% | 0% | 51% | 0.0 |
| 2010s | 1928 | 100% | 86% | 88% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1234 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 75% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 24 clubes
- 1993: 25 clubes
- 1994 a 1995: 16 clubes
- 1996: 18 clubes
- 1997 a 1998: 14 clubes
- 1999 a 2000: 16 clubes
- 2001: 17 clubes
- 2002: 12 clubes
- 2003: 17 clubes
- 2004: 19 clubes
- 2005 a 2008: 16 clubes
- 2009: 14 clubes
- 2010 a 2011: 12 clubes
- 2012: 14 clubes
- 2013 a 2020: 12 clubes
- 2021 a 2023: 14 clubes
- 2024: 13 clubes
- 2025: 14 clubes
- 2026: 16 clubes

**Pontos por vitória:**

- 1992 a 1994: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1992 a 2001: Campeonato Cazaque (Liga Superior)
- 2002 a 2007: Super Liga do Cazaquistão
- 2008 a 2026: Premier Liga do Cazaquistão

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 1992: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1993: Primeira fase (grupos, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 1997: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2000: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2002: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2008: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2010: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2011: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2013: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2014: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2015: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2016: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 21 temporadas
- pontos, confronto direto, saldo de gols: 9 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 9 temporadas
- pontos, número de vitórias, saldo de gols: 7 temporadas
- pontos, número de vitórias, saldo de gols; pontos acumulados com a fase regular: 4 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 3 temporadas
- jogo único; empate, jogo extra: 3 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 2000: punições: CSKA Almaty -3 pontos
- 2002: pontos oficiais da RSSSF: Aktobe, 46 (pontos da RSSSF (kaz02.html: "FK Aqtobe Lento 32 13 7 12 37-40 46", como os jogos); a tabela do grupo do título da Wikipédia troca as linhas do Aktobe e do Shakhter); Shakhter Karagandy, 43 (pontos da RSSSF (kaz02.html: "Shakhtyor Qaraghandy 32 11 10 11 45-39 43"); a tabela do grupo do título da Wikipédia troca as linhas do Aktobe e do Shakhter)
- 2003: punições: Okzhetpes -6 pontos
- 2004: punições: Zhenis -3 pontos
- 2007: punições: Zhenis -3 pontos
- 2008: punições: Shakhter Karagandy -9 pontos; Kairat -3 pontos; Zhenis -3 pontos
- 2009: punições: Vostok -3 pontos; Kazakhmys -3 pontos; Kyzylzhar -7 pontos
- 2011: pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
- 2012: pontos oficiais da RSSSF: Akzhayik, 31 (pontos da RSSSF (kaz2012.html: "NB: Aqjayiq 3 points deducted"); a tabela da Wikipédia dá 34, sem a punição)
- 2013: punições: Zhetysu -3 pontos; Akzhayik -6 pontos; pontos oficiais da RSSSF: Ordabasy, 26 (pontos da RSSSF (kaz2013.html: 26, a metade de cima dos pontos da 1ª fase, sem punição); a Wikipédia dá 23, com os 3 pontos da punição do Irtysh); Irtysh Pavlodar, 24 (pontos da RSSSF (kaz2013.html: 24, com a punição de 3 pontos de 31/10: "Yertis 3 points deducted on Oct 31"); a Wikipédia dá 27, sem ela); pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
- 2014: pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
- 2015: pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
- 2016: pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
- 2017: punições: Atyrau -3 pontos; Taraz -6 pontos
- 2018: punições: Aktobe -6 pontos
- 2019: punições: Aktobe -12 pontos
- 2021: punições: Zhetysu -3 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- Astana: 7
- Kairat: 5
- Irtysh Pavlodar: 5
- Aktobe: 5
- Yelimay: 3
- Zhenis: 3
- Tobol: 2
- Shakhter Karagandy: 2
- Ordabasy: 2
- Taraz: 1

**Rebaixamentos:** 64 no total; quem mais caiu: Zhetysu (7), Akzhayik (6), Kaisar (5), Okzhetpes (5), Caspiy (4).

**Punições em pontos:**

- 2000: CSKA Almaty -3
- 2003: Okzhetpes -6
- 2004: Zhenis -3
- 2007: Zhenis -3
- 2008: Shakhter Karagandy -9
- 2008: Kairat -3
- 2008: Zhenis -3
- 2009: Vostok -3
- 2009: Kazakhmys -3
- 2009: Kyzylzhar -7
- 2013: Zhetysu -3
- 2013: Akzhayik -6
- 2017: Atyrau -3
- 2017: Taraz -6
- 2018: Aktobe -6
- 2019: Aktobe -12
- 2021: Zhetysu -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/kaz-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1992 · Okzhetpes:** 20º, fora da zona de rebaixamento; não está em 1993: a RSSSF (kaz93.html: "Kokshetau Kokchetav to Azhar Kokchetav (?)") diz que ele virou o Azhar, que a Wikipédia liga a outro artigo (FC Azhar, o Zenit de 1992)
- **1993 · Dostyk (Almaty):** desistiu antes de 1994 (RSSSF, kaz94.html: "Dostyk Alma-Ata withdrew.")
- **1995 · Gornyak:** desistiu depois da temporada (RSSSF, kaz95.html: "Apparently Gornyak Khromtau withdrew after this season")
- **1997 · Aktobe:** desistiu depois da 22ª rodada (RSSSF, kaz97.html: "Ulytau Jezkazgan and Aktobemunay Aktyubinsk withdrew after Round 14 and Round 22 respectively, and therefore are both relegated")
- **1997 · Ulytau:** desistiu depois da 14ª rodada (RSSSF, kaz97.html: "Ulytau Jezkazgan and Aktobemunay Aktyubinsk withdrew after Round 14 and Round 22 respectively, and therefore are both relegated")
- **1998 · Nasha Kampaniya:** dissolvido no fim da temporada (RSSSF, kaz98.html: "Nasha Kompaniya Akmola disbanded at end of season")
- **1999 · Ekibastuzets:** jogou 2000 (o Batyr desistiu depois de 15 jogos e os resultados dele foram anulados: RSSSF, kaz00.html, "Batyr Ekibastuz 15 ... Withdrew and relegated"; a Wikipédia o deixa fora da tabela de 2000)
- **2000 · CSKA Almaty:** fundiu-se com o SOPFK Kairat no Kairat Almaty (RSSSF, kaz01.html: "SOPFK Kairat and CSKA Kairat merged into Kairat Almaty")
- **2000 · Zhiger (Shymkent):** fundiu-se com o Tomiris no meio da temporada, no Dostyk, o Ordabasy de hoje (RSSSF, kaz00.html: "Zhiger Shymkent ... Ceased to be after 1st leg"; Wikipédia, artigo FC Ordabasy: "FC Dostyk was formed as the merger of FC Zhiger and FC Tomiris at the middle of 2000 season")
- **2004 · Kaisar:** expulso depois da 30ª rodada, com os jogos restantes dados por 0-3 (RSSSF, kaz04.html: "Qaysar were expelled from the championship after Round 30")
- **2004 · Akzhayik:** expulso depois da 36ª rodada (RSSSF, kaz04.html: "Aq Jayiq Oral were expelled after Round 36 for repeated violations of the regulations")
- **2007 · Ekibastuzets:** expulso por manipulação de resultados (Wikipédia, 2007: "Ekibastuzets were expelled from the Premier League for Match fixing, and as a result Okzheptes spared relegation")
- **2008 · Megasport:** fundiu-se com o FK Almaty e se mudou para Astana: o Lokomotiv Astana, o FC Astana de hoje (RSSSF, kaz08.html: "MegaSport Almati and FK Almati merged after the season and relocated to Astana, entering the Premier League 2009 as Lokomotiv Astana")
- **2008 · Alma-Ata:** fundiu-se com o MegaSport e se mudou para Astana: o Lokomotiv Astana, o FC Astana de hoje (RSSSF, kaz08.html: "MegaSport Almati and FK Almati merged after the season and relocated to Astana")
- **2008 · Kairat:** excluído de 2009 por problemas financeiros (RSSSF, kaz08.html: "Qayrat Almati and FK Astana excluded for the 2009 season for financial reasons and relegated to the second level")
- **2008 · Zhenis:** excluído de 2009 por problemas financeiros (RSSSF, kaz08.html: "Qayrat Almati and FK Astana excluded for the 2009 season for financial reasons and relegated to the second level")
- **1997 · Kairat:** o CSKA Kairat ficou com o lugar dele em 1998 (Wikipédia, 1998: "Prior to the start of the season, Kairat were replaced by CSKA Kairat"; RSSSF, kaz98.html: "Kayrat CSKA Almaty" na tabela)
- **2012 · Kaisar:** não se inscreveu para 2013 (RSSSF, kaz2012.html: "Qaysar Qizilorda do not enter 2013")
- **2023 · Maktaaral:** ficou sem a licença para 2024 e foi para a 3ª divisão (RSSSF, kaz2024.html: "Maqtaaral (Atakent) failed to obtain the license for 2024 and were relegated. Premier League runs with 13 club")

### Rebaixamentos fora de campo e casos especiais (observação da edição) (`FORA_DE_CAMPO`)

- re.compile('(?i)rated with|awarded|walk ?over|forfeit|technical|declared invalid|official (?:home|away) win|not (?:to )?conduct|interrupted|abandon|expell?ed|fail(?:ed|ing)? to appear|did not (?:travel|appear|ar, re.IGNORECASE)

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2015 · Atyrau · Zhetysu · 2015-06-24:** [3, 0] W.O. dado ao Atyrau; em campo, 1-2, o placar do ogol (RSSSF, kaz2015.html: "Atirau awd Jetisu [awarded 3-0, originally 1-2]"; a matriz e a tabela da Wikipédia contam o 3-0)
- **2026 · Altai · Kyzylzhar · 2026-08-08:** [3, 0] W.O. dado ao Altai; em campo, 2-2, o placar da matriz da Wikipédia ("DA" no ogol, sem placar) (RSSSF, kaz2026.html: "Altai 3-0 Qyzyljar [Technical result. Original score (2-2) canceled"; as tabelas da Wikipédia e da RSSSF contam o 3-0)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1992:** grupo B: a tabela da Wikipédia dá ao CSKA Almaty 23 jogos (são 24, como na RSSSF; daí os 155 jogos esperados pela tabela dela); Ekibastuzets x Shakhter: as duas tabelas dão ao Ekibastuzets 35 gols e ao Shakhter 17 sofridos, um a mais que as matrizes (a da Wikipédia e a da RSSSF, de acordo nos dois jogos do par) / grupos finais: as matrizes da Wikipédia e da RSSSF só têm os jogos contra o outro grupo, e incompletas (45 dos 48 do grupo de rebaixamento); a classificação usa as tabelas publicadas (ULTIMA_FASE)
- **1993:** grupo de rebaixamento: a tabela da Wikipédia dá ao Zhetysu 23 jogos (são 24, como na RSSSF; daí os 155 jogos esperados pela tabela dela)
- **2007:** Zhenis (o FK Astana de 1964): a Wikipédia dá a punição de 3 pontos ("adjust_points"); a tabela da RSSSF (kaz07.html) não a tem e dá 41 pontos: fica a da Wikipédia, 38
- **2008:** Vostok, expulso depois da 25ª rodada (os jogos restantes dados por 0-3 contra ele), fica em último na ordem oficial, abaixo de clubes com menos pontos (Wikipédia: posição "—"; RSSSF, kaz08.html: "-.Vostok Öskemen")
- **2011:** Aktobe x Astana (10/09/2011, grupo do título): o ogol e a matriz da Wikipédia dão 1-0; as tabelas da Wikipédia e da RSSSF (kaz2011.html, só as tabelas) contam um empate (o Aktobe com uma vitória a menos e um gol sofrido a mais, o Astana com um gol a mais): fica o 1-0, sem uma 3ª fonte jogo a jogo
- **2022:** Taraz (12º) não está em 2023 e a Wikipédia o marca como rebaixado ("R", sem nota); a RSSSF (kaz2022.html) só marca o Turan e o Akzhayik (13º e 14º): fica rebaixado, pela regra (não está na temporada seguinte)

## 8. O que não deu para coletar

- **Datas de 1992 a 1999:** o ogol não tem os jogos, a matriz da Wikipédia não tem datas e a RSSSF não dá o dia (de 1992 a 1996 nem as rodadas; 1997 sem as rodadas 13, 14 e 20; 1999 só com as rodadas 1 a 11, 31 e 32). Em 2000, 2001, 2004, 2006 e 2007 (antes do ogol nesses jogos) a RSSSF tem só parte das datas.
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores de 1997 a 2007 e de 2022 a 2026 (fonte possível para depois).
- **Matrizes que não fecham com as tabelas (1992 a 1996, 1999, 2002, 2006):** sem rodadas da RSSSF (ou com poucas), a classificação final fica com os números publicados nos clubes em que a soma dos jogos não fecha (observação na linha).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1992 a 1999: o ogol não tem os jogos, a matriz da Wikipédia não tem datas e a RSSSF não dá o dia. De 1992 a 1996 não há nem as rodadas. 1997 não tem as rodadas 13, 14 e 20, e 1999 só tem as rodadas 1 a 11, 31 e 32. Em 2000, 2001, 2004 e 2006 a RSSSF tem só parte das rodadas. Sem hora antes de 2007, e a de depois é a que o ogol dá, sem converter o fuso.
- Autores dos gols só de 2000 a 2007 e de 2022 a 2026 (rodadas da RSSSF) e nos 3 jogos de ouro (fichas da Wikipédia). Não há cartões: a ESPN e o football-data não têm a liga. As rodadas de 1997 a 1999 têm os autores em outro formato ("Antonov'54"), que ficou sem leitor. A RSSSF não tem a lista de artilheiros da liga.
- Matrizes que não fecham com as tabelas, sem 3ª fonte jogo a jogo: 1996, 1999, 2006 e a 2ª fase de 2002, além de um gol em 1992, 1994 e 1998. Nesses clubes, a classificação fica com os números publicados. Em 2011, Aktobe x Astana (10/09) tem 1-0 no ogol e na matriz, mas as duas tabelas contam um empate.
- Fora do escopo (decisão do Guilherme, 23/12/2026): o campeonato da RSS Cazaque (1936 a 1991), as barragens com a 1ª Liga e 2027.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2007 (as edições de 1992 a 2006 vêm vazias), conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF. Vale a regra "2 fontes contra 1": a matriz e a RSSSF de acordo contra o ogol, como nos 6 jogos de 2009. Antes de 2007 a base é a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF (1997 a 2006: casar_rsssf). De 1992 a 1994 entram as matrizes da RSSSF (casar_cruzada, novo). 2016 fica na matriz, com as datas do ogol, porque o calendário dele troca jogos entre as fases. Pontos: 2 por vitória até 1994 e 3 desde 1995.
- Formatos: 1992 e 1993 em grupos A e B, e depois o grupo do título e o de rebaixamento (ULTIMA_FASE). Em 1992 os grupos levam o confronto do grupo da 1ª fase; em 1993 recomeçam do zero. Em 2002, 2010, 2011 e 2013 a 2016 há 1ª fase e grupos finais. Em 2010 e 2011 a tabela da 2ª fase com "split6" é dividida em dois grupos. A metade dos pontos vale em 2011 e de 2013 a 2016. Os jogos de ouro (1997, 2000, 2008) estão na fase "Desempate". 2020 foi interrompida, tem o Kairat como campeão e teve rebaixamento. Os "ANU" do ogol ficam fora em 2020 e em 2024 (o FK Aksu, que não jogou).
- Corrigido com fonte: 2008 (o Vostok expulso, com 0-3 nos jogos restantes; o Shakhter 2-1 Vostok anulado; dois W.O. do MegaSport revogados), 2012 (dois placares), 2014 (MESA: Aktobe x Kairat), 2015, 2019 (duas datas), 2023 e 2026 (W.O. e um jogo repetido pelo ogol). Pontos da RSSSF: 2002 (a Wikipédia troca as linhas do Aktobe e do Shakhter), 2012 (Akzhayik com -3) e 2013 (a punição do Irtysh). Não caíram (D-18): 14 clubes, listados em NAO_REBAIXADOS.
- Identidade 1 (23/12/2026): 41 clubes. Os dois FK Astana ficam separados: o de 1964 é o Zhenis, o de 2009 é o Astana. O CSKA Kairat liga ao CSKA Almaty. Pela exceção aprovada, o Zhiger fica à parte do Ordabasy como "Zhiger (Shymkent)". "Dostyk (Almaty)" é o de 1993. O Okzhetpes de 1992 e o Azhar seguem os links da Wikipédia, embora a RSSSF diga que o Kokshetau virou o Azhar em 1993.

## 10. Arquivos

- Código: `coleta/kaz-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_kaz.py`.
- Fontes baixadas: `data/coleta/kaz-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-kaz-1/`.
- Pacote: `data/coleta/kaz-1/pacote/`; relatório: `docs/coleta/kaz-1.md`.
- Refazer do zero: `python coleta/kaz-1/baixar.py ...` (ver o docstring), `python coleta/kaz-1/importar.py`, `python coleta/comum-europa/testar_carga.py kaz-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

