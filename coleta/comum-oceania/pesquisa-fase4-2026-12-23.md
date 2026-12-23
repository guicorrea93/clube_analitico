# Fase 4 (o resto): pesquisas de escopo de 23/12/2026

Resultado das 8 pesquisas feitas em paralelo (subagentes de 23/12) para a proposta de escopo da fase 4 de cada país:
a) 3ª divisão e abaixo; b) outros torneios nacionais; c) torneios regionais. Nada aqui foi aprovado ainda: vale o que o
Guilherme decidir (registrar a decisão no COMECE-AQUI). Inclui um achado: falta a fase 2 de Tuvalu (copa) e de Kiribati.

## Nova Zelândia

Downloads e scripts no scratchpad `fase4\nzl\` (web\: páginas extras do UNZS, rsssf nz-varcuphist, RSSSF de 1930 e 1965-1969; pre70\: UNZS 1965-1969; blocos.txt: divisões de cada página já em data/coleta/nzl-2/unzs/) e `fase4\scripts\` (nivel3.py, abaixo.py).

### a) 3º nível e abaixo: `nzl-3`

As páginas do UNZS já baixadas trazem as divisões de baixo (matriz e tabela, sem datas): Northern Div One a Div Four, Central Div One a Div Three, Southern Div Two Norte/Sul, Capital Div One, Football South Championship. A RSSSF acrescenta 2000-2004 ("Lower Levels" com "[3rd Level]" em todas as federações; quase só tabela) e 2023-2025 ("Regional Leagues (Lower Levels)").

Modelo da nzl-2: uma edição por ano, divisões em paralelo como grupos, sem campeão (D-31), 1º de cada grupo na observação. O 3º nível por época:
- **1970-1992:** Northern Div One (1970), Div Two (1971-83), Div One (1984+); Central Div Two (Div One em 1992); Southern Div Two (Norte/Sul 1972-79, 1987-92). Matriz completa na Northern (salvo 1970) e na Central (salvo 1978-79); só tabela Northern 1970, Central 1978-79, Southern 1970-79, Southern Norte 1987-88 e os grupos de classificação de 1987; Southern 1980-86 sem 3º nível na fonte.
- **1993-1999:** Northern Div One e Central Div One; Southern Div One Norte/Sul só 1997-98. Matriz completa.
- **2000-2004:** Northern Div One e Capital Div One (UNZS); opcional os "[3rd Level]" das outras federações (RSSSF).
- **2005-2020:** Northern Div One (2010: classificação e Div One A/B), Capital Premier e Central Federation League (abaixo da Central League). Falta a Central Federation em 2007-09 e 2011-12. Sul nada. 2020 encurtado.
- **2021-2026:** Northern Div Two (Norte/Sul desde 2023); Capital Div One (2021-24); Capital Premier (2025-26, abaixo da Central League 2). Central Federation Premier 2025 só tabela RSSSF; Sul nada.
- ~14.100 jogos (57 edições), 1.730 linhas de tabela, 27 grupos só com tabela. Times reserva: 94 linhas com o nome de clube do 2º nível no mesmo ano (regra da nzl-2, agora contra nzl-1 e nzl-2 do mesmo inverno, em todos os anos).
- Abaixo: 4º nível ~9.900 jogos, 5º ~4.400, 6º ~1.600 (amador, times B/C).
- Recomendação: fazer a nzl-3 só com o UNZS, 1970-2026, em 3 partes (1970-1992, 1993-2004, 2005-2026); não fazer o 4º nível em diante.

### b) Torneios nacionais

1. **`nzl-supercopa`** (Challenge Trophy 1978, 1980-1987; Charity Cup 2011-2020 e 2024): 20 edições de um jogo; campeão da liga x campeão da copa. Fontes: RSSSF nz-varcuphist (data, estádio, placar), nz78, nz80-nz87 (autores e escalações), UNZS nzfa_challenge_trophy__chari.htm, Wikipédia "Charity Cup". Ano do jogo (UNZS e Wikipédia), com a temporada da RSSSF na observação. 5 jogos de 2016-2020 também valeram pela liga (já na nzl-1). 2025-2026: parece que não houve. Recomendação: fazer.
2. **`nzl-copa-air`** (Air New Zealand Cup 1974-1979, 1984-1985; pré-temporada nacional, 90-95 inscritos nos anos 1970, os 12 da NSL em 1984-85): RSSSF nz74-nz79, nz84, nz85, nz-varcuphist, UNZS air_nz_pre_season_cup.htm. ~165 jogos (1974-76 das quartas das zonas em diante; 1977 só semis e final; 1978-79 da 1ª rodada da fase principal; 1984-85 completo); "jogos incompletos". Recomendação: fazer (alternativa de slug `nzl-copa-liga`).
3. **Pular:** White Ribbon Cup (2011/12), Inter-Federation Cup (2012), NZFA Challenge Cup 1987 (dentro da liga), Winfield Provincial Championship e English/FA Trophy (seleções), South-Central Series 2021 (já na nzl-1), base, Rothmans Cup 1962-63 (só se quiser tudo).

### c) Regionais

1. **Ligas regionais de antes da NSL (1965-1969)** (`nzl-regional`?): Northern League (desde 1965), Central e Southern (1968), Central Districts e Western League 1965-67 (RSSSF). UNZS Northern id53-id57, Central id37-38, Southern id92-93 (no scratchpad pre70\); RSSSF nz65-nz69. Northern matriz 1965, 1967, 1968; só tabela 1966; 1969 parcial; Central 1968-69 matriz; Southern só tabela. ~450-500 jogos. Recomendação: baixa prioridade, só depois da nzl-3.
2. **South Island Football Championship** (2008-09, 2011-17, 2020; ~16 jogos): pular, ou o campeão na observação da nzl-2.
3. **Pular:** Country Foods Cup (só finais), English Cup de Canterbury (só campeões), campeões provinciais 1892-1968, AFA Days, playoffs internos das divisões.

### Decisões (com a recomendação)

1. `nzl-3` (1970-2026): sim. 2. "[3rd Level]" das outras federações 2000-2004 pela RSSSF: não. 3. Grupos só com tabela: entram com a tabela. 4. Times B e C contra nzl-1 e nzl-2 do mesmo inverno, todos os anos: sim. 5. 4º nível em diante: não. 6. `nzl-supercopa` com Challenge Trophy e Charity Cup juntos, ano do jogo: sim. 7. Os 5 jogos de 2016-2020 também na supercopa, com observação: sim. 8. `nzl-copa-air` com "jogos incompletos": sim. 9. White Ribbon e Inter-Federation: pular. 10. Ligas regionais 1965-1969: só depois, se ele quiser. 11. South Island Championship, Country Foods Cup, English Cup, campeões provinciais: pular.

Ordem: nzl-supercopa, nzl-copa-air, nzl-3 parte 1, parte 2, parte 3 (antes, rodar baixar_unzs.py), opcional 1965-1969.

## Ilhas Salomão e Papua-Nova Guiné

Nenhum dos dois tem 3ª divisão nacional (letra a). Tudo da RSSSF já está em `data/coleta/sol-1/rsssf/` e `data/coleta/png-1/rsssf/` (textos no scratchpad `fase4\sol-png\txt\`). Fora, nos dois: torneios de seleções de associações/províncias (Solomon Cup, Interprovincial, PNGFA/Besta Cup, Haus Bilas) e fontes só de fragmentos.

### Ilhas Salomão

- **a)** Pular (as Division One/Two de Honiara têm tabela só em 2017-2019).
- **b)** Nada: Solomon Cup 1991-2026 (seleções provinciais; finais 1991-2020 em solomchamp, grupos em 2005, 2009, 2017, 2020, 2022, 2025, 2026), Interprovincial 1977-85 (seleções), playoffs da OFC (2011, 2022, 2023; vaga, não título), President's Cup 2022 (cancelada); sem supercopa (o "TSL Championship 2018" já está na sol-1).
- **c1) `sol-hon-1` = liga de Honiara (HFA Premier / Super League):** fontes solomchamp + solom02-06, 08, 09, 2010, 2017-2020, 2022, 2023; Wikipédia "Honiara FA League" (sem fontes); SIFF para a final de 2021/22. Cobertura: só o campeão em 21 anos de 1969-1999 (1969, 1971-76, 1978, 1979, 1984, 1985, 1988-91, 1994-99) e em 2000, 2001; 2002/03 (12 jogos com placar, 6 sem, duas tabelas que não batem; Koloale); 2004 HFA Clubs Champions League (25 clubes, 5 grupos; só o mata-mata; Makuru nos pênaltis); 2005 liga cancelada (Telekom Cup Challenge, final não jogada); 2006/07 (~40 jogos; Makuru); 2007/08 (~42 jogos + Top 8 Challenge, ~16; Koloale); 2008/09 (~64 jogos + Honiara Playoff; KOSSA); 2009/10 (33 jogos com placar, 18 sem, sem campeão conhecido); 2016 só os 3 primeiros (CDL Lekas); 2017, 2018, 2019 só a tabela (Henderson Eels, Mars United, CY Strikers); 2021/22 grupos (só tabelas) + mata-mata (Sewa Nuts 2-0 Mars United); 2010/11-2015 e 2022/23-2026 nada. ~33 edições com campeão. Clubes: os da sol-1 com o nome de lá; CY Strikers = Central Coast; muitos novos. Recomendação: fazer.
- **c2) `sol-hon-sl` = S-League de franquias de Honiara 2004-2005** (lista de campeões própria na RSSSF; excluída da sol-1): 2004 (tabela de 8, ~30 de 56 jogos, Knockout dos 8: Wan Toks 3-2 JP Su'uria); 2005 (~51 jogos com placar, tabela "reported", Knock-out: JP Su'uria 4-2 East Harbour Strikers). Campeão da liga nos dois anos: JP Su'uria (= Makuru). Nomes de franquia já mapeados na sol-1; novos: Agfa Hana, East Harbour Strikers, Real Reds, Eastern Knights. Recomendação: competição à parte, com o mata-mata como fase. Alternativa: como edições da sol-hon-1.
- **Pular:** Honiara Cup Challenge 2003 (uma edição; alternativa `sol-hon-copa`), ligas de Malaita/Auki, Gizo/Western, classificatórias provinciais 2008-10, Malaita Cup 1994-95.

### Papua-Nova Guiné

- **a)** Pular (só divisões das cidades).
- **b1) `png-ncc` = National Club Championship** (amador; alternativa de slug `png-club-championship`): fontes pngchamp + png82, 84-88, 97-99, 00-08, 2019; Wikipédia (lista 1976-2019 igual; "no competition" 2009-2018); The National 2025 (Pascol 2-1 Sobou) e 2026 (semifinais, 3º lugar, final Sobou 1-0 PNG Hekari); Substack 2026; OFC 2019 (fase regional). Cobertura: só o campeão 1976-79, 1981, 1995; não houve 1980, 1983, 1985, 2007, 2020; desconhecido 1991, 1993, 1994, 2009-2018; completos 1986-1988 (1988 em matrizes); 1982 e 1984 com mata-mata; só a final 1989, 1990, 1992, 1996, 1999, 2008, 2025 (1997 com o 3º lugar); participantes e mata-mata 1998, 2000-2006 (2006 quase completo); 2019 fase nacional completa (Mungkas 1-0 City United); 2026 semifinais em diante; 2024 sem fonte. ~33 edições com campeão. Clubes amadores, muitos homônimos (Guria, Blue Kumuls, Buresong, Rapatona, Tarangau: nome + cidade onde colide); ligações com a png-1: Rapatona, PS United, University Inter, Hekari United (= PNG Hekari). Recomendação: fazer, à parte da png-1, `oficial` = "sim", só a fase nacional (regionais na observação), 2024 fora com pendência.
- **b2) `png-supercopa` = Overall Final de 2006** (campeão da NSL PRK Souths United/Hekari x campeão amador University, ida e volta; University no agregado, 4-2 pela Wikipédia; valia a vaga na OFC; não está na png-1). Recomendação: fazer junto com o png-ncc; University = University Inter (a confirmar). Alternativa: só observação.
- **b3)** PNGFA Cup / Besta Cup e Haus Bilas: seleções de associações; pular (a Wikipédia troca associações por clubes).
- **c1) `png-pom-1` = liga de Port Moresby (PMSA/POMSA Premier Division):** fontes pngchamp (seção Port Moresby) + png84, png98-png09, png2011, 2012, 2017, 2018, 2019, 2023. Campeões em 23 anos (1985-2019 com lacunas; 2008 "awd"; 2009 não terminada; 2014-2015 não houve; "1985" repetido na lista); jogos incompletos 1998-2008 (60-90 por ano; tabelas em 2001, 2004-2006, 2008; playoffs em 1998, 2003-2005); 2009 (34 com placar, 16 sem); 2017 só tabela e grande final; 2018 (56 jogos) e 2019 (90 + playoff) completos; 2023 parcial. Formato australiano: campeão = vencedor da grande final (o 1º da fase regular na observação). Muitos clubes da png-1 (Rapatona, PS United, PS Rutz, University Inter, Vitis Yamaros...). Recomendação: fazer, 1985-2023 (anos com campeão, mais 2009 e 2023 sem campeão; 1984 fora).
- **c2) `png-bgv-1` = liga de Bougainville:** pngchamp (seção Bougainville) + png-bgv2016 a png-bgv2026. Só o campeão 2003, 2005, 2006, 2008-2015; grande final 2016-2019 e 2022; não houve 2020-2021; Arawa FA B-League 2023-2026 quase completa (25-44 jogos com placar por ano + playoff). 20 edições com campeão. Ressalva: antes de 2016 a RSSSF não diz o nome da liga. Recomendação: fazer, a lista inteira, com a observação.
- **Pular:** Lae, Lahi e outras municipais (alternativa: `png-lae-1` só com campeões), copas locais, PNG Games, Grassroots Games.

### Decisões (com a recomendação)

- **G1.** Torneios de seleções de associações/províncias (Solomon Cup, Interprovincial, PNGFA/Besta Cup, Haus Bilas): não (decidir de uma vez para a região, junto com o IDC de Fiji, que é outro caso: os distritos são os próprios times da fij-1).
- **G2.** Slugs regionais no molde `bra-<uf>-1`: `sol-hon-1`, `png-pom-1`, `png-bgv-1`: sim.
- **G3.** Pular a letra a nos dois países e as divisões de baixo de Honiara e da PMSA: sim.
- **S1.** `sol-hon-1` de 1969 a 2021/22, anos só com campeão incluídos, 2009/10 sem campeão: sim. **S2.** "2002" e "2002/03" = uma edição "2002/03". **S3.** 2004 sim (Clubs Champions League), 2005 fora. **S4.** `sol-hon-sl` à parte. **S5.** Clubes que jogaram a S-League e Honiara no mesmo ano: o mesmo clube, com nota. **S6.** Honiara Cup Challenge 2003: pular.
- **P1.** `png-ncc` à parte, `oficial` = "sim". **P2.** Só a fase nacional. **P3.** 2024 fora (pendência). **P4.** `png-supercopa` sim; University = University Inter. **P5.** Homônimos: nome + cidade onde colide. **P6.** `png-pom-1`: campeão da grande final; 1985-2023; 1984 fora. **P7.** `png-bgv-1`: lista inteira com observação. **P8.** Lae, Lahi etc.: pular.

Ordem: letra a nada; b: png-ncc + png-supercopa; c: sol-hon-1, sol-hon-sl, png-pom-1 (o maior, ~900-1.000 jogos), png-bgv-1. O site da PNGFA recusa conexão.

## Fiji

Downloads no scratchpad `fase4\fij\` (rsssf\ cópias; web\ páginas NOVAS da RSSSF fiji34 e fiji38-fiji74 menos fiji70; fiji30-33 e 35-37 dão 404; wikitexto idc/bog/ncc; ogol; plataforma). **Achado:** a RSSSF tem uma página por temporada de 1938 a 1976, não ligada na lista de campeões; todas trazem o IDC. Nenhuma está no repositório.

### a) 3º nível: pular

Não há liga de distritos de 3º nível (só 1998, "Regional Leagues (Third Level?)", duas tabelas só de pontos). As ligas locais de clubes de cada distrito (Ba, Rewa, Nadi, Suva, Lautoka...) são o futebol de clubes dentro do distrito, não um 3º nível; na RSSSF aparecem soltas (2002, 2006-2010, 2012-2020, 2022), na plataforma da federação (2019-2026) com muitos jogos sem placar. Recomendação: pular a letra a inteira.

### b) Torneios nacionais

- **b1) `fij-idc` = Inter-District Championship (seção principal):** 1938-1975 mata-mata em sede única; desde 1976 grupos, semis e final (2002-2012 2 grupos de 5; 2013-2026 2 grupos de 4). Sem 1987 e 2021: **87 edições**. Fontes: fijicuphist (todas as finais com placar), fiji38-fiji2026, Wikipédia "Inter-District Championship" (sede de todo ano; bate nas finais), hif.wikipedia (conferência). Cobertura: completa 1986, 1991, 2002-2020, 2022-2026 (2010 com 2 W.O. de tribunal; 2012 final "awd"); mata-mata parcial 1938-1983 (só a final em vários anos); tabelas dos grupos sem jogos 1984-1985; só semis e final 1988, 1990, 1993-1998; só a final 1989, 1992; parcial 1999-2001. ~650 jogos. Clubes = distritos da fij-1/fij-2; nomes antigos: "Ra", "Sigatoka" (= Nadroga, regra já existe), "Naitasiri" (1947), "Tailevu/Naitasiri", Levuka, Taveuni. Recomendação: fazer as 87 (anos só com a final, como tah-copa/ncl-copa); Ricarnie Cup 1924-25 fora. Alternativas: só 1976-2026 ou só 2002-2026.
- **b2) `fij-idc-2` = IDC 2º nível ("Premier Division Section"; "Senior League Section" 2017-2020):** mesma semana e sede; 2026 com dois convidados (seleção de Kiribati, campeã 6-1 no Seaqaqa, e Fiji U-17). 29 edições conhecidas (1973, 1985, 1989, 1999, 2000, 2002-2020, 2022-2026); completa ou quase 2006-2010, 2013, 2017-2020, 2022-2026; parcial nos outros. ~250 jogos. Recomendação: fazer, com o mesmo leitor.
- **b3) `fij-idc-3` = IDC 3º nível ("Senior Division Section"):** 6 edições (1999; 2022-2026 completas). Recomendação: fazer junto (é a primeira a cortar).
- **b4) `fij-bog` = Battle of the Giants:** desde 1978, distritos da 1ª, sede única, grupos (2 de 5 até 2011, 2 de 4 desde 2012), semis e final; sem 1987 e 2021: **47 edições**. Fontes: fijicuphist, páginas de temporada, Wikipédia, ogol 2952 (conferência). Completa 2000-2013, 2015, 2016, 2018-2020, 2022-2026; 2014 tabelas + mata-mata; 2017 só a final; 1999 tabelas, semis e final (a "Premier League Section" fica fora); antes quase só finais. ~480 jogos. Recomendação: fazer (leitor da fij-copa se adapta).
- **b5) `fij-supercopa` = Champion versus Champion (CVC):** abertura da temporada, ida e volta, campeão da liga x campeão do IDC (substitutos pela regra de 2000); 2009/10 triangular (6 jogos); 2010/11 e 2011/12 quadrangulares só com campeão; 2013/14 com desempate; sem 2021/22: **33 edições** (1992 a 2025/26). Fontes: fijicuphist (dois placares de quase todas), páginas de temporada (datas e estádios em ~15 anos), ogol 4677 (conferência); a Wikipédia tem anos deslocados: não usar. ~70 jogos. Recomendação: fazer.
- **b6) `fij-clubes` = National Club Championship** (alternativa `fij-campeonato-clubes`): a única competição nacional de CLUBES, desde 1986, entre campeões e vices das ligas locais (zonas e fase final); sem 2001-02, 2019, 2021/22; desconhecidos 1987-88, 1994-95, 2003-04; 2026 só na plataforma (4R 0-2 Rays United, 15/11). Fontes: fijichamp, páginas de temporada, Wikipédia. Fase final completa 1989, 1992, 2010-2018, 2020/21, 2022/23-2025; misturada com ligas locais 2006-2009; parcial 2000, 2005; só a final ou o campeão nos outros. Fase final ~300 jogos (com zonas ~700). Riscos: ~100-200 clubes novos, nomes de patrocinador (4R Electric = 4R FC; Wailailai Youth = (GM) Kings United = General Machinery (Ba), outro que não o General Machinery (Lautoka); Combine Stars = Combine Brothers; Southern Forest = Southern Forest Combine; três Police diferentes). Recomendação: fazer por último, só a fase final, 1986-2026. Alternativas: com as zonas, só 2010-2026, ou pular.
- **b7) Pular:** Club Franchise League (2004/05, 2006), Clash of Champions 1989, Fiji Games 1994-98, Girmit (1998, 1999, 2007), Ricarnie Cup, seções de 2º nível do BoG de 1999.

### c) Regionais: pular

Pacific Community Cup 2012-2024 (seleções de distritos + All Stars das comunidades no exterior; só finais 2012-2016, grupos 2019, 2022-2024), Southern Forest McIlwain Cup 2003, copas locais. Se quiser uma: só a Pacific Community Cup 2019-2024.

### Decisões (com a recomendação)

1. IDC: seção principal como `fij-idc`, as de baixo à parte (`fij-idc-2`, `fij-idc-3`): sim. 2. IDC 1938-2026 (87), anos só com a final incluídos; Ricarnie fora. 3. `fij-idc-2` com 29 edições: fazer; 1977 (Bua pela Wikipédia/Fiji Sun, x RSSSF) fora, na observação. 4. `fij-idc-3` com 6: fazer junto. 5. Convidados do IDC 2026: times à parte ("Seleção de Kiribati", sem colidir com a kir-1; "Fiji U-17"); campeão Kiribati, como a fonte. 6. Nomes antigos: "Ra" = Rakiraki e "Naitasiri" (1947) = Tailevu Naitasiri, com observação. 7. Finais especiais: 1982 Ba campeão (replay como W.O.); 2012 W.O. a favor do Suva com o 1-0 na observação; 2010 os 2 jogos de tribunal com o placar original na observação. 8. `fij-bog` com 47: fazer. 9. `fij-supercopa` com 33: rótulos da RSSSF; 2010/11 e 2011/12 só com o campeão; 1999 Ba campeão (após protesto); conflitos: vale a RSSSF. 10. `fij-clubes`: fazer por último, só a fase final, 1986-2026, 2026 pela plataforma. 11. Pular: 3º nível e ligas locais, Club Franchise League, Clash of Champions, Fiji Games, Girmit, Ricarnie, McIlwain, Pacific Community Cup. 12. Conflitos de fonte: vale a RSSSF.

Ordem: fij-idc (antes, baixar fiji34, fiji38-fiji69, fiji71-74 para o repositório; fiji70, 75, 76 estão na rsssf_extra), fij-idc-2 e fij-idc-3, fij-bog, fij-supercopa, fij-clubes se aprovada.

## Nova Caledônia

Páginas fora do repositório (newcal74, 75, 76, 79, 88) no scratchpad `fase4\ncl\web\`; as cópias atuais da RSSSF batem com as do repositório. Resumo: quase tudo da fase 4 é fragmento; só vale construir as ligas provinciais de 1999 a 2001 (letra c).

### a) 3º nível (Première Division), `ncl-3`

Ligas de distrito da Grande Terre ("Première Division", "1ère Division Nord / Sud"; em 2009 "Première Division d'Honneur"); 4º nível "Deuxième Division" / "Première Division Promotion". Cobertura: 1976 só o campeão; 2001 tabela da Deuxième Division Sud (nível incerto); 2002 Nord só a final e os promovidos; 2003/04 2 jogos do playoff; 2004/05 e 2006/07 sem placar; 2005/06 só os promovidos; **2009** (Nord 3 zonas, só a 1ª rodada e os vencedores + playoff; Sud 39 jogos e tabela de 10; 4º nível Sud 34 jogos e tabela de 12); **2022** (Nord com tabela de 6, Côte Océanienne só participantes, playoff Nord 3 jogos; Sud tabela de 6; foot-nc.com fora do ar); 2026 vazio. Recomendação: pular (2 temporadas com conteúdo, ~85 jogos, ~25 clubes de vila novos). Alternativas: B `ncl-3` só 2009 e 2022 ("jogos incompletos", D-31, 4º nível fora); C = B + 2002 e 2003/04 só com campeão/promovidos.

### b) Outros torneios nacionais

- **Supercopa** (Trophée des Champions / Coupe des Champions / Coupe des Super-Champions), `ncl-supercopa`: 1960 só o vencedor (Île des Pins); 1979 JS Baco bt Gélima de Canala; 1985 CA Saint-Louis 2-0 AS Kunié; 2013 Gaïtcha 0-2 Hienghène (1/3/2014); 2015 Magenta 2-1 Hienghène (27/2/2016); a newcalcuphist diz "JS Baco won 3 Super Coupes" (só uma conhecida). Recomendação: pular. Alternativa: as 5 edições, feitas à mão.
- **Copa da liga e copas soltas:** Coupe d'Ouverture (1999 só Sud, 12 jogos; 2005 8 clubes da DH, 7 jogos, USC campeão; 2006 3 jogos; 2007/08 só Lifou; 2013 e ~2022 só anúncios); Coupe de la Fédération 2005/06 (uma edição, 31 jogos, final AS Magenta 4-2 Qanono, 6/5/2006); Coupe de Reprise 2006 (3 jogos, sem final); Coupe du Président 2013 (sem resultados); listas antigas sem jogos (Coupe Gillespie 1928-30, Fédération 1933, Inter-districts e Puma 1974). Recomendação: pular tudo. Alternativas: `ncl-copa-liga` (Ouverture 2005-2006, 10 jogos) ou `ncl-copa-federacao` (2005/06, 31 jogos).
- Fora, como já decidido: Coupe T.O.M., futsal, feminino, base.

### c) Regionais

1. **`ncl-provincias` = ligas provinciais do 1º nível, 1999-2001** (os "Championnats de Promotion d'Honneur" provinciais que levavam ao torneio nacional; a ncl-1 só tem o nacional, decisão de 24/11): newcal99, newcal00, newcal01, já no repositório. 1999 tabelas completas de Nord (A 10, B 8) e Sud (10), ~15 jogos; 2000 Nord Oeste e Est (~39 jogos e 2 tabelas + playoff, Baco), Sud (~91 jogos, 2 poules), Lifou (tabela parcial, Traput); 2001 Nord 2 zonas + "Poule des As", Sud fase I (14 clubes) + II + III, Lifou (64 jogos e tabela), Inter-Îles (13). ~216 jogos com placar, 35 sem. Clubes em boa parte da ncl-1/ncl-2/ncl-copa; novos de vila. Recomendação: fazer, à parte, 1999-2001 (3 edições, ~350 jogos), uma edição por ano com Nord (zonas), Sud e Lifou como grupos e as fases seguintes de cada província; sem campeão (D-31), vencedor de cada província na observação; 4-2-1; reservas e times de vila à parte. Alternativas: B como "Fase regional" da ncl-1 (contraria a decisão de 24/11); C incluir as ilhas 2002-2009; D pular. Antes de 1999 só listas de campeões regionais (1984, 1997, 1998) e a tabela da Nouméa League de 1985: fora.
2. **Ligas das ilhas e Championnat des Îles 2002-2011** (1º nível de fato; Lifou com tabelas parciais e muitos "bt/lt"; Ouvéa só 2002/03; Maré só o campeão; Inter-Îles 2-4 jogos por ano): ~170 jogos, quase tudo incompleto. Recomendação: pular (alternativa C acima).
3. **Eliminatórias provinciais da Coupe de Calédonie** (~220 jogos, todos parciais; 2011-2026 quase nada): pular (reafirma 16/12).
4. **Copas locais de 2026** (Coupe Comité Nord/Sud, Trophée Jules Hmeun, Coupes de Lifou, Maré, Ouvéa; sem arquivo): pular.

### Decisões (com a recomendação)

1. 3º nível: pular. 2. Supercopa: pular. 3. Copa da liga e copas soltas: pular. 4. Ligas provinciais 1999-2001: fazer `ncl-provincias` à parte. 5. Ilhas 2002-2009: pular. 6. Eliminatórias da Coupe de Calédonie e copas locais de 2026: pular. 7. Na `ncl-provincias`: D-31, vencedor de cada província na observação, 4-2-1, reservas e times de vila à parte (lista de clubes da ncl-copa e ncl-2): sim. 8. Pendência das fases 1 e 2: newcal79 (supercopa), newcal88 (final da copa de 1988), newcal74-76 existem na RSSSF mas não no repositório: só registrar (a final de 1988 já está na newcalcuphist).

Ordem: ncl-provincias (um commit); alternativas só se aprovadas; registrar as puladas no COMECE-AQUI.

## Taiti

Downloads no scratchpad `fase4\tah\dl\` (ftf\, ftf_moo\, ftf_ilhas\, ftf_old\; rsssf\ tahitichampcuphist, tahiti78, tahitifound; `cdx_all.txt` com as 11.340 URLs do tps.ftf.pf no Wayback, única forma de achar os nomes das páginas por temporada). As páginas de temporada da RSSSF já estão em `data/coleta/tah-1/rsssf/`; o leitor `ftf()` da tah-copa/tah-2 serve.

**Achado para a tah-2 (fora da fase 4):** a FTF tem os jogos da Ligue 2 de 2015/16 (`2015-2016/L2_P1_2015`, 108 jogos) e 2016/17 (`2016-2017/L2_P1_2016`, 84), onde a tah-2 só tem a tabela: pendência para quando o Guilherme mandar.

### a) `tah-3` = 3ª divisão de Tahiti

Deuxième Division até 2003/04; Première Division 2004/05-2006/07; Division 2 2007/08; Ligue 3 / Division 3 2015/16-2017/18 (4º nível acabou em 2003/04; 2008/09-2014/15 sem 3º nível nas fontes). 1969 tabela de 11 + triangular de acesso; 1970 tabela de 9; 1971 tabela de 10; 1985 só o campeão (AS Mahaena); 2002/03 só os participantes (fora); 2005/06 todos os jogos (~105) e tabela; 2006/07 90 jogos e tabela; 2007/08 80 jogos (Tefana 2 em 1º, Arue promovido); 2015/16 FTF L3_P1_2015 só o "Groupe 1" (45 jogos, Vénus em 1º); 2016/17 FTF ligue_3 (71, Central B? em 1º); 2017/18 FTF ligue_3 (85, Mataiea em 1º, Papara promovido). ~480 jogos, ~40 clubes, muitos times B/2/C. Recomendação: fazer 1969-2017/18, 10 edições. Alternativas: só as 6 com jogos; Mooréa como grupo paralelo (desaconselhado).

### b) Torneios nacionais

- **`tah-supercopa` = Trophée des Champions / Coupe des Champions** ("Coupe Pento" em 1970): jogo único campeão da liga x campeão da copa. Fontes: RSSSF tahitichampcuphist (fora do repositório), páginas de temporada (1970, 2007, 2008, 2014, 2016, 2017, 2021-2025), FTF (2016/17, 2021/22-2025/26, com data e estádio), Wikipédia (vices de 1995 e 1996). 19 edições: com placar 1967, 1970, 1997, 2007, 2008, 2014-2019, 2021-2025; só o campeão 1995, 1996, 1999; não houve 1968-69, 2020. Conflitos só de mando; 2023 W.O. (Pirae não compareceu, "0-0 FORF"). Recomendação: fazer, ano do jogo.
- **`tah-copa-tahiti` = Coupe de Tahiti paralela 2001-2006** (outubro-dezembro, vaga na Copa da França): 2001 (~5 jogos, final Vénus 6-0 Central, 23/12/2000; a página troca os nomes), 2004 (~9; Pirae 1-1 Tefana, 4-5 pen.), 2005 (só a final, Manu Ura 0-0 Pirae, 10-9 pen.), 2006 (~16; Tefana 2-0 Tamarii Faa'a); 2002 e 2003 sem dados. Recomendação: as 4 edições com dados (~31 jogos); o ler.py da tah-copa já recorta.
- **`tah-copa-2` = copa da 2ª divisão** (Coupe Excellence / Coupe de la Première Division / Coupe de Tahiti D2 / Coupe Ligue 2): 2005 (só a final), 2006 (~11), 2008 (17), 2008/09 (~7), 2016/17 (14, Tefana B), 2017/18 (13, JT), 2019/20 (4 com placar, parada, sem campeão), 2023/24 (8), 2025/26 (2, Excelsior). Recomendação: 2005-2025/26, 9 edições, ~80 jogos; Coupe Bernasconi (1966-1970, 2º e 3º níveis, só finais) fora.
- **Pular:** copas do 3º nível (2005, 2006, 2008), Super Coupe Ligue 2 2019/20 (nada jogado), femininas, Coupe Élite (lazer), empresas, futsal, base, torneios entre ilhas (2002, 2007, Socredo 2008, Festival des Iles 2009-2014), Coupe des Iles 1971 (seleções), Coupe T.O.M. e Tournoi du Pacifique (internacionais).

### c) Regionais

- **`tah-moorea` = liga de Mooréa** (Championnat de Moorea / Première Division / Division 2 / Ligue 2 Moorea): 1968/69 tabela só com pontos; 1970 os 2 primeiros; 1971 parcial + campeão (Mira); 2001/02, 2008/09, 2010/11-2013/14 só o campeão; 2005/06 (56, completo), 2006/07 (48 + playoff), 2007/08 parcial, 2009/10 (42), 2014/15 (~81), 2015/16 (~83) pela RSSSF; 2016/17-2025/26 pela FTF (56 a 112 por ano). ~1.000 jogos, ~12 clubes. Problemas: quando o principal joga em Tahiti, o de Mooréa é o "2" (RSSSF "Tiare Tahiti 2", FTF só "AS MIRA"); bônus administrativos. Recomendação: fazer 1968/69-2025/26 (2026/27 em andamento fica fora).
- **`tah-moorea-copa` = Coupe de Mooréa** (~150 jogos, 1971-2025/26 com lacunas): opcional, baixa prioridade.
- **Outras ilhas** (Raiatea-Tahaa, Huahine, Tahaa, Bora Bora, Marquesas, Australes, Tuamotu) e as copas das ilhas: 3-9 clubes, 2-42 jogos por temporada; pular.

### Decisões (com a recomendação)

1. `tah-3`: as 10 edições (2002/03 fora). 2. 2015/16 só com o Groupe 1, marcada (D-31). 3. Campeão = 1º da tabela mesmo time B, promovido na observação. 4. Mooréa à parte (`tah-moorea`). 5. Times "2" de Mooréa: clube à parte com nome de time B nos anos em que o principal joga em Tahiti. 6. `tah-supercopa` com 1995, 1996, 1999 só com o campeão (vices da Wikipédia em 1995-96). 7. `tah-copa-tahiti`: só as 4 com dados. 8. `tah-copa-2`: sem a Bernasconi, sem as copas do 3º nível, 2019/20 sem campeão (D-31). 9. Slugs: tah-3, tah-supercopa, tah-copa-tahiti, tah-copa-2, tah-moorea (+ tah-moorea-copa). 10. Pular outras ilhas, torneios entre ilhas, Super Coupe Ligue 2, femininas, lazer, empresas. 11. Anotar a pendência da tah-2 (FTF 2015/16 e 2016/17).

Ordem: tah-3, tah-supercopa, tah-copa-tahiti, tah-copa-2, tah-moorea, tah-moorea-copa (opcional).

## Vanuatu

Fonte: quase tudo já em `data/coleta/van-1/rsssf/` (textos no scratchpad `van2\txt\`); baixadas à parte: vanuatu84 (só a final da Independence Cup de 1984) e páginas da Wikipédia. Não existem na RSSSF: vanuatu97, 99, 01, 2010, nem lista de copas. **As decisões do título geral de 2017-2019 já estão na van-1**, como fase "Desempate do título" (jogos 2016-0041, 2018-0011, 2019-0004).

### a) 3º nível e abaixo

- **a1) `van-3` = a 2ª divisão de Port Vila** (Fes Divisen / First Division até 2023; "Ligue 1 Championship" em 2024; Premier League desde 2024/25, "Premia Divisen 2025/26" no título da RSSSF). O campeão sobe direto; o vice vai à repescagem. Fonte: RSSSF (vanuatuchamp, 20 campeões 2006-2026; vanuatu09, 2011-2026). Alinhada com a van-2 (2009/10-2025/26, 17 edições, todas com campeão): jogos completos 2024/25 e 2025/26 (30 cada); 2013/14 quase completa (29 jogos); tabela com gols 2017 ("reported", saldo +1), 2024, 2019/20; sem gols 2016; só pontos 2020/21; parcial 2009/10; só o campeão 2010/11, 2011/12, 2012/13, 2014/15, 2017/18, 2018/19, 2021/22, 2022/23. ~95 jogos. Conflitos com a Wikipédia: 2013/14 (Narak Tegapu x Seveners da RSSSF), vice 2008/09: seguir a RSSSF. Armadilhas: "Ligue 1" de 2024 é o 2º nível de Port Vila; "League 1" de 2025/26 já é o 3º; a reforma de 2024 mandou o 7º-11º da 1ª para a Premier League (Tafea, Erakor, Pango, Seveners em 2024/25). Recomendação: fazer 2009/10-2025/26. Alternativa: 2006-2026 (20 edições; não recomendado: antes de 2009/10 era o 2º nível de fato).
- **a2) 3ª divisão de Port Vila (seria a van-4):** Sekon Divisen / "Ligue 2" 2024 / "League 1" 2025/26; sem lista de campeões; algo em 7 temporadas. Recomendação: pular (e a 4ª, só 2025/26; e as divisões de baixo de 2003-2007).

### b) Torneios nacionais

- **b1) Supercopa / decisão do título geral 2017-2019:** já na van-1. Recomendação: não criar `van-supercopa` (duplicaria jogos).
- **b2) `van-copa-vff` = VFF Cup / Bred Cup / TVL Cup 2005-2011** (torneio nacional com fases Norte e Sul e final; vaga na OFC 2005-2009; ficou fora da van-1 em 02/12): 2005 Tafea (final com o Vaum, nos pênaltis, sem placar; ~6 jogos); 2008 Port Vila Sharks 4-0 Tafea Hornets (~11 jogos); 2009 Tafea 4-1 Vaum United (~11, com a Henger Cup de Shefa); 2010 final da Bred Cup Tafea 5-2 Vaum, com a TVL Cup de 2010 como eliminatória (7); 2011 TVL Cup Nalkutan 1-0 Siaraga (30/09/2011, notícias da OFC; ~3). Fora 2006, 2007 (sem resultado) e a VFF Cup de 2003 (4 de 10 rodadas, sem campeão). 5 edições, ~38 jogos. Fontes: RSSSF vanuatu05, 06, 08, 09, 2011; OFC archives-4367 e archives-15125; Wikipédia "VFF Champions League". Atenção: 2008 com nomes de franquia (Port Vila Sharks, Tafea Hornets, Port Vila Mauriki, Shefa Kings United, Sanma Rainbows, Malampa Supa Maka): times à parte. Recomendação: fazer.
- **b3) Outros:** playoffs da Liga dos Campeões da OFC 2022-2023 (classificatórias) e torneios de seleções (National Games 2016, Province of Origin 2005, provincial 2003, VFF National League 2021): fora.

### c) Regionais

- **c1) `van-pv-1` = Liga de Port Vila 1975-2008/09** (quando era a 1ª de fato), regional à parte no modelo `bra-<uf>-1`; a van-2 continua a mesma liga desde 2009/10. Motivo: o recorde do Tafea (15 títulos seguidos, 1994-2008/09) não aparece hoje no banco. 23 edições com campeão: 1975, 1977, 1980, 1983/84, 1986-1989, 1994-2007 e 2008/09 (sem campeão conhecido: 1976, 1978-79, 1981-83, 1985, 1990-93). Cobertura: 2007 completa (56 jogos); 2008/09 quase (39 de 56, 13 só com o vencedor); parciais 2006, 2005, 2004, 2003 (duas fases, a 1ª provavelmente anulada), 2000; 2002 só pontos; ~15 só o campeão. Conflito: vice 2003 (Shepherds na Wikipédia x Seveners na RSSSF). Recomendação: fazer, com 1975-1989 `oficial` = "não" (como a cok-1; a Wikipédia conta só desde 1994); 2003 pela fase final. Alternativas: estender a van-2 para trás (opção D, já recusada) ou pular.
- **c2) Luganville (Santo):** sem lista de campeões, só 2019 completo e pedaços. Pular.
- **c3) Províncias:** só pedaços. Pular.
- **c4) Copas de Port Vila** (Independence Cup desde ~1981, algo em 9 edições, ~80 jogos; Port Vila Shield 2013-2015; copas de abertura; avulsas): pular; se o Guilherme quiser alguma, só a Independence Cup.

### Decisões (com a recomendação)

1. `van-3`: sim, 2009/10-2025/26 (17). 2. Edições só com o campeão: sim, pela RSSSF. 3. 3ª e 4ª de Port Vila: pular. 4. Supercopa 2017-19: não criar. 5. `van-copa-vff`: sim (2005, 2008-2011); 2010 = Bred Cup com a TVL Cup como eliminatória; Port Vila Sharks e Tafea Hornets à parte. 6. Playoffs da OFC e seleções: fora. 7. `van-pv-1`: sim, 23 edições (1975-1989 não oficiais; 2003 pela fase final). 8. Luganville, províncias e copas de Port Vila: pular.

Ordem sugerida: van-3, van-copa-vff, van-pv-1.

## Ilhas Cook e Samoa

Fontes: quase tudo já em `data/coleta/cok-1/rsssf/` e `data/coleta/sam-1/rsssf/`; baixadas à parte (scratchpad): allsamoacup02, allsamoacup04, samoa2026, samoa2025a, cook2026, cookchamp. A web quase não acrescenta (Cook Islands News e Samoa Observer com notícias soltas; Wikipédia nada abaixo da 1ª).

### Ilhas Cook

- **a) 3ª divisão:** não existe (a 2ª era liga de reservas, extinta em 2007). Recomendação: pular.
- **b1) Air New Zealand Cup (pré-temporada de Rarotonga), `cok-pretemporada`:** RSSSF cook00-cook06. 1999 só o campeão (Sokattack = Nikao); 2000 final Tupapa 4-1 Avatiu; 2001 6 jogos da 1ª fase, semifinais e final (Nikao 3-1 Avatiu); 2002 1 jogo, semifinais, final (Tupapa 2-1 Nikao); 2003 dois grupos parciais, semifinais, final (Tupapa 0-0 Nikao, 4-2 pen.); 2004 só a final (Tupapa 0-0 Nikao, 4-3 pen.); 2005 fragmentos, campeão desconhecido. ~25 jogos. Erros de digitação: Puaikara/Arurangi = Puaikura; Tupapu = Tupapa; Nikoa = Nikao; Ataviu = Avatiu. Recomendação: fazer (prioridade baixa), 1999-2004 com campeão e 2005 sem campeão (D-31); fora as finais "Senior B"/"Men B". Alternativa: pular, como Tonga.
- **b2) Charity Shield, `cok-supercopa`:** 2000 Nikao 2-2 Avatiu (6-5 pen.); 2002 Tupapa x Avatiu e 2005 Nikao x Tupapa sem resultado; 2015 Tupapa 5-3 Takuvaine ("first ever edition"). Recomendação: pular (só 2 com vencedor). Alternativa: as 4, com D-31 em 2002 e 2005.
- **c) Ligas das outras ilhas** (Aitutaki 2004-2007, Mangaia, Pukapuka, Atiu 2001): quase só campeões. Recomendação: pular. Alternativa: `cok-aitutaki` mínima. Fora: Cook Islands Games, National Football Championship de 2018 (seleções), Purapura Games (5 contra 5).

### Samoa

- **a) `sam-3` (3º nível de Upolu):** samoa84 (só o campeão: Instant Printing), samoa04 (zonas A e B, 10+10, e o quadrangular de acesso completo, 6 jogos; sobem Konica Machine e USP), samoa07 (poucos jogos misturados: fora), samoa2021 (grupos A e B, 7+7, e semifinais; sem final), samoa2023 = temporada 2022 (tabela de 14; Faleasi'u 13 em 13). Em 2023 o 2º e o 3º nível se fundiram. Recomendação: fazer 1984, 2004 (campeão Konica Machine, 1º do quadrangular, com nota), 2021 (D-31) e 2022; 2-1-0 em 1984 e 3-1-0 nas outras; em 2004 os times de clubes da Premier/2ª divisão como times B, com nota. Alternativa: pular (muito time B, ~8 jogos).
- **b1) Champ of Champs, `sam-copa-liga`** ("Premier League Cup Champ of Champs" na RSSSF de 2003-2004; alternativa de slug `sam-champ-of-champs`): 2000 (20 clubes em 4 grupos, quartas, semifinais, 3º lugar, ~40 jogos; final Sogi 4-1 Faatoia), 2001 (2 jogos; Lepea 3-3 Moataa, 5-4 pen.), 2002 (grupos parciais, ~26 jogos; Vaivase-tai bt Hosanna), 2003 (completa, ~52 jogos; Lepea 5-2 Moataa; 3º lugar n/p), 2004 (completa, 19 clubes, ~39 jogos; Tuanaimato Breeze 3-2 Central United; Tuanaimato Breeze = Lepea). Recomendação: fazer 2000-2004 (5 edições, ~160 jogos). Fora: Plate e Bowl de 2004; 1997-1999, 2006 e 2007 (ali o Champ of Champs decidiu o título e já está na sam-1); 2008 (~4 jogos, sem campeão: na observação). Clubes: Gold Star Sogi = Sogi; Strickland Brothers / Tuanaimato Breeze = Lepea; Kiwi PL = Kiwi; Kiwi A/B times B; Manumea U-20 = "Samoa U-20"; Marist St. Josephs = Marist (Samoa); (AST) Central United = Central United (Samoa); Maagoa = Maagao; Moa Moa = Moamoa; Vikings = Viking; Faatoia: conferir com Fa'atoia United. Novos: Matautu Youth, Apia Youth, Solosolo, Lotopa, Letava, Vailima, Vaiusu. Data errada na RSSSF de 2004 (rodada 2 "Nov 14").
- **b2) GM Bakery Trophy/Cup (liga do 1º semestre), `sam-pretemporada`:** 2002 (~28 jogos com clubes de fora, sem tabela final: fora), 2003 (completa, 10 clubes, 9 rodadas; campeão Sogi), 2004 (~38 jogos, só os 3 primeiros da tabela; campeão Lupe ole Soaga). A sam-1 usou a ANZ Cup como título em 2002-2004: não há jogo repetido. Recomendação: fazer 2003 e 2004; fora os jogos "hors concours" do Manumea Samoa de 2004. Alternativa: pular, como as pré-temporadas de Tonga.
- **Fora (como nos escopos anteriores):** escudos de desafio (Challenge Shield 1984-85, North/South Shield 1999, "Shield Match", President's Cup 2008); Samoa Cup 2002 e 2004 (convites com a Samoa Americana); Samoa Cup 2018 (zonas); All Stars 2025 (seleções); copas da 2ª divisão (First Division Cup 2000, Division Cup e Plate 2001); Top-8 de 2020, 2024, 2025 (já na sam-1).
- **c) Liga de Savai'i, `sam-savaii`:** samoa2015 (1 rodada de 2014/15), samoa2016 (semanas 1 e 6), samoa2018 (3 rodadas e os 4 primeiros; campeão Saipipi). Recomendação: pular. Alternativa: mínima, 2018 com campeão e as outras D-31. Fora a Falealili District league de 2008.

### Decisões (com a recomendação)

1. Cook, 3ª divisão: pular. 2. `cok-pretemporada`: fazer (1999-2004; 2005 D-31). 3. `cok-supercopa`: pular. 4. Outras ilhas Cook: pular. 5. `sam-3`: fazer (1984, 2004, 2021 D-31, 2022); 5a campeão de 2004 = Konica Machine; 5b times de clubes de cima em 2004 como B. 6. `sam-copa-liga`: fazer 2000-2004; 6a 1997-99, 2006, 2007 só na sam-1; 6b 2008 fora; 6c Plate e Bowl fora; 6d slug `sam-copa-liga`. 7. `sam-pretemporada`: fazer 2003 e 2004. 8. Savai'i: pular. 9. Escudos, convites, seleções e copas da 2ª: fora.

Ordem sugerida: sam-copa-liga, sam-pretemporada, sam-3, cok-pretemporada (pequenas; multiagente, um commit ou dois).

## Samoa Americana, Tonga, Tuvalu e Kiribati

Páginas novas no scratchpad `fase4\asa-tga-tuv-kir\dl\rsssf\`: tuvalucuphist, tuvalucup02, kiri2016, kiri2020, kiri2021, kiri2022, kiri2024.

### Antes da fase 4: falta a fase 2 em Tuvalu e Kiribati

A fase 2 foi fechada em 22/12, antes de Tuvalu e Kiribati terem a 1ª divisão; as copas desses dois nunca foram avaliadas. **Tuvalu tem copa com fonte boa (`tuv-copa`, Independence Cup)**; Kiribati não tem copa nacional de clubes com fonte ("Kiribati: sem copa", como Vanuatu e PNG).

### KIFF Pro League (Kiribati): ainda sem campeão (conferido 23/12)

30/09/2026 "first round complete"; League 1 com 8 clubes, League 2 com 6; falta "a further round", sem data; Rainbow e Tekinati empatados no topo (28 pontos). Sem jogos depois da 1ª fase em kiri.football; Wikipédia com 2026 vazio. Recomendação: esperar.

### Samoa Americana: pular as três letras

a) não há 3ª divisão (a Division 2 de 2012-2015 já é a asa-2; RSSSF sem 2026). b) "Shield"/"Cup Match" (troféu de desafio dentro da liga, já nos jogos), liga dissidente de 2002, 7 contra 7 de 2006, Samoa Cups 2002/2004: pular. c) nada.

### Tonga

- **a) `tga-3` (Tongatapu):** 2021 Division III (tonga2021, já no repositório: grupos completos, 10 clubes, ~45 jogos e tabela; quartas com placar, semifinais "bt"/"lt", final Toloa Old Boys bt Afaa; "Hala Hopohopo = Nukuhetulu II" time B, "Vahe-Loto = Loto Tonga"); 2009 Second Division (3º nível; 3 jogos e os 3 primeiros: Kolofo'ou, Folaha, Fo'ui; "Haamoko" talvez = Ha'amoko United B); 2002 Third Division (só o campeão "Veitongo/Lotoha'apai", talvez um 2º time). Fora 2006 (nível incerto), 2022 (um jogo sem placar), 2023-2026 (sem fonte; tongafootball.to sem DNS).
- **a') `tga-2` escopo B (anos antigos):** somar 1970/71 (Division B, tabela parcial e 10 jogos; Tonga Club), 1971/72 (só o campeão, Veitongo B), 1975 (Tonga High School), 1984 (Class 2, tabela de 18 sem gols; Youth '84), 1998 (só os 3 primeiros; Kumifonua), 2002 (Funga'onetaka). Fora 1979, 1982, 1983, 1991. Segundos times à parte pela regra de clubes_tga.py.
- **b) Friendly Islands Biscuit Cup** (tonga71, tonga72): 1971 (17 times, 4 grupos sem jogos; semifinais "bt"; final 20/03/1971 Veitongo No.1 5-3 Ha'ateiho No.1); 1972 (16 times; semifinais; final de 29/04 "winner unknown"). Recomendação: dentro da `tga-copa` (1971 com campeão, 1972 D-31); alternativa `tga-copa-biscuit`. Pular os outros fragmentos (Patron's Cup 2003, pré-temporada 2000, BP Oil Challenge Cup 1998, West Star Cup 1971, Captain's Cup 1972, King's Birthday Trophy 1978, Bowl e Plate 2024/25).
- **c)** Pular: BP Cup e Independence Trophy (seleções de distritos, quase só vencedores), Inter-Island 1990, Vava'u; alternativa `tga-distritos` (~5 edições).

### Tuvalu

Fonte principal: https://www.rsssf.org/tablest/tuvalucuphist.html (só no scratchpad); jogos nas páginas tuvalu05-tuvalu2026 já em data/coleta/tuv-1/rsssf/ e na tuvalucup02. Nas copas de 2020-2023 os times têm o nome da ilha (mapa da tuv-1 resolve).

- **Fase 2 (pendente): `tuv-copa` = Independence Cup** (desde 1988, em 1º de outubro): 28 edições (1988, 1990, 1998-2013, 2015-2024); final com placar em 1988, 1990, 1998-2013, 2020-2023 (2020 e 2023 "bt"); só o campeão 2015-2019 e 2024; jogos de grupo em 2012, 2013, 2018, 2020-2023. Recomendação: só a Divisão A (primeiros times); fora B, C e "outer island teams".
- **a)** Não há 3ª divisão (a C-Division é de terceiros times). Pular.
- **b)** (todos em Funafuti, com os clubes das ilhas):
  - `tuv-copa-nbt` (NBT Cup 2006-2025; 18 edições com campeão; 15 finais com placar; jogos em 2010, 2012, 2013, 2016, 2019-2023, 2025): fazer.
  - `tuv-copa-natal` (Christmas Cup 2010-2021; 11 edições; jogos em 2012, 2013, 2020, 2021): fazer.
  - `tuv-jogos` (Tuvalu Games, futebol, 2008-2014 e 2017, mais os Mini Games de 2016; jogos em 2012-2014, 2016, 2017; dúvida 2017 liga x Jogos na observação): fazer.
  - `tuv-copa-ko` (Knock-Out Cup 1980-1990, 1998, 2001; 13 campeões; só a final de 1998 com placar; conflito 1985-1990 com a "Rothmans Knock-Out Cup", que dá sempre o Nauti): opcional; se fizer, vale a lista do Knock-Out Cup.
  - Pular: MEYS Cup 2021, Queen's Birthday 2021, Benson & Hedges 1997, Taganoa Cup 2021 (troféu de desafio), Tutokotasi Cup (Nova Zelândia).
- **c)** Ilhas de fora sem fonte: pular.

### Kiribati: pular tudo por enquanto

a) não há 3ª divisão (a League 2 da Pro League, quando tiver vencedor, pode virar `kir-2`). b) KIFF Business Runga 2026 (empresas; SB Rainbow 1-0 Tentanini), National Day Cup 2025 (só uma quarta de final; possível `kir-copa` no futuro), Taiwan Sport Tournament 2016: pular. c) Tarawa Champions League (2020-2024/25, só 2 com campeão; alternativa `kir-tarawa`), Tekinati Cup, MMB Cup, Police, Independence Cups locais, Tarawa Cup 2004, BKL Cup 2006, ligas das ilhas: pular.

### Decisões (com a recomendação)

1. `tuv-copa` (Independence Cup, 28 edições, só a Divisão A) como fase 2, antes da fase 4: sim. 2. "Kiribati: sem copa": sim. 3. Samoa Americana: pular a, b e c. 4. `tga-3`: 2002, 2009, 2021; o "Veitongo/Lotoha'apai" de 2002 como 2º time à parte. 5. `tga-2` escopo B: somar 1970/71, 1971/72, 1975, 1984, 1998, 2002. 6. Biscuit Cup dentro da `tga-copa`. 7. Tonga, regionais e distritos: pular. 8. Tuvalu, letra b: `tuv-copa-nbt`, `tuv-copa-natal`, `tuv-jogos` sim; `tuv-copa-ko` opcional (lista do Knock-Out Cup, Rothmans na observação). 9. Tuvalu 2017: dúvida só na observação. 10. KIFF Pro League: esperar; decidir depois (era nova da kir-1 ou `kir-liga`, conforme a RSSSF). 11. Kiribati: pular Business Runga, Tarawa Champions League e copas locais.

Ordem: tuv-copa; tga-3 + tga-2 (anos antigos); Biscuit Cup na tga-copa; tuv-copa-nbt, tuv-copa-natal, tuv-jogos; tuv-copa-ko se aprovada; Kiribati quando houver campeão.

