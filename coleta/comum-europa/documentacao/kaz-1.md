# Campeonato Cazaque (`kaz-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/kaz-1/pacote/` e do importador `coleta/kaz-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/kaz-1.md`.

## 1. O que temos

- **Edições:** 35, de 1992 a 2026.
- **Jogos:** 7958; **gols:** 20144; **gols com autor:** 5353 (27%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 43; **artilheiros:** 32 temporadas com artilheiro (37 linhas, com empates).
- **Classificação final:** 35 temporadas; **rodada a rodada:** 24 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1289 linhas, de 69 tabelas.
- **Observação da competição:** A liga do Cazaquistão independente, desde 1992 (a Super Liga de 2002 a 2007 e a Premier Liga desde 2008), sempre no ano civil. 1992 e 1993 em dois grupos e depois os grupos do título e do rebaixamento; 2002, 2010, 2011 e 2013 a 2016 com uma 1ª fase e os grupos finais.

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-cazaque"): base dos jogos desde 2007, com data, hora (convertida do horário de Brasília para a hora local) e rodada (as edições de 1992 a 2006 vêm vazias); calendários em `data/cache/ogol-kaz-1/`. 2020: os jogos "ANU" (a tabela cancelada pela covid e os 2 do Ertis) ficam fora; 2024: os 26 "ANU" do FK Aksu, que não jogou, também (`ANU_FORA`);
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 2006, sem datas; depois, conferência jogo a jogo) e as tabelas (ordem oficial, punições, notas); as fichas dos jogos de ouro; em 2010 e 2011, a tabela da 2ª fase vem inteira, com a linha que separa os grupos ("split6"), e o importador a divide nos dois grupos;
- RSSSF: a página de cada temporada (tablesk/kaz92.html a kaz09.html, kaz2010.html a kaz2026.html, umas em UTF-16): as tabelas; de 1992 a 1994, as matrizes ("Crosstable"), como 3ª fonte dos placares da matriz da Wikipédia (`casar_cruzada`); de 1997 a 2006, os jogos rodada a rodada (a rodada e a data dos jogos da matriz, e o 3º placar quando a matriz não fecha com as tabelas: `casar_rsssf`); desde 2007, o voto na conferência do ogol e os resultados dados fora de campo ("awd", "Technical result"), e a data de cada jogo, para conferir a do ogol; a lista de campeões (kazchamp.html). Não há lista de artilheiros da liga;
- Wikipédia ru (3ª fonte da ex-URSS, parecer de 26/12/2026; `data/coleta/kaz-1/wikipedia_ru/`, as páginas que a revisão baixou): a tabela de cada temporada (a ordem nos empates em pontos, com a RSSSF: `ordem_oficial_empates`), a matriz (2011: Aktobe 1-1 Astana), a seção "Изменения" (quem saiu da liga e por quê: `NAO_REBAIXADOS`, `READMITIDOS`) e a tabela "Призёры по годам" (os artilheiros);
- transfermarkt (KAS1, saison_id = ano - 1; `data/coleta/kaz-1/transfermarkt/`, o calendário de cada temporada): a data dos jogos sem data (de 1992 a 2006, casados pelo par e pelo placar; o mando invertido do transfermarkt não dá a data) e o voto contra a data do ogol, com a RSSSF (`datas_fontes`); 11 placares de 1996, 1999 e 2006 (`CORRIGE_MATRIZ`, KAZ1-007).

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1); quando a matriz e a RSSSF concordam contra o ogol num par, o par inteiro é conferido pelo `datas.corrigir_par`: primeiro a troca de mando (o mesmo jogo visto do outro lado), só depois a de placar (2009, KAZ1-013). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. W.O. pela nota da matriz ("Match awarded.", "turned into a 0–3 win"): "awd" (`fora_de_campo`). Data do ogol: quando o transfermarkt e a RSSSF dão o mesmo dia, outro, fica o delas (o ogol dá a data da rodada nos jogos adiados), sem a hora do ogol. Rebaixado = só a zona de queda (D-18; `ZONA`, pela RSSSF e pela Wikipédia ru): quem saiu da liga fora dela (falência, desistência, fusão, expulsão, licença) não caiu (`NAO_REBAIXADOS`); quem estava na zona e ficou é "rebaixado em campo, readmitido" (`READMITIDOS`, D-18 d). Ordem: a da Wikipédia en, menos nos empates em pontos em que a RSSSF e a Wikipédia ru concordam noutra (`ordem_oficial_empates`; a trava "pontos fora de ordem" do testar_carga, com --estrito, não acusa nada). Clube com os resultados anulados (o Kokshetau em 1993, o Batyr em 2000, o Ertis em 2020): os jogos ficam fora e ele no fim da classificação, sem números. Artilheiros: só com a Wikipédia ru e a en de acordo (D-75). D-228, D-245 e D-246 (intervalo de datas e dia incerto da RSSSF): as rodadas da liga cazaque na RSSSF não têm intervalo nem dia com "?" (os colchetes de duas datas são da copa, em ida e volta). Pontos: 2 por vitória de 1992 a 1994, 3 desde 1995.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 29 tabelas, confronto direto em 14, número de vitórias em 12).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 87 tabelas fecham com os jogos e 22 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 1994, 2007.
- Temporadas com alguma tabela divergente: 1992, 1993, 1994, 1998, 2002, 2006, 2007, 2011, 2012, 2013, 2014.
- Temporadas com número de jogos diferente do turno e returno completo: nenhuma.

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 2364 | 66% | 0% | 18% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2000s | 2432 | 100% | 14% | 82% | 0% | 0% | 0% | 0% | 51% | 0.0 |
| 2010s | 1928 | 100% | 86% | 88% | 0% | 0% | 0% | 0% | 0% | 0.0 |
| 2020s | 1234 | 100% | 100% | 100% | 0% | 0% | 0% | 0% | 75% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 24 clubes
- 1993: 26 clubes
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

