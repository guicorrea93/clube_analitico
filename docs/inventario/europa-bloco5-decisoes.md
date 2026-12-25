# Europa, bloco 5: decisões da revisão das dúvidas (24/12/2026)

Um workflow só, por frente: um revisor decidiu as dúvidas e, em seguida, um aplicador as pôs no bruto da frente (só nele).
Abaixo está o que cada revisor decidiu, como devolveu. Tudo foi aplicado, menos as ABERTA. Na junção foram aplicados os
pedidos para outros arquivos: notas em rou-bul.csv (as regiões búlgaras de Skopje e Bitola), em srb-yug.csv (o campeonato de
Skopje começa em 1921; a 2ª divisão de Sérvia e Montenegro) e em ger.csv (a 1. Klasse Luxemburg); e saíram de
subdivisoes.csv os códigos sem uso (MNE SJE, SRE e JUZ, GEO AB).

## Europa, bloco 5: decisões das dúvidas da frente Macedônia do Norte e Albânia (mkd-alb.csv) (24/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção" (nenhuma é de MKD ou ALB). A dúvida da conferência sobre a Regionalna liga é a mesma da 3ª dúvida da frente. Por isso aparece uma vez só, na decisão 1. Conferi uefa.csv, srb-yug.csv, rus-urs.csv, isl-irl.csv, eng.csv, bih-kvx.csv, gre.csv e rou-bul.csv. Fora a Regionalna liga, nenhuma linha MKD ou ALB se repete. A única linha MKD fora de mkd-alb.csv é a do Skopski podsavez (srb-yug.csv), que fica lá.

### Macedônia do Norte

1. SAI | mkd-alb.csv | Regionalna liga (1941-1944) | Conferência e frente. É repetida da linha BUL A oblastna futbolna grupa (rou-bul.csv).
   - A bg.wikipedia (temporadas de 1942 e 1943) diz que a Bulgária criou em 1942 a Скопска e a Битолска спортна област, com duas vagas cada no Държавно първенство. Eram regiões esportivas búlgaras, a 1ª fase do campeonato estatal, como as outras.
   - Não havia uma liga regional macedônia separada. A RSSSF só põe o título "as part of Bulgaria", sem nome de competição. A en.wikipedia a chama de "WW2 Regional League", sem organizador.
   - Os "campeões" da RSSSF não são todos campeões de região. Em 1942 o Makedonija Skopje jogou pela região de Sofia (bg.wikipedia) e foi vice-campeão búlgaro. Em 1941 ele entrou como clube das "novas terras", sem região.
   - Precedente: as Gauligen dos territórios anexados ficam em GER (revisão do bloco 1). A Gauliga Ostmark só passou para AUT porque o pacote austríaco conta os títulos. Aqui o pacote mkd-1 começa em 1992 e não conta 1942-1944.

   Na linha BUL A oblastna futbolna grupa (rou-bul.csv), acrescentar no fim da observação: " / em 1942-1944 também a Скопска e a Битолска спортна област (Skopje e Bitola), na Macedônia sob administração búlgara, com duas vagas cada no Държавно първенство: a RSSSF e a en.wikipedia listam como títulos macedônios de 1942 a 1944 o Makedonija Skopje (vice-campeão búlgaro em 1942, pela região de Sofia) e o ŽSK Skopje, sem linha MKD".

   Fonte: https://bg.wikipedia.org/wiki/Първенство_на_България_по_футбол_1942

2. CORRIGE | mkd-alb.csv | Prva makedonska fudbalska liga | Efeito da decisão 1. Na observação, trocar "(podsavez, guerra, liga da república, linhas próprias)" por "(o podsavez e a liga da república em linhas próprias, os de 1942-1944 na linha BUL A oblastna futbolna grupa)". Fonte: https://www.rsssf.org/tablesf/fyromchamp.html

3. CORRIGE | srb-yug.csv | Prvenstvo Skopskog loptačkog podsaveza | Frente (a "Royal District League" de 1922-1927). A linha SRB BLP não a cobre: era o campeonato da parte macedônia, abaixo do BLP. Ela entra nesta linha, como o campeonato de Cetinje de 1922-1930 (decisão 3 do bloco 4).
   - A en.wikipedia (Skoplje Football Subassociation) dá campeões de 1921-22 a 1926-27. Eram ligas de distrito (Skopje, Bitola), com final entre os campeões. O podsavez foi criado em 18/12/1926.
   - A en.wikipedia (List of Macedonian football champions) dá uma lista só, de 1922 a 1940-41: primeiro a "Royal District League", depois a "Royal Subdivision League".

   Início: 1927 → 1921. Na observação, trocar "Skopski (Skopljanski) loptački podsavez, criado em 1926-27 com os clubes do sul que eram do de Belgrado" por "Skopski (Skopljanski) loptački podsavez, criado em 18/12/1926 com os clubes do sul que eram do de Belgrado / de 1921-22 a 1926-27 campeonato da parte macedônia dentro do Beogradski loptački podsavez (linha SRB Prvenstvo Beogradskog loptačkog podsaveza), em ligas de distrito (Skopje, Bitola) com final entre os campeões, abaixo do campeonato do BLP / a en.wikipedia dá uma lista só de campeões de 1922 a 1941 (Royal District League e Royal Subdivision League)".

   Na linha SRB Prvenstvo Beogradskog loptačkog podsaveza (srb-yug.csv), trocar "perdeu Skopje (1926)" por "perdeu Skopje (1926, a parte macedônia tinha campeonato próprio abaixo deste desde 1921-22, linha MKD Prvenstvo Skopskog loptačkog podsaveza)".

   Fonte: https://en.wikipedia.org/wiki/Skoplje_Football_Subassociation

4. MANTER e CORRIGE | mkd-alb.csv | Makedonska republička fudbalska liga | Frente (o 2º nível). A divisao 2 fica.
   - A en.wikipedia (Yugoslav Second League) diz que em 1946-47 "each of the six Yugoslav federal republics had its own league". Diz também que em 1952 "each of the republics played its own second-level Republic League again", com clubes macedônios (Pobeda, Tikveš).
   - A en.wikipedia (Macedonian Republic Football League) lista todas as temporadas de 1944-45 a 1991-92, sem falhas. Ela chama a liga de 3º nível "most of the time" e diz que o campeão foi "usually promoted to Yugoslav Second League".

   Na observação, trocar "2º nível em 1946-47 e 1952 (como as ligas das outras repúblicas, a confirmar para a Macedônia)" por "2º nível em 1946-47 e 1952 (a en.wikipedia, Yugoslav Second League, dá as ligas das seis repúblicas como 2º nível nesses anos)". Trocar "/ grupos e anos de cada nível a confirmar" por "/ todas as temporadas de 1944-45 a 1991-92 jogadas (en.wikipedia) / grupos de cada época a confirmar".

   Fonte: https://en.wikipedia.org/wiki/Yugoslav_Second_League

5. MANTER (sem linha) e CORRIGE | mkd-alb.csv | Makedonska republička fudbalska liga | Frente (a "Зонска лига" do Rabotnički).
   - A mk.wikipedia dá "Зонска лига IV" em 1955-56, 1956-57 e 1957-58. A nota diz que ela decidia quem jogava o play-off da 1ª liga federal.
   - São os anos das zonas da Druga savezna liga (Zona I, II-A, II-B, III e IV). Essas zonas já são grupos da linha YUG Druga savezna liga, então ela não ganha linha.

   Acrescentar no fim da observação: " / a Зонска лига IV de 1955-56 a 1957-58 (mk.wikipedia) é a Zona IV da Druga savezna liga (linha YUG), não uma liga macedônia".

   Fonte: https://mk.wikipedia.org/wiki/Список_на_сезони_на_ФК_Работнички

6. ABERTA | mkd-alb.csv | ligas de zona e de podsavez abaixo da liga da república (1946-1991, não listadas) | Frente. Pela revisão do bloco 1, os níveis históricos abaixo do topo regional entram com uma linha por nível. Mas nenhuma fonte aberta dá nomes, níveis ou anos: a en.wikipedia da liga da república e a RSSSF não falam delas. É o mesmo caso das zonske lige bósnias (bloco 4).
   - (a) Se uma fonte der o nome e os anos (ffm.mk, ou a mk.wikipedia de clubes como Pelister, Bregalnica ou Belasica), entra uma linha por nível. Exemplo para o 1º nível abaixo: `MKD;regional;;Podsojuzni fudbalski ligi (SR Makedonija);4;liga;<início>;1991;extinto;Подсојузни фудбалски лиги / ligas dos podsavezi (Skopje, Bitola, Štip e outros) abaixo da Makedonska republička fudbalska liga (linha própria) / o campeão subia para a liga da república / 4º nível na maior parte do tempo, 5º de 1988 a 1992 (abaixo da Međurepublička liga) / uma linha para o conjunto / a pirâmide ia até o 5º nível;<fonte>`. A divisao é o nível mais alto que a liga teve: 4, ou 3 se foi o caso em 1946-47 e 1952.
   - (b) Se não houver fonte, fica sem linha. Na observação da liga da república, acrescentar " / abaixo dela, ligas de zona e de podsavez sem fonte para nomes e anos".

   Fonte: https://en.wikipedia.org/wiki/Macedonian_Republic_Football_League

7. MANTER e CORRIGE | mkd-alb.csv | Kup na SR Makedonija | Frente (vaga na Copa da Iugoslávia).
   - A linha fica por outro motivo: é a copa da federação da república, antecessora da FFM (seção 3, item 2). A RSSSF e a en.wikipedia a listam.
   - Nenhuma das duas diz se ela dava vaga no Kup maršala Tita, mas as duas dão as edições que faltam.

   Na observação, trocar "algumas edições não disputadas e 1948-49 desconhecida" por "sem edição em 1955-56 e 1974-75 e campeão de 1948-49 desconhecido (RSSSF e en.wikipedia)". Trocar "vaga na fase principal da Copa da Iugoslávia (Kup maršala Tita) a confirmar, como nas copas das outras repúblicas" por "entra como copa da federação da república / vaga na fase principal da Copa da Iugoslávia (Kup maršala Tita) a confirmar: a RSSSF e a en.wikipedia não a citam (a copa eslovena dava, linha SVN Pokal Slovenije (republiški pokal))".

   Fonte: https://rsssf.org/tablesf/fyromcuphist.html

8. CORRIGE | mkd-alb.csv | Opštinski fudbalski ligi (5. MFL) | Frente (início). A en.wikipedia (Macedonian Municipal Football Leagues) diz que as ligas municipais são o "fourth- and fifth-highest tier", fundadas em 1992.

   Início: vazio → 1992. Na observação, trocar "nome de cada liga e início a confirmar" por "a en.wikipedia dá as ligas municipais como 4º e 5º nível desde 1992 / nome de cada liga e início em cada OFS a confirmar".

   Fonte: https://en.wikipedia.org/wiki/Macedonian_Municipal_Football_Leagues

9. ABERTA | mkd-alb.csv | Prvenstvo na rezervite na Prva liga | Frente (nome e situação). A en.wikipedia só diz "established in 2014": é dos times reservas dos clubes da Prva liga, sem limite de idade citado. Ela não dá organizador nem temporadas, e a busca não achou nada no ffm.mk. A linha fica, porque existe e é nacional (seção 3, item 5).
   - (a) Se o ffm.mk mostrar edições recentes, fica como está, com o nome macedônio do regulamento.
   - (b) Se acabou, fim = a última temporada e situacao extinto.
   - (c) Se for sub-21 ou sub-23, sai (é base, seção 1).

   Onde buscar: regulamentos e tabelas no ffm.mk. Fonte: https://en.wikipedia.org/wiki/Macedonian_First_Football_League_Reserves_Championship

### Albânia

10. CORRIGE | mkd-alb.csv | Kategoria Superiore | Frente (nomes da elite). As fontes não batem, então a observação dá as duas versões.
    - A en.wikipedia (tabela "Names") dá Kampionati Kombëtar Shqiptar de 1930 a 2003 e Kategoria Superiore desde 2003.
    - A sq.wikipedia diz que antes ela se chamava Kategoria e Parë e Kategoria A1, e Kategoria Superiore "që nga viti 1999".
    - Nas páginas da en.wikipedia, o 2º e o 3º nível trocam de nome na temporada 2003-04, e a Kategoria e Tretë de hoje (4º nível) nasce em 2003. Isso fecha com uma reforma em 2003.

    Na observação, trocar "Kampionati Kombëtar Shqiptar (desde 1930) / Kategoria e Parë e Kategoria A1 até 1998 (sq.wikipedia) / Kategoria Superiore desde 1998 (Abissnet Superiore desde 2021)" por "Kampionati Kombëtar Shqiptar (o campeonato nacional, desde 1930) / o 1º nível se chamou Kategoria e Parë e Kategoria A1 / Kategoria Superiore desde 2003-04 pela en.wikipedia (com a troca de nomes das outras divisões) ou desde 1999 pela sq.wikipedia / Abissnet Superiore desde 2021 (patrocínio)". Trocar "1948-49 abandonado e 1968-69 sem campeão" por "1948-49 abandonado (o de 1949 é outra edição) e 1968-69 sem campeão (a RSSSF dá sem disputa)".

    Fonte: https://en.wikipedia.org/wiki/Kategoria_Superiore

11. CORRIGE | mkd-alb.csv | Kategoria e Parë | Frente (ano da troca de nomes). A tabela de campeões da en.wikipedia dá Kategoria e Dytë até 2002-03 e Kategoria e Parë desde 2003-04.

    Na observação, trocar "Kategoria e Dytë (2º nível) de 1930 a 2003-04 / Kategoria A2 / Kategoria e Parë desde 2004-05 (sq.wikipedia dá 2005)" por "Kategoria e Dytë (2º nível) de 1930 a 2002-03 / Kategoria A2 / Kategoria e Parë desde 2003-04 (temporadas da en.wikipedia, na reforma em que o 1º nível virou Kategoria Superiore / a sq.wikipedia dá 2005)". Trocar "não confundir com a Kategoria e Parë de antes de 1998 (nome do 1º nível" por "não confundir com a Kategoria e Parë de antes de 2003 (nome do 1º nível".

    Fonte: https://en.wikipedia.org/wiki/Kategoria_e_Parë

12. CORRIGE | mkd-alb.csv | Kategoria e Dytë | Frente (ano da troca de nomes). A en.wikipedia se contradiz: o texto diz "since the 2004–05 season", mas a tabela dá Kategoria e Tretë até 2002-03 e Kategoria e Dytë desde 2003-04. Fica a tabela, que fecha com as outras divisões.

    Na observação, trocar "Kategoria e Tretë (3º nível) de 1960 até 2004-05 / Kategoria e Dytë desde 2005 (en.wikipedia: Second Division desde 2004-05)" por "Kategoria e Tretë (3º nível) de 1960 a 2002-03 / Kategoria e Dytë desde 2003-04 (tabela da en.wikipedia / o texto da en.wikipedia dá 2004-05 e a sq.wikipedia 2005)".

    Fonte: https://en.wikipedia.org/wiki/Kategoria_e_Dytë

