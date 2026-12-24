# Campeonato Bielorrusso (`blr-1`) — documentação

Gerado por `python coleta/comum-europa/documentar.py` a partir do pacote `data/coleta/blr-1/pacote/` e do importador `coleta/blr-1/importar.py`. O relatório da importação, com as ocorrências temporada a temporada, está em `docs/coleta/blr-1.md`.

## 1. O que temos

- **Edições:** 36, de 1992 a 2026.
- **Jogos:** 7713; **gols:** 19619; **gols com autor:** 10753 (55%); **cartões:** 0; **jogos com estatísticas** (chutes, faltas, escanteios): 0.
- **Clubes:** 45; **artilheiros:** 35 temporadas com artilheiro (38 linhas, com empates).
- **Classificação final:** 36 temporadas; **rodada a rodada:** 32 temporadas.
- **Tabelas publicadas guardadas para conferência:** 1128 linhas, de 72 tabelas.
- **Observação da competição:** A Vysheyshaya Liga da Bielorrússia independente, desde 1992: a primavera de 1992, outono-primavera de 1992/93 a 1994/95, o outono de transição de 1995 e ano civil desde 1996. 2022 sem campeão (título cassado).

## 2. Fontes e regras

**Fontes:**

- ogol (zerozero, "liga-bielorrussa"): base dos jogos desde 1999, com data, hora (a do ogol, que vem no horário de Brasília, convertida para a local; a que cai no dia seguinte fica sem hora) e rodada; as edições de 1992 a 1998 vêm vazias (e há uma "1995" só para 1994/95 e o outono de 1995). Calendários em `data/cache/ogol-blr-1/`;
- Wikipédia (en): a matriz de resultados (base dos jogos de 1992 a 1998; nas outras, conferência jogo a jogo; em 2025 o placar vem com o sinal de menos, "0−1") e as tabelas (ordem oficial, punições, notas); os desempates de 2002 e 2004, das fichas;
- RSSSF: a página de cada temporada (tablesw/witr92.html; witr93, witr94 e witr95 = 1992/93, 1993/94 e 1994/95; witr95b = o outono de 1995; witr96 a witr2026): as tabelas e, desde o outono de 1995, os jogos rodada a rodada (a rodada, a data desde 1997, o 3º placar quando a matriz não fecha com as tabelas, `casar_rsssf`, e os autores dos gols quando a conta fecha com o placar: 1997, 1999 a 2006, as 7 primeiras rodadas de 2007 e desde 2018); desde 1999, voto na conferência do ogol (e, em 2012, a tabela cruzada); a lista de campeões (witrchamp.html) e a de artilheiros (witrtops.html). As páginas vêm em ASCII ou cp1252, em UTF-16 (2010 a 2016) e em UTF-8 com o BOM (desde 2018): `texto_rsssf` lê as três; os nomes vêm em russo transliterado até 1999 e depois em bielorrusso (desde 2018 no alfabeto latino bielorrusso, "Šachcior", "BielŠyna").

**Regras da importação:** cada tabela publicada (Wikipédia e RSSSF, casadas pelo nome e pelos números) é comparada com a tabela calculada dos jogos. Placar do ogol diferente da matriz da Wikipédia: as trocas pela matriz só ficam quando melhoram a conferência da temporada inteira (trava do isr-1). Placar da matriz diferente da RSSSF (anos sem ogol): fica a RSSSF só quando fecha melhor com as tabelas. Rebaixado = clube que não está na 1ª divisão na temporada seguinte, depois de buscar o motivo (D-18: fusão, desistência, dissolução e exclusão não são queda; `NAO_REBAIXADOS`, com a fonte); em 2026, a marca da Wikipédia (não há liga de 2027 nas fontes). Os resultados anulados do Dinamo-93 Minsk em 1998 ficam fora do pacote, como na tabela oficial (`FORA_ANULADOS`), com a nota na edição. W.O. e resultados de tribunal com a marca "awd" (`DECIDIDOS`, `WO_MATRIZ`, `WO_DA`). O Shakhtyor x Belshina da 30ª rodada de 2022 vale derrota para os dois, sem placar, com o 4-1 de campo na observação (`DERROTA_DOIS_OGOL`). Pontos: 2 por vitória até 1994/95; 3 desde o outono de 1995.