- pontos, saldo de gols, gols marcados: 20 temporadas
- pontos, confronto direto, saldo de gols: 9 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 9 temporadas
- pontos, número de vitórias, saldo de gols: 8 temporadas
- pontos, número de vitórias, saldo de gols; pontos acumulados com a fase regular: 4 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 3 temporadas
- jogo único; empate, jogo extra: 3 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 2000: punições: CSKA Almaty -3 pontos
- 2002: pontos oficiais da RSSSF: Aktobe, 46 (pontos da RSSSF (kaz02.html: "FK Aqtobe Lento 32 13 7 12 37-40 46", como os jogos); a tabela do grupo do título da Wikipédia troca as linhas do Aktobe e do Shakhter); Shakhter Karagandy, 43 (pontos da RSSSF (kaz02.html: "Shakhtyor Qaraghandy 32 11 10 11 45-39 43"); a tabela do grupo do título da Wikipédia troca as linhas do Aktobe e do Shakhter)
- 2003: punições: Okzhetpes -6 pontos
- 2004: punições: Zhenis -3 pontos
- 2007: pontos oficiais da RSSSF: Zhenis, 41 (41 pontos, sem punição: a RSSSF (kaz07.html), a Wikipédia ru 2007 e o transfermarkt; só a Wikipédia en tira 3 ("adjust_points"))
- 2008: punições: Shakhter Karagandy -9 pontos; Kairat -3 pontos; Zhenis -3 pontos
- 2009: punições: Vostok -3 pontos; Kazakhmys -3 pontos; Kyzylzhar -7 pontos
- 2011: punições: Vostok -3 pontos; pontos oficiais da RSSSF: Vostok, 14 (14 pontos, com a punição de 3 (Wikipédia ru 2011: "С «Востока» снято 3 очка по решению юридических органов ФФК"; RSSSF, kaz2011.html: "Vostok had 3 additional points deducted"); a Wikipédia en dá 17); pontos da 1ª fase divididos ao meio (arredondados para cima) no início do grupo do título e do de rebaixamento (a diferença fica em ajuste_pontos)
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

**Rebaixamentos:** 60 no total; quem mais caiu: Zhetysu (6), Akzhayik (6), Kaisar (5), Okzhetpes (5), Caspiy (3).

**Punições em pontos:**

- 2000: CSKA Almaty -3
- 2003: Okzhetpes -6
- 2004: Zhenis -3
- 2008: Shakhter Karagandy -9
- 2008: Kairat -3
- 2008: Zhenis -3
- 2009: Vostok -3
- 2009: Kazakhmys -3
- 2009: Kyzylzhar -7
- 2011: Vostok -3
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