13. CORRIGE | mkd-alb.csv | Kategoria e Tretë | Frente (a fundação em 2003 não fechava). Agora fecha com a troca de nomes de 2003-04 (decisões 10 a 12).

    Na observação, trocar "(4º nível desde a troca de nomes de 2004-05, a confirmar)" por "(4º nível desde 2003-04, quando as divisões trocaram de nome e o 1º nível virou Kategoria Superiore)".

    Fonte: https://sq.wikipedia.org/wiki/Kategoria_e_Tretë

14. MANTER (sem linha) | mkd-alb.csv | Kategoria Amatore I a III (não listadas) | Frente. Ficam fora.
    - A sq.wikipedia diz que os últimos da Kategoria e Tretë "nuk bien më poshtë" (não caem mais). Antes, caíam para a Kategoria Amatore I.
    - Nenhuma fonte cita acesso delas para a Tretë. Sem acesso nem rebaixamento, são amadoras ao lado da pirâmide (seção 3, item 6), como as ligas sênior irlandesas.
    - Se um regulamento da FSHF mostrar acesso da Amatore I para a Tretë, entra uma linha com divisao 5.

    Fonte: https://sq.wikipedia.org/wiki/Kategoria_e_Tretë

15. MANTER (sem linha) | mkd-alb.csv | torneio de Fier de 1911 (não listado) | Frente. Fica fora.
    - A RSSSF diz que ele foi organizado "at the occasion of a local fair", em mata-mata, antes de existir a FSHF (1930).
    - A sq.wikipedia o chama de evento não oficial ("eveniment jozyrtar").
    - Basta a citação que já está na observação da Kategoria Superiore.

    Fonte: https://www.rsssf.org/tablesa/albachamp.html

16. CORRIGE | mkd-alb.csv | Kupa e Shqipërisë | Frente (ano de início). A en.wikipedia (1938–39 Albanian Cup) diz que a edição começou em 11/12/1938 e acabou em 22/01/1939. Pela regra da 5.2, a temporada que cruza o ano usa o ano em que começou.

    Início: 1939 → 1938. Na observação, trocar "1ª edição 1938-39 em pontos corridos (Tirana), jogada em 1939 (a infobox da en.wikipedia dá fundação em 1938)" por "1ª edição 1938-39 em pontos corridos (Tirana), de 11/12/1938 a 22/01/1939".

    Fonte: https://en.wikipedia.org/wiki/1938–39_Albanian_Cup

## Europa, bloco 5: decisões das dúvidas da frente Belarus e Lituânia (blr-ltu.csv) (24/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri o que a junção decidiu:
- o campeonato lituano de 1922-1943 e o de 1990 são PARTE da A lyga;
- os grupos das apygardos de Kaunas, Klaipėda e Šiauliai (1924-1930) são PARTE do campeonato do entreguerras;
- a Sekmadienio futbolo lyga saiu.

As dúvidas da conferência sobre BLR (o nível das voblasts e a Kubak sezona) são as mesmas da frente: estão nas decisões 1 e 6.
Nenhuma linha BLR ou LTU se repete em uefa.csv, srb-yug.csv, rus-urs.csv, isl-irl.csv ou eng.csv. A Liga Báltica de 1990 e a de 2007-2010 ficam só em uefa.csv. Os okręgi poloneses de Wilno, Białystok e Polesie (pol.csv) são de antes da guerra e não se repetem em LTU nem em BLR.

### Belarus: pirâmide de hoje

1. MANTER (divisao 3) e CORRIGE | blr-ltu.csv | Chempiyanat Brestskai voblastsi, Chempiyanat Homelskai voblastsi, Chempiyanat Hrodzenskai voblastsi, Chempiyanat Mahilyowskai voblastsi, Chempiyanat Minskai voblastsi, Chempiyanat horada Minska, Chempiyanat Vitsebskai voblastsi | Conferência e frente. A divisao fica 3, porque é o nível de hoje e os clubes delas passam à fase final nacional da Druhaya Liga. Elas não viram parte, porque o título é da voblast. Mas a troca não começou em 2025:
   - a RSSSF mostra a Druhaya Liga com fase regional por voblast e fase final desde pelo menos 2021 ("Top 16 teams proceed to the Final Playoff Stage");
   - em 2022, a ru.wikipedia diz que eram zonas da própria liga ("6 зон в соответствии с областным делением и 7-я зона, представляющая город Минск");
   - em 2024, a ru.wikipedia diz que "Региональный этап проводился региональными федерациями футбола", com tabelas como "Брестская область, Высшая лига";
   - a reforma da АБФФ (a "Региональная лига — третья лига") foi barrada pelo Ministério do Esporte em abril de 2024.

   Nas sete linhas, trocar "4º nível de 1992 a 2024" por "4º nível desde 1992 (a ru.wikipedia, com dados de 2020, põe os campeonatos das voblasts e de Minsk no 4º nível, com pedido de acesso para os três primeiros)". Trocar também "desde 2025 é a fase regional da Druhaya Liga (3º nível), com vaga na fase final (RSSSF)" por "desde 2024 é a fase regional da Druhaya Liga (3º nível), jogada pelas federações regionais, com vaga na fase final (ru.wikipedia 2024, RSSSF 2025) / em 2021-2022 a fase regional era em zonas da própria Druhaya Liga, e 2023 fica a confirmar". Em Brest, o trecho "(os primeiros podiam pedir acesso à Druhaya Liga)" sai.

   Fonte: https://ru.wikipedia.org/wiki/Вторая_лига_Белоруссии_по_футболу_2024
2. CORRIGE | blr-ltu.csv | Pershaya liha Brestskai voblastsi, Klas B Homelskai voblastsi, Klas B Hrodzenskai voblastsi, Klas B Mahilyowskai voblastsi, Pershaya liha Vitsebskai voblastsi, Druhaya liha Vitsebskai voblastsi | Consequência da decisão 1. Nas cinco primeiras, trocar "5º nível até 2024 e 4º desde 2025" por "5º nível até 2023 e 4º desde 2024". Na Druhaya liha Vitsebskai voblastsi, trocar "5º nível desde 2025 (6º antes, fora do corte)" por "5º nível desde 2024 (6º antes, fora do corte)" | https://ru.wikipedia.org/wiki/Вторая_лига_Белоруссии_по_футболу_2024
3. CORRIGE | blr-ltu.csv | Druhaya Liga | Consequência da decisão 1. Trocar "desde 2025 (RSSSF) tem uma fase regional jogada nos campeonatos das voblasts e da cidade de Minsk (linhas próprias) e uma fase final nacional em seis grupos de seis, com os times B dos clubes da Vysheyshaya Liga" por "tem fase regional por voblast e fase final nacional desde ao menos 2021 (RSSSF) / desde 2024 a fase regional é jogada nos campeonatos das voblasts e da cidade de Minsk (linhas próprias), e em 2025 a fase final teve seis grupos de seis, com os times B dos clubes da Vysheyshaya Liga / a reforma da АБФФ de 2023-24, que criaria uma liga regional de 4º nível, foi barrada pelo Ministério do Esporte em abril de 2024 (ru.wikipedia)" | https://rsssf.org/tablesw/witr2021.html
4. MANTER (sem linha nova) | blr-ltu.csv | Chempiyanat Minskai voblastsi e Chempiyanat horada Minska (2ªs divisões, não listadas) | Frente. Não há 2ª divisão à parte. Na RSSSF de 2025, a voblast de Minsk é um campeonato só, de 24 clubes: o "Group Best" e os grupos Norte e Sul, com playoffs para os lugares 9 a 24. A cidade de Minsk tem uma liga única de 10 clubes | https://rsssf.org/tablesw/witr2025.html
5. MANTER | blr-ltu.csv | Kubak Brestskai voblastsi, Kubak Homelskai voblastsi, Kubak Hrodzenskai voblastsi, Kubak Mahilyowskai voblastsi, Kubak Minskai voblastsi, Kubak horada Minska, Kubak Vitsebskai voblastsi; e o inicio vazio dos campeonatos das voblasts | Frente. As copas ficam, pela seção 3, item 3 (as copas da subdivisão cujo campeonato entra). São só sete, e a RSSSF de 2025 traz as sete com final. O inicio fica vazio, porque nenhuma fonte aberta dá a 1ª edição | https://rsssf.org/tablesw/witr2025.html

### Belarus: supercopas

6. SAI | blr-ltu.csv | Kubak sezona | Conferência e frente. A ru.wikipedia diz: "Официального статуса этот трофей не получил, и в дальнейшем его розыгрыш не проводился". A estatística da supercopa diz "Без учёта матча за Кубок Сезона (1994 год)". Na linha Superkubak Belarusi, trocar "a Kubak sezona de 1994 e a supercopa da RSS (1984-1992) são linhas próprias, sem unificação" por "a supercopa da RSS (1984-1992) é linha própria, sem unificação / o Кубок сезона de 1994 (Dinamo Minsk x Fandok Bobruisk, jogo único) fica sem linha: não teve status oficial (ru.wikipedia) e a estatística da supercopa não o conta" | https://ru.wikipedia.org/wiki/Суперкубок_Белоруссии_по_футболу
7. CORRIGE e ABERTA | blr-ltu.csv | Superkubok Belorusskoi SSR | Frente.
   - **Corrige.** A en.wikipedia diz que o campeão da RSS jogava o "Season's Cup" contra o dono da copa da república. A RSSSF confirma: em 1984 jogaram o Obuvschik Lida (campeão de 1983) e o Torpedo Zhodino (copa de 1983), e em 1988 o SKIF Minsk, dono da copa, não jogou. Trocar "Суперкубок Белорусской ССР / supercopa da RSS da Bielorrússia (RSSSF: List of Super Cup Finals before independence) / em ida e volta entre o campeão da copa e o vice" por "Суперкубок Белорусской ССР / Кубок сезона / Season's Cup (en.wikipedia) / supercopa da RSS da Bielorrússia (RSSSF: List of Super Cup Finals before independence) / em ida e volta entre o campeão da RSS e o dono da copa da república".
   - **Fica aberta.** Nenhuma fonte dá o organizador, e a ru.wikipedia não tem página (404). É o caso do Superkubok SSSR, que saiu no bloco 4 por ser de um jornal. (a) Se foi da federação ou do comitê de esportes da RSS, fica, com o nome do organizador. (b) Se foi de um jornal, sai, e a linha Superkubak Belarusi perde a menção a ela. Recomendação: (a) até haver fonte (anuários da АБФФ, footballfacts.ru).

   Fonte: https://en.wikipedia.org/wiki/Football_Championship_of_the_Belarusian_SSR

### Belarus: nomes e anos

8. CORRIGE | blr-ltu.csv | Pershaya Liga | Frente. A ru.wikipedia confirma: "до 1998 года турнир назывался Вторая лига". Trocar "chamada Вторая лига de 1992 a 1997 e Первая лига desde 1998 segundo a ru.wikipedia (a confirmar) / Maxline Pershaya Liga (patrocínio, a confirmar)" por "chamada Вторая лига de 1992 a 1997 e Первая лига desde 1998 (ru.wikipedia: 'до 1998 года турнир назывался Вторая лига') / Maxline Pershaya Liga (patrocínio, no quadro da ru.wikipedia)". A ru.wikipedia também confirma o nome Третья лига da Druhaya Liga | https://ru.wikipedia.org/wiki/Первая_лига_Белоруссии_по_футболу
9. CORRIGE | blr-ltu.csv | Vysheyshaya Liga | Achado na revisão. O ano civil começou em 1996, porque 1995 foi um outono de transição (é o que diz o pacote blr-1). Trocar "outono-primavera de 1992-93 a 1994-95, ano civil desde 1995" por "outono-primavera de 1992-93 a 1994-95, outono de transição em 1995 e ano civil desde 1996" | https://en.wikipedia.org/wiki/Belarusian_Premier_League
10. MANTER (sem linha) | blr-ltu.csv | Kubok Federatsii (não listado) | Frente. A ru.wikipedia só o cita na barra lateral, sem página, sem organizador e sem anos | https://ru.wikipedia.org/wiki/Система_футбольных_лиг_Белоруссии
11. CORRIGE | blr-ltu.csv | Chempionat BSSR sredi gorodov e Chempionat Belorusskoi SSR | Frente. A en.wikipedia dá as edições não oficiais em 1922, 1924, 1926, 1928 e 1933, com os campeões dados pelo nome da cidade, e as regulares desde 1934.
   - Chempionat BSSR sredi gorodov: o fim passa de `1928` para `1933`. Na observação, trocar "Чемпионат Белорусской ССР (1922-1928)" por "Чемпионат Белорусской ССР (1922-1933)". Trocar também "edições em 1922, 1924, 1926 e 1928 (sem edição em 1923, 1925 e 1927)" por "edições em 1922, 1924, 1926, 1928 e 1933 (sem edição em 1923, 1925, 1927 e 1929-1932) / a de 1928 fez parte da Espartaquíada bielorrussa / a en.wikipedia chama todas de não oficiais".
   - Chempionat Belorusskoi SSR: o inicio passa de `1933` para `1934`. Na observação, trocar "a RSSSF dá 1933 (Homiel) e a ru.wikipedia dá edições regulares desde 1934" por "edições regulares desde 1934 (en.wikipedia e ru.wikipedia) / a de 1933 (Homiel, RSSSF) fica na linha Chempionat BSSR sredi gorodov, com as não oficiais".
   - Os campeonatos das cidades de Homiel e de Mahilioŭ de 1911 seguem sem linha, porque são de cidade e não deram título do país.

   Fonte: https://en.wikipedia.org/wiki/Football_Championship_of_the_Belarusian_SSR

### Copas das RSS (Belarus e Lituânia)

12. MANTER e CORRIGE | blr-ltu.csv | Kubok Belorusskoi SSR | Frente. Fica linha própria, com o período inteiro, como as copas das RSS da Armênia, da Letônia, do Cazaquistão, do Azerbaijão e da Moldávia. A RSSSF mostra que o Dinamo Minsk, da liga soviética, ganhou em 1936 e em 1940. Trocar "/ a confirmar se os times de mestres jogavam: se ela virou copa só de КФК, o fim passa ao último ano com eles" por "/ o Dinamo Minsk, da liga soviética, ganhou em 1936 e 1940 (RSSSF) / depois da guerra fica a confirmar se os times de mestres jogavam / fica como as copas das RSS da Armênia, da Letônia, do Cazaquistão, do Azerbaijão e da Moldávia (linhas próprias)" | https://rsssf.org/tablesw/witrcuphistfull.html
13. REPETIDA | blr-ltu.csv | sai Tiesos taurė, fica LFF taurė | Frente. Aqui é a mesma copa com outro nome e outro organizador, e não o caso das outras RSS. Segundo a lt.wikipedia, ela foi criada em 1947 pelo jornal Tiesa e "suteiktas nacionalinės taurės statusas". A mesma página diz: "1991 m. iš „Tiesos" laikraščio taurės varžybų organizavimą perėmė Lietuvos futbolo federacija". A lt.wikipedia dá uma lista só de finais desde 1947, e a RSSSF conta as vitórias juntas: "Number of Cup Wins (81; all since 1947)". Não há pacote de copa, então nenhum slug muda. Na LFF taurė, o inicio passa de `1990` para `1947`. Na observação, trocar "LFF desde 1991, quando o Tiesos taurė (linha própria) virou copa nacional" por "Tiesos taurė 1947-1991 (Кубок Литовской ССР): criado em 1947 pelo jornal Tiesa, com status de copa nacional, só para os times do campeonato da RSS (sem os da liga soviética, como o Žalgiris) / a LFF assumiu a organização em 1991 (lt.wikipedia) / a lt.wikipedia dá uma lista só de finais desde 1947, e a RSSSF conta as vitórias juntas ('all since 1947')" | https://lt.wikipedia.org/wiki/Lietuvos_futbolo_taurė