**Desempate:** o critério calculado que reproduz a ordem oficial (saldo em 17 tabelas, confronto direto em 13, número de vitórias em 7, número de vitórias e depois o confronto direto em 3).

## 3. Conferência

- Cada temporada é comparada com as tabelas publicadas (RSSSF, Wikipédia): 72 tabelas fecham com os jogos e 8 divergem (divergência sempre explicada no relatório).
- Temporadas em que nenhuma tabela publicada fecha: 2022.
- Temporadas com alguma tabela divergente: 1992/93, 2001, 2009, 2013, 2018, 2020, 2022.
- Temporadas com número de jogos diferente do turno e returno completo: 2020 (240 de 239).

## 4. Cobertura de cada campo, por década

Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols).

| Década | Jogos | data | hora | rodada | estádio | público | árbitro | estatísticas | gols c/ autor | cartões/jogo |
|---|---|---|---|---|---|---|---|---|---|---|
| 1990s | 1922 | 18% | 0% | 55% | 0% | 0% | 0% | 0% | 28% | 0.0 |
| 2000s | 2054 | 100% | 39% | 100% | 0% | 0% | 0% | 0% | 74% | 0.0 |
| 2010s | 2087 | 99% | 95% | 94% | 0% | 0% | 0% | 0% | 22% | 0.0 |
| 2020s | 1650 | 99% | 99% | 100% | 0% | 0% | 0% | 0% | 99% | 0.0 |

## 5. Formato do campeonato ao longo do tempo

**Número de clubes:**

- 1992: 16 clubes
- 1992/93: 17 clubes
- 1993/94 a 1997: 16 clubes
- 1998: 15 clubes
- 1999 a 2000: 16 clubes
- 2001 a 2002: 14 clubes
- 2003 a 2004: 16 clubes
- 2005 a 2007: 14 clubes
- 2008: 16 clubes
- 2009: 14 clubes
- 2010 a 2011: 12 clubes
- 2012: 11 clubes
- 2013 a 2014: 12 clubes
- 2015: 14 clubes
- 2016 a 2022: 16 clubes
- 2023: 15 clubes
- 2024 a 2026: 16 clubes

**Pontos por vitória:**

- 1992 a 1994/95: 2
- 1995 a 2026: 3

**Nome oficial:**

- 1992 a 2026: Vysheyshaya Liga da Bielorrússia

**Temporadas com mais de uma fase ou fora dos pontos corridos:**

- 2002: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2004: Liga (liga, pontos_corridos); Desempate (mata_mata, jogo_unico)
- 2013: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)
- 2014: Fase regular (liga, pontos_corridos); Grupo do título (grupos, pontos_corridos); Grupo de rebaixamento (grupos, pontos_corridos)

**Critério de desempate** (o que reproduz a ordem oficial em cada temporada):

- pontos, saldo de gols, gols marcados: 14 temporadas
- pontos, confronto direto, saldo de gols: 12 temporadas
- pontos, número de vitórias, saldo de gols: 7 temporadas
- pontos, número de vitórias, confronto direto, saldo de gols: 3 temporadas
- pontos, saldo de gols, gols marcados; pontos acumulados com a fase regular: 3 temporadas
- jogo único; empate, jogo extra: 2 temporadas
- pontos, confronto direto, saldo de gols; pontos acumulados com a fase regular: 1 temporadas

**Observações das edições** (formato, punições, casos especiais):