- **1992 · Kyzylzhar:** 19º, fora da zona; saiu por falta de dinheiro (Wikipédia ru 1993, "Изменения": "«Металлист» (Петропавловск) — 19-е место (недостаток финансирования)"; a RSSSF, kaz92.html, só marca "Relegated" o 22º, o 23º e o 24º)
- **1993 · Okzhetpes:** desistiu no meio da temporada (D-18: desistência não é queda)
- **1996 · Caspiy:** 4º; saiu da liga depois da temporada (desistência ou rebaixamento administrativo: RSSSF, kaz96.html, "Kaynar Taldy-Kurgan, Munayshi Aktau, Tobol Kustanay, and SKIF Ordabasy Chimkent either withdrew or were relegated"; Wikipédia ru 1997: "«Мунайшы» (Актау) — 4-е место"; D-243)
- **1996 · Zhetysu:** 9º; saiu da liga depois da temporada (desistência ou rebaixamento administrativo: RSSSF, kaz96.html, "Kaynar Taldy-Kurgan, Munayshi Aktau, Tobol Kustanay, and SKIF Ordabasy Chimkent either withdrew or were relegated"; Wikipédia ru 1997: "«Кайнар» (Талдыкорган) — 9-е место"; D-243)
- **1996 · Tobol:** 11º; saiu da liga depois da temporada (desistência ou rebaixamento administrativo: RSSSF, kaz96.html, "Kaynar Taldy-Kurgan, Munayshi Aktau, Tobol Kustanay, and SKIF Ordabasy Chimkent either withdrew or were relegated"; Wikipédia ru 1997: "«Тобол» (Костанай) — 11-е место"; D-243)
- **1996 · Okzhetpes:** desistiu depois da 19ª rodada, com os jogos restantes dados por 0-3 (Wikipédia ru 1996: "«Кокше» (Кокшетау) — снялась после 19-го тура"; Wikipédia en: "As Kokshe withdrew after 18 games, the remaining 16 games were turned into a 0–3 win for the opponents"; D-239)
- **2003 · Okzhetpes:** desistiu em 14/10/2003 por falta de dinheiro, com os jogos restantes dados por 0-3 (RSSSF, kaz03.html: "On October 14, they withdrew due to lack of finances and all remaining matches are awarded 0-3 against them"); jogou 2004: a federação admitiu os 17 clubes de 2003 (Wikipédia ru 2004: "были допущены все 17 команд Суперлиги-2003")
- **2020 · Irtysh Pavlodar:** desistiu no meio da temporada (D-18: desistência não é queda; a RSSSF, kaz2020.html, o marca "Relegated"; Wikipédia ru 2021: "«Иртыш» (Павлодар) — снялся с чемпионата")
- **2022 · Taraz:** 12º, fora da zona; desistiu de 2023 por motivo financeiro (Wikipédia ru 2023, "Изменения": "«Тараз» (Тараз) — отказ от участия по финансовым причинам"; a RSSSF, kaz2022.html, só marca "Relegated" o Turan e o Akzhayik; a Wikipédia en marca "R" sem nota)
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

### Rebaixados em campo e readmitidos (`READMITIDOS`)