### Lituânia: pirâmide

14. MANTER e CORRIGE | blr-ltu.csv | LFF II lyga B divizionas | Frente. A divisao fica 4. A lt.wikipedia diz que a II lyga tem uma divisão A (16 clubes) e uma B (12): os dois últimos da A caem para a B e os dois primeiros da B sobem. A página de 2025 já lista times de 2024 nas duas, e o inicio 2024 fica. Trocar "/ a confirmar o rebaixamento para a LFF III lyga" por "/ recebe os clubes que sobem da LFF III lyga, e a lt.wikipedia não cita rebaixamento da B para ela" | https://lt.wikipedia.org/wiki/2025_m._LFF_II_lyga
15. MANTER e CORRIGE | blr-ltu.csv | LFF III lyga | Frente. A divisao fica 5. Trocar "/ 4º nível até 2023 e 5º desde 2024 (abaixo da II lyga B)" por "/ 4º nível até 2023 e 5º desde 2024, abaixo da II lyga B (a lt.wikipedia da III lyga ainda diz 4º nível, mas a da II lyga de 2025 põe a III lyga abaixo da B)". A liga de 5º nível de 1994-1995 fica sem linha: em 1994 esta liga se chamava IV lyga e era o 4º nível, e nenhuma fonte dá um nível abaixo dela | https://lt.wikipedia.org/wiki/LFF_III_lyga
16. NOVA | blr-ltu.csv | Lietuvos futbolo pirmenybės, antrasis lygis (1924-1943) | Frente. Entra pela regra dos níveis históricos (uma linha por nível). `LTU;nacional;;Lietuvos futbolo pirmenybės, antrasis lygis (1924-1943);2;liga;1924;1943;extinto;2º nível do campeonato lituano do entreguerras / B grupė 1924, B klasė 1927, A klasė 1931, Sričių lyga 1938, II lyga 1940, Rajonų klasės 1942 (lt.wikipedia) / em 1924-1930 jogado dentro das apygardos, como o 1º nível / a lt.wikipedia dá a fundação do 2º nível em 1923 / fim junto com o 1º nível (linha Lietuvos futbolo pirmenybės) / o 3º nível (C klasė, 1925 e 1931) fica sem linha: as fontes não dão os anos / a lt.wikipedia liga este nível à LFF I lyga de hoje, sem unificação de títulos;https://lt.wikipedia.org/wiki/LFF_I_lyga`
17. NOVA | blr-ltu.csv | Lietuvos TSR futbolo pirmenybės, antrasis lygis (1946-1989) | Frente. É o mesmo critério: era o 4º nível soviético em 1946-1962 e o 5º depois. `LTU;nacional;;Lietuvos TSR futbolo pirmenybės, antrasis lygis (1946-1989);4;liga;1946;1989;extinto;2º nível do campeonato da RSS da Lituânia, abaixo da linha Lietuvos TSR futbolo pirmenybės / II grupė 1946, B klasė 1951, B grupė 1954, B klasė 1955, I grupė 1960, A klasės II grupė 1964, A klasė 1967, A grupė 1973, I grupė 1981, I lyga 1987 (lt.wikipedia) / em 1956 em zonas e cidades, cujos campeões disputavam a vaga na A klasė / nível soviético: 4º em 1946-1962 e 5º depois / o 2º nível de 1990 fica a confirmar: a lt.wikipedia diz que a liga única de hoje foi formada em 1991 (linha LFF I lyga) / a lt.wikipedia liga este nível à LFF I lyga, sem unificação de títulos;https://lt.wikipedia.org/wiki/LFF_I_lyga`
18. CORRIGE | blr-ltu.csv | LFF I lyga e Lietuvos TSR futbolo pirmenybės | Consequência das decisões 16 e 17.
   - Na LFF I lyga, trocar "a lt.wikipedia liga o nível aos 2º níveis do entreguerras (B grupė 1924, B klasė 1927, A klasė 1931, Sričių lyga 1938) e da RSS (II grupė, B klasė, I grupė, A klasė, I lyga 1987), sem linha própria" por "a lt.wikipedia liga o nível aos 2º níveis do entreguerras e da RSS (linhas próprias, sem unificação) e diz que a liga única de hoje foi formada em 1991".
   - Na Lietuvos TSR futbolo pirmenybės, trocar "/ o 2º nível da república (II grupė, B klasė, I lyga) não tem linha" por "/ o 2º nível da república tem linha própria (Lietuvos TSR futbolo pirmenybės, antrasis lygis)".

   Fonte: https://lt.wikipedia.org/wiki/LFF_I_lyga

### Lituânia: o resto

19. CORRIGE | blr-ltu.csv | Kauno apygardos pirmenybės, Klaipėdos apygardos pirmenybės, Šiaulių apygardos pirmenybės | Frente (nomes). As três continuam PARTE. A lt.wikipedia de 1925 não dá nome oficial e só usa o nome da apygarda como título de seção. Nas três, trocar "/ nome a confirmar" por "/ nome descritivo: a lt.wikipedia só usa o nome da apygarda como título de seção" | https://lt.wikipedia.org/wiki/1925_m._Lietuvos_futbolo_pirmenybės
20. MANTER (sem linha) | blr-ltu.csv | campeonato de reservas da Lituânia (não listado) | Frente. Nenhuma fonte dá um campeonato nacional de reservas sem limite de idade. Os times B jogam a I lyga e a II lyga | https://en.wikipedia.org/wiki/A_Lyga
21. MANTER (sem linha) | blr-ltu.csv | Kooperacijos taurė, Žiemos taurė, Pavasario taurė, Sekminių taurė e Tautinė olimpiada (não listadas) | Frente. A lt.wikipedia diz que os torneios de antes da guerra não tiveram status oficial de copa nacional | https://lt.wikipedia.org/wiki/Lietuvos_futbolo_taurė

### Belarus: achado sem linha

22. ABERTA | blr-ltu.csv | 2º nível do campeonato da RSS da Bielorrússia (não listado) | Achado na revisão, com o critério das decisões 16 e 17. A en.wikipedia cita uma "Second League" da RSS, sem dados em 1966-1969 e 1974-1988. Seria o 4º nível soviético nos anos 1940 e 1950 e o 5º depois. Nenhuma fonte dá o nome e os anos. (a) Se uma fonte der os anos, entra `BLR;nacional;;Chempionat Belorusskoi SSR, vtoraya gruppa;4;liga;<início>;<fim>;intermitente;2º nível do campeonato da RSS da Bielorrússia, abaixo da linha Chempionat Belorusskoi SSR / 4º nível soviético nos anos 1940 e 1950 e 5º depois / anos sem dados 1966-1969 e 1974-1988 (en.wikipedia);<fonte>`. (b) Se não houver fonte, fica sem linha, como a B klase da Letônia (ABERTA 14 do bloco 4). Recomendação: (b), decidida junto com a Letônia | https://en.wikipedia.org/wiki/Football_Championship_of_the_Belarusian_SSR

### Recado para a junção (fora do bruto)

23. Códigos de uf (conferência), todos ISO 3166-2, para subdivisoes.csv: `BLR;BR;Brest (voblast);região`, `BLR;HO;Homiel (voblast);região`, `BLR;HR;Hrodna (voblast);região`, `BLR;MA;Mahilioŭ (voblast);região`, `BLR;MI;Minsk (voblast);região`, `BLR;HM;Minsk (cidade);cidade`, `BLR;VI;Viciebsk (voblast);região`, `LTU;KU;Kaunas (apygarda de 1924-1930, código do condado de hoje);distrito`, `LTU;KL;Klaipėda (apygarda de 1924-1930, código do condado de hoje);distrito`, `LTU;SA;Šiauliai (apygarda de 1924-1930, código do condado de hoje);distrito` | https://en.wikipedia.org/wiki/ISO_3166-2:BY

### Sites fora do ar ou com erro

- Nenhum. A ru.wikipedia não tem página da supercopa da RSS (já sabido). Não insisti.

### Resumo

- 23 itens: 22 decisões e 1 recado de códigos. As 22 contam 7 MANTER (5 delas sem linha nova), 10 CORRIGE (3 delas junto com MANTER e 1 junto com ABERTA), 2 NOVA, 1 SAI, 1 REPETIDA e 2 ABERTA.
- Todos os trechos a trocar foram conferidos no bruto e existem com o texto exato.

## Europa, bloco 5: decisões das dúvidas da frente Gibraltar, Andorra e Malta (gib-and-mlt.csv) (24/12/2026)


Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Conferi uefa.csv, esp.csv e eng.csv: nenhuma linha de GIB, AND ou MLT se repete neles. A dúvida da conferência sobre a Euro Cup é a mesma da frente e aparece uma vez só, na decisão 6. A outra dúvida da conferência (código GOZ) está na decisão 1.

### Malta: níveis e Gozo

1. MANTER | gib-and-mlt.csv | Gozo Football League First Division, Gozo Football League Second Division e Gozo Third Division | Frente e conferência.
   - Ficam com divisao 1, 2 e 3 da pirâmide de Gozo.
   - A en.wikipedia diz que os clubes de Gozo não podem entrar nas ligas maltesas (só "há esperança" de uma competição única no futuro). Então a pirâmide de Gozo fica fora da nacional, como os estaduais do Brasil (seção 5.2).
   - As observações já explicam isso. Nada a mudar.
   - A Gozo Third Division fica como está (datas vazias): só aparece nos modelos de navegação da en.wikipedia (ver decisão 23).
   - Código GOZ: já existe em subdivisoes.csv (linha 518). A dúvida da conferência está resolvida para MLT.

   Fonte: https://en.wikipedia.org/wiki/Maltese_football_league_system
2. CORRIGE | gib-and-mlt.csv | Maltese Challenge League | Frente (nome do 2º nível antes de 1980).
   - A RSSSF tem a "Second Division" em 1922-23, com resultados. O nome está confirmado.
   - Em 1980-81 a Premier League foi criada no topo e cada nível ganhou o nome do de cima: em 1996-97 a RSSSF dá First Division = 2º nível, Second = 3º, Third = 4º.
   - A en.wikipedia (Football in Malta) diz que houve uma liga só até 1939-40 e que o 2º nível teve vida curta. A RSSSF desmente isso para 1922-23. Fica a nota.

   Na observação, trocar "chamada Second Division até 1979-80 (a confirmar)" por "chamada Second Division até 1979-80 (RSSSF, malt23.html: Second Division em 1922-23)". Trocar "/ a en.wikipedia dá fundação em 2019 na ficha, por conta do nome novo" por "/ em 1980-81 os níveis ficaram e os nomes mudaram, com a criação da Premier League no topo / a en.wikipedia (Football in Malta) diz que a liga foi única até 1939-40 e que o 2º nível teve vida curta, o que a RSSSF desmente para 1922-23: houve temporadas sem 2º nível (anos a confirmar) / a ficha da en.wikipedia (Maltese Challenge League) dá 1910".

   Fonte: https://rsssf.org/tablesm/malt23.html
3. CORRIGE | gib-and-mlt.csv | Maltese Second Division | Frente (início do 3º nível e o que houve em 1980-81).
   - A linha passa a ser a do 3º nível, como a Challenge League é a do 2º.
   - A RSSSF tem um 3º nível (Third Division) em 1912-13 e em 1922-23 ("second time a third level league was held; the first time had been in 1912/13").
   - A Sons of Malta Cup (1967-1980) teve versões para a Second e a Third Division (maltafootball.com). Então havia 3º nível nos anos 1970.
   - Em 1996-97 a Second Division era o 3º nível, com seções A e B (RSSSF, malt97.html).

   Campo inicio: `1912`. Observação nova: "BOV Second Division (patrocínio) / MFA / linha do 3º nível até 2019-20 / chamado Third Division antes de 1980-81 (RSSSF: 1912-13 e 1922-23, malt23.html, e a Sons of Malta Cup teve versões da Second e da Third Division nos anos 1970) e Second Division desde 1980-81, quando a Premier League foi criada no topo e cada nível ganhou o nome do de cima / sem continuidade comprovada antes de 1980: houve temporadas sem 3º nível (anos a confirmar) / em 1996-97 tinha seções A e B (RSSSF, malt97.html) / a RSSSF lista campeões desde 1996-97 e a en.wikipedia desde 2000-01 / não é a Second Division de antes de 1980 (2º nível, linha Maltese Challenge League) / fundida em 2020 com a Third Division na National Amateur League (linha própria)".

   Fonte: https://rsssf.org/tablesm/malt23.html
4. CORRIGE | gib-and-mlt.csv | Maltese Third Division | Frente (início do 4º nível).
   - A RSSSF já tem o 4º nível (Third Division) em 1996-97. A fundação em 2000 da ficha da en.wikipedia não vale.
   - A en.wikipedia (Football in Malta) só diz que o 4º nível surgiu nas últimas décadas do século 20. O início fica vazio (decisão 23).

   Na observação, trocar "a RSSSF lista campeões desde 1996-97 e a en.wikipedia dá fundação em 2000: início a confirmar na MFA" por "a RSSSF já tem o 4º nível em 1996-97 (malt97.html), então a fundação em 2000 da ficha da en.wikipedia não vale / a en.wikipedia (Football in Malta) só diz que o 4º nível surgiu nas últimas décadas do século 20: início a confirmar na MFA / não é a Third Division de antes de 1980 (3º nível, linha Maltese Second Division)".

   Fonte: https://rsssf.org/tablesm/maltlowchamp.html
5. MANTER (fora) | gib-and-mlt.csv | liga amadora da MAFA (1922-1932, não listada) | Frente. Fica fora.
   - A RSSSF diz só que a MAFA "served as second level league for a while and still exists". Não dá anos, nem acesso.
   - A MAFA era uma associação à parte da MFA e de amadores. É o caso das federações paralelas (o ATSB) e das amadoras sem acesso (as ligas sênior irlandesas), que saíram.
   - O 2º nível da própria MFA existia em 1922-23 (decisão 2).

   Fonte: https://www.rsssf.org/tablesm/maltamafoot.html

### Malta: copas e supercopas antigas