- 1992/93: a tabela da RSSSF (witr93.html) dá ao Neman Grodno 25 gols sofridos e ao Torpedo Minsk 27 marcados, 2 a menos que a matriz e a tabela da Wikipédia, que concordam entre si; sem outra fonte jogo a jogo, ficam os números da Wikipédia
- 1998: resultados anulados, fora do pacote: Dinamo-93 Minsk (o Dinamo-93 Minsk foi dissolvido e saiu do campeonato depois de 15 rodadas, e os resultados dele foram anulados (RSSSF, witr98.html: "Dinamo-93 Minsk were excluded at the half-way stage and record expunged: 15 4 6 5 19-23 18", e "[annulled]" nos jogos; Wikipédia: "They were excluded from the final table and their results were annulled"); os 15 jogos ficam fora, como na tabela oficial (escopo aprovado em 23/12/2026))
- 2002: punições: Belshina Bobruisk -3 pontos
- 2013: punições: Belshina Bobruisk -6 pontos; pontos oficiais que a tabela da Wikipédia não traz: Belshina Bobruisk, 47 (6 pontos a menos, tirados pela federação em 06/11/2013 por não cumprir obrigações financeiras (RSSSF, witr2013.html: "Belshyna 6 points deducted"; Wikipédia em russo, "Чемпионат Беларуси по футболу 2013": "6 очков сняты за невыполнение финансовых обязательств"); a tabela da Wikipédia em inglês não traz a punição)
- 2017: punições: Isloch Minsk Raion -7 pontos; Naftan Novopolotsk -5 pontos
- 2022: sem campeão: o título do Shakhtyor Soligorsk, 1º em campo, foi cassado em 11/05/2023 por manipulação de resultados, e a federação declarou que não houve campeão; a prata do Energetik-BGU (o SKA-1938) também foi cassada (RSSSF, witrchamp.html: "the top-2 finishers of the 2022 season were both found guilty of match fixing and the championship title of Shakhtsyor was revoked"; witr2022.html: "Disqualified" nos dois; escopo aprovado em 23/12/2026); a classificação fica na ordem de campo, com o Shakhtyor em 1º
- 2023: punições: Shakhtyor Soligorsk -35 pontos; SKA-1938 Minsk -23 pontos; Belshina Bobruisk -11 pontos
- 2024: punições: Shakhtyor Soligorsk -20 pontos
- 2025: punições: Vitebsk -3 pontos

## 6. Campeões, rebaixados e punições

**Títulos:**

- BATE Borisov: 15
- Dinamo Minsk: 9
- Shakhtyor Soligorsk: 3
- Slavia Mozyr: 2
- Maxline Vitebsk: 2
- Dnepr Mogilev: 1
- Belshina Bobruisk: 1
- Gomel: 1
- Dynamo Brest: 1
- Sem campeão: 2022

**Rebaixamentos:** 60 no total; quem mais caiu: Belshina Bobruisk (5), Gomel (4), Vitebsk (4), Dnepr Mogilev (4), Lida (3).

**Punições em pontos:**

- 2002: Belshina Bobruisk -3
- 2013: Belshina Bobruisk -6
- 2017: Isloch Minsk Raion -7
- 2017: Naftan Novopolotsk -5
- 2023: Shakhtyor Soligorsk -35
- 2023: SKA-1938 Minsk -23
- 2023: Belshina Bobruisk -11
- 2024: Shakhtyor Soligorsk -20
- 2025: Vitebsk -3

## 7. Correções e decisões (com o motivo)

Registradas em `coleta/blr-1/importar.py`; cada uma também aparece no relatório, na temporada.

### Fora da temporada seguinte sem ter sido rebaixado (`NAO_REBAIXADOS`)