- **1995 · Shakhter-Bulat:** manteve a vaga por decisão da federação (Wikipédia ru 1996: "По решению федерации футбола место в Высшей лиге сохранили: «Булат» (Темиртау) — 15-е место")
- **1995 · Caspiy:** manteve a vaga por decisão da federação (Wikipédia ru 1996: "По решению федерации футбола место в Высшей лиге сохранили: ... «Мунайшы» (Актау) — 16-е место")
- **1996 · Shakhter-Bulat:** ficou na liga (RSSSF, kaz96.html: "It would seem that Bulat Temirtau were not relegated after all")
- **1999 · Zhetysu:** manteve a vaga por decisão da federação (Wikipédia ru 2000: "Решением федерации футбола место в Высшей лиге сохранили: «Жетысу» (Талдыкорган) — 15-е место")
- **2003 · Akzhayik:** a federação admitiu em 2004 os 17 clubes de 2003 (Wikipédia ru 2004: "Решением ФСК для участия в Суперлиге-2004 были допущены все 17 команд Суперлиги-2003")
- **2006 · Kaisar:** a federação admitiu em 2007 15 dos 16 clubes de 2006 (Wikipédia ru 2007: "Решением ФФК для участия в Суперлиге-2007 были допущены 15 команд Суперлиги-2006")
- **2007 · Okzhetpes:** ficou com a vaga do Ekibastuzets, expulso (Wikipédia en 2007: "Ekibastuzets were expelled from the Premier League for Match fixing, and as a result Okzheptes spared relegation")
- **2008 · Kyzylzhar:** ficou na liga pelas saídas do Kairat e do FK Astana e pela fusão do MegaSport com o FK Almaty (RSSSF, kaz08.html: "Yesil-Bogatyr, Atirau and Vostok remained in the league because of the developments explained in [*1] and [*2]")
- **2008 · Atyrau:** ficou na liga pelas saídas do Kairat e do FK Astana e pela fusão do MegaSport com o FK Almaty (RSSSF, kaz08.html: "Yesil-Bogatyr, Atirau and Vostok remained in the league because of the developments explained in [*1] and [*2]")
- **2008 · Vostok:** ficou na liga pelas saídas do Kairat e do FK Astana e pela fusão do MegaSport com o FK Almaty (RSSSF, kaz08.html: "Yesil-Bogatyr, Atirau and Vostok remained in the league because of the developments explained in [*1] and [*2]")
- **2009 · Okzhetpes:** o Vostok caiu no lugar dele (RSSSF, kaz09.html: "Vostok were relegated instead of Oqjetpes"; a Wikipédia ru 2010 diz que o Vostok foi excluído e o Okzhetpes ficou com a vaga)

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2015 · Atyrau · Zhetysu · 2015-06-24:** [3, 0] W.O. dado ao Atyrau; em campo, 1-2, o placar do ogol (RSSSF, kaz2015.html: "Atirau awd Jetisu [awarded 3-0, originally 1-2]"; a matriz e a tabela da Wikipédia contam o 3-0)
- **2014 · Aktobe · Kairat · 2014-11-01:** [3, 0] W.O. dado ao Aktobe; em campo, 1-0, o placar do ogol e da matriz da Wikipédia (RSSSF, kaz2014.html, grupo do título: "Aqtöbe awd Qayrat [awarded 3-0, originally 1-0]"); as tabelas da RSSSF e da Wikipédia ru contam os gols do 3-0 (Aktobe 54-31, Kairat 58-33), a da Wikipédia en os de campo
- **2026 · Altai · Kyzylzhar · 2026-08-08:** [3, 0] W.O. dado ao Altai; em campo, 2-2, o placar da matriz da Wikipédia ("DA" no ogol, sem placar) (RSSSF, kaz2026.html: "Altai 3-0 Qyzyljar [Technical result. Original score (2-2) canceled"; as tabelas da Wikipédia e da RSSSF contam o 3-0)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **1992:** grupo B: a tabela da Wikipédia dá ao CSKA Almaty 23 jogos (são 24, como na RSSSF; daí os 155 jogos esperados pela tabela dela); Ekibastuzets x Shakhter: as duas tabelas dão ao Ekibastuzets 35 gols e ao Shakhter 17 sofridos, um a mais que as matrizes (a da Wikipédia e a da RSSSF, de acordo nos dois jogos do par) / grupos finais: as matrizes da Wikipédia e da RSSSF só têm os jogos contra o outro grupo, e incompletas (45 dos 48 do grupo de rebaixamento); a classificação usa as tabelas publicadas (ULTIMA_FASE)
- **1996:** Shakhter Karagandy 4-0 Okzhetpes: o transfermarkt dá 3-0 em 03/11/1996, depois da desistência do Kokshe (um dos 16 W.O.); as tabelas publicadas da Wikipédia en e da RSSSF contam o 4-0 da matriz (com o 3-0 elas pioram: KAZ1-007): fica o 4-0, sem a marca de W.O.
- **1993:** grupo de rebaixamento: a tabela da Wikipédia dá ao Zhetysu 23 jogos (são 24, como na RSSSF; daí os 155 jogos esperados pela tabela dela)
- **2007:** Zhenis (o FK Astana de 1964): a Wikipédia en dá a punição de 3 pontos ("adjust_points"); a RSSSF (kaz07.html), a Wikipédia ru e o transfermarkt dão 41, sem ela: ficam os 41 (KAZ1-011)
- **2008:** Vostok, expulso depois da 25ª rodada (os jogos restantes dados por 0-3 contra ele), fica em último na ordem oficial, abaixo de clubes com menos pontos (Wikipédia: posição "—"; RSSSF, kaz08.html: "-.Vostok Öskemen")
- **2011:** Aktobe x Astana (10/09/2011, grupo do título): o ogol e a matriz da Wikipédia en dão 1-0; a matriz da Wikipédia ru dá 1-1, como contam as tabelas da Wikipédia en, da RSSSF e da ru: fica o 1-1 (KAZ1-009) / Vostok: 14 pontos, com a punição de 3 da Wikipédia ru e da RSSSF; a Wikipédia en dá 17 (KAZ1-012)

## 8. O que não deu para coletar