6. SAI | gib-and-mlt.csv | Euro Cup | Conferência e frente.
   - O maltafootball.com a chama de "a pre-season tournament for the teams competing in UEFA competitions". A RSSSF diz que a Independence Cup foi estendida em 1969-70 "as preparation for the European cups", e que ela virou a Euro Cup em 1982 e a Löwenbräu Cup em 1993.
   - É torneio de pré-temporada, e a seção 1 o tira. É o caso da Watney Cup, da Drybrough Cup e da Ziemas kauss letã, que saíram mesmo com vaga por critério.
   - O "no longer considered as an official competition" do maltafootball.com não cita a MFA.
   - A Löwenbräu Cup (1993-2003) continua sem linha.
   - Se o Guilherme quiser os torneios oficiais de pré-temporada, ela volta com a linha atual.

   Fonte: https://www.maltafootball.com/archive/discontinued-competitions/
7. CORRIGE | gib-and-mlt.csv | Independence Cup | Conferência e frente.
   - Foi supercopa (campeão x vencedor do FA Trophy) de 1964-65 a 1968-69. A lista de supercopas da RSSSF tem 1964-65, 1966-67, 1967-68 e 1968-69 e a dá como não oficial.
   - Desde 1969-70, foi torneio de pré-temporada dos clubes nas copas da UEFA (fora, como a Euro Cup).
   - A linha fica só com o período de supercopa, como as copas de condado (seção 3, item 3).

   Campo fim: `1968`. Observação nova: "criada em 1964 pela independência de Malta / campeão da liga x vencedor do FA Trophy antes da temporada / sem edição em 1965-66 / a linha cobre só o período de supercopa (1964-65 a 1968-69, as edições da lista de supercopas da RSSSF, que a dá como não oficial) / de 1969-70 a 1981-82 foi torneio de pré-temporada dos clubes nas copas da UEFA, em turno único, como preparação para elas (fora, seção 1), e em 1982 virou a Euro Cup e em 1993 a Löwenbräu Cup (fora, pré-temporada) / organizador não citado (MFA a confirmar) / sucede a Scicluna Cup (fora, do dono do Empire Stadium)".

   Fonte: https://rsssf.org/tablesm/maltlowenbrauhist.html
8. CORRIGE | gib-and-mlt.csv | Sons of Malta Cup | Frente (organizador).
   - Fica. O troféu foi doado à MFA ("donated by Maltese emigrants in Australia to the Malta Football Association"). É competição da MFA.
   - A RSSSF a põe entre as supercopas não oficiais, antes da Maltese Super Cup.

   Na observação, acrescentar no fim: "/ a RSSSF a lista entre as supercopas não oficiais, antes da Maltese Super Cup (1985)".

   Fonte: https://rsssf.org/tablesm/maltsupcuphist.html
9. SAI | gib-and-mlt.csv | Scicluna Cup | Frente (organizador).
   - A RSSSF diz que foi ideia de Carmel Scicluna, dono do Empire Stadium, que doou o troféu. A renda ia para os clubes.
   - Foi extinta em 1965-66 "when the Stadium management changed hands" e substituída pela Testaferrata Cup, dos novos donos do estádio.
   - A RSSSF a dá como não oficial. Nenhuma fonte diz que a MFA organizou ou reconheceu.
   - É competição do dono do estádio, como a Testaferrata Cup, que ficou fora (decisão 10).

   Na linha Maltese Super Cup, trocar "sucede a Sons of Malta Cup e a Scicluna Cup (linhas próprias), sem unificação" por "sucede a Sons of Malta Cup e a Independence Cup (linhas próprias, não oficiais para a RSSSF), sem unificação / a Scicluna Cup (1949-1965) e a Testaferrata Cup (1964-1980), dos donos dos estádios, ficam fora".

   Fonte: https://rsssf.org/tablesm/maltsciclunahist.html
10. MANTER (fora) | gib-and-mlt.csv | Super 5 Tournament e Testaferrata Cup (não listados) | Frente. Ficam fora.
    - Super 5 (1990-91 a 2005-06): patrocinado pelo departamento de loteria do governo, com os 4 primeiros da liga. Começou na pré-temporada. Nenhuma fonte cita a MFA.
    - Testaferrata Cup (1964-65, 1974-75 a 1980-81): dos donos do estádio, os irmãos Testaferrata Moroni Viani. Parou dez anos por uma briga deles com a MFA. A RSSSF a lista entre as supercopas não oficiais.

    Fonte: https://www.maltafootball.com/archive/discontinued-competitions/
11. MANTER (fora) | gib-and-mlt.csv | National Cup 1910-11, Mile End Cup 1912, Malta Cup 1943-44, Centenary Cup 2000 e jogo dos 100 anos da liga (2010) (não listados) | Frente. Ficam fora.
    - São edições únicas. A RSSSF não dá o organizador da National Cup, da Mile End Cup nem da Malta Cup.
    - A Centenary Cup e o jogo de 2010 foram comemorativos, como o Football League Centenary Tournament inglês, que saiu no bloco 1.
    - A Malta Cup 1943-44 foi de guerra, só para clubes malteses e sem os times militares. Se uma fonte mostrar que era da MFA, entra como copa de guerra.

    Fonte: https://rsssf.org/tablesm/maltoldcups.html
12. MANTER | gib-and-mlt.csv | Cousis Shield | Frente (organizador).
    - Fica. Foi a copa principal antes do FA Trophy.
    - A RSSSF dá as edições de 1914-15 a 1930-31, com lacunas. Os clubes eram os da liga e um Amateur-XI.
    - O organizador continua sem fonte. A observação já diz "MFA a confirmar".

    Fonte: https://rsssf.org/tablesm/maltoldcups.html

### Malta: copas de hoje sem linha

13. NOVA | gib-and-mlt.csv | GFA First Division Knock-Out | Frente ("Gozo First Division Knock-Out ... sem datas").
    - Existe e segue ativa. O maltafootball.com tem as finais de 2013 (Kercem Ajax 2-1 Victoria Hotspurs), 2014, 2018, 2019 e 2024. A gozofa.com tem a semifinal de novembro de 2025.
    - É uma copa de Gozo, a subdivisão que já tem a G.F.A. Cup e os mata-matas da Second Division. Pela seção 3, item 3, entram as copas da subdivisão.
    - O início não se sabe (decisão 23).

    Linha: `MLT;estadual;GOZ;GFA First Division Knock-Out;;copa;;atual;ativo;First Division Knock-Out Cup / GFA (Gozo Football Association) / mata-mata só para os clubes da Gozo First Division, com final no Gozo Stadium / a final mais antiga achada é a de setembro de 2013 (Kercem Ajax x Victoria Hotspurs) / ainda disputada em 2025-26 / início a confirmar na GFA / não é a Maltese First Division Knock-Out (linha própria, do 2º nível maltês);https://www.maltafootball.com/2013/09/11/first-honour-for-kercem-ajax`

    Fonte: https://www.maltafootball.com/2013/09/11/first-honour-for-kercem-ajax
14. MANTER (fora) | gib-and-mlt.csv | Challenge Cup (Malta) e Republic Cup (Gozo) (não listados) | Frente. Ficam fora.
    - As duas só aparecem no modelo de navegação da en.wikipedia, com links vermelhos (página não existe).
    - Nenhuma fonte diz quem joga, quem organiza nem desde quando.

    Fonte: https://en.wikipedia.org/wiki/Template:Football_in_Malta

### Gibraltar

15. CORRIGE | gib-and-mlt.csv | Gibraltar Third Division | Frente (fim e início).
    - A RSSSF tem o 3º nível em 1998-99 (gib99.html) e de 2000-01 a 2007-08 (gib01 a gib08.html). Em 2008-09 (gib09.html) não há mais 3º nível.
    - Então o fim é 2007-08. A en.wikipedia da Second Division está certa ("Until 2008"). A página Football in Gibraltar ("Up until 2005–06") está errada.
    - O início continua vazio (decisão 23).

    Campo fim: `2007`. Observação nova: "GFA / 3º nível, com acesso e descenso com a Second Division / dominada por times reservas / a RSSSF tem o 3º nível em 1998-99 (gib99.html) e de 2000-01 a 2007-08 (gib01 a gib08.html), e nenhum em 2008-09 (gib09.html): fim em 2007-08, como diz a en.wikipedia da Second Division ('until 2008') / a página Football in Gibraltar dá a fusão depois de 2005-06, o que a RSSSF desmente / início a confirmar na GFA (a Fourth Division de 1996-97 indica um 3º nível já então)".

    Fonte: https://www.rsssf.org/tablesg/gib08.html
16. MANTER | gib-and-mlt.csv | Gibraltar Fourth Division | Frente.
    - Fica com 1996-1996. A en.wikipedia diz "only thought to have lasted for one season in 1996-97". A RSSSF não tem página de 1996-97.
    - A observação já diz "a confirmar na GFA".

    Fonte: https://en.wikipedia.org/wiki/Football_in_Gibraltar
17. CORRIGE | gib-and-mlt.csv | Gibraltar Second Division | Frente (outro nome achado na conferência da Third Division).
    - Em 1951-52 o 2º nível se chamou Junior Division. O vencedor subiu à First Division em 1952-53 (RSSSF, gib52.html).

    Na observação, trocar "/ 2º nível de 1909-10 a 2018-19" por "/ 2º nível de 1909-10 a 2018-19 / chamada Junior Division em 1951-52 (RSSSF, gib52.html: o vencedor subiu à First Division)".

    Fonte: https://www.rsssf.org/tablesg/gib52.html
18. MANTER (fora) | gib-and-mlt.csv | Gibraltar Intermediate League e Intermediate Cup (não listados) | Frente. Ficam fora.
    - A Intermediate League é sub-23, com até 5 jogadores mais velhos. É base, como a Nachwuchsoberliga alemã, que saiu no bloco 1.
    - O Hound Dogs ter jogado nela com o time principal não muda a natureza da liga.
    - A Reserves Division (2008-2017) fica, e a observação dela já cita a sucessora.

    Fonte: https://en.wikipedia.org/wiki/Gibraltar_Intermediate_League
19. MANTER (fora) | gib-and-mlt.csv | ligas militares britânicas (1900-1920, não listadas) e Rock Cup | Frente.
    - As ligas militares ficam fora. A RSSSF diz "the military organised garrison leagues between 1900 and 1920". Eram dos militares e sem clubes civis ("local civil teams were not allowed to compete in them", en.wikipedia). Não eram da associação civil (hoje a GFA).
    - A Rock Cup fica com 1894 e com a Merchants Cup dentro. A en.wikipedia a trata como a mesma copa com outro nome ("From 1894/95 Gibraltar's Cup Competition was known as 'The Senior Merchant's Cup'"). A tabela por clube soma os títulos de antes de 1935.
    - Não muda nada.

    Fonte: https://en.wikipedia.org/wiki/Rock_Cup

### Andorra

20. MANTER | gib-and-mlt.csv | Primera Divisió | Frente.
    - Fica com início em 1994. A FAF reconhece o título amador de 1994-95.
    - O pacote and-1 também conta essa edição (edicoes.csv, 1994/95 FC Santa Coloma).

    Fonte: https://ca.wikipedia.org/wiki/Primera_Divisi%C3%B3_d%27Andorra
21. CORRIGE | gib-and-mlt.csv | Copa Constitució | Frente.
    - A ca.wikipedia dá a copa como criada em 1990-91. As edições de 1990-91, 1993-94 e 1994-95 são "no oficial".
    - A copa só tem caráter oficial desde 1995-96, quando entrou na FIFA e na UEFA ("Des de la temporada 1995-96, el torneig s'afilià a la FIFA i a la UEFA, i te caràcter oficial").
    - Edição não oficial não conta no início (como a Copa Ibérica, no bloco 1). A diferença com a Primera Divisió é que a FAF reconhece o título da liga de 1994-95, e o da copa não.

    Campo inicio: `1995`. Na observação, trocar "os títulos de 1991 e 1994 são dados como não oficiais / sem edição em 1992 e 1993 / a en.wikipedia dá o início em 1990 no texto e 1991 na ficha" por "criada em 1990-91 / as edições de 1990-91, 1993-94 e 1994-95 são dadas como não oficiais e ficam fora: a copa só tem caráter oficial desde 1995-96, com a filiação à FIFA e à UEFA (ca.wikipedia) / sem edição em 1991-92 e 1992-93".

    Fonte: https://ca.wikipedia.org/wiki/Copa_Constituci%C3%B3

### Geral

22. MANTER | uefa.csv | (nenhuma linha nova) | Frente ("nenhuma competição internacional nova"). Conferi, e nenhuma linha de uefa.csv, esp.csv ou eng.csv cita Gibraltar, Andorra ou Malta como competição própria. O FC Andorra continua só em esp.csv.

    Fonte: https://en.wikipedia.org/wiki/Template:Football_in_Malta
23. ABERTA | gib-and-mlt.csv | Maltese Third Division, Gibraltar Third Division, Gozo Third Division e GFA First Division Knock-Out | Início (e, na Gozo Third Division, também o fim).
    - O que falta: o ano da 1ª edição. A RSSSF só tem o 4º nível maltês desde 1996-97 e o 3º gibraltino desde 1998-99. A en.wikipedia não tem página da Gozo Third Division. A final mais antiga achada da GFA First Division Knock-Out é de 2013.
    - Onde buscar: os sites da MFA (mfa.com.mt), da GFA de Gibraltar (gibraltarfa.com) e da Gozo FA (gozofa.com), ou o arquivo do Times of Malta.
    - (a) Se o ano aparecer, CORRIGE o campo inicio (e o fim da Gozo Third Division).
    - (b) Se não aparecer, as linhas ficam como estão: inicio vazio, e a Gozo Third Division com fim "?".

    Fonte: https://rsssf.org/tablesm/maltlowchamp.html

Não reabri: o campeonato estoniano de 1921-1940 continua PARTE da Meistriliiga, e a IV liiga continua com divisao 6.

Repetidas: nenhuma linha EST ou GEO se repete em uefa, arm-lva, blr-ltu, rus-urs, srb-yug, isl-irl ou eng. A linha URS Pervenstvo Zakavkazya é das seleções das três repúblicas e não repete o campeonato da RSS da Geórgia.

1. MANTER e CORRIGE | est-geo.csv | Liivimaa karikas | Fica com pais UEFA. Não está em uefa.csv nem em arm-lva.csv. Joga o campeão da Estônia contra o da Letônia, as duas federações organizam e não há convite. Na observação, trocar "/ sem edição em 2006 (substituída pela Baltic Champions Cup) / a en.wikipedia lista edições até 2026 e marca a lista de vencedores como duvidosa" por "/ criada pela EJL em 2002 (et.wikipedia), 1ª edição em 2003 / sem edição em 2006 (no lugar dela, a Baltic Champions Cup, sem linha), 2007, 2009, 2010, 2012-2017, 2019-2022 e 2025 / a en.wikipedia a põe entre os torneios amistosos internacionais da Estônia e da Letônia e marca a lista de vencedores como duvidosa / fica por ser das duas federações e só com os campeões, sem convite" | https://en.wikipedia.org/wiki/Livonia_Cup