- **1997 · Ataka Minsk:** desistiu depois da temporada; não houve rebaixamento (RSSSF, witr97.html: "after the season Dnepr and Transmash merged into Dnepr-Transmash Mogilyov, while Ataka-Aura apparently withdrew; therefore no teams were relegated")
- **1997 · Transmash Mogilev:** fundiu-se com o Dnepr Mogilev no Dnepr-Transmash; não houve rebaixamento (RSSSF, witr97.html: "after the season Dnepr and Transmash merged into Dnepr-Transmash Mogilyov ... therefore no teams were relegated")
- **2004 · Torpedo Minsk:** 6º; perdeu o patrocínio e acabou antes de 2005 (RSSSF, witr05.html: "Tarpeda-SKA Minsk have ceased to be due to lack of financing"; Wikipédia: "lost financial support from their sponsor in early 2005 ... had to relegate to Second League")
- **2017 · Krumkachy Minsk:** excluído em março de 2018, antes da temporada, por não entregar os documentos da licença e não pagar os salários (RSSSF, witr2018.html: "Tarpeda Minsk replaced Krumkachy Minsk who were excluded in March 2018 after missing several deadlines for providing licensing documents and paying salary debts")
- **2018 · Luch Minsk:** fundiu-se com o Dnepr Mogilev no Dnyapro Mogilev, que jogou a 1ª divisão de 2019 (RSSSF, witr2018.html: "in March 2019, Luch Minsk merged with Dnyapro Mahilyou into Dnyapro Mahilyou, thus enabling the Mahilyou club to remain at the top level")
- **2018 · Dnepr Mogilev:** 16º, na zona de rebaixamento, mas fundiu-se com o Luch Minsk no Dnyapro Mogilev (outro artigo da Wikipédia), que ficou na 1ª divisão de 2019 (RSSSF, witr2018.html: "in March 2019, Luch Minsk merged with Dnyapro Mahilyou into Dnyapro Mahilyou, thus enabling the Mahilyou club to remain at the top level")
- **2019 · Torpedo Minsk:** desistiu no meio da temporada, por problemas financeiros, com os jogos restantes dados por 0-3 contra ele (RSSSF, witr2019.html: "Tarpeda Minsk withdrew halfway the season for financial reasons; all remaining matches were awarded 0-3 losses against them")
- **2020 · Gorodeya:** dissolvido no inverno, depois da saída do patrocinador (RSSSF, witr2021.html: "FC Haradzieja were disbanded in winter due to withdrawal of their main sponsor")
- **2021 · Football Center Brest:** o Rukh Brest desistiu antes de 2022, por problemas financeiros (RSSSF, witr2022.html: "Ruch Brest withdrew due to financial troubles, replaced with Dniapro")
- **2021 · Sputnik Rechitsa:** desistiu depois da 15ª rodada e foi dissolvido, com os jogos do returno dados por 0-3 contra ele (RSSSF, witr2021.html: "They withdrew after Round 15, in all the second half matches they are to be awarded 0-3 defeats"; "Withdrew and disbanded")

### Observações na classificação final (`OBS_CLASSIF`)

- **2022 · Shakhtyor Soligorsk:** 1º em campo; o título foi cassado em 11/05/2023 por manipulação de resultados, e a federação declarou que não houve campeão de 2022 (RSSSF, witr2022.html: "Disqualified"; escopo aprovado em 23/12/2026)
- **2022 · SKA-1938 Minsk:** 2º em campo (o Energetik-BGU); a prata foi cassada por manipulação de resultados (RSSSF, witr2022.html: "Disqualified")

### Jogos que valeram derrota para os dois (`DERROTA_DOIS_OGOL`)

- **8553004:** o Shakhtyor x Belshina da 30ª rodada de 2022 (4-1 em campo) virou derrota técnica para os dois, por manipulação de resultados (RSSSF, witr2022.html: "Šachcior -/- BielŠyna [Technical defeat both teams for match-fixing. Original score (4-1) canceled"); a tabela da RSSSF conta a derrota para os dois, a da Wikipédia o 4-1 (escopo aprovado em 23/12/2026, como o APOEL x Omonia de 2008/09 no cyp-1)

### Jogos decididos fora de campo, com o placar oficial dado à mão (`DECIDIDOS`)