- **Datas de 1992 a 1996:** o ogol não tem os jogos, a matriz da Wikipédia não tem datas e a RSSSF não dá o dia; o transfermarkt dá a data de quase todos (casados pelo par e pelo placar), menos os que ele tem com o mando invertido (1992 a 1996), os da 2ª fase de 1992 e 1993 que ele mistura com a 1ª, e os que dariam a um clube dois jogos no mesmo dia (ocorrências de cada temporada).
- **Autores dos gols e cartões:** a ESPN e o football-data não têm a liga; a RSSSF traz os autores de 1997 a 2007 e de 2022 a 2026 (fonte possível para depois).
- **Matrizes que não fecham com as tabelas (1992 a 1995, 2002):** sem rodadas da RSSSF (ou com poucas), a classificação final fica com os números publicados nos clubes em que a soma dos jogos não fecha (observação na linha). 1996, 1999 e 2006 fecham com os 11 placares do transfermarkt (KAZ1-007); em 2006 sobra o Ekibastuz na tabela da RSSSF ("6-10-16", erro de digitação: as outras dão 6-8-16).

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Datas: de 1992 a 2006 o ogol não tem os jogos e a matriz da Wikipédia não tem datas. A RSSSF dá o dia de parte das rodadas desde 1997; de 1992 a 1996 não há nem as rodadas. O transfermarkt (fonte nova, parecer de 26/12/2026) dá a data de cerca de 2.100 jogos, casados pelo par e pelo placar. Ficam sem data 795 jogos: os da 2ª fase de 1992 e 1993 (o transfermarkt os mistura com a 1ª), os que ele tem com o mando invertido (1992 a 1996), os 15 W.O. do Kokshe em 1996 (não houve jogo; a data marcada fica na observação) e os que dariam a um clube dois jogos no mesmo dia. Sem hora antes de 2007; a de depois é a do ogol, convertida do horário de Brasília para a hora local (a de Almaty). Ficam sem hora 4 jogos com a hora que o ogol põe quando não a tem e os jogos com a data do ogol trocada pela do transfermarkt e da RSSSF.
- Autores dos gols só de 2000 a 2007 e de 2022 a 2026 (rodadas da RSSSF) e nos 3 jogos de ouro (fichas da Wikipédia). Não há cartões: a ESPN e o football-data não têm a liga. As rodadas de 1997 a 1999 têm os autores em outro formato ("Antonov'54"), que ficou sem leitor. A RSSSF não tem a lista de artilheiros da liga. Os artilheiros (D-75) vêm da Wikipédia ru ("Призёры по годам") e da en de acordo: 37 em 32 temporadas. Ficam sem artilheiro 1998 (a ru dá 23 gols ao Litvinenko, a en 14), 2013 (a ru dá o artilheiro por dois clubes) e 2026 (a ru ainda não tem).
- Matrizes que não fecham com as tabelas, sem 3ª fonte jogo a jogo: a 2ª fase de 2002 e um gol em 1992, 1994 e 1998. Nesses clubes, a classificação fica com os números publicados. 1996, 1999 e 2006 fecham com 11 placares do transfermarkt (KAZ1-007). Em 2006 sobra o Ekibastuz na tabela da RSSSF ("6-10-16", erro de digitação). Em 2011, Aktobe x Astana (10/09) fica 1-1 pela matriz da Wikipédia ru, como contam as tabelas (KAZ1-009).
- Fora do escopo (decisão do Guilherme, 23/12/2026): o campeonato da RSS Cazaque (1936 a 1991), as barragens com a 1ª Liga e 2027.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 2007 (as edições de 1992 a 2006 vêm vazias), conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF. Desde 26/12/2026, o "2 fontes contra 1" (a matriz e a RSSSF de acordo contra o ogol) passa pelo datas.corrigir_par: primeiro a troca de mando, só depois a de placar. Em 2009, os pares Tobol x Vostok e Atyrau x Shakhter ficam com o mando trocado, não o placar (KAZ1-013). A data do ogol sai quando o transfermarkt e a RSSSF dão o mesmo dia, diferente (datas.data_por_fontes: 27 jogos de 2007 a 2025, KAZ1-014). Antes de 2007 a base é a matriz, com a rodada, a data e o 3º placar das rodadas da RSSSF (1997 a 2006: casar_rsssf); o jogo sem data recebe a data do transfermarkt (KAZ1-017). De 1992 a 1994 entram as matrizes da RSSSF (casar_cruzada). 2016 fica na matriz, com as datas do ogol, porque o calendário dele troca jogos entre as fases. A Wikipédia ru é a 3ª fonte (tabelas, matriz, "Изменения" e artilheiros). Pontos: 2 por vitória até 1994 e 3 desde 1995.
- Formatos: 1992 e 1993 em grupos A e B, e depois o grupo do título e o de rebaixamento (ULTIMA_FASE). Em 1992 os grupos levam o confronto do grupo da 1ª fase; em 1993 recomeçam do zero. 1993 tem 26 clubes: o Kokshetau (Okzhetpes) desistiu depois da 8ª rodada, com os resultados anulados, e fica no fim, sem números (KAZ1-020). Em 2002, 2010, 2011 e 2013 a 2016 há 1ª fase e grupos finais. Em 2010 e 2011 a tabela da 2ª fase com "split6" é dividida em dois grupos. A metade dos pontos vale em 2011 e de 2013 a 2016. Os jogos de ouro (1997, 2000, 2008) estão na fase "Desempate". 2020 foi interrompida, tem o Kairat como campeão e teve rebaixamento. Os "ANU" do ogol ficam fora em 2020 e em 2024 (o FK Aksu, que não jogou).
- Corrigido com fonte: 2008 (o Vostok expulso, com 0-3 nos jogos restantes; o Shakhter 2-1 Vostok anulado; dois W.O. do MegaSport revogados), 2012 (dois placares), 2015, 2019 (duas datas), 2023 e 2026 (W.O. e um jogo repetido pelo ogol). Pontos da RSSSF: 2002 (a Wikipédia troca as linhas do Aktobe e do Shakhter), 2012 (Akzhayik com -3) e 2013 (a punição do Irtysh). Parecer de 26/12/2026: 11 placares do transfermarkt em 1996, 1999 e 2006 (KAZ1-007); 2011 Aktobe 1-1 Astana pela matriz da ru (KAZ1-009); o W.O. de 2014 Aktobe x Kairat com os gols do 3-0, como a RSSSF e a ru (DECIDIDOS, KAZ1-016); Kyzylzhar e Okzhetpes de 2002 com os números publicados (KAZ1-010); Zhenis 2007 com 41 pontos e Vostok 2011 com 14 (KAZ1-011, KAZ1-012). W.O. pela nota da matriz em 11 jogos de 1996, 1999 e 2001, e os 8 do Kokshe depois da desistência em 1996 (fora_de_campo e WO_DESISTENTE). Nos empates em pontos vale a ordem da RSSSF e da ru: 2004 (Ordabasy 13º) e 2021 (Aktobe 6º) (KAZ1-001, KAZ1-002). Rebaixado = só a zona (ZONA; D-18): não caíram o Kyzylzhar de 1992, o Caspiy, o Zhetysu e o Tobol de 1996 (D-243) e o Taraz de 2022. NAO_REBAIXADOS tem 27 saídas com o motivo, e READMITIDOS os 11 que ficaram na zona (D-18 d).
- Identidade 1 (23/12/2026): 43 clubes. Os dois FK Astana ficam separados: o de 1964 é o Zhenis, o de 2009 é o Astana. O CSKA Kairat liga ao CSKA Almaty. Pela exceção aprovada, o Zhiger fica à parte do Ordabasy como "Zhiger (Shymkent)". "Dostyk (Almaty)" é o de 1993. Pela D-230 (26/12/2026, refundação = outro clube): o time de Shortandy/Stepnogorsk de 1997 a 1999 (Avtomobilist, Khimik, Akmola) é o "Akmola (Stepnogorsk)", rebaixado em 1999 (D-239, KAZ1-005); o Elimai de 2024 a 2026 é o "Elimai" (D-233, KAZ1-021). O Altai de Oskemen aparece como "Altai (Oskemen)" (D-35, KAZ1-015). O Okzhetpes (Kokshetau) jogou 1993 e desistiu depois da 8ª rodada (KAZ1-020); o Azhar de 1993 é o Zenit de 1992, rebaixado em campo e readmitido.

## 10. Arquivos

- Código: `coleta/kaz-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_kaz.py`.
- Fontes baixadas: `data/coleta/kaz-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-kaz-1/`.
- Pacote: `data/coleta/kaz-1/pacote/`; relatório: `docs/coleta/kaz-1.md`.
- Refazer do zero: `python coleta/kaz-1/baixar.py ...` (ver o docstring), `python coleta/kaz-1/importar.py`, `python coleta/comum-europa/testar_carga.py kaz-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