2. MANTER (fora) | uefa.csv | Baltic Champions Cup (não listada) | Fica sem linha. Teve duas edições, 2006 e 2011, em estádio coberto, no inverno, e nenhuma fonte dá o organizador. É o caso da Ziemas kauss, que saiu no bloco 4. Fica só citada na observação da Liivimaa karikas | https://en.wikipedia.org/wiki/Baltic_Champions_Cup

3. CORRIGE | est-geo.csv | Eesti meistrivõistlused jalgpallis (1921-1940) | Duas trocas na observação, seguindo a et.wikipedia (língua do país).
- Trocar "A-klass 1921-1923, I klass 1924-1926 e Liiduklass 1927-1940 na en.wikipedia (a et.wikipedia dá 1. klass 1924-1927 e Liiduklass 1928-1940)" por "A-klass 1921-1923, 1. klass 1924-1927 e Liiduklass 1928-1940 (et.wikipedia, na língua do país; a en.wikipedia dá I klass 1924-1926 e Liiduklass 1927-1940)".
- Trocar "as edições de guerra (1941 e 1944 não terminadas, 1942 e 1943 na ocupação alemã) são dadas como não oficiais" por "as edições de 1941 a 1944 são dadas como não oficiais (et.wikipedia) / 1941 e 1944 não terminadas para a en.wikipedia e não jogadas para a et.wikipedia e a RSSSF / 1942 e 1943 na ocupação alemã".
Fonte: https://et.wikipedia.org/wiki/Premium_liiga

4. ABERTA | est-geo.csv | divisões inferiores do entreguerras e da RSS da Estônia (não listadas) | A RSSSF, a et, a en e a ru.wikipedia não citam nenhuma divisão abaixo do 1º nível. A ru.wikipedia diz que o campeonato da RSS era competição de КФК.
- (a) Se uma fonte mostrar uma 2ª divisão (B-klass ou II klass no entreguerras, ou uma liga abaixo da kõrgliiga na RSS): entra uma linha por nível. A divisao é o nível mais alto que teve: 2 no entreguerras; na RSS, o nível soviético (4 em 1945-1962), só se ficar até o 5º.
- (b) Se nada aparecer: ficam sem linha. Na observação de 1921-1940, trocar "/ divisões inferiores do entreguerras a confirmar" por "/ nenhuma fonte cita divisões inferiores no entreguerras".
Fonte: https://www.rsssf.org/tablese/estchamp.html

5. MANTER e CORRIGE | est-geo.csv | IV liiga | As temporadas não têm buraco desde 1995-96 (et.wikipedia). Abaixo dela houve uma V liiga, de 1999 a 2006, no 6º nível. Na observação, trocar "/ último nível da pirâmide estoniana /" por "/ último nível da pirâmide estoniana (abaixo dela houve uma V liiga, 6º nível, de 1999 a 2006, fora do corte) / temporadas sem buraco desde 1995-96 (et.wikipedia) /" | https://et.wikipedia.org/wiki/IV_liiga

6. CORRIGE | est-geo.csv | Väikesed karikavõistlused | Três campos mudam.
- inicio: de 2005 para 2001.
- observação: trocar "/ copa nacional de mata-mata só para clubes do 4º nível (II liiga) para baixo, outono-primavera / a en.wikipedia dá 2005 como 1ª edição, mas a tabela de vencedores cita 2001 (a confirmar)" por "/ copa nacional de mata-mata da II liiga e das ligas de baixo (hoje do 4º nível para baixo; 3º nível para baixo até 2012), prevista no estatuto do EJL / o campeão representa a Estônia na UEFA Regions' Cup / 1ª final conhecida em 2001 (a et.wikipedia lista temporadas desde 2000, sem resultado em 2000 e 2002) / a en.wikipedia dá 2005 no quadro".
- fonte: https://et.wikipedia.org/wiki/Väikesed_karikavõistlused

7. MANTER | est-geo.csv | Eesti NSV karikas | Saber se os times de mestres jogavam não muda a linha, e a observação já diz "a confirmar" | https://www.rsssf.org/tablese/estcuphist.html

8. MANTER e CORRIGE | est-geo.csv | Liga 3 | Fica uma linha só desde 1990: a en.wikipedia a chama de "rebrand of the former Meore Liga". Na observação, trocar "/ anos sem edição da Meore Liga a confirmar" por "/ a en.wikipedia não cita pausa desde 1990 (a RSSSF só mostra algumas temporadas da Meore Liga) / 2016 de transição, sem acesso" | https://en.wikipedia.org/wiki/Liga_3_(Georgia)

9. MANTER e CORRIGE | est-geo.csv | Regionuli Liga | Duas trocas na observação.
- Trocar "/ 4º nível até 2018 e 5º desde a criação da Liga 4 em 2019 /" por "/ 4º nível desde 1990 até 2018 e 5º desde a criação da Liga 4 em 2019 /".
- Trocar "/ a en.wikipedia dá 1990 como fundação (a confirmar: a RSSSF só a traz desde 2022) /" por "/ a en.wikipedia diz que a GFF a organiza desde 1990 (vencedores de grupo listados só desde 2017, e a RSSSF só a traz desde 2022) /".
Fonte: https://en.wikipedia.org/wiki/Regionuli_Liga

10. MANTER e CORRIGE | est-geo.csv | Sakartvelos SSR chempionati | Fica uma linha só, sem linha à parte do tipo selecoes: a RSSSF põe 1927 e 1928 na mesma lista de campeões. Na observação, trocar "/ 1927 e 1928 com seleções de cidades (Batumi XI, Tbilisi XI) /" por "/ 1927 e 1928 com seleções de cidades (Batumi XI, Tbilisi XI), na mesma lista de campeões da RSSSF: ficam nesta linha /" | https://www.rsssf.org/tablesg/georchamp.html

11. MANTER e CORRIGE | est-geo.csv | Tbilisis liga | Nenhuma fonte dá nome oficial, então o nome do inventário fica. Na observação, trocar "/ nome original a confirmar" por "/ sem nome oficial nas fontes (RSSSF: 'a local league in Tbilisi'; en.wikipedia: 'Tbilisi championship') / a cidade se chamava Tiflis (Тифлис) / o campeonato da cidade de 1923 (27 times, en.wikipedia) é da era soviética e fica só citado aqui" | https://www.rsssf.org/tablesg/georchamp.html

12. SAI | est-geo.csv | Apsny Superliga | A federação é da CONIFA, fora da UEFA e da FIFA. É o mesmo caso da KTFF do norte de Chipre (bloco 3). A Crimeia ficou porque a UEFA acompanhou a criação da liga. A copa e a supercopa da Abcásia e o campeonato da Ossétia do Sul também ficam sem linha | https://en.wikipedia.org/wiki/Abkhazian_Premier_League

13. CORRIGE | est-geo.csv | Sakartvelos Supertasi | O jogo de fevereiro de 2000 é a edição de 1999 (en.wikipedia, 28/02/2000). Na observação, trocar "/ sem edição de 2000 a 2004 e em 2016 (a RSSSF traz uma Super Cup jogada em fevereiro de 2000, a confirmar)" por "/ sem edição de 2000 a 2004 e em 2016 / a edição de 1999 foi jogada em fevereiro de 2000 (RSSSF e en.wikipedia)" | https://en.wikipedia.org/wiki/Georgian_Super_Cup

14. MANTER | est-geo.csv | Erovnuli Liga, Erovnuli Liga 2, Liga 4, Sakartvelos Tasi e Sakartvelos SSR tasi | Sem dúvida. Ficam como estão | https://en.wikipedia.org/wiki/Erovnuli_Liga

15. MANTER (recado) | subdivisoes.csv | GEO TB e GEO AB | Os dois códigos já estão em subdivisoes.csv. TB fica, porque a Tbilisis liga o usa. AB fica sem uso se a Apsny sair; quem juntar decide se o tira | https://www.rsssf.org/tablesg/georchamp.html

## Europa, bloco 5: decisões das dúvidas da frente Irlanda do Norte (nir.csv) (24/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri o que a junção decidiu: a Belfast Charity Cup saiu, e a George Wilson Cup termina em 1976 (1976-77).
Duas dúvidas da conferência são as mesmas da frente: a da IFA Reserve League com a B Division (decisões 1 a 3) e a das copas intermediárias (decisão 14). Cada uma aparece uma vez só.
Conferi uefa.csv, isl-irl.csv e eng.csv: nenhuma linha NIR se repete neles. As copas entre clubes da Irish League e da League of Ireland (Texaco, Inter-City, North-South, Blaxnit, Tyler, Setanta, Champions Cup) já estão em uefa.csv.
O pacote nir-1 não tem as ligas de guerra (1915-1919 e 1940-1947), como as linhas próprias delas dizem. Não há pacote nir-2 nem nir-3.

### O 3º nível: B Division, Second Division e Premier Intermediate League

1. REPETIDA | nir.csv | sai "Irish League B Division", fica "NIFL Premier Intermediate League" | Frente (linhagem do 3º nível) e conferência (Section 2 nas duas linhas).
   - A en.wikipedia do sistema de ligas diz: "In 1999 Section 1 was renamed the Second Division, and Section 2 became the Reserve League".
   - Foi troca de nome, com o mesmo organizador (a Irish League) e os mesmos clubes intermediários. Pela seção 4, é uma linha só.
   - A B Division não é parte da NIFL Championship: a Championship nasceu em 1995, da divisão da Irish League em duas. A RSSSF e a en.wikipedia põem a B Division na lista do 2º nível, mas sem unificação oficial.
   - A sobreposição da conferência some: de 1977-78 a 1998-99 a linha é a Section 1. A Section 2 fica só na IFA Reserve League.

   Nota para a que fica: ver a decisão 2 (observação nova inteira).

   Fonte: https://en.wikipedia.org/wiki/Northern_Ireland_football_league_system
2. CORRIGE | nir.csv | NIFL Premier Intermediate League | Frente. Campos novos:
   - divisao: de "3" para "2" (extinta: o nível mais alto que teve, o 2º de 1951 a 1995);
   - inicio: de "1999" para "1951";
   - fim, situacao e tipo ficam (2025, extinto, liga).

   Observação nova inteira: "Irish League B Division 1951-52 a 1976-77 (times reservas dos clubes da Irish League e clubes intermediários, com seções Norte e Sul em 1974) / B Division Section 1 1977-78 a 1998-99 (só os clubes intermediários: a Section 2, dos reservas, está na linha IFA Reserve League) / Irish League Second Division 1999-2003 (a Section 1 renomeada) / Irish Second Division 2003-2008 / IFA Interim Intermediate League 2008-09 (liga provisória de uma temporada, com 12 clubes da IFA Intermediate League que não entraram na IFA Championship, que tem página própria na en.wikipedia mas está na lista do 3º nível) / IFA Championship 2 2009-2013 / NIFL Championship 2 2013-2016 / NIFL Premier Intermediate League 2016-2026 (liga intermediária mais alta) / 2º nível 1951-52 a 1994-95 (a RSSSF e a en.wikipedia da NIFL Championship põem a B Division na lista do 2º nível, sem unificação) e 3º nível 1995-96 a 2025-26 / substituída em 2026 pela NCL Premier (linha própria), com novo organizador"

   Fonte: https://en.wikipedia.org/wiki/Northern_Ireland_football_league_system
3. CORRIGE | nir.csv | IFA Reserve League | Conferência. Na observação, trocar "Irish League B Division Section 2 1977-1999 (parte da B Division)" por "Irish League B Division Section 2 1977-1999 (a Section 1, dos clubes intermediários, está na linha NIFL Premier Intermediate League) / a Section 2 virou a Reserve League em 1999".

   Fonte: https://en.wikipedia.org/wiki/Northern_Ireland_football_league_system
4. CORRIGE | nir.csv | NIFL Championship | Recado da decisão 1. Na observação, trocar "/ a en.wikipedia cita a B Division (linha própria) como antecessora no 2º nível" por "/ a en.wikipedia e a RSSSF põem a B Division (1951-52 a 1994-95, hoje na linha NIFL Premier Intermediate League) na lista de campeões do 2º nível, sem unificação oficial".

   Fonte: https://rsssf.org/tablesn/nil2champ.html
5. CORRIGE | nir.csv | Irish Intermediate League | Recado da decisão 1. Na observação, trocar "extinta em 1954, os clubes foram para a B Division" por "extinta em 1954, os clubes foram para a B Division (linha NIFL Premier Intermediate League)".

   Fonte: https://en.wikipedia.org/wiki/Northern_Ireland_football_league_system
6. MANTER e CORRIGE | nir.csv | NCL Premier | Frente. Fica em linha própria.
   - A en.wikipedia diz que ela "was created in 2026, following abolishment of the NIFL Premier Intermediate League", com novo organizador (a Northern Amateur Football League).
   - Não há unificação oficial nem pacote que conte as duas juntas.
   - A NCL League One e a League Two não entram: só começam em 2027.

   No fim da observação, acrescentar " / a en.wikipedia a trata como liga nova, embora leve para a página dela a lista de campeões do 3º nível desde 1999 (o endereço da NIFL Premier Intermediate League redireciona para ela)".

   Fonte: https://en.wikipedia.org/wiki/NCL_Premier_(Northern_Ireland)

### Copas nacionais

7. CORRIGE | nir.csv | Ulster Cup | Frente.
   - A en.wikipedia diz que a NIFL "brought the trophy back, awarding it to the winners of the UEFA Europa Conference League Play-Off" (2025-26).
   - Não é competição própria: é o troféu do play-off, que é fase da liga. Play-off de vaga não ganha linha (como o Millî Lig baraj, no bloco 2).
   - Campos novos: fim de "atual" para "2002"; situacao de "intermitente" para "extinto".

   Na observação, trocar "/ troféu reintroduzido pela NIFL em 2026 ligado ao play-off europeu da Premiership (formato a confirmar)" por "/ desde 2025-26 a NIFL dá o troféu ao vencedor do play-off da Premiership pela vaga na Conference League, que é fase da liga e não competição própria".

   Fonte: https://en.wikipedia.org/wiki/Ulster_Cup
8. MANTER e CORRIGE | nir.csv | Championship 2 League Cup | Frente. A RSSSF confirma a edição única de 2009-10, na lista das copas do 2º nível. Fica.

   Observação nova inteira: "IFA Championship 2 League Cup / copa da IFA Championship 2 (3º nível) / edição única 2009-10 / a RSSSF a lista entre as copas do 2º nível (Second Level Cup Winners), ao lado da B Division Knockout Cup e da Intermediate League Cup / organizador não citado na fonte"

   Fonte: https://rsssf.org/tablesn/nil2cuphist.html

### Ligas regionais do 4º e do 5º níveis