- **2016 · Isloch Minsk Raion · Dynamo Brest · 2016-04-30:** [0, 3] resultado mudado pela federação, depois da investigação de manipulação de resultados; em campo, 2-4, o placar do ogol (RSSSF, witr2016.html: "Isloch awd Dynama-Brest [awarded 0-3; originally 2-4]"; nota da matriz da Wikipédia: "originally ended 2–4 and was later changed to 0–3 as a result of match fixing investigation")
- **2020 · Slutsk · Smolevichi · 2020-11-28:** [0, 3] W.O. dado ao Smolevichi: o Slutsk estava em quarentena pela covid e o jogo da 30ª rodada não foi disputado ("ANU" no ogol, sem placar; "–" na matriz da Wikipédia); RSSSF, witr2020.html: "Sluck 0-3 Smaliavičy [Technical result. FC Sluck are on a coronavirus lockdown"; a tabela da RSSSF conta o 0-3, a da Wikipédia dá 29 jogos aos dois
- **2023 · Naftan Novopolotsk · Smorgon · 2023-09-24:** [3, 0] W.O. dado ao Naftan; em campo, 2-2, o placar do ogol e da matriz da Wikipédia (RSSSF, witr2023.html: "Naftan 3-0 FC Smarhoń [Technical result. Original score (2-2) canceled"; as tabelas da Wikipédia e da RSSSF contam o 3-0)

### Divergências entre fontes já explicadas (`EXPLICACOES`)

- **2000:** a matriz da Wikipédia inverte o mando do par Belshina x Lokomotiv-96 (o FC Vitebsk): dá Belshina 0-2 e Vitebsk 0-3; o ogol e a RSSSF dão Belshina 3-0 Lokomotiv-96 na 2ª rodada (witr00.html, com os autores do Belshina) e Lokomotiv-96 2-0 Belshina na 17ª (a RSSSF repete a 17ª rodada com esse par invertido, "Belshyna 0-2 Lakamatyu-96"); fica o ogol, e as tabelas não mudam
- **2012:** nos três jogos em que o ogol diverge da matriz da Wikipédia (o mando de Gomel x Naftan e Naftan x Gomel, o placar do Dynamo Brest x Slavia do 3º turno), a tabela cruzada da RSSSF (witr2012.html, sem as rodadas) dá o mesmo que a matriz: Gomel 0-0 Naftan e Naftan 0-1 Gomel nos dois primeiros turnos, Brest 2-0 Slavia no 3º
- **2013:** a tabela da RSSSF dá ao Belshina 47 pontos, com os 6 tirados pela federação em 06/11/2013; a da Wikipédia em inglês dá 53, sem a punição; a classificação fica com os 47 (PONTOS_OFICIAIS, confirmados pela Wikipédia em russo), e o Belshina segue em 7º
- **2006:** Shakhtyor e MTZ-RIPA (o Partizan) empataram em pontos (51), vitórias (16) e no confronto direto (2-0 e 1-3); o Shakhtyor fica em 3º pelo gol fora de casa no confronto (RSSSF, witr06.html: "1 ag" e "0 ag"), critério que o cálculo não tem; a ordem é a oficial
- **2020:** o Slutsk x Smolevichi da 30ª rodada não foi jogado (o Slutsk em quarentena) e valeu 0-3 para o Smolevichi: a tabela da RSSSF conta o W.O., a da Wikipédia deixa os dois com 29 jogos (o pacote fica com a RSSSF)
- **2022:** a tabela da Wikipédia conta o 4-1 de campo do Shakhtyor x Belshina da 30ª rodada (o Shakhtyor com 20 vitórias, 55-17 e 65 pontos); a da RSSSF e o pacote, a derrota para os dois (19 vitórias e 62 pontos), como o escopo aprovado. A RSSSF ainda conta 3 gols contra cada um nesse jogo (o Shakhtyor 51-19, o Belshina 36-49); o pacote grava a derrota para os dois sem gols (plano de coleta, 2.2), e os gols sofridos dos dois ficam 3 abaixo dela
- **2024:** o Shakhtyor Soligorsk (16º e último, com 20 pontos a menos pela manipulação de resultados de 2022) caiu em campo (RSSSF, witr2024.html: "Relegated"); a Wikipédia não lhe põe a marca porque o clube acabou depois da temporada ("folded after being excluded due to financial issues")

### Edições sem título oficial (`SEM_TITULO`)

- **2022:** o título do Shakhtyor Soligorsk, 1º em campo, foi cassado em 11/05/2023 por manipulação de resultados, e a federação declarou que não houve campeão; a prata do Energetik-BGU (o SKA-1938) também foi cassada (RSSSF, witrchamp.html: "the top-2 finishers of the 2022 season were both found guilty of match fixing and the championship title of Shakhtsyor was revoked"; witr2022.html: "Disqualified" nos dois; escopo aprovado em 23/12/2026); a classificação fica na ordem de campo, com o Shakhtyor em 1º

## 8. O que não deu para coletar

- **Datas de 1992 a 1998:** o ogol não tem os jogos, a matriz da Wikipédia não tem datas e a RSSSF não tem datas de 1992 a 1996 (de 1992 a 1994/95, nem as rodadas); em 1997, só a faixa de dias de cada rodada (fica a data só nas rodadas de um dia), e em 1998 só parte das rodadas tem a data.
- **Autores dos gols:** a RSSSF não tem os autores de 1992 a 1996, de 1998, de 2007 depois da 7ª rodada nem de 2008 a 2017; nos outros anos, ficam só os jogos em que a conta fecha com o placar. Sem a ESPN, sem cartões.
- **Datas de 2011 e 2012 na RSSSF:** as páginas só têm a tabela e a tabela cruzada; as datas e as rodadas são as do ogol.

## 9. Pendências

- nenhuma em aberto na coleta.

**Limites de fonte (fechados):** nenhuma fonte em lote tem o dado; só volta com uma fonte nova.

- Sem datas de 1992 a 1998: o ogol não tem esses jogos (as edições vêm vazias), a matriz da Wikipédia não tem datas e a RSSSF não dá o dia de 1992 a 1996 (de 1992 a 1994/95, nem as rodadas); em 1997 só vem a faixa de dias de cada rodada, e a data fica só nas rodadas de um dia, e em 1998 só parte das rodadas tem a data.
- Autores dos gols só pelas rodadas da RSSSF (1997, 1999 a 2006, as 7 primeiras rodadas de 2007 e desde 2018) e pelas fichas dos dois desempates, e só quando a conta fecha com o placar; de 1992 a 1996, em 1998, no resto de 2007 e de 2008 a 2017 a RSSSF não os traz. Não há cartões: a ESPN e o football-data não têm a liga.
- 2022: o Shakhtyor x Belshina da 30ª rodada fica como derrota para os dois, sem gols (plano de coleta, 2.2); a RSSSF conta 3 gols contra cada um e a Wikipédia conta o 4-1 de campo, e as duas tabelas ficam divergentes nesses dois clubes. Erros de digitação de uma das tabelas, com a outra fechando com os jogos: 1992/93, 2001 e 2018 na RSSSF e 2009 na Wikipédia. Em 2020 a Wikipédia não conta o 0-3 do Slutsk x Smolevichi (o Slutsk em quarentena), que a RSSSF conta.
- Fora do escopo (decisão do Guilherme, 23/12/2026): a liga da RSS da Bielorrússia (1922 a 1991), as barragens com a 1ª Liga e 2027. Os jogos anulados do Dinamo-93 Minsk em 1998 ficam fora, como na tabela oficial.
- Sem hora de 1999 a 2004 e em metade de 2005: a hora que o ogol dá (19:00 de Brasília) cai depois da meia-noite em Minsk, é a do jogo sem horário, e fica sem hora. Desde 2005, a hora é a do ogol convertida para a de Minsk.

**Com o agente de revisão:** decisões da coleta que ele confere.