9. CORRIGE | nir.csv | Northern Amateur Football League Division 1A | Frente (data de criação). A NAFL diz: "In 1961, Division 2A was elevated to intermediate status as Division 1B, with the top division renamed as Division 1A". Em 1986 entrou a Division 1C. Em 1991 as seções viraram Premier Division, Division 1A e Division 1B. Então esta linha é a 2ª seção intermediária desde 1961.
   - inicio: de "1991" para "1961".

   Observação nova inteira: "2ª seção intermediária da NAFL, abaixo da Premier Division / Division 1B 1961-1991 (a Division 2A subiu a intermediária em 1961, quando a de cima passou a Division 1A) / Division 1C criada em 1986 / Division 1A desde 1991, quando as seções foram renomeadas Premier Division, Division 1A e Division 1B / 5º nível na pirâmide desde 2010 / a pirâmide segue até o 7º nível (NAFL Division 1B e 1C), fora do corte"

   Fonte: https://en.wikipedia.org/wiki/Northern_Amateur_Football_League
10. CORRIGE | nir.csv | Northern Amateur Football League Premier Division | Recado da decisão 9. Na observação, trocar "seções intermediárias renomeadas Premier Division, Division 1A e 1B em 1991" por "divisão de cima chamada Division 1A de 1961 a 1991 / seções intermediárias renomeadas Premier Division, Division 1A e 1B em 1991".

    Fonte: https://en.wikipedia.org/wiki/Northern_Amateur_Football_League
11. CORRIGE | nir.csv | Ballymena & Provincial Football League Intermediate Division 2 | Frente.
    - A página da liga diz que ela anunciou em 2023 duas divisões, Division One e Division Two, a partir de 2024-25.
    - inicio: de vazio para "2024".

    Na observação, trocar "ano de criação a confirmar (en.wikipedia fala em nova estrutura de duas divisões em 2024-25)" por "criada na reestruturação anunciada em 2023, com duas divisões intermediárias desde 2024-25 (a en.wikipedia não diz com todas as letras que a divisão nasceu ali)".

    Fonte: https://en.wikipedia.org/wiki/Ballymena_%26_Provincial_Football_League
12. CORRIGE | nir.csv | Mid-Ulster Football League Intermediate A e Mid-Ulster Football League Intermediate B | Frente (escopo).
    - A en.wikipedia diz: "The league is overseen by the Mid-Ulster Football Association". A área é a da uf MUL, que já está em subdivisoes.csv.
    - Nas duas linhas: escopo de "regional" para "estadual"; uf de vazio para "MUL".
    - O início 1997 da Intermediate B fica, com o "a confirmar" da observação: a página não dá o ano das divisões A e B.

    Fonte: https://en.wikipedia.org/wiki/Mid-Ulster_Football_League
13. MANTER | nir.csv | Northern Amateur Football League Premier Division, Northern Amateur Football League Division 1A, Ballymena & Provincial Football League Intermediate Division 1, Ballymena & Provincial Football League Intermediate Division 2 e Northern Ireland Intermediate League | Frente (escopo e início).
    - Ficam com escopo regional, sem uf: as fontes não as ligam a uma só associação divisional.
    - O início fica no 1º ano da liga (ou da divisão), como nas outras frentes. A entrada na pirâmide (2010-11) já está na observação de cada uma.

    Fonte: https://en.wikipedia.org/wiki/Northern_Ireland_football_league_system

### Copas das associações divisionais

14. SAI | nir.csv | Steel & Sons Cup, Bob Radcliffe Cup e Craig Memorial Cup | Conferência e frente.
    - São as copas intermediárias, as segundas de cada associação, dos clubes de baixo e dos reservas.
    - O precedente é o da Escócia, de Gales e das copas de condado inglesas: só a copa principal de cada associação.
    - A Steel & Sons dá vagas na County Antrim Shield. Dar vaga em outra copa não basta (seção 3, item 6).
    - Ficam a County Antrim Shield, a Mid-Ulster Cup e a North West Senior Cup, que os clubes da Premiership jogam.

    Fonte: https://en.wikipedia.org/wiki/Steel_%26_Sons_Cup
15. MANTER (fora) | nir.csv | Fermanagh & Western FA: Mulhern Cup, Mercer League e Fermanagh & Western Intermediate Cup (não listadas) | Frente.
    - É uma das quatro associações regionais da IFA (fundada em 1907).
    - A página não diz qual copa é a principal. Os clubes recentes da Mulhern Cup são reservas (Ballinamallard United Reserves, 2011). As finais listadas vão até 2011.
    - O Ballinamallard joga a North West Senior Cup com o time principal. Nenhum clube profissional ou semiprofissional joga as copas dela, e a Mercer League não aparece na pirâmide. Não cabe no item 3 do corte.

    Fonte: https://en.wikipedia.org/wiki/Fermanagh_%26_Western_FA

### Internacional e ligas do sul antes de 1921

16. SAI | nir.csv | Irish News Cup (pais UEFA) | Frente.
    - A en.wikipedia não dá organizador: só o patrocínio do jornal The Irish News.
    - Os clubes eram do noroeste, escolhidos sem classificação. Nem os campeões da liga nem os da copa jogavam.
    - Sem federação que a tenha organizado ou reconhecido, é torneio de convite (seção 3, item 6).
    - Se aparecer fonte de que a IFA e a FAI a organizaram, ela volta em uefa.csv com a linha atual.

    Fonte: https://en.wikipedia.org/wiki/Irish_News_Cup
17. MANTER (fora) | isl-irl.csv | Leinster Senior League e Munster Senior League antes de 1921 (não listadas) | Frente.
    - São da Irlanda (IRL). O bloco 4 já as tirou como amadoras e sem acesso (decisão 1 de isl-irl).
    - Antes de 1921 também não cabem no corte: o topo era a Irish League, da ilha toda, com entrada por eleição. Elas não eram o topo nem classificavam para ele.
    - A Leinster Senior Cup e a Munster Senior Cup já estão em isl-irl.csv.

    Fonte: https://en.wikipedia.org/wiki/Leinster_Senior_League_(association_football)

Abertas: 0. Faltam só dois anos, que ficam com "a confirmar" na observação: o início das divisões A e B da Mid-Ulster League e o ano exato da Intermediate Division 2 da Ballymena & Provincial.

## Europa, bloco 5: decisões das dúvidas da frente Luxemburgo e Montenegro (lux-mne.csv) (24/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri o que a junção decidiu (nada da junção toca LUX ou MNE). A conferência não teve dúvida própria de LUX. A de MNE (códigos de uf) entra na decisão 11. Conferi uefa.csv, srb-yug.csv, ger.csv, rus-urs.csv, isl-irl.csv e eng.csv. Nenhuma linha LUX ou MNE se repete neles. A linha MNE Prvenstvo Cetinjskog loptačkog podsaveza (1922-1940) continua só em srb-yug.csv. Nada foi criado para ela, como pediu o recado do bloco 4.

### Luxemburgo

1. CORRIGE | lux-mne.csv | Éierepromotioun | Dúvida da frente (início e nomes antigos do 2º nível). O início 1909 fica: a RSSSF dá campeão do 2º nível desde 1909-10. Mudam dois campos.
   - observacao, texto novo inteiro: "Promotion d'Honneur / Ehrenpromotion / FLF / 2º nível desde 1909-10 / nomes do 2º nível na RSSSF: Classe B de 1909-10 a 1911-12 (sem disputa em 1912-13), Deuxième Division de 1913-14 a 1919-20, Promotion de 1920-21 a 1931-32, Première Division de 1932-33 a 1956-57 (abaixo da Division d'Honneur, então o 1º nível) e Promotion d'Honneur desde 1957-58 / sem disputa de 1940-41 a 1944-45 (guerra) / de 1988-89 a 1993-94 em dois grupos (Bezirke), com rodada de acesso junto com os últimos da Nationaldivisioun e sem campeão do nível / 16 clubes"
   - fonte → https://rsssf.org/tablesl/lux2hist.html
   Fonte: https://rsssf.org/tablesl/lux2hist.html (e https://rsssf.org/tablesl/lux2champ.html)
2. CORRIGE | lux-mne.csv | 1. Divisioun | Dúvida da frente (início). A RSSSF só tem tabelas dos níveis de baixo desde 1983-84. Muda a observação. O início fica vazio (decisão 5).
   - observacao, texto novo inteiro: "1. Division / Éischt Divisioun / FLF / 3º nível, em duas séries (Serie 1 e Serie 2) / na RSSSF como I. Division (3rd class) desde 1983-84, em dois Bezirke / a en.wikipedia lista os campeões desde 1996-97 / início a confirmar (a RSSSF só tem as tabelas dos níveis de baixo desde 1983-84)"
   Fonte: https://rsssf.org/tablesl/luxhist.html
3. CORRIGE | lux-mne.csv | 2. Divisioun | Dúvida da frente (início). Mudam dois campos.
   - observacao, texto novo inteiro: "2. Division / Zweet Divisioun / FLF / 4º nível, em duas séries / na RSSSF como II. Division (4th class) desde 1983-84, em quatro Bezirke em 1983-84 e três em 1985-86 / início a confirmar (a RSSSF só tem as tabelas dos níveis de baixo desde 1983-84)"
   - fonte → https://rsssf.org/tablesl/luxhist.html
   Fonte: https://rsssf.org/tablesl/luxhist.html
4. CORRIGE | lux-mne.csv | 3. Divisioun | Dúvida da frente (início e 4º ou 5º nível do passado). Houve um 6º nível em 1983-84 e em 1984-85. Ele fica fora do corte e é anotado aqui, na última divisão listada (seção 3, item 1). Mudam dois campos.
   - observacao, texto novo inteiro: "3. Division / Drëtt Divisioun / FLF / 5º e último nível da pirâmide, sem rebaixamento (uma ou duas séries conforme a temporada) / na RSSSF como III. Division (5th class) desde 1983-84, em quatro Bezirke / em 1983-84 e 1984-85 houve ainda uma IV. Division (6th class, oito Bezirke), fora do corte / início a confirmar (a RSSSF só tem as tabelas dos níveis de baixo desde 1983-84)"
   - fonte → https://rsssf.org/tablesl/luxhist.html
   Fonte: https://rsssf.org/tablesl/luxhist.html
5. ABERTA | lux-mne.csv | 1. Divisioun, 2. Divisioun e 3. Divisioun (início) | Falta o ano em que o 3º, o 4º e o 5º níveis começaram. Nenhuma fonte aberta o dá: a en.wikipedia, a de.wikipedia, a lb.wikipedia e a RSSSF não trazem esse ano. A lux2hist da RSSSF vai só até 1982-83 e só tem o 2º nível.
   - (a) Se as páginas de temporada da RSSSF (lux19xx.html) ou o arquivo de Arno Funck (fussball-lux.lu) mostrarem um 3º nível antes de 1983, o início passa a ser esse ano. Os nomes antigos vão na observação, numa linha por nível, como na regra. O mais provável é um 3º nível chamado Deuxième Division de 1932-33 a 1956-57 e 1. Division desde 1957-58.
   - (b) Sem fonte, o início fica vazio com "início a confirmar". É a recomendação de agora.
   Fonte: https://rsssf.org/tablesl/luxhist.html
6. ABERTA | lux-mne.csv | Coupe FLF (início) | A linha fica. É copa nacional da federação (seção 3, item 2). Falta o ano da 1ª edição. Não há página dela na en, de, fr nem lb.wikipedia, e a RSSSF não a lista.
   - (a) Se o site da FLF ou uma página de temporada da RSSSF der a 1ª edição, preencher o início.
   - (b) Sem fonte, o início fica vazio com "ano de início a confirmar no site da FLF", como já está. É a recomendação.
   Fonte: https://de.wikipedia.org/wiki/Fu%C3%9Fball_in_Luxemburg
7. CORRIGE | lux-mne.csv | Coupe de la Ligue | Dúvida da frente. A RSSSF confirma que era campeão contra vencedor da copa: nos anos de dobradinha, o vice da copa entrava no lugar. Fica supercopa, numa linha à parte. A Supercoupe FLF era da federação, e a RSSSF dá às três um título de seção cada uma, sem unificação.
   - observacao, texto novo inteiro: "Coupe de la Ligue da LFL (Lëtzebuerger Football Ligue), jogo único em julho, de 2016 a 2019, entre o campeão e o vencedor da Coupe de Luxembourg (o vice da copa quando o campeão fez a dobradinha) / a RSSSF a põe na lista de supercopas, depois da Supercoupe FLF de 1982-1986 / não disputada de 2020 a 2023 / sucedida pela Supercoupe du Luxembourg da LFL em 2024 (linha própria, sem unificação)"
   Fonte: https://rsssf.org/tablesl/luxsupcuphist.html
8. CORRIGE | lux-mne.csv | Nationaldivisioun | Dúvida da frente (1940-41). Em 1940-41 não houve competição para os clubes luxemburgueses. Não entra linha nova. Desde 1941-42 eles jogaram a Gauliga Moselland (grupo West) e a 1. Klasse Luxemburg, o 2º nível alemão. As duas já estão em ger.csv: a Gauliga tem linha própria, e a 1. Klasse está dentro da linha Bezirksklasse (1933-1945).
   - observacao, trecho a trocar: "não disputada em 1912-13 nem de 1940-41 a 1943-44 (ocupação alemã: os clubes jogaram a Gauliga Moselland, linha GER em ger.csv)" → "não disputada em 1912-13 nem de 1940-41 a 1943-44 (ocupação alemã: sem competição em 1940-41, e de 1941-42 a 1943-44 os clubes jogaram a Gauliga Moselland, grupo West, e a 1. Klasse Luxemburg, linhas GER Gauliga Moselland e Bezirksklasse (1933-1945) em ger.csv) / 1944-45 sem liga, em séries regionais com torneio final (Coupe de la Libération)"
   - Recado para a junção, em ger.csv | Bezirksklasse (1933-1945): acrescentar antes da fonte " / inclui a 1. Klasse Luxemburg (1941-1944), no Luxemburgo anexado (Sportgau Moselland)".
   - Recado para a coleta, sem mudar linha: a luxhist.html da RSSSF dá uma "Cup Final 1940-1941". A luxcuphist.html dá a final de 1940 e "1941-44 not held". Conferir na coleta da copa.
   Fonte: https://de.wikipedia.org/wiki/1._Klasse_Luxemburg_(1941%E2%80%931944)

### Montenegro

9. REPETIDA | lux-mne.csv | sai Regionalne lige Crne Gore, fica Treća crnogorska liga | Dúvida da frente. É a mesma competição, com outro nome: as mesmas três ligas regionais (Sjever, Centar, Jug), com o mesmo formato. Em 2006 ela só subiu de nível com a independência. É o caso da Finlândia no bloco 4: o nível renomeado fica numa linha só. Na que fica, mudam dois campos.
   - inicio → 1968
   - observacao, texto novo inteiro: "Трећа црногорска лига / Regionalne lige Crne Gore (Регионалне лиге Црне Горе) de 1968 a 2006 / três ligas regionais (Sjever, Centar e Jug), organizadas pelas uniões regionais de clubes, hoje sob a FSCG / 4º nível na Iugoslávia, na RF Iugoslávia e em Sérvia e Montenegro (5º de 1988 a 1992, abaixo da Međurepublička liga), com os campeões subindo à Crnogorska republička liga / 3º e último nível desde 2006-07, com o mesmo formato e os mesmos grupos e com fase de acesso entre os três campeões / a página da Treća liga na en.wikipedia fala em acesso dos campeões regionais desde 1961 (a confirmar; a da liga da república dá a criação do sistema regional em 1968) / níveis abaixo das ligas regionais antes de 2006 a confirmar"
   - divisao (3), tipo, fim (atual), situacao (ativo) e fonte ficam.
   Fonte: https://en.wikipedia.org/wiki/Montenegrin_Republic_League (e https://en.wikipedia.org/wiki/Montenegrin_Third_League)