- Base: o ogol desde 1999, pelos ids das edições (OGOL_ID em edicoes.py; numa das vezes o ogol devolveu a página de outra competição, com o seletor dela), conferido com a matriz da Wikipédia (trava do isr-1) e com as rodadas da RSSSF, que votam e dão os autores. De 1992 a 1998 a base é a matriz, com a rodada, a data, os autores e o 3º placar das rodadas da RSSSF (casar_rsssf, desde o outono de 1995). Em 2025 a matriz vem com o sinal de menos. Pontos: 2 até 1994/95 e 3 desde o outono de 1995. Até 2013 o critério de desempate é pontos, vitórias e confronto direto (vitorias_confronto, novo).
- Formatos: turno único em 1992 e no outono de 1995; três turnos de 2010 a 2012; em 2013 e 2014, a 1ª fase e os grupos do título e do rebaixamento, com os pontos inteiros. Os desempates de 2002 (BATE 1-0 Neman, título) e de 2004 (Lokomotiv Vitebsk 1-4 MTZ-RIPO, rebaixamento) estão na fase "Desempate", das fichas da Wikipédia (EXTRAS_OGOL). 2022 fica sem campeão (SEM_CAMPEAO e OBS_CLASSIF), e o Shakhtyor x Belshina conta como derrota para os dois (DERROTA_DOIS_OGOL). Ficam fora os jogos do Dinamo-93 de 1998 (FORA_ANULADOS). Os W.O.: em 1992/93, os que a matriz mostra com placar (WO_MATRIZ); os dos desistentes de 2019 e 2021 (WO_DA); os de tribunal de 2016, 2020 e 2023 (DECIDIDOS). Em 2013 o Belshina perde 6 pontos (PONTOS_OFICIAIS e PUNICAO_EXTRA, pela RSSSF e pela Wikipédia em russo).
- Correções com fonte, com a RSSSF e a matriz de acordo contra o ogol: o mando trocado pelo ogol em 2006, 2007, 2009, 2015, 2016, 2021, 2023, 2025 e 2026 (MANDO_RSSSF e CORRIGE_MANDO; em 2012, pela tabela cruzada da RSSSF); as datas que davam dois jogos no mesmo dia a um clube em 2006, 2016, 2023, 2024 e 2025; as rodadas trocadas em 2021, 2023 e 2026; placares de 2005, 2008 e 2012 (regra "2 fontes contra 1"). Não caíram (D-18): Ataka e Transmash em 1997, Torpedo Minsk em 2004 e em 2019, Krumkachy em 2017, Luch e Dnepr em 2018 (a fusão no Dnyapro), Gorodeya em 2020, Rukh e Sputnik em 2021.
- Identidade 1 (23/12/2026), com 45 clubes. Juntos, pelos links: o FC Dinamo Brest com o FC Dynamo Brest; o SKB-Lokomotiv com o Lokomotiv Vitebsk (1986); o Energetik-BGU com o SKA-1938; o Rukh com o Football Center Brest; o Granit com o Mikashevichi; o Vedrich com o Rechitsa (FC Rechitsa-2014). Separados: o Dnepr e o Dnyapro Mogilev (o Dnyapro só em 2019); o FC Vitebsk, o Lokomotiv Vitebsk e o Maxline Vitebsk; o FC Bobruisk e o Belshina. As páginas da RSSSF vêm em ASCII, cp1252, UTF-16 e UTF-8 (texto_rsssf), e os nomes em três grafias: russa, bielorrussa e latina bielorrussa (PADROES e esd).

## 10. Arquivos

- Código: `coleta/blr-1/` (`edicoes.py`, `baixar.py`, `importar.py`); cadastro dos clubes em `coleta/comum-europa/clubes_blr.py`.
- Fontes baixadas: `data/coleta/blr-1/` (uma pasta por fonte); calendários do ogol (escudos) em `data/cache/ogol-blr-1/`.
- Pacote: `data/coleta/blr-1/pacote/`; relatório: `docs/coleta/blr-1.md`.
- Refazer do zero: `python coleta/blr-1/baixar.py ...` (ver o docstring), `python coleta/blr-1/importar.py`, `python coleta/comum-europa/testar_carga.py blr-1 <pasta temporária>` e `python coleta/comum-europa/documentar.py`.