10. CORRIGE | lux-mne.csv | Crnogorska republička liga | Ajuste pela decisão 9 e pela tabela de níveis da en.wikipedia. A divisao 2 fica, como nas ligas das outras repúblicas (CRO, MKD). Em 1946 era a qualificatória da liga federal, e as outras linhas também a tratam assim.
   - observacao, trecho a trocar: "/ 2º nível em 1946-47, 1952 e 1953," → "/ em 1946 qualificatória da 1ª liga federal de 1946-47 (nível I na tabela da en.wikipedia) / 2º nível em 1946-47, 1952 e 1953,"
   - observacao, acrescentar no fim: " / desde 1968 subiam a ela os campeões das três ligas regionais (linha Treća crnogorska liga)"
   Fonte: https://en.wikipedia.org/wiki/Montenegrin_Republic_League
11. SAI | lux-mne.csv | Kup Sjeverne regije, Kup Srednje regije e Kup Južne regije | Dúvida da frente (finalistas ou semifinalistas). Não importa quantos sobem: as três só dão vaga na 1ª fase da Kup Crne Gore. Por isso saem, como as copas de cantão da FBiH (bloco 4), as megyei kupák húngaras e a KNVB Districtsbeker (seção 3, item 6).
   - Na linha Kup Crne Gore, observacao, trecho a trocar: "/ os clubes da Treća liga entram pelas três copas regionais (linhas próprias)" → "/ os clubes da Treća liga entram pelas três copas regionais, Sjever, Centar e Jug (sem linha: só dão vaga na copa nacional; a página da copa diz que entram os semifinalistas, a das copas regionais diz que entram os finalistas) / sucessora do Republički kup Crne Gore (1947-2006, linha própria, sem unificação)"
   - Conferência (códigos de uf): SJE, SRE e JUZ já estão em subdivisoes.csv (região, não ISO). Com a saída das três copas, nenhuma linha os usa. Tirar os três na junção, se nenhum outro bruto os usar. CLP (Cetinje) fica: é usado em srb-yug.csv.
   Fonte: https://en.wikipedia.org/wiki/Montenegrin_Cup (e https://en.wikipedia.org/wiki/Montenegrin_Regional_Cups)
12. CORRIGE | lux-mne.csv | Republički kup Crne Gore | Dúvida da frente (fim). A página própria da copa dá a 1ª edição em 1947-48 e a última em 2005-06. O início 1947 e o fim 2005 ficam. Mudam dois campos.
   - observacao, texto novo inteiro: "Републички куп Црне Горе / Montenegrin Republic Cup / copa da república de Montenegro para os clubes que não jogavam a 1ª liga federal (sobretudo os da Druga savezna liga e da Crnogorska republička liga, mais os vencedores e finalistas das copas regionais), organizada pela FS Crne Gore / 32 clubes ou mais na RSF Iugoslávia, 16 desde 1992 / o vencedor (muitas vezes também o finalista) ia à copa iugoslava e depois à de Sérvia e Montenegro (linhas YUG Kup maršala Tita e SRB Kup Srbije) / 1ª edição 1947-48 e última 2005-06, algumas contadas por ano civil e com anos sem edição na lista / extinta com a independência, sucedida pelo Kup Crne Gore (linha própria, sem unificação)"
   - fonte → https://en.wikipedia.org/wiki/Montenegrin_Republic_Cup_(1947%E2%80%932006)
   Fonte: https://en.wikipedia.org/wiki/Montenegrin_Republic_Cup_(1947%E2%80%932006)
13. MANTER (recado) | srb-yug.csv e lux-mne.csv | SRB Prva liga Srbije e MNE Prva crnogorska fudbalska liga | Dúvida da frente (2º nível de 2005-06). Não entra linha nova. Em 2005-06, o 2º nível de Sérvia e Montenegro teve duas ligas, uma por república. A montenegrina já se chamava Prva crnogorska liga e veio do grupo Crna Gora da Druga liga de 2004-05. É parte da linha SRB, não edição da Prva CFL: o pacote mne-1 começa em 2006-07. Só as observações mudam.
   - srb-yug.csv | Prva liga Srbije, observacao, trecho a trocar: "em 2005-06 duas ligas por república, a sérvia já Prva liga Srbije" → "em 2005-06 duas ligas por república, a sérvia já Prva liga Srbije e a montenegrina já Prva crnogorska liga (as duas nesta linha)"
   - lux-mne.csv | Prva crnogorska fudbalska liga, observacao, trecho a trocar: "(linhas YUG e SRB em srb-yug.csv)" → "(linhas YUG e SRB em srb-yug.csv) / a liga montenegrina de 2º nível de 2005-06, já chamada Prva crnogorska liga, fica na linha SRB Prva liga Srbije (o pacote mne-1 começa em 2006-07)"
   Fonte: https://en.wikipedia.org/wiki/2005%E2%80%9306_Montenegrin_First_League
14. ABERTA | lux-mne.csv | ligas abaixo da Crnogorska republička liga de 1946 a 1968, e abaixo das ligas regionais até 2006 | Dúvida da frente. As páginas da en.wikipedia sobre a liga da república, a Treća liga e o futebol em Montenegro não citam ligas de podsavez nem de zona antes de 1968. Também não citam níveis abaixo das ligas regionais. A página da liga em sr.wikipedia não abriu (404).
   - (a) Se uma fonte (sr.wikipedia, RSSSF, sjevernaregija.me, FSCG) mostrar ligas de podsavez ou de zona logo abaixo da liga da república antes de 1968, entra uma linha só para elas: "Podsavezne lige Crne Gore", escopo regional, divisao no nível mais alto que tiveram (3 ou 4), fim 1967. A linha cita a Treća crnogorska liga como sucessora, sem unificação.
   - (b) Um nível abaixo das ligas regionais até 2006 entra só se ficou no 5º nível, ou seja, só em 1968-1988. Se ficou no 6º, vai só na observação da Treća liga.
   - (c) Sem fonte, nada entra, e a observação da Treća liga já diz "a confirmar". É a recomendação de agora.
   Fonte: https://en.wikipedia.org/wiki/Montenegrin_Republic_League

Resumo: 14 decisões. Entre elas, 1 REPETIDA (as Regionalne lige saem para a Treća liga, com início em 1968) e 1 SAI (as 3 copas regionais). Também 8 CORRIGE, 1 MANTER com recado e 3 ABERTA. No inventário: lux-mne.csv perde 4 linhas (de 20 para 16).

Arquivo gravado: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\europa5-rev\luxmne\decisoes.md

Arquivo gravado: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\europa5-rev\walsmr\decisoes.md

## Europa, bloco 5: decisões das dúvidas da frente País de Gales e San Marino (wal-smr.csv) (24/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada da junção (ela não decidiu nenhum caso de WAL ou SMR).
Três dúvidas da conferência são as mesmas da frente: o Trofeo Federale (decisão 21), a FAW Premier Cup (decisão 15) e a do 2º e 3º níveis (decisões 1 a 4). Escrevi cada uma uma vez só.
Conferi eng.csv, uefa.csv, isl-irl.csv, srb-yug.csv e rus-urs.csv: nenhuma linha WAL ou SMR se repete neles.

### Gales: o 2º e o 3º níveis (conferência)

Critério (seção 3, item 1). Os dois níveis entram, porque a FAW os organiza em nível nacional. Falta decidir quantas linhas cada um ganha. A regra das linhas segue o que o inventário já faz:
- uma liga com nome e campeão próprios ganha linha própria, com escopo regional. Exemplos: as Third Division North e South da Football League (eng.csv) e as Regionalligen (ger.csv);
- os grupos ou seções de uma mesma liga ficam na observação dela. Exemplos: a Segunda Federación (esp.csv) e a National 2 (fra.csv).

Nos dois níveis galeses há duas ligas paralelas: a Cymru North e a Cymru South no 2º, e a Ardal Northern e a Ardal Southern no 3º. As seções NE, NW, SE e SW são as seções das ligas Ardal. Por isso, cada nível fica com duas linhas regionais. Assim também se mantém a linhagem: antes de 2019, o 2º nível já eram duas ligas regionais, a Cymru Alliance e a Welsh Football League.

1. CORRIGE | wal-smr.csv | Cymru North | Origem: conferência. Fica com escopo regional e divisao 2. Na observação, trocar "/ forma com a Cymru South (linha própria) o 2º nível" por "/ forma com a Cymru South (linha própria) o 2º nível, organizado pela FAW / o campeão sobe à Cymru Premier se tiver a licença / uma linha por liga, como a Ardal Northern e a Ardal Southern no 3º nível". Fonte: https://en.wikipedia.org/wiki/Cymru_Leagues
2. CORRIGE | wal-smr.csv | Cymru South | Origem: conferência. Fica com escopo regional e divisao 2. Na observação, trocar "/ forma com a Cymru North (linha própria) o 2º nível" por "/ forma com a Cymru North (linha própria) o 2º nível, organizado pela FAW / o campeão sobe à Cymru Premier se tiver a licença / uma linha por liga, como a Ardal Northern e a Ardal Southern no 3º nível". Fonte: https://en.wikipedia.org/wiki/Cymru_Leagues
3. CORRIGE | wal-smr.csv | Ardal Leagues | Origem: conferência. A linha passa a ser só a liga do norte.
   - nome: "Ardal Northern";
   - escopo: "regional";
   - observação nova inteira: "Ardal Northern League / Cynghreiriau Ardal (Ardal Leagues) é o nome das duas ligas do 3º nível / FAW, a 1ª vez que a federação organiza o 3º nível / criada em 2020, com a temporada 2020-21 cancelada (covid), 1ª temporada 2021-22 / duas seções de 16 clubes, Ardal North East e Ardal North West, cada uma com campeão próprio, que sobe à Cymru North se tiver a licença / os vices das duas seções jogam um play-off por mais uma vaga / forma com a Ardal Southern (linha própria) o 3º nível / as duas Ardal substituíram a Division One da Welsh Football League, a Division One da Mid Wales League, a Division 1 da Welsh Alliance e a Premier Division da Welsh National League (Wrexham Area) (linhas próprias) / copa própria: Ardal North Cup (linha própria)".
   - Os outros campos ficam (divisao 3, 2021, atual, ativo, a mesma fonte).
   Fonte: https://en.wikipedia.org/wiki/Ardal_Leagues
4. NOVA | wal-smr.csv | Ardal Southern | Origem: conferência. A liga do sul do 3º nível, que estava junto na linha Ardal Leagues.
   `WAL;regional;;Ardal Southern;3;liga;2021;atual;ativo;Ardal Southern League / uma das duas Ardal Leagues (Cynghreiriau Ardal) do 3º nível / FAW / criada em 2020, com a temporada 2020-21 cancelada (covid), 1ª temporada 2021-22 / duas seções de 16 clubes, Ardal South East e Ardal South West, cada uma com campeão próprio, que sobe à Cymru South se tiver a licença / os vices das duas seções jogam um play-off por mais uma vaga / forma com a Ardal Northern (linha própria) o 3º nível / as duas Ardal substituíram a Division One da Welsh Football League, a Division One da Mid Wales League, a Division 1 da Welsh Alliance e a Premier Division da Welsh National League (Wrexham Area) (linhas próprias) / copa própria: Ardal South Cup (linha própria);https://en.wikipedia.org/wiki/Ardal_Leagues`

### Gales: copas que faltavam (frente)

5. NOVA | wal-smr.csv | Ardal North Cup (não listada) | Origem: frente. Entra pela seção 3, item 2 (copa da liga). Segue o precedente da Highland League Cup e da Lowland League Cup (swe-sco.csv) e da Intermediate League Cup (nir.csv). A FAW administra a copa.
   `WAL;regional;;Ardal North Cup;;copa;2021;atual;ativo;Lock Stock Ardal Northern League Cup (nome completo na en.wikipedia) / FAW / copa dos clubes da Ardal North East e da Ardal North West (3º nível, linha Ardal Northern) / a 1ª edição seria 2020-21, cancelada (covid), e começou em 2021-22;https://en.wikipedia.org/wiki/Ardal_North_Cup`
6. NOVA | wal-smr.csv | Ardal South Cup (não listada) | Origem: frente. Mesmo critério da decisão 5.
   `WAL;regional;;Ardal South Cup;;copa;2021;atual;ativo;FAW / copa dos clubes da Ardal South East e da Ardal South West (3º nível, linha Ardal Southern) / a 1ª edição seria 2020-21, cancelada (covid), e começou em 2021-22;https://en.wikipedia.org/wiki/Ardal_South_Cup`
7. NOVA | wal-smr.csv | FAW Trophy (não listada) | Origem: frente. A frente a tirou como amadora, mas ela entra. É a copa nacional da FAW para os clubes do 3º nível (Ardal) para baixo, e esses clubes estão dentro do corte. Ela não corre ao lado de um campeonato profissional. Seguem o mesmo critério a Irish Intermediate Cup (nir.csv), o FA Trophy (eng.csv) e a Fótbolti.net bikarinn (isl-irl.csv, bloco 4, decisão 14). O FA Vase saiu porque é só de níveis abaixo do corte.
   `WAL;nacional;;FAW Trophy;;copa;1890;atual;ativo;Welsh Junior Cup até 1902, Welsh Amateur Cup até 1974, FAW Intermediate Cup até 1993, FAW Trophy desde 1993-94 (FAW Amateur Trophy e Dragon Signs Amateur Trophy nos anos 2020) / FAW / 1ª edição 1890-91 / hoje para clubes do 3º nível (Ardal Leagues) para baixo, sem os dois níveis de cima / de 1902 a 1974 foi a copa dos amadores, ao lado da Welsh Cup / paradas nas duas Guerras e na covid (2019-20 não terminada, sem edição em 2020-21);https://en.wikipedia.org/wiki/FAW_Trophy`
8. MANTER (fora) | wal-smr.csv | WWFA Intermediate Cup e supercopa galesa (não listadas) | Origem: frente. A WWFA Intermediate Cup é só para clubes abaixo do 3º nível. Na área da West Wales FA, a copa principal é a West Wales FA Senior Cup, que já tem linha. Também não achei supercopa galesa. Fonte: https://en.wikipedia.org/wiki/West_Wales_FA_Senior_Cup
9. MANTER e CORRIGE | wal-smr.csv | Cymru League Cup | Origem: frente. Ficam o fim "atual" e a situação intermitente. A en.wikipedia diz só que a copa não será disputada em 2026-27, sem falar em extinção. Na observação, trocar "/ não será disputada em 2026-27" por "/ sem edição em 2020-21 (covid) / não será disputada em 2026-27". Fonte: https://en.wikipedia.org/wiki/Welsh_League_Cup
10. MANTER | wal-smr.csv | Welsh Football League Cup e Cymru Alliance League Cup | Origem: frente. As duas ficam: são copas de ligas que foram o topo regional antes de 1992 (seção 3, item 2). Fonte: https://en.wikipedia.org/wiki/Cymru_Alliance

### Gales: inícios e nomes das ligas de 2020 (frente)

11. CORRIGE | wal-smr.csv | North Wales Coast East Football League Premier Division, North Wales Coast East Football League Division One, North Wales Coast West Football League Premier Division, North Wales Coast West Football League Division One, North East Wales Football League Division One e North East Wales Football League Division Two | Origem: frente.
   - inicio: 2020 → 2021 nas seis linhas. A temporada 2020-21 foi anulada nas duas ligas cuja página consultei, a NWC East e a NEWFL ("Season void"; a NEWFL "was eventually launched in July 2021"). A 1ª edição é 2021-22. Fica igual às Ardal Leagues e à West Wales Premier League. A West segue a East: foi criada "at the same time".
   - Na North Wales Coast East Football League Premier Division, trocar "1ª temporada a confirmar (2020-21 cancelada em quase toda a pirâmide pela covid)" por "temporada 2020-21 anulada (covid), 1ª temporada 2021-22". Na North Wales Coast West Football League Premier Division, trocar "1ª temporada a confirmar (2020-21, covid)" pelo mesmo texto. As duas Division One da North Wales Coast só mudam o inicio.
   - Na linha North East Wales Football League Division One, trocar "/ 1ª temporada a confirmar (2020-21, covid)" por "/ temporada 2020-21 anulada (covid), 1ª temporada 2021-22 / divisões Premier Division e Championship de 2021-22 a 2024-25, Division One, Two e Three desde 2025-26".
   - Na linha Division Two, trocar "2ª divisão da North East Wales Football League" por "2ª divisão da North East Wales Football League (Championship de 2021-22 a 2024-25, Division Two desde 2025-26)".
   Fontes: https://en.wikipedia.org/wiki/North_Wales_Coast_East_Football_League e https://en.wikipedia.org/wiki/North_East_Wales_Football_League
12. CORRIGE | wal-smr.csv | Central Wales Football League | Origem: frente.
   - inicio: 1946 → 1900. A en.wikipedia dá a fundação em 1900, com lista de campeões desde 1900-01 (Llandrindod Wells).
   - Na observação, trocar "/ ano de fundação a confirmar na RSSSF" por "/ fundada em 1900, com campeões desde 1900-01 (en.wikipedia)".
   Fonte: https://en.wikipedia.org/wiki/Mid_Wales_Football_League

### Gales: a Welsh Football League e as ligas do norte (frente)

13. CORRIGE | wal-smr.csv | Welsh Football League Division Two e Welsh Football League Division Three | Origem: frente. Ficam as três linhas por nível. Os nomes de 1983 a 1992 estão confirmados na RSSSF de 1987-88: National Division (1º nível), Premier Division (2º) e Division 1 (3º).
   - Na Division Two, trocar "(Premier Division depois de 1983, Division Two de 1992 a 2020: nomes de cada época a confirmar na RSSSF)" por "(Premier Division de 1983 a 1992, confirmado na RSSSF de 1987-88, e Division Two de 1992 a 2020 / o nome antes de 1983 a confirmar)".
   - Na Division Three, trocar "(Division One depois de 1983, Division Three de 1992 a 2019: nomes de cada época a confirmar na RSSSF)" por "(Division 1 de 1983 a 1992, confirmado na RSSSF de 1987-88, e Division Three de 1992 a 2019 / o nome antes de 1983 a confirmar)".
   - Os inícios ficam vazios. A en.wikipedia não dá o ano de criação de cada divisão.
   Fonte: https://rsssf.org/tablesw/wal88.html
14. MANTER e CORRIGE | wal-smr.csv | Welsh League North e Welsh Alliance League | Origem: frente. Ficam separadas. A RSSSF tem uma lista só de campeões do norte de 1945-46 a 1989-90 e diz "known as Welsh Alliance until 1990". Já a en.wikipedia tem páginas e listas separadas: a Welsh League North (1935-1984) "transition into" a Welsh Alliance, que foi "formed in 1984". Nenhuma das duas diz que foi só troca de nome, e não há unificação oficial.
   - Na Welsh League North, trocar "transformada na Welsh Alliance League (linha própria) para 1984-85" por "transformada na Welsh Alliance League (linha própria) para 1984-85 / a RSSSF dá uma lista só de campeões do norte de 1945-46 a 1989-90 (Welsh Alliance until 1990), mas a en.wikipedia trata as duas como ligas diferentes / se a coleta mostrar que foi só troca de nome, as duas viram uma linha só".
   - Na Welsh Alliance League, trocar "sucessora da Welsh League North (linha própria)" por "sucessora da Welsh League North (linha própria), que se transformou nela em 1984 (a RSSSF põe as duas na mesma lista de campeões do norte)".
   - A frase da RSSSF de que a liga do norte e a do centro "merged into the Cymru Alliance" em 1990 é resumida demais. As duas seguiram existindo abaixo da Cymru Alliance, e a Mid Wales League segue hoje como Central Wales Football League. Não muda nenhuma linha.
   Fontes: https://rsssf.org/tablesw/walchamp.html e https://en.wikipedia.org/wiki/Welsh_League_North
15. MANTER e CORRIGE | wal-smr.csv | FAW Premier Cup | Origem: conferência. Fica. A FAW organizava a copa e escolhia os clubes por critério fixo, sem promotor:
   - os três galeses da Football League;
   - até 2001-02, o Merthyr com vaga garantida; desde 2001-02, o mais bem colocado entre Newport, Merthyr e Colwyn Bay; desde 2004-05, os dois mais bem colocados;
   - os primeiros da League of Wales, os 10 primeiros desde 2004-05;
   - o campeão da Welsh Cup.
   O nome Invitation Cup não faz dela um torneio de convite pela regra da seção 3, item 6.
   No fim da observação, acrescentar " / fica no corte: os clubes vinham por critério fixo da FAW (os galeses da Football League, os mais bem colocados entre Newport, Merthyr e Colwyn Bay, os primeiros da League of Wales e o campeão da Welsh Cup), não por escolha de um promotor".
   Fonte: https://en.wikipedia.org/wiki/FAW_Premier_Cup

### Gales: ligas de área e ligas antigas (frente)

16. NOVA e CORRIGE | wal-smr.csv | Clwyd Football League (estava dentro da linha Ligas regionais de 5º nível (até 2020)) | Origem: frente. A en.wikipedia diz que a divisão de cima esteve "at different periods at the second, third and fourth levels" do norte de Gales. Pelo campo divisao (numa extinta, o nível mais alto que teve) e pela regra "uma linha por nível", ela sai da linha coletiva de 5º nível e ganha linha própria.
   `WAL;regional;;Clwyd Football League;2;liga;1974;2010;extinto;Clwyd League / formada em 1974 pela fusão da Dyserth League com a Halkyn Mountain League / liga do nordeste e do litoral norte de Gales / a divisão de cima esteve em épocas diferentes no 2º, no 3º e no 4º nível do norte de Gales (en.wikipedia, anos de cada nível a confirmar) / acesso à Welsh Alliance League (linha própria) / última temporada 2010-11 / dividida em 2011 na Clwyd East Football League e na Vale of Clwyd and Conwy Football League (linha Ligas regionais de 5º nível (até 2020));https://en.wikipedia.org/wiki/Clwyd_Football_League`

   Na linha Ligas regionais de 5º nível (até 2020), na observação:
   - trocar "Vale of Clwyd and Conwy Football League (2011-2020, sucessora da Clwyd League, 1974-2011)" por "Vale of Clwyd and Conwy Football League e Clwyd East Football League (2011-2020, sucessoras da Clwyd Football League, linha própria)";
   - trocar "/ níveis de cada época a confirmar (a en.wikipedia não tem a pirâmide histórica)" por "/ a en.wikipedia dá o 5º nível à Gwynedd League e à Division One da South Wales Senior League (1991-2015) / os níveis de antes de 2010 estão a confirmar: uma liga que alimentava a Welsh Alliance de divisão única (1984-2010), como a Gwynedd League, pode ter ficado mais acima e, se a fonte confirmar, ganha linha própria, como a Clwyd Football League".
   Fontes: https://en.wikipedia.org/wiki/Clwyd_Football_League, https://en.wikipedia.org/wiki/Gwynedd_League e https://en.wikipedia.org/wiki/South_Wales_Senior_League
17. MANTER e CORRIGE | wal-smr.csv | North Wales Coast League | Origem: frente. Fica. A Welsh Senior League (North) acabou em 1898, e os clubes fortes do norte jogavam ligas inglesas. De 1898 a 1921, a NWCL foi a principal liga galesa do litoral norte. Em 1921, foi absorvida pela Welsh National League (North), que a en.wikipedia dá como 1º nível.
   - fonte: trocar por https://en.wikipedia.org/wiki/Welsh_National_League_(North). A página antiga (North_Wales_Alliance_League) só cita a NWCL numa lista.
   - Na observação, trocar "/ entrou como principal liga do litoral norte antes de 1921 (nível a confirmar na RSSSF)" por "/ entrou como principal liga galesa do litoral norte depois do fim da Welsh Senior League (1898) e antes de 1921 / a en.wikipedia diz que a Welsh National League (North), 1º nível, foi criada absorvendo-a / nenhuma fonte dá o nível dela".

   Ficam fora, sem linha:
   - a North Wales Alliance League (1912-1921): liga da área de Wrexham, Flintshire e Denbighshire. Os clubes de cima de Wrexham jogavam ligas inglesas, e nenhuma fonte a põe no topo;
   - a Wrexham and District League (1903-12 e 1925-39): liga de distrito.
   Fonte: https://en.wikipedia.org/wiki/North_Wales_Alliance_League
18. ABERTA | wal-smr.csv | North Wales Football Combination (não listada) | Origem: frente.
   - Em 1930, a Welsh National League (North) acabou, e a maior parte dos clubes foi para a North Wales Football Combination e para a Welsh League.
   - Depois disso, de 1930 a 1935, não há linha para o topo do norte. A Welsh League North só começa em 1935.
   - A en.wikipedia não tem página da Combination (404). A lista da RSSSF não dá campeão do norte entre 1898 e 1945.

   O que fazer em cada hipótese:
   - (a) se uma fonte a der como a principal liga do norte em 1930-1935, entra a linha `WAL;regional;;North Wales Football Combination;1;liga;1930;?;extinto;liga do norte de Gales criada em 1930 com clubes da Welsh National League (North) (linha própria) / principal liga do norte antes da Welsh League North (1935, linha própria) / fim e organizador a confirmar;https://en.wikipedia.org/wiki/Welsh_National_League_(North)`. Se a liga seguiu além de 1935 num nível de baixo, o fim é o último ano dela, e a observação diz desde quando ficou abaixo da Welsh League North;
   - (b) se ela ficou abaixo de outra liga galesa (ou se os clubes de cima foram para a Welsh League do sul), fica sem linha.

   Onde buscar: a RSSSF da Welsh National League (North) e os anuários da FAW de 1930-1935.
   Fonte: https://en.wikipedia.org/wiki/Welsh_National_League_(North)
19. MANTER (fora) | eng.csv | The Combination (1890-1911) e Western League (não listadas) | Origem: frente. São ligas da Inglaterra com clubes galeses (Wrexham, Druids, Chirk na Combination). Não entram em WAL. Pelo corte, também não entram em eng.csv: não foram o topo inglês, não davam vaga num campeonato nacional e estão fora da pirâmide de hoje dentro do 5º nível. A North Wales Alliance League mostra que os clubes de Wrexham jogavam nelas. Fonte: https://en.wikipedia.org/wiki/North_Wales_Alliance_League
20. MANTER | subdivisoes.csv | WAL NWC, NEW, CWA, WWA, SWA e GWE | Origem: conferência. Os seis códigos das associações de área já estão em subdivisoes.csv (linhas 528 a 533, termo "área"). Não falta nada para Gales.

### San Marino (frente e conferência)

21. MANTER e CORRIGE | wal-smr.csv | Trofeo Federale e Supercoppa Sammarinese | Origem: conferência e frente. Ficam separadas, sem parte_de.
   - A it.wikipedia chama a Supercoppa de "diretta erede", mas o albo d'oro tem duas seções: Trofeo Federale (1986-2011) e Supercoppa (desde 2012).
   - Só a tabela de vitórias por clube soma os dois períodos. As estatísticas de participação começam em 2012.
   - Não há reconhecimento da FSGC citado, e o projeto não tem pacote da supercopa.
   - O formato também mudou: o Trofeo era de 4 clubes, os finalistas do play-off do campeonato e da Coppa Titano; a Supercoppa é um jogo só, campeão x vencedor da copa.

   No Trofeo Federale, trocar "/ a it.wikipedia chama a Supercoppa Sammarinese (linha própria) de herdeira direta e conta as edições juntas desde 1986" por "/ os 4 clubes eram os finalistas do play-off do Campionato Sammarinese e da Coppa Titano / a it.wikipedia chama a Supercoppa Sammarinese (linha própria) de herdeira direta: o albo d'oro separa as duas, e só a tabela de vitórias por clube as soma / sem unificação da FSGC".
   Na Supercoppa Sammarinese, trocar "/ herdeira direta do Trofeo Federale (linha própria), contado junto pela it.wikipedia" por "/ herdeira direta do Trofeo Federale (linha própria) pela it.wikipedia, que soma os dois só na tabela de vitórias por clube / sem unificação da FSGC / 2020 sem edição (Coppa Titano 2019-20 sem vencedor)".
   Fonte: https://it.wikipedia.org/wiki/Supercoppa_Sammarinese
22. MANTER | wal-smr.csv | Campionato Sammarinese (torneios de 1937 e 1938 e edições de teste de 1980 a 1985, sem linha) | Origem: frente. Ficam só na observação.
   - O torneio de 1937, que teve uma 2ª edição no ano seguinte, foi feito "sotto il patrocinio dell'Ente Sammarinese per le Attività Sportive", não da FSGC. A it.wikipedia o chama de "antenato".
   - As cinco "edizioni di prova" de 1980 a 1985 vieram antes do 1º campeonato oficial (1985-86), e a própria it.wikipedia as separa dele.
   - O pacote smr-1 conta os títulos só desde 1985-86 (os 41 da RSSSF).
   Pela regra, fica o que a federação organizou ou reconheceu como campeonato.
   Fonte: https://it.wikipedia.org/wiki/Campionato_sammarinese_di_calcio

Abertas: 1 (a North Wales Football Combination, 1930-1935, decisão 18).
