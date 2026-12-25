# Inventário: decisões das dúvidas da Oceania (25/12/2026)

Revisão das 130 dúvidas da etapa 3 (Oceania), feita por um workflow: em cada frente, um revisor decidiu as dúvidas com
fonte e um aplicador pôs as decisões no bruto da frente. O resumo está em `duvidas.md`, "Revisão das dúvidas da Oceania".

# Frente: OFC (ofc.csv)

### Oceania: decisões das dúvidas da frente OFC (continentais e internacionais) (ofc.csv) (25/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção", porque nenhuma é de ofc.csv. As dúvidas da conferência sobre a President's Cup, a Melanesian Super Cup, a Coupe T.O.M. e a Coupe des clubs champions de l'Outre-Mer são as mesmas das notas da frente. Por isso aparecem uma vez só. Conferi conmebol-mundo.csv (linhas MUNDO) e uefa.csv (a linha MUNDO do UEFA–CONMEBOL Club Challenge). Nenhuma linha de ofc.csv se repete lá. Nenhuma linha de ofc.csv tem slug nem é pai de parte. Não há pacote da OFC em data/coleta.

#### Continentais da OFC

1. MANTER | ofc.csv | OFC Champions League | Frente (início em 1987). Fica uma linha só, com início em 1987. A OFC chama o torneio de 1987 de "the first OFC club tournament" e diz que ele "is now known as the OFC Champions League". A observação já registra que a RSSSF dá 1999 como início oficial. | https://www.oceaniafootball.com/ofc-club-championship-1987/

2. MANTER e CORRIGE | ofc.csv | Oceania Cup Winners' Cup | Conferência e frente (oficial ou amistoso?). Fica.
   - Não é convite: os dois clubes entraram por direito, como vencedores das copas nacionais da Austrália e da Nova Zelândia.
   - Era a irmã do Oceania (Qantas Pacific) Champions' Cup de 1987 (mesma série, mesmo mês), que a OFC conta como a 1ª edição da sua Champions League.
   - A en.wikipedia a põe entre as competições da OFC, como "one of the two main Oceania tournaments for clubs".
   - O nome já está sem o patrocinador (Qantas fica na observação).
   Na observação, trocar "listada pela Wikipédia entre as competições extintas da OFC, mas a RSSSF diz que não se sabe se foi oficial nem se a OFC participou" por "irmã do Oceania (Qantas Pacific) Champions' Cup de 1987, que a OFC conta como a 1ª edição da OFC Champions League (linha própria) / vagas por direito, sem convite / listada pela Wikipédia entre as competições extintas da OFC, mas a RSSSF diz que não se sabe se foi oficial nem se a OFC participou, e a página da OFC sobre 1987 não a cita".
   Fonte: https://en.wikipedia.org/wiki/Oceania_Cup_Winners%27_Cup

3. SAI | ofc.csv | OFC President's Cup | Conferência e frente (convite). Sai.
   - A OFC organizou (decisão do Comitê Executivo de março de 2014), mas só 2 das 6 vagas eram por direito: o campeão e o vice da OFC Champions League. As outras eram dois times da AFC, sem critério conhecido, e "two further invitational sides".
   - Um dos convidados era a seleção sub-23 de Singapura. Não é competição só de clubes.
   - Teve edição única, comemorativa, no meio da temporada.
   - Precedente: o Football League Centenary Tournament de 1988 e a Centenary Cup da MFA saíram, mesmo com organizador oficial. A Copa Rio só ficou porque a FIFA a reconheceu em 2014. Aqui não há reconhecimento parecido.
   - Se o Guilherme preferir o critério "organizada pela confederação, fica", a linha volta como está (OFC, intercontinental).
   Fonte: https://en.wikipedia.org/wiki/OFC_President%27s_Cup

4. SAI | ofc.csv | Melanesian Super Cup | Conferência e frente (organizador e critério de vaga). Sai. É torneio de convite (seção 3, item 6, como a Pequeña Copa del Mundo).
   - A OFC (notícia de 13/10/2015) diz que "the competition is organised by Black Pacific Events", com ajuda da federação de Vanuatu e da associação de Port Vila. É uma empresa de eventos, ou seja, um promotor.
   - Não há critério de vaga. Em 2015 entraram o campeão de Vanuatu (Amicale), o Erakor Golden Star e o Solomon Warriors, como dono do título.
   Fonte: https://www.oceaniafootball.com/archives-8271

5. MANTER | ofc.csv | OFC Professional League | Frente (pais, escopo e o convidado australiano). Fica como está: OFC, continental, liga, divisão vazia.
   - É a liga da própria OFC, é profissional e dá a vaga da OFC na Copa Intercontinental da FIFA.
   - As franquias foram escolhidas pela OFC, não por um promotor.
   - O South Melbourne convidado não a torna torneio de convite, como os clubes mexicanos convidados não tornaram a Libertadores um.
   Fonte: https://en.wikipedia.org/wiki/OFC_Professional_League

#### Internacionais da região e a copa ultramarina

6. MANTER e CORRIGE | ofc.csv | Coupe T.O.M. | Conferência e frente (organizador, pais, parte). Fica com pais OFC e escopo internacional. Não é parte da Coupe des clubs champions de l'Outre-Mer.
   - Pais: era entre os campeões de dois membros da OFC (Tahiti e Nova Caledônia), uma parte do continente. É como a Copa Aldao (CONMEBOL, internacional), entre os campeões de dois países. FRA não serve: os clubes são de NCL e TAH, que o projeto trata como países.
   - Não é convite: os dois campeões entravam por direito.
   - Parte: não. Era a eliminatória do Pacífico, jogada em Nouméa e Papeete, com título próprio ("Championnat des Territoires Français du Pacifique"). O título não conta como da copa ultramarina. Fica como a Copa Pre-Libertadores: linha separada que cita a outra. Por isso a diferença de pais não atrapalha.
   - Organizador: nenhuma fonte aberta o nomeia (a fff.fr bloqueia). A RSSSF diz que ela servia "to determine the pacific qualifiers for the Coupe D.O.M.-T.O.M.".
   Na observação, trocar "organizador a confirmar na fff.fr (bloqueou)" por "os campeões das duas ligas entravam por direito, em ida e volta / eliminatória do Pacífico da competição da FFF, mas com título próprio, por isso linha separada / organizador não citado nas fontes abertas (a fff.fr bloqueia)".
   Fonte: https://rsssf.org/tablesf/franseaterrcuphist.html

7. CORRIGE | ofc.csv | Coupe des clubs champions de l'Outre-Mer | Conferência e frente (escopo e pais).
   - Escopo: intercontinental → internacional. Era competição de uma federação nacional (a FFF), não de confederações nem da FIFA. A seção 5.2 diz que internacional vale para "dois continentes sem ser oficial". Nas linhas MUNDO, intercontinental é sempre de confederações ou da FIFA (Copa Intercontinental, Interamericana, Afro-Asian).
   - Pais: fica MUNDO. Os clubes vinham de três confederações (OFC, CONCACAF e CAF), e não há outro código para isso. FRA não serve, porque nenhum clube era da França europeia. UEFA também não serve. O id não muda (mundo-int-…).
   - Organizador: a FFF. O "Palmarès des Coupes de l'Outre-Mer" da FFF lista os campeões de 2004 a 2007. A página bloqueia a leitura direta, mas o texto aparece no resultado de busca.
   - Formato: de 1997 a 2003 era uma final só, entre o vencedor da Coupe D.O.M. e o da Coupe T.O.M. (RSSSF). Os quatro clubes são só de 2004 a 2007.
   Na observação, trocar "jogada na França entre quatro clubes dos departamentos e territórios ultramarinos franceses: os vencedores da Coupe D.O.M. (Antilhas e Guiana), da Coupe T.O.M. (Tahiti x Nova Caledônia) e, desde 2004, das eliminatórias do Oceano Índico (Reunião x Mayotte) / competição da FFF, a confirmar na fff.fr (bloqueou)" por "jogada na França entre clubes dos departamentos e territórios ultramarinos franceses: de 1997 a 2003 uma final entre o vencedor da Coupe D.O.M. (Antilhas, Guiana e Reunião) e o da Coupe T.O.M. (Tahiti x Nova Caledônia, linha OFC), de 2004 a 2007 quatro clubes, vindos das eliminatórias Antilhas-Guiana, do Pacífico (Coupe T.O.M.) e do Oceano Índico (Reunião x Mayotte) / competição da FFF, que lista os campeões de 2004 a 2007 no Palmarès des Coupes de l'Outre-Mer (fff.fr) / escopo internacional porque é de uma federação nacional, não de confederações".
   Fonte: https://rsssf.org/tablesf/franseaterrcuphist.html

8. MANTER | ofc.csv | Coupe de l'Outre-Mer (2008, 2010 e 2012), não listada | Frente. Fica fora.
   - Era da FFF, mas jogada entre os times representativos dos territórios. Entre os que podiam entrar estavam as seleções da Nova Caledônia e de Tahiti, membros da FIFA.
   - É competição de seleções (seção 1), não o campeonato de seleções estaduais de um país.
   - A AFC-OFC Challenge Cup também fica fora, pelo mesmo motivo.
   Fonte: https://en.wikipedia.org/wiki/Coupe_de_l%27Outre-Mer

#### Recado para as etapas da CONCACAF e da CAF

9. Recado (não é linha deste arquivo):
   - A Coupe D.O.M. fica para a CONCACAF, com pais CONCACAF e escopo internacional. Nome oficial: Challenge Yves Jean-Jean. Anos: 1963 e de 1989 a 2011. Depois se chamou Éliminatoires Antilles-Guyane e Coupe des Clubs Champions Antilles-Guyane. Até 2003 tinha também os clubes da Reunião (CAF).
   - As Éliminatoires zone Océan Indien (Reunião x Mayotte, 2004-2007) ficam para a CAF, com pais CAF e escopo internacional.
   - As duas citam na observação a linha MUNDO Coupe des clubs champions de l'Outre-Mer, sem parte_de: o pais é diferente, e cada uma tem título próprio.
   Fonte: https://rsssf.org/tablesf/franseaterrcuphist.html

Abertas: 0.

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\ofc-rev\ofc\decisoes.md

# Frente: Nova Zelândia (nzl.csv)

### Oceania: decisões das dúvidas da frente Nova Zelândia (nzl.csv) (25/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri o que a junção decidiu: as seis formas antigas do campeonato nacional são PARTE da New Zealand National League; o slug nzl-2 fica na Northern League; a Chatham Cup tem o slug nzl-copa. Nenhuma decisão abaixo muda o nome dessas linhas (Northern League, New Zealand National League, Chatham Cup).
As dúvidas da conferência sobre a Rothmans Cup, a Winfield, as três ligas regionais, a Western League e a Central Districts League são as mesmas da frente: aparecem uma vez só.
Conferi ofc.csv e conmebol-mundo.csv (linhas MUNDO): nenhuma linha NZL se repete. A Oceania Cup Winners' Cup de 1987 fica com a frente OFC.
Os códigos de uf da NZL já estão em subdivisoes.csv.

#### Ligas regionais e numeração dos níveis

1. MANTER (divisao 1, sem parte_de) e CORRIGE | nzl.csv | Northern League, Central League, Southern League | Conferência e frente (o nível e a parte).
   - Ficam com divisao 1, o nível de hoje. A en.wikipedia (New Zealand National League) diz: "There are two stages to the competition: the regional phase" e "the championship phase". O pacote nzl-1 as conta como a 1ª fase desde 2022, e a nzl-2 tem, desde 2021, as ligas logo abaixo delas.
   - Precedente: os campeonatos das voblasts bielorrussas (bloco 5, decisão 1) ficaram com o nível da liga de que são a fase regional, e não viraram parte.
   - Não viram PARTE: o título delas é regional, não conta como título nacional, e elas existem desde 1965-1968 como competição própria.
   - A numeração abaixo fica como a frente fez: NRFL Championship e as outras no nível 2, e assim por diante. As 13 linhas de divisao 5 ficam, e nada é cortado. A nota "nível N na en.wikipedia" de cada linha continua.
   - Na Northern League, trocar "o projeto a conta como 1ª fase do nzl-1 (1º nível), a en.wikipedia a põe no nível 2" por "o projeto a conta como 1ª fase do nzl-1 (1º nível: a en.wikipedia, New Zealand National League, dá 'two stages to the competition: the regional phase' e 'the championship phase'), e a en.wikipedia (league system) a põe no nível '2 (provisionally)' / não é parte da National League: o título é regional".
   - Na Central League e na Southern League, trocar "1ª fase do nzl-1 no projeto (1º nível), nível 2 na en.wikipedia" por "1ª fase do nzl-1 no projeto (1º nível: 'the regional phase' da National League, en.wikipedia), nível '2 (provisionally)' na en.wikipedia (league system) / não é parte da National League: o título é regional".
   - O slug fica só na Northern League (o juntar dá um slug por linha). A Central e a Southern seguem sem slug, com "projeto nzl-2 até 2020" e "até 1999" na observação.

   Fonte: https://en.wikipedia.org/wiki/New_Zealand_National_League

2. MANTER (início 1968) e CORRIGE | nzl.csv | Central League | Frente (fundação em 1968 ou 1992). A RSSSF diz "The official Central League was launched in 1968".

   Na observação, trocar "a en.wikipedia dá a fundação em 1992, mas o Ultimate NZ Soccer e a RSSSF têm a liga desde 1968" por "a en.wikipedia dá a fundação em 1992, mas a RSSSF diz 'The official Central League was launched in 1968' e o Ultimate NZ Soccer tem a liga desde 1968".

   Fonte: https://rsssf.org/tablesn/nz67.html

#### Western League e Central Districts League

3. MANTER (linha separada) e CORRIGE | nzl.csv | Western League | Conferência e frente.
   - A RSSSF (1966) diz "Open to club teams from Wanganui and Manawatu", com o Napier Rovers (Hawke's Bay) e o Moturoa (Taranaki). Ela a chama de "one of the fore-runners of the Central League".
   - A RSSSF (1967) diz que, em 1966, Wanganui barrou a entrada do Eastern Union, e as outras associações saíram para criar a Central District League.
   - São competições diferentes: a Central Districts League foi criada por quem saiu da Western League. Nenhuma das duas tem unificação oficial com a Central League, e o pacote nzl-2 só começa em 1970. Por isso, ficam linhas separadas, sem parte_de.

   Observação nova inteira: "liga regional de 1966, aberta aos clubes de Wanganui e Manawatu, com o Napier Rovers (Hawke's Bay) e o Moturoa (Taranaki) / campeão Kiwi United (Manawatu) / a RSSSF a chama de 'one of the fore-runners of the Central League' e põe o campeão na lista da Central League / em 1966 Wanganui barrou a entrada do Eastern Union (Poverty Bay), e as outras associações saíram para criar a Central Districts League (linha própria) / topo da região, sem liga nacional / sem unificação oficial com a Central League (1968)".

   Fonte: https://rsssf.org/tablesn/nz66.html

4. MANTER (linha separada) e CORRIGE | nzl.csv | Central Districts League | Conferência e frente. A RSSSF diz: "Of those, the Central District League became the direct fore-runner of the Central League". Diz também que "Wanganui did not enter the Central District League".

   Observação nova inteira: "Central District League na RSSSF / liga regional de 1967, criada pelas associações que saíram da Western League (linha própria) quando Wanganui barrou o Eastern Union / clubes de Taranaki, Manawatu, Wairarapa, Hawke's Bay e Poverty Bay, sem Wanganui / campeão Eastern Union (Gisborne) / a RSSSF a chama de 'the direct fore-runner of the Central League' (1968) e põe o campeão na lista da Central League / topo da região, sem liga nacional / sem unificação oficial com a Central League".

   Fonte: https://rsssf.org/tablesn/nz67.html

5. CORRIGE | nzl.csv | Manawatu Championship, Taranaki Championship (provincial), Hawke's Bay Championship (provincial), Poverty Bay Championship, Wairarapa Championship, Wanganui Championship | Efeito das decisões 3 e 4. Em 1966-1967, os de cima foram para a Western League e para a Central Districts League, não para a Central League (que é de 1968). Os anos não mudam.
   - Manawatu Championship: trocar "em 1966 os de cima foram para a Central League" por "em 1966 os de cima foram para a Western League e em 1967 para a Central Districts League (linhas próprias, a Central League é de 1968)".
   - Taranaki Championship (provincial): trocar "em 1966 os de cima foram para a Central League" por "em 1966 o Moturoa foi para a Western League e em 1967 os de cima para a Central Districts League (linhas próprias, a Central League é de 1968)".
   - Hawke's Bay Championship (provincial): trocar "em 1966 os de cima foram para a Central League" por "em 1966 o Napier Rovers foi para a Western League e em 1967 os de cima para a Central Districts League (linhas próprias, a Central League é de 1968)".
   - Poverty Bay Championship: trocar "em 1967 os de cima foram para a Central League" por "em 1967 o Eastern Union foi para a Central Districts League (linha própria, a Central League é de 1968)".
   - Wairarapa Championship: trocar "em 1967 os de cima foram para a Central League" por "em 1967 os de cima foram para a Central Districts League (linha própria, a Central League é de 1968)".
   - Wanganui Championship: trocar "sem disputa em 1915-1918 e 1941-1945 /" por "sem disputa em 1915-1918 e 1941-1945 / em 1966 jogada junto com a Western League (RSSSF: 'Played in conjunction with the Western League'), e em 1967 Wanganui não entrou na Central Districts League /".

   Fonte: https://rsssf.org/tablesn/nz66.html

#### Southern League e South Island Football Championship

6. MANTER (uma linha, intermitente) e CORRIGE | nzl.csv | Southern League | Frente.
   - A en.wikipedia trata a liga de 2021 como a mesma, revivida ("Revival of the Southern League", infobox "Revived: 2021"). É o mesmo caso da Central League, que ficou parada de 2000 a 2004 e segue numa linha só.
   - A en.wikipedia também diz que, em 2018, a Mainland e a FootballSouth "reintroduced the Southern League as a proper league rather than a one-off playoff", e que "The same format continued in 2019". Esses dois anos passam a esta linha.

   Na observação, trocar "/ entre as duas, o South Island Football Championship (linha própria) /" por "/ entre as duas, o South Island Football Championship (2008-2017 e 2020, linha própria) e a Southern League de 2018-2019 (a en.wikipedia: 'reintroduced the Southern League as a proper league', em turno único com os de cima da Mainland e da Football South, como 2ª fase das ligas das federações) /".

   Fonte: https://en.wikipedia.org/wiki/Southern_League_(New_Zealand)

7. CORRIGE | nzl.csv | South Island Football Championship | Efeito da decisão 6. O início (2008) e o fim (2020) ficam, e a situação continua intermitente.

   Na observação, trocar "Southern Football League em 2018-2019 (turno único com os de cima das duas federações, 2ª fase das ligas) / edição avulsa em 2020" por "em 2018-2019, a Mainland e a Football South voltaram a jogar a Southern League como liga (turno único com os de cima das duas federações, 2ª fase das ligas): esses dois anos estão na linha Southern League / edição avulsa em 2020".

   Fonte: https://en.wikipedia.org/wiki/Southern_League_(New_Zealand)

#### Regional Leagues Division Two e Division Three (uma linha por liga)

As duas linhas juntam ligas regionais diferentes. A Division Three junta, além disso, dois níveis nacionais: o 4º degrau da Northern (5º nível de 1970 em diante) e o 3º da Central (4º nível). Por isso, cada uma vira uma linha por liga e por degrau, com o nível nacional de cada uma. As da Northern de cima já são assim (NRFL Championship e NRFL Conference).

8. CORRIGE | nzl.csv | Regional Leagues Division Two | Conferência. O nome passa a "Central League Division Two". A divisao (2), o início (1968), o fim (1999) e a situação (extinto) ficam.

   Observação nova inteira: "o 2º degrau da Central League: Division Two em 1968-1991 e Division One em 1992-1999 (abaixo da Premier League) / antes Regional Leagues Division Two, que juntava a Central e a Southern (a da Southern é a linha Southern League Division Two) / 2º nível em 1968-1969, 3º de 1970 a 1999 / acabou com a liga em 1999 (sem Central League de 2000 a 2004) / o 2º degrau da Northern é a NRFL Championship, e o do centro hoje é a Central League 2 (linhas próprias)".

   Fonte: https://www.ultimatenzsoccer.com/Central/id49.htm

9. NOVA | nzl.csv | Southern League Division Two | Conferência (a parte Southern da antiga Regional Leagues Division Two).

   `NZL;regional;;Southern League Division Two;2;liga;1968;1998;extinto;o 2º degrau da Southern League: Division Two em 1968-1992 (com zonas Norte e Sul) e Division One em 1997-1998 (com zonas, abaixo da Premier League) / sem 2º degrau listado de 1993 a 1996 / 2º nível em 1968-1969, 3º depois / saiu da linha Regional Leagues Division Two, que juntava a Central e a Southern / acabou com a liga em 1999 / anos pelo Ultimate NZ Soccer (seção Southern League), a conferir;https://en.wikipedia.org/wiki/Southern_League_(New_Zealand)`

10. CORRIGE | nzl.csv | Regional Leagues Division Three | Conferência. O nome passa a "Northern League Division Three". A divisao (4), o início (1965), o fim (2003) e a situação (extinto) ficam. O Ultimate NZ Soccer tem a coluna "Div Three" desde 1965 e a "Div Four" desde 1971.

    Observação nova inteira: "o 4º degrau da Northern League: Division Three em 1965-1970 e 1984-2003, Division Four em 1971-1983 (com zonas Norte e Sul de 1978 a 1983) / 4º nível em 1965-1969, 5º de 1970 a 2003 / antes Regional Leagues Division Three, que juntava esta e o 3º degrau da Central (linha Central League Division Three) / as ligas das federações e das associações tomaram o lugar / abaixo, a Division Four de 1984-1997 (6º nível) fica fora do corte / o 2º e o 3º degrau da Northern são a NRFL Championship e a NRFL Conference (linhas próprias)".

    Fonte: https://www.ultimatenzsoccer.com/Northern/id63.htm

11. NOVA | nzl.csv | Central League Division Three | Conferência (a parte Central da antiga Regional Leagues Division Three).

    `NZL;regional;;Central League Division Three;4;liga;1974;1999;extinto;o 3º degrau da Central League: Division Three em 1974-1991 (com zonas Norte e Sul de 1976 a 1985) e Division Two em 1992-1999 / 4º nível / saiu da linha Regional Leagues Division Three, que juntava esta e o 4º degrau da Northern (linha Northern League Division Three) / acabou com a liga em 1999 / abaixo dela, de 1992 a 1997, o 4º degrau (linha Central League Division Three (1992-1997));https://www.ultimatenzsoccer.com/Central/id49.htm`

12. NOVA | nzl.csv | Central League Division Three (1992-1997) | Frente (a Central League Division Three de 1992-1997, deixada fora). No centro, de 1992 a 1997, ela era o 5º nível: Premier League (2), Division One (3), Division Two (4) e Division Three (5). Por isso fica dentro do corte. A Northern League Division Four de 1984-1997 era o 6º nível e fica fora (decisão 10).

    `NZL;regional;;Central League Division Three (1992-1997);5;liga;1992;1997;extinto;o 4º degrau da Central League, chamado Division Three de 1992 a 1997, abaixo da Division Two (linha Central League Division Three, o 3º degrau) / 5º nível / abaixo dela, as ligas das associações, fora do corte / anos pelo Ultimate NZ Soccer;https://www.ultimatenzsoccer.com/Central/id49.htm`

#### Ligas de hoje do 3º ao 5º nível

13. MANTER | nzl.csv | Canterbury Championship League, Nelson Bays Division 2, Marlborough Division 1, South Canterbury Division 1, Otago Division 1, Southland Division 1 e as ligas de divisao 4 e 5 sem início | Frente (falta de início, e se continuam as ligas provinciais antigas).
    - O início fica vazio, como em outras 460 linhas do inventário.
    - A en.wikipedia não dá datas, e a RSSSF só lista os campeões provinciais até 1968. Nenhuma fonte diz que a Otago Division 1 continua o Otago Championship, ou a Southland Division 1 o Southland Championship.
    - Pela regra "antecessora ou sucessora sem unificação oficial", as linhas ficam separadas, e a observação de cada uma já cita a outra.

    Fonte: https://en.wikipedia.org/wiki/New_Zealand_football_league_system

14. MANTER | nzl.csv | Capital 2, Southland Division 2 | Frente.
    - Na en.wikipedia, o centro vai de Capital 1 (nível 5) para Capital 3 (6) e Capital 4 (7). Falta a Capital 2 na sequência, e o site da Capital Football lista as "Men's Capital Leagues" sem detalhar. Fica a Capital 2 no 5º nível do projeto (o 6º da en.wikipedia), com o "nível a confirmar" que já está na observação.
    - A Southland Division 2 fica no 4º nível (o 5º da en.wikipedia). A repetição dela no nível 6 é erro da própria página, e a observação já anota isso.

    Fonte: https://en.wikipedia.org/wiki/New_Zealand_football_league_system

#### Ligas provinciais antigas

15. ABERTA | nzl.csv | divisões de acesso das ligas provinciais antes de 1965-1968 (não listadas) | Frente. Pela revisão do bloco 1, os níveis históricos abaixo do topo regional entram com uma linha por nível. Mas a RSSSF (nzchamp) só lista os campeões do topo de cada província, e não achei outra fonte com nomes e anos.
    - (a) Se uma fonte der os nomes e os anos (o Ultimate NZ Soccer por província, ou as páginas de temporada da RSSSF, nz65 a nz67), entra uma linha para o conjunto. Modelo: `NZL;regional;;Provincial second divisions;2;liga;<início>;1967;extinto;as 2ªs divisões das ligas das associações provinciais (Auckland, Wellington, Canterbury, Otago e outras) abaixo das ligas provinciais (linhas próprias) / 2º nível quando não havia liga nacional nem regional / uma linha para o conjunto / a pirâmide ia até o <N>º nível;<fonte>`.
    - (b) Sem fonte, fica sem linha. Na observação da Wellington Championship e da Auckland Championship, acrescentar " / abaixo dela, divisões de acesso sem fonte para nomes e anos".

    Fonte: https://www.rsssf.org/tablesn/nzchamp.html

16. NOVA | nzl.csv | North Otago Championship | Frente (deixada fora por "Champions unknown"). A RSSSF põe North Otago entre as associações dos "Provincial Champions 1892-1968", só que sem campeões. É o mesmo critério das outras 20 ligas provinciais: o topo da província quando não havia liga nacional nem regional. Ficam sem data o início e o fim.

    `NZL;estadual;OTA;North Otago Championship;1;liga;;?;extinto;liga da associação provincial de North Otago (Oamaru), na lista de Provincial Champions 1892-1968 da RSSSF com 'Champions unknown' / nome oficial, início e fim a confirmar / North Otago FA / nível mais alto do país na época, como as outras ligas provinciais / em 1966 só o Oamaru e o Otematata, de North Otago, jogaram a 'Central' League Cup com South Canterbury, e a região entrou na área da Southern League (1968);https://www.rsssf.org/tablesn/nzchamp.html`

#### Copas

17. ABERTA | nzl.csv | copas das federações (NRF, WaiBOP, Capital, Central, Football South) e copas provinciais antigas anteriores à Chatham Cup (não listadas) | Frente.
    - Critério (seção 3, item 3): entra só a copa principal de cada federação. Entra também a copa provincial antiga que foi a principal antes da Chatham Cup, só com o período em que foi a principal, como a English Cup.
    - A categoria de copas da en.wikipedia só tem a Chatham Cup, a Charity Cup, a English Cup, a White Ribbon Cup e as femininas. A RSSSF (nz-varcuphist) não tem copas de federação, e uma busca não achou nenhuma.
    - (a) Se o site da federação ou o Ultimate NZ Soccer der o nome e os anos, entra uma linha por federação. Modelo: `NZL;estadual;<CAP|CEN|NRF|WBP|SOU>;<nome>;;copa;<início>;atual;ativo;copa principal da <federação> para os primeiros times dos seus clubes;<fonte>`. Do mesmo jeito, uma linha por copa provincial antiga, com fim em 1922.
    - (b) Sem fonte, fica sem linha.

    Fonte: https://en.wikipedia.org/wiki/Category:Association_football_cup_competitions_in_New_Zealand

18. MANTER (sem linha) e CORRIGE | nzl.csv | Northern League | Frente (Country Foods Cup).
    - O Ultimate NZ Soccer a dá numa tabela à parte, com campeões de 1980 a 1988, sem organizador nem formato.
    - O nome é de patrocinador, e não se sabe se era copa da liga ou torneio de pré-temporada. A RSSSF, por exemplo, dá a Air New Zealand Cup de 1974-1985 como "pre-season tournament", e ela fica fora pela seção 1.
    - Fica sem linha.

    Acrescentar no fim da observação: " / a Country Foods Cup (1980-1988, no Ultimate NZ Soccer) fica sem linha: organizador e formato não confirmados (pode ser copa da liga ou de pré-temporada)".

    Fonte: https://www.ultimatenzsoccer.com/Northern/id63.htm

19. MANTER (nome e tipo copa) e CORRIGE | nzl.csv | Rothmans Cup | Conferência (patrocinador) e frente (tipo).
    - A RSSSF dá só esse nome: "Inter-club series featuring the local champions from Auckland, Wellington, Canterbury and Otago", e "The winners were considered to be unofficial New Zealand champions". Não há nome neutro, e o nome fica, como a Texaco Cup inglesa.
    - Os clubes entravam pelo título local, não por convite. Por isso, fica.
    - Fica como copa: era uma série eliminatória entre campeões, com final de ida e volta em 1962. Não era uma liga.

    Acrescentar no fim da observação: " / Rothmans Cup (patrocínio da Rothmans) é o único nome nas fontes, sem nome neutro / organizador não dito pela RSSSF / clubes classificados pelo título local, sem convite".

    Fonte: https://www.rsssf.org/tablesn/nz-varcuphist.html

20. CORRIGE | nzl.csv | Winfield Provincial Championship | Conferência (patrocinador) e frente (tipo).
    - A RSSSF diz "Provincial championship for the Winfield Trophy". Os finalistas eram províncias (Canterbury, Auckland, Hawke's Bay, Bay of Plenty), e não clubes. O tipo selecoes fica.
    - O nome passa a "Provincial Championship".

    Observação nova inteira: "Winfield Provincial Championship / Winfield Trophy / 'Provincial championship for the Winfield Trophy' na RSSSF / times das províncias (Canterbury, Auckland, Hawke's Bay e Bay of Plenty nas finais), por isso tipo selecoes / 1990 e 1991, acabou com a proibição do patrocínio de tabaco no esporte / organizador não dito pela RSSSF (a Winfield era também a patrocinadora da National Soccer League)".

    Fonte: https://www.rsssf.org/tablesn/nz-varcuphist.html

21. MANTER (fim 2024, intermitente) e CORRIGE | nzl.csv | Charity Cup | Frente. A en.wikipedia lista 1978, 1980-1987, 2011-2020 e 2024, e nem 2025 nem 2026. A RSSSF (Charity Shield) vai até 2023.

    Na observação, trocar "edições de 2025 e 2026 a confirmar" por "a en.wikipedia não lista 2025 nem 2026 (fim a conferir na próxima edição)".

    Fonte: https://en.wikipedia.org/wiki/Charity_Cup

22. MANTER (sem linha turno) | nzl.csv | New Zealand Football Championship | Frente (o "premier" da temporada regular).
    - A NZF conta como campeão o vencedor da Grand Final. O 1º da temporada regular não é título contado à parte, nem competição própria, e a observação já diz isso.
    - Além disso, a linha já é PARTE da National League (junção).
    - Ficam fora também o Inter-Island match (1920-1967), que é jogo avulso entre seleções, e a Air New Zealand Cup, que é de pré-temporada (decisão 18).

    Fonte: https://en.wikipedia.org/wiki/New_Zealand_Football_Championship

#### uf de Canterbury

23. CORRIGE | nzl.csv | Canterbury Premiership League e English Cup | Conferência. Nas duas, a uf passa de MAI para CAN.
    - A Premiership é só de Canterbury desde 2022, e a linha é ativa, com a uf de hoje. A observação já conta a fase Mainland, de 1998 a 2021, com Nelson e Marlborough.
    - A en.wikipedia dá a região da English Cup como Canterbury. Ela é organizada pela Mainland Football, e a observação já diz isso.
    - Com isso, nenhuma linha usa NZL MAI. Na junção, tirar de subdivisoes.csv a linha `NZL;MAI;Mainland (federação de Canterbury e, até 2021, Nelson e Marlborough);federação`, como foram tirados os códigos sem uso no bloco 5.

    Fonte: https://en.wikipedia.org/wiki/English_Cup_(Christchurch)

Resumo: 23 decisões. 2 ABERTA (as divisões de acesso provinciais antes de 1965 e as copas das federações). 4 NOVA (Southern League Division Two, Central League Division Three, Central League Division Three (1992-1997), North Otago Championship). Duas linhas mudam de nome: Regional Leagues Division Two passa a Central League Division Two, e Regional Leagues Division Three passa a Northern League Division Three. A Winfield Provincial Championship passa a Provincial Championship. Nenhuma linha sai, e nenhuma parte nova. A NZL fica com 77 competições e 6 partes.

# Frente: Ilhas Salomão e Papua-Nova Guiné (sol-png.csv)

### Oceania: decisões das dúvidas da frente Ilhas Salomão e Papua-Nova Guiné (sol-png.csv) (25/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\ofc-rev\solpng\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção". O National Club Championship das Salomão segue como PARTE da S-League, e o png-1 segue na Premier Soccer League. Nenhuma decisão muda o nome de um pai de parte nem de uma linha com slug à mão. Na Premier Soccer League (slug png-1) muda só a observação. Conferi ofc.csv e conmebol-mundo.csv: nenhuma linha SOL ou PNG aparece repetida.

Critério para PNG (decisões 7 e 8): desde 2006 o National Club Championship (NCC) é amador e corre ao lado da liga semiprofissional, sem dar acesso a ela. A entrada na PSL é por inscrição. Pela regra do amador (seção 3, item 6) e pelo precedente da Kubok URSR (bloco 3), o NCC e as ligas que só o alimentam entram só com o período em que valiam. Esse período vai até 2006, porque nesse ano o campeão do NCC ainda disputou o Overall Final pela vaga na OFC. Nas Salomão é diferente: a S-League sucedeu o NCC (o pacote sol-1 junta os dois), e as ligas de lá seguem ativas, no 2º nível.

#### Ilhas Salomão

1. CORRIGE | sol-png.csv | Provincial FA leagues | Conferência e frente. Campo divisao: 1 → 2. Elas estão ativas (a RSSSF dá a Auki Capital League em 2025), e o nível de hoje é o mesmo da Honiara FA League. Fica uma linha só. Na observação, trocar "/ nomes, anos e vínculo atual com a S-League a confirmar" por "/ ativas: a RSSSF dá a Lauru FA (Choiseul) em 2004, a Fo'ondo League (Malaita), a Gizo FA League, o campeonato da Western Province e as ligas de zona da Makira-Ulawa FA em 2005, e a Auki Capital League (Malaita) em 2025 / divisão 2 como a Honiara FA League (linha própria): 2º nível de hoje, ao lado dela, abaixo da S-League / uma linha para o conjunto, porque as fontes não dizem qual liga é o topo de cada província / vínculo atual com a S-League a confirmar" | https://rsssf.org/tabless/solom05.html

2. MANTER e CORRIGE | sol-png.csv | Honiara FA League | Frente. A divisao 2 fica. A HFA Division One e a Division Two ficam sem linha. De liga de cidade entra só a 1ª divisão (seção 3, item 4). A única fonte que dá os 3º e 4º níveis é a en.wikipedia, sem fonte própria. A coleta não achou acesso à S-League. Na observação, trocar "/ desde 2010 corre em paralelo à S-League e a en.wikipedia a põe como 2º nível /" por "/ desde 2010 corre em paralelo à S-League e a en.wikipedia a põe como 2º nível (a página da S-League fala de rebaixamento para uma 'Second Division', sem fonte) / a HFA Division One e a Division Two (3º e 4º níveis pela en.wikipedia, e em 2005 a RSSSF cita uma premier division de 12 clubes e uma 'Honiara second division') ficam sem linha: de liga de cidade entra só a 1ª divisão (seção 3, item 4), e o acesso à S-League não está confirmado /" | https://en.wikipedia.org/wiki/Honiara_FA_League

3. CORRIGE | sol-png.csv | S-League | Frente. É a linha local CT de 2004-2005. Ela não foi o topo nem deu vaga. Pela RSSSF, em 2004 a vaga na OFC foi do campeão do NCC (Central Realas), e o Makuru foi ao nacional pela HFA Clubs Champions League. Campo divisao: 1 → 2. Na observação, trocar "/ fora da sol-1" por "/ não era o topo nem dava vaga: em 2004 a vaga na OFC foi do campeão do National Club Championship (Central Realas), e os clubes seguiam nas competições da Honiara FA (o Makuru foi ao nacional de 2004 pela HFA Clubs Champions League) / divisão 2, o nível da liga de Honiara nesses anos / organizador não citado pela RSSSF / fora da sol-1" | https://rsssf.org/tabless/solom04.html

4. MANTER (sem linha) | sol-png.csv | Knockout Championship | Frente: o "TSL Championship" de 2015-16 e 2017-18. São playoffs da sol-1, e a observação já diz isso. O fim fica 2012, como no sol-copa | https://en.wikipedia.org/wiki/Solomon_Islands_S-League

5. MANTER (sem linha) | sol-png.csv | Malaita Cup (1994-1995, não listada) | Frente. Os vencedores, West Kwara'ae e East Fataleka, têm nome de distrito de Malaita. Era um torneio entre equipes de distrito de uma província, abaixo do corte | https://www.rsssf.org/tabless/solomchamp.html

6. MANTER (na observação) | sol-png.csv | Knockout Championship e Papua New Guinea Premier Soccer League | Frente. O Champions League Play-off das Salomão (2011 e 2012) e o Overall Final de PNG (2006) foram jogos pela vaga na OFC. Não deram título próprio. Ficam só na observação, como já estão | https://en.wikipedia.org/wiki/Papua_New_Guinea_National_Club_Championship

#### Papua-Nova Guiné

7. CORRIGE | sol-png.csv | Papua New Guinea National Club Championship | Conferência e frente. Campo fim: atual → 2006. A situacao fica intermitente e a divisao fica 1. Observação nova inteira: "PNGFA / campeonato amador de clubes em torneio curto, com os campeões e vices das ligas locais / topo do país de 1976 a 2005 / sem edição em 1980, 1983 e 1985 / em 2006 correu ao lado da nova National Soccer League (linha Papua New Guinea Premier Soccer League), e o campeão ganhou do campeão dela o Overall Final pela vaga na OFC / a linha cobre só 1976-2006: depois seguiu amador, fora da pirâmide e sem acesso à liga, em 2008, 2019 (eliminatórias nas regiões Momase, Papua, Highlands e Islands e fase final) e de 2024 a 2026 pela The National (Pascol 2025, Sobou 2026), fora do corte (seção 3, item 6) / fora da png-1 (a coleta o deixou para a fase 4)" | https://en.wikipedia.org/wiki/Papua_New_Guinea_National_Club_Championship

8. CORRIGE | sol-png.csv | ligas de associação de PNG (linhas 16 a 27) | Conferência e frente, efeito da decisão 7. A divisao fica 1, o nível mais alto que tiveram. Os nomes ficam, com "nome oficial a confirmar".
   - O fim passa a 2006 (era ? ou atual) em: Port Moresby Soccer Association Premier Division, Lae Soccer Association League, Lahi Soccer Association League, Goroka Soccer Association League, Wau Kik, Madang Soccer Association League, East New Britain Soccer League e Bougainville League. Acrescentar no fim da observação de cada uma: " / a linha cobre só até 2006: depois a liga seguiu, mas só alimenta o National Club Championship, amador e fora da pirâmide da Premier Soccer League (seção 3, item 6)".
   - Bougainville League: a situacao também muda, de ativo para intermitente.
   - O fim fica ? em Mount Hagen Soccer Association League, Wabag Soccer Association League, Kimbe Soccer Association League e Manus Soccer League. Acrescentar no fim da observação: " / se seguiu depois de 2006, só alimenta o National Club Championship, amador e fora da pirâmide (seção 3, item 6)".
   - A Highlands Regional Championship fica como está.
   Fonte: https://en.wikipedia.org/wiki/Papua_New_Guinea_Premier_Soccer_League

9. CORRIGE | sol-png.csv | Lahi Soccer Association League | Conferência e frente. A liga é da Lahi Soccer Association, sediada em Lae. A en.wikipedia a chama de "Lahi Regional League".
   - Nome novo: Lahi Regional League.
   - uf: LAHI → LAE.
   - fim: 2006.
   - Na observação, trocar "liga da associação de Lahi (Sobou, Guria, Unitech)" por "liga da Lahi Soccer Association, sediada em Lae (Sobou, Guria Lahi, Unitech), à parte da liga da cidade de Lae (linha Lae Soccer Association League), com campeões diferentes nos mesmos anos / a The National cita a Bulolo FA como filiada a ela". Tirar "/ localização e nome oficial a confirmar". Acrescentar o trecho da decisão 8.
   - Em subdivisoes.csv, tirar a linha PNG LAHI.
   A linha não é pai de parte e não tem slug | https://en.wikipedia.org/wiki/Unitech_F.C.

10. MANTER (sem linha) | sol-png.csv | Toniva Soccer Association (não listada) | Conferência e frente. A RSSSF só tem a final de 2018, sem lugar nem organizador. Pelo corte da decisão 8, ela fica fora de qualquer modo | https://www.rsssf.org/tablesp/png2018.html

11. SAI | sol-png.csv | National Premier League | Frente. A FFPNG Champions League Cup de 2018 é a mesma liga. Ela era da FFPNG, federação rebelde não reconhecida pela FIFA. Federação paralela sai, como o ATSB e a MAFA na revisão da Europa | https://www.rsssf.org/tablesp/pngchamp.html

12. CORRIGE | sol-png.csv | Papua New Guinea Premier Soccer League | Frente e efeito das decisões 7, 8 e 11. A linha tem o slug png-1, e o nome fica igual.
   - Na observação, trocar "Premier Soccer League desde 2022 pela en.wikipedia (2023 pela coleta)" por "KPHL National Soccer League em 2019 (patrocinador), Premier Soccer League desde maio de 2022 (en.wikipedia, a coleta dava 2023)".
   - Trocar "/ sem 2ª divisão nacional: abaixo ficam as ligas de associação / png-1" por "/ sem 2ª divisão nacional nem acesso: a entrada é por inscrição (a Conference Division prevista para 2019-20 foi cancelada), e as ligas de associação só alimentam o National Club Championship, amador e paralelo desde 2006 (linha própria) / a National Premier League da FFPNG, federação rebelde não reconhecida pela FIFA, correu em paralelo em 2017 e 2018 (com o nome FFPNG Champions League Cup em 2018), fora: federação paralela / png-1".
   Fonte: https://en.wikipedia.org/wiki/Papua_New_Guinea_Premier_Soccer_League

Abertas: 0.

# Frente: Fiji (fij.csv)

As decisões completas estão em C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\ofc-rev\fij\decisoes.md

Formato: AÇÃO | arquivo | nome exato | o que fazer | fonte. Não reabri nada das "Decididas na junção". As 3 dúvidas da conferência sobre FIJ são as mesmas das frentes. Não há repetidas em ofc.csv nem em conmebol-mundo.csv. Nenhuma linha FIJ é pai de parte nem tem slug à mão. Os nomes de fij-1, fij-2 e fij-copa não mudam.

Critério do sistema de clubes:
- As ligas locais de clubes não dão acesso à liga dos distritos nem rebaixam. Elas só dão vaga no National Club Championship (NCC), que não é o título nacional.
- Pela regra da Oceania e pela regra do amador de 23/12, fica o NCC (copa da federação) e fica a Club Franchise League (da federação, dava a vaga na OFC).
- Saem as 15 ligas locais e os 5 knock-outs.

1. CORRIGE | fij.csv | National Club Championship
   - Tipo liga → copa. Divisao 1 → vazio. Com liga e divisão 1, ele disputaria o slug fij-1.
   - Na observação, trocar "/ divisão 1 só no sistema de clubes" por "/ copa da Fiji FA fora da pirâmide dos distritos, sem acesso a ela / as vagas vêm das ligas locais de clubes das associações de distrito (Ba, Labasa, Lautoka, Nadi, Nadroga, Nasinu, Navua, Rewa, Suva, Tailevu Naitasiri, Tavua, Savusavu, Seaqaqa, Nadogo e outras) e dos knock-outs delas, que não entram: são amadoras e só dão vaga neste torneio / a edição de 2008 foi a 21ª (RSSSF) / antecessora sem unificação: Vriddhi Cup (1928-1930), que a RSSSF põe na mesma seção Club Championship".
   - Fonte: rsssf.org/tablesf/fijichamp.html

2. CORRIGE | fij.csv | Club Franchise League
   - Divisao 1 → vazio. O tipo liga fica.
   - Na observação, trocar o trecho inicial ("liga de clubes-franquia (uma por distrito, seis) formada pela Fiji FA para dar a vaga de Fiji no campeonato de clubes da OFC, em 2004/05 e 2006") por "liga de clubes-franquia (seis 'clubes' de distrito) formada pela Fiji FA para dar a vaga de Fiji no campeonato de clubes da OFC, de novembro a janeiro, em 2004/05 e 2006 (a RSSSF a chama de 'inaugural club league' e de torneio classificatório da OFC) / fora da pirâmide, por isso sem divisão".
   - Fonte: rsssf.org/tablesf/fiji05.html

3. SAI | fij.csv | as 15 ligas locais: Ba, Labasa, Lautoka, Nadi, Nadroga, Nasinu, Navua, Rewa, Savusavu, Seaqaqa, Suva, Tailevu Naitasiri e Tavua Local League, Nadogo Football Local League e Levuka Local League
   - São amadoras e ficam fora da pirâmide. Só dão vaga no NCC.
   - Nunca foram o topo do país: antes de 1977, o topo era o IDC.
   - Com elas saem as dúvidas sobre as ligas sem fonte e sobre as divisões de acesso delas.
   - Para quem junta: tirar os 15 códigos FIJ de subdivisoes.csv (BA, LBS, LEV, LTK, NAD, NAS, NAV, NDG, NDR, RWA, SVS, SQQ, SUV, TNS, TAV).
   - Fonte: fijichamp.

4. SAI | fij.csv | Suva District Knock-out, Lautoka Knock-out, Nadroga Knock-out, Nasinu Knock-out, Tailevu Naitasiri Knock-out Tournament
   - Saem pelo mesmo critério da decisão 3. A Tailevu North Knock-out também fica fora.
   - Fonte: fiji07.

5. CORRIGE | fij.csv | Indian Reform League
   - Nome → `Vriddhi Cup`. Tipo liga → copa. Divisao 1 → vazio.
   - Fica no inventário. Não é federação étnica paralela: em 1928-1930 não havia federação.
   - Não é a liga local de Rewa. A Wikipédia separa as duas ("Rewa started its own league in 1928"; "Rewa United... formed to take part in the Vriddhi Cup Tournament"). Não é REPETIDA nem PARTE.
   - Observação nova inteira: "torneio de clubes indianos de Suva e Rewa, organizado pela Indian Reform League, associação da comunidade indiana, antes da federação (1938, multirracial só em 1961) / antigo nome nesta lista: Indian Reform League / a RSSSF o põe como a 1ª parte da lista Club Championship, com edições de 1928 a 1930 / principal campeonato de clubes da época / não é a liga local de Rewa, também de 1928: o Rewa United foi formado para jogar a Vriddhi Cup (Wikipédia, Football in Fiji) / antecessora do National Club Championship (1986), sem unificação".
   - Fonte: en.wikipedia.org/wiki/Football_in_Fiji

6. MANTER | fij.csv | Inter-District Championship
   - O tipo copa fica (não selecoes). Os times são as associações de distrito, as mesmas da fij-1 e da FACT.
   - A Wikipédia o chama de "the amateur Fijian football cup".
   - Fonte: en.wikipedia.org/wiki/Inter-District_Championship

7. CORRIGE | fij.csv | Inter-District Championship Premier Division
   - O início 1968 fica.
   - Na observação, trocar "/ a Wikipédia do IDC diz que a Premier Division começou em 1985" por "/ a RSSSF diz 'first held in 1968' (vale), a Wikipédia do IDC diz 'from 1985' / em 1968 a Fiji FA adotou as Divisions A e B, com acesso e descenso no fim da temporada / em 2019 e 2020 a Wikipédia chama este 2º nível de Senior Division".
   - Fonte: fijicuphist.

8. CORRIGE | fij.csv | Inter-District Championship Senior Division
   - Na observação, trocar "/ a Wikipédia do IDC dá uma Senior Division também em 2019 e 2020 (a confirmar se era este 3º nível ou o nome do 2º)" por "/ a Senior Division de 2019 e 2020 da Wikipédia é o 2º nível (linha Inter-District Championship Premier Division), não este / a Wikipédia chama o de 1999 de 'short lived third level division'".
   - Fonte: fijicuphist.

9. CORRIGE | fij.csv | Fiji Regional Leagues (Third Level)
   - Fim ? → 1998.
   - Na observação, trocar "/ período a confirmar" por "/ só em 1998: em 1999 a RSSSF só mostra dois níveis na liga (o 3º nível daquele ano é a Senior Division Section do IDC) / acesso ao 2º nível não indicado".
   - Fonte: rsssf fiji99.

10. MANTER | fij.csv | Fiji Senior League
    - O início 1982 fica: é a repescagem de 1982 na RSSSF, já aceita no escopo da fij-2 de 23/12.
    - Fonte: fijichamp.

11. MANTER (sem linha) | Clash of Champions, Girmit Soccer Tournament, Fiji Games, Pacific Community Cup, Jimmy Ram Pratap Trophy, King Irving Cup, TIV Sangam Convention, Labasa Sanatan League
    - Ficam fora: comemorativos, multiesportivos, de comunidades, de jogo único ou religiosos.
    - Fonte: fijicuphist.

12. MANTER (sem linha) | Knock-out Cup nacional de 2003
    - Fica fora: um jogo só, sem organizador, e a fijicuphist não a tem.
    - Fonte: fiji03.

13. MANTER (sem linha) | Caine's Cup, Sugar Cup, North-west tournament
    - Ficam fora: são regionais abaixo do IDC, sem organizador nem período.
    - Fonte: Football in Fiji.

Resultado: 0 ABERTA. Saem 20 linhas. Ficam 13 competições FIJ, sem partes. Mudam 6 linhas.

# Frente: Nova Caledônia e Taiti (ncl-tah.csv)

### Oceania: decisões das dúvidas da frente Nova Caledônia e Taiti (ncl-tah.csv) (25/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\ofc-rev\ncltah\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção": a Division d'Honneur de Grande Terre continua PARTE da Super Ligue. A Coupe de la Fédération (decisão 4) e o Tournoi Inter-Îles (decisão 12) vieram da conferência e da frente, e aparecem uma vez só. Conferi ofc.csv e as linhas MUNDO de conmebol-mundo.csv: nenhuma linha de NCL ou TAH se repete. A única ligação é a Coupe T.O.M. (ofc.csv), que fica lá. Nenhuma linha que é pai muda de nome.

#### Nova Caledônia

1. MANTER | ncl-tah.csv | Super Ligue | Frente (início em 1933).
   - Na lista da RSSSF, o 1º campeão é o Impassible, em 1933 ("Championnat calédonien"). Depois vem "1934-49 unknown".
   - O inventário registra a 1ª edição, não o começo da coleta. A observação já diz "coletado desde 1950".
   - A linha é pai (slug ncl-1). O nome fica.
   Fonte: https://www.rsssf.org/tablesn/newcalchamp.html

2. MANTER | ncl-tah.csv | Championnat de Promotion d'Honneur de la Province Nord e Championnat de Promotion d'Honneur de la Province Sud | Frente.
   - Já é uma linha por comité.
   - Até 2001, cada uma era o topo da província, com título próprio.
   - Desde 2002, a PH Nord e a PH Sud são grupos da linha Promotion d'Honneur (ncl-2).
   - São antecessora e sucessora, sem títulos que contem como de outra. O ncl-1 só tem a fase nacional. Por isso ficam separadas.
   Fonte: https://www.rsssf.org/tablesn/newcal01.html

3. MANTER | ncl-tah.csv | Ligues régionales de la Grande Terre | Frente. Fica uma linha só.
   - A RSSSF só tem os campeões de 1984 e 1985.
   - Seis linhas não teriam período nem fonte próprios.
   - Nouméa já tem linha.
   Fonte: https://www.rsssf.org/tablesn/newcal84.html

4. CORRIGE | ncl-tah.csv | Coupe de la Fédération | Conferência e frente.
   - Em 1933 foi um troféu da temporada, vencido pelo Impassible B, entregue junto com os campeonatos de categoria.
   - Em 2005/06 foi uma copa com fases provinciais, aberta à DH e à PH.
   - Não são a mesma competição.
   Campos:
   - inicio: 1933 → 2005;
   - fim: fica 2005;
   - situacao: intermitente → extinto;
   - observação nova inteira: "copa da federação (FCF) de edição única conhecida, 2005/06 (outubro de 2005 a maio de 2006), com fases provinciais (Nord, Sud, Îles) e clubes da DH e da PH / em 1933 houve um troféu de mesmo nome, vencido pelo Impassible B (time B, entregue com os campeonatos de 2ª a 4ª categoria), sem ligação conhecida com esta".
   Fonte: https://www.rsssf.org/tablesn/newcal06.html

5. MANTER (fora, sem linha) | ncl-tah.csv | Coupe de Reprise 2006, Coupe du Président 2013, Coupe Puma 1974, Coupe de la Municipalité 1933, Coupe d'Ouverture e Challenge Super Ligue | Frente.
   - Coupe de Reprise: 3 jogos, sem final.
   - Coupe du Président: não há prova de que foi jogada.
   - Coupe Puma: marca, sem organizador.
   - Coupe de la Municipalité: municipal.
   - Coupe d'Ouverture e Challenge Super Ligue: pré-temporada.
   Fonte: https://www.rsssf.org/tablesn/newcalcuphist.html

6. NOVA | ncl-tah.csv | Première Division de Lifou | Frente. É um nível histórico abaixo do topo da ilha.
   - Na RSSSF, a ilha tinha em 2000 um "Second Level (Première Division)", com tabela.
   - Em 2001 houve acesso: "Neibac and Inagoj promoted".
   `NCL;estadual;LIF;Première Division de Lifou;2;liga;2000;?;extinto;Second Level (Première Division) de Lifou, abaixo da Promotion d'Honneur da ilha (linha Championnat de Lifou) / tabelas de 2000 e 2001 na RSSSF, com acesso e queda em 2001 / 2º nível em 2000-2001, quando a PH de Lifou era o 1º / não aparece no site da federação em 2026 / a pirâmide de Lifou termina aqui;https://www.rsssf.org/tablesn/newcal00.html`

7. MANTER (fora, sem linha) | ncl-tah.csv | liga de Île des Pins | Frente.
   - A RSSSF diz "unclear how it fits in league pyramid".
   - Não há prova de acesso nem de vaga.
   Fonte: https://www.rsssf.org/tablesn/newcal01.html

8. CORRIGE | ncl-tah.csv | Trophée des Champions (NCL) | Frente. Os campos ficam: intermitente, fim 2015.
   - Na observação, trocar "/ última edição conhecida 2015" por "/ última edição conhecida 2015 / nenhuma edição nas páginas de temporada da RSSSF de 2016 a 2026".
   Fonte: https://www.rsssf.org/tablesn/newcal2015.html

9. PARTE | ncl-tah.csv | filho: Championnat des Îles; pai: Promotion d'Honneur (NCL) | Conferência (confiança média).
   - Na RSSSF de 2022, as PH de Lifou, Maré e Ouvéa são "second level leagues". O Championnat des Îles é o playoff entre elas.
   - O pacote ncl-2 já o tem como grupo da edição em 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2022, 2023 e 2026. É a exceção aceita.
   - Relação: "fase final das ligas das ilhas (Lifou, Maré, Ouvéa) dentro do 2º nível desde 2012: o vencedor vai à barragem ou ao playoff de acesso à Super Ligue / o pacote ncl-2 o tem como grupo da Promotion d'Honneur / de 2001 a 2011 dava a vaga das ilhas na fase nacional do título (ncl-1)".
   - As ligas de Lifou, Maré e Ouvéa ficam sem parte, com divisao 2. Elas têm título próprio, e o ncl-2 só as tem em 2022 e 2026.
   - O pai tem o slug ncl-2. O nome não muda.
   Fonte: https://www.rsssf.org/tablesn/newcal2022.html

10. CORRIGE | ncl-tah.csv | Coupe de Calédonie | Frente (Tournoi du Pacifique de 1985). O torneio não ganha linha.
    - Era a vaga do Pacífico na Coupe de France, contra clubes do Taiti.
    - A Coupe T.O.M. começou em 1996 e é outra competição.
    - Na observação, trocar "o campeão vai à Coupe de France desde 1998 (antes, playoff com o Taiti)" por "o campeão vai à Coupe de France desde 1998 / até cerca de 1993 a vaga na Coupe de France se decidia num playoff com clubes do Taiti (e, em 1975, das Novas Hébridas), como o Tournoi du Pacifique de 1985, sem linha própria".
    - A linha tem o slug ncl-copa. O nome não muda.
    Fonte: https://www.rsssf.org/tablesn/newcalcuphist.html

11. MANTER | ncl-tah.csv | códigos de uf NOR, SUD, ILE, LIF, MAR, OUV, NOU (NCL) e MOO (TAH) | Conferência.
    - Todos já estão em docs/inventario/subdivisoes.csv.
    - A linha nova usa LIF, que já existe.
    Fonte: docs/inventario/subdivisoes.csv

#### Taiti

12. SAI | ncl-tah.csv | Tournoi Inter-Îles | Conferência e frente.
    - Em 2002, foi um torneio entre os campeões de ilhas fora da pirâmide, mais dois clubes de Tahiti sem critério claro.
    - Em 2007, a sede teve 2 vagas.
    - A Socredo Cup leva o nome de um banco patrocinador. O Festival des Îles é o futebol de um evento multiesportivo.
    - Não dá título, acesso nem vaga, e não tem organizador nomeado. Sai como amador solto da pirâmide.
    Fonte: https://www.rsssf.org/tablest/tahiti07.html

13. MANTER (fora, sem linha) | ncl-tah.csv | ligas de Raiatea, Huahine, Bora Bora, Tahaa, Marquises, Australes e Tuamotu | Frente.
    - Não há acesso comprovado: o Samine só "applied for entry" em 2006.
    - Em 2026/27, a Ligue 1 ficou "restricted to Tahiti".
    Fonte: https://www.rsssf.org/tablest/tahiti06.html

14. MANTER | ncl-tah.csv | Coupe de Tahiti | Frente.
    - Período 2000-2005, pelo ano de início: a edição "2001" acabou em 23/12/2000.
    Fonte: https://www.rsssf.org/tablest/tahiticuphist.html

15. MANTER (fora, sem linha) | ncl-tah.csv | reservas de 2004/05 e Super Coupe Ligue 2 de 2019/20 | Frente.
    - Não há prova de que o campeonato de reservas foi jogado.
    - Da Super Coupe, nada foi jogado.
    Fonte: https://www.rsssf.org/tablest/tahiti05.html

16. MANTER (fora, sem linha) | ncl-tah.csv | Coupe des Australes | Frente.
    - É a copa de um grupo de ilhas fora da pirâmide.
    Fonte: https://www.rsssf.org/tablest/tahiticuphist.html

Abertas: 0.

# Frente: Vanuatu, Ilhas Cook e Samoa (van-cok-sam.csv)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\ofc-rev\vancoksam\decisoes.md

### Oceania: decisões das dúvidas da frente Vanuatu, Ilhas Cook e Samoa (van-cok-sam.csv) (25/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". Uma delas é desta frente: o slug van-2 está na Port Vila Football League. Não mudo o nome dessa linha nem o da VFF Champions League (van-1) e o da Samoa National League (sam-1). Só mexo nas observações delas. Quando a dúvida da conferência é a mesma de uma frente, ela aparece uma vez só. Conferi ofc.csv e conmebol-mundo.csv (linhas MUNDO): nenhuma linha de VAN, COK ou SAM se repete lá. A Melanesian Super Cup (ofc.csv) tem clubes de Vanuatu, mas é outra competição e fica com a frente OFC.

#### Vanuatu

1. CORRIGE | van-cok-sam.csv | VFF Bred Cup | Conferência (nome com patrocinador) e o pedido de ver o pacote van-1.
   - Ela é antecessora, não parte. O pacote van-1 começa em 2010 e deixa a Bred Cup de fora (escopo de 02/12 e "Vanuatu: sem copa", 16/12). A RSSSF põe a "VFF Bred Cup" (2005-2009) numa lista própria, separada da "National Soccer League/Champions League". Só a Wikipédia junta as duas (fundação em 2005, títulos de Tafea de 2005 e 2009 na mesma contagem), sem citar unificação da VFF. E em 2010 as duas correram em paralelo: houve a Bred Cup 2010 (final com o vencedor da TVL Cup e o vice de Port Vila) e a National Soccer League 2010. Logo, não é a mesma competição com outro nome.
   - nome: "VFF Bred Cup" → "VFF Cup" (o nome de 2005, sem o banco Bred).
   - Na observação, trocar "VFF Cup em 2005, Bred Cup 2006-2010" por "VFF Cup em 2005, VFF Bred Cup 2006-2010 (patrocínio do banco Bred, nome antigo desta linha)". Acrescentar no fim: " / antes dela, a RSSSF só cita um 'Vanuatu Football Federation Championship' em 2000 (Tafea) e a 'VB League Championship Cup' de 2004 (vaga na copa da OFC), sem formato nem participantes: sem linha".
   - divisao 1, tipo liga, 2005-2010: ficam (era o campeonato nacional de clubes, em mata-mata).
   Fonte: https://www.rsssf.org/tablesv/vanuatuchamp.html

2. CORRIGE | van-cok-sam.csv | VFF Champions League | Efeito da decisão 1 (só a observação; o nome e o slug van-1 ficam). Trocar "a Wikipédia põe a VFF Bred Cup (2005-2009) na mesma lista, a RSSSF não: linha própria" por "a Wikipédia (fundação em 2005) põe a VFF Bred Cup (2005-2009) na mesma lista, a RSSSF não, e em 2010 as duas correram em paralelo: antecessora sem unificação oficial, linha VFF Cup". Fonte: https://en.wikipedia.org/wiki/VFF_National_Super_League

3. MANTER e CORRIGE | van-cok-sam.csv | VFF TVL Cup | Conferência (nome com patrocinador). As fontes não dão nome sem patrocínio: a RSSSF usa "TVL Cup 2010", com "TVL Cup Southern Championships", "Northern Championships" e "TVL Cup Final". O nome fica, com a nota. Ela não vira parte da VFF Cup: o título dela não é o nacional. Acrescentar no fim da observação: " / em 2010 foi a fase dos clubes de fora de Port Vila para a final da Bred Cup (RSSSF: 'winners qualified for Bred Cup Final', linha VFF Cup), em 2011 copa à parte / TVL é a Telecom Vanuatu, patrocinadora: as fontes não dão nome sem patrocínio (a RSSSF usa 'TVL Cup')". Fonte: https://www.rsssf.org/tablesv/vanuatu2011.html

4. CORRIGE | van-cok-sam.csv | Vanuatu Club Championship | Conferência (início). A RSSSF diz que os clubes de Port Vila não jogaram o nacional de 2016, 2018 e 2019. Nesses três anos o campeão da NSL jogou contra o de Port Vila pelo título geral. A decisão de 17/02/2017 (Erakor 1-0 Nalkutan, "VFF TVL Cup") é a da temporada 2016: o Nalkutan foi o campeão da NSL de 2016.
   - inicio: 2017 → 2016.
   - Na observação, trocar "VFF TVL Cup na de 17/02/2017 (temporada 2016)" por "VFF TVL Cup na de 17/02/2017 (temporada 2016, a RSSSF a põe no ano de 2017; TVL é a Telecom Vanuatu, patrocinadora)".
   - Não é parte da VFF Champions League: o pacote van-1 dá o título ao campeão da NSL e põe a decisão como fase fora da tabela.
   Fonte: https://www.rsssf.org/tablesv/vanuatuchamp.html

5. CORRIGE | van-cok-sam.csv | Port Vila Football League | Efeito da decisão 1 (só a observação; o nome e o slug van-2 ficam). A observação diz que não havia campeonato nacional antes de 2009/10, mas a VFF Cup existiu de 2005 a 2010. Trocar "(não havia campeonato nacional, o campeão ia à copa da OFC)" por "(até 2004 não havia campeonato nacional de clubes, e de 2005 a 2010 a VFF fez o mata-mata nacional da linha VFF Cup, com os clubes de Port Vila)". Fonte: https://www.rsssf.org/tablesv/vanuatu05.html

6. MANTER | van-cok-sam.csv | Port Vila Football League | Frente (início 1975 ou 1994). O início fica 1975. A lista de campeões da RSSSF começa em 1975 e diz que o Inter foi penta "just before and after 1970". O 1994 da Wikipédia é a fundação da associação de hoje, não da liga. A observação já diz isso. Fonte: https://www.rsssf.org/tablesv/vanuatuchamp.html

7. MANTER e CORRIGE | van-cok-sam.csv | Port Vila Premier League | Conferência e frente (Premier League x First Division). As linhas ficam separadas, como a frente fez.
   - A RSSSF de 2024 mostra a reforma: da Premia Divisen de 2024 (12 clubes), os 6 primeiros foram à Super League. Os 7º a 11º foram à nova Premier League, com o campeão da Ligue 1 (United Malampa). O resto da Ligue 1 seguiu no degrau de baixo. Então a Premier League nasceu da metade de baixo da 1ª divisão. Ela não é a Ligue 1 renomeada.
   - A Wikipédia dá quatro níveis em Port Vila (Super League, Premier League, First Division e Second Division). Isso bate com as quatro linhas.
   - A lista "First Division/Premier League" da RSSSF (2006-2026, "second level, called Premier League since 2024/25") junta o 2º degrau de cada época. Isso vai na observação.
   - Na linha Port Vila First Division, acrescentar no fim da observação: " / a RSSSF continua a lista de campeões dela com a Premier League desde 2024/25 (2º degrau de Port Vila), mas pelos clubes a Premier League é nova (linha própria)".
   Fonte: https://www.rsssf.org/tablesv/vanuatu2024.html

8. CORRIGE | van-cok-sam.csv | Port Vila Independence Cup | Frente (copas de Port Vila).
   - Pela seção 3, item 4, de uma liga de cidade entra só a 1ª divisão. Pela regra da Oceania, entram as copas da federação. As copas da PVFA não são da VFF.
   - A exceção aceita é a época em que Port Vila era o topo de fato do país. Nessa época a RSSSF de 2000 chama a Independence Cup, a Mitsubishi Cup e a Championship Cup de "national cup tournaments". Por isso a Independence Cup fica só até 2009. Isso segue a regra das copas de condado (seção 3, item 3: só o período em que foi a principal, com o resto na observação).
   - Ficam fora: o Port Vila Shield (desde 2013, que a Wikipédia chama de "National Cup", mas é só da PVFA e nasceu quando Port Vila já não era o topo), a PVFA Cup, a Opening Cup, a President's Cup, a Champions Cup, a TVL Kap, a Mitsubishi Cup e a Championship Cup. As duas últimas não têm anos nem formato.
   - fim: ? → 2009. situacao: intermitente → extinto.
   - Na observação, trocar "edições na RSSSF de 2002 a 2021" por "edições na RSSSF de 2002 a 2021: a linha vai só até 2009, o último ano em que Port Vila foi o topo de fato do país, e desde 2009/10 ela segue como copa da PVFA, fora do corte (como o Port Vila Shield, que a Wikipédia chama de 'National Cup' desde 2013) / a RSSSF de 2000 cita também a Mitsubishi Cup e a Championship Cup como copas nacionais, sem anos nem formato: sem linha".
   Fonte: https://www.rsssf.org/tablesv/vanuatu00.html

9. MANTER (sem linha) | van-cok-sam.csv | LBF League (2002, não listada) | Frente. A RSSSF só tem "LBF League (1st edition)" em 2002, vencida pelo Tupuji Imere, com Shepherds United e Tafea. São clubes de Port Vila. A sigla não é explicada e não há organizador nem 2ª edição. Fica fora. Fonte: https://www.rsssf.org/tablesv/vanuatu02.html

10. MANTER (sem linha) | van-cok-sam.csv | Vanuatu Football Federation Championship (2000) e VB League Championship Cup (2004), não listados | Frente. A RSSSF de 2000 só diz "winners: Tafea FC". A de 2004 diz que o vencedor vai à copa da OFC, com "promotion matches" depois de 20/03. Nenhuma das duas dá participantes, formato ou organizador. Ficam sem linha, citadas na observação da VFF Cup (decisão 1). Fonte: https://www.rsssf.org/tablesv/vanuatu04.html

11. MANTER e CORRIGE | van-cok-sam.csv | Province of Origin Football Tournament | Conferência e frente (repetida da VFF National League?). Não é repetida, e as linhas ficam separadas.
    - A RSSSF de 2005 diz "first ever edition; participants are provincial selections". Eram só as seis províncias (Malampa, Penama, Tafea, Shefa, Torba e Sanma), sem Port Vila e Luganville.
    - A VFF National League de 2021 ("selections of regional FAs; second edition") teve as oito associações.
    - O nome, o tipo de seleção e os participantes são outros, e nenhuma fonte liga as duas.
    - fim: ? → 2005. situacao: intermitente → extinto.
    - Observação nova inteira: "Torneio entre seleções das seis províncias (Malampa, Penama, Tafea, Shefa, Torba e Sanma, sem Port Vila e Luganville), em semifinais e final / única edição conhecida 2005 (RSSSF: first ever edition, campeão Malampa) / não é a 1ª edição da VFF National League (linha própria), que é das oito associações da VFF".
    Fonte: https://www.rsssf.org/tablesv/vanuatu05.html

12. CORRIGE | van-cok-sam.csv | VFF National League | Efeito da decisão 11. Na observação, trocar "a 1ª não está na RSSSF (talvez o Province of Origin de 2005)" por "a 1ª edição não está na RSSSF (não é o Province of Origin de 2005, que era só das seis províncias: linha própria) / início desconhecido". Fonte: https://www.rsssf.org/tablesv/vanuatu2021.html

13. SAI | van-cok-sam.csv | Vanuatu National Games | Frente (jogos multiesportivos).
    - Critério: o torneio de futebol de jogos multiesportivos sai. Os jogos são um festival do governo ou de um comitê, não um campeonato da federação. É o mesmo caso dos Jogos Sul-Brasileiros, que o Brasil tirou.
    - Fica quando a federação o conta como o campeonato dela. É o caso do Te Runga de Kiribati (kir-1), o campeonato nacional jogado nos Jogos Nacionais.
    - Em Vanuatu, a VFF tem o campeonato de clubes (van-1) e o de seleções das associações (VFF National League). Os National Games são à parte.
    - O mesmo critério vale para a Tuvalu Games, que é da frente de Tuvalu.
    Fonte: https://www.rsssf.org/tablesv/vanuatu2016.html

14. SAI | van-cok-sam.csv | Inter District Games | Frente. Mesmo critério da decisão 13: são os jogos multiesportivos antes dos National Games, com quatro edições de 1984 a 1988 e só uma nota da RSSSF. Fonte: https://www.rsssf.org/tablesv/vanuatu2016.html

15. MANTER (sem linha) | van-cok-sam.csv | ligas de área abaixo das províncias (North e South Efate, North e South Epi, Emae, Saot Pentecost Futbol Lig), não listadas | Frente. A RSSSF só dá campeões soltos ("Area Leagues Champions 2002": South Efate, Ifira FC). Não há acesso conhecido para a liga da província nem anos seguidos. As observações da Shefa e da Penama já as citam. Os inícios das ligas provinciais ficam como a 1ª edição conhecida, e a Malampa fica sem ano. Fonte: https://www.rsssf.org/tablesv/vanuatu02.html

16. CORRIGE | subdivisoes.csv | códigos de VAN (conferência, "Todos os arquivos") | Registrar os oito códigos usados nesta frente. SEE, TAE, SAM, MAP, PAM e TOB são as províncias da ISO 3166-2:VU. PVL e LUG são associações da VFF, com código próprio. Linhas:
    `VAN;PVL;Port Vila (Port Vila Football Association), código próprio;associação`
    `VAN;LUG;Luganville (Luganville Football Association), código próprio;associação`
    `VAN;SEE;Shefa;província`
    `VAN;TAE;Tafea;província`
    `VAN;SAM;Sanma;província`
    `VAN;MAP;Malampa;província`
    `VAN;PAM;Penama;província`
    `VAN;TOB;Torba;província`
    Fonte: https://en.wikipedia.org/wiki/Port_Vila_Football_League

#### Ilhas Cook

17. CORRIGE | van-cok-sam.csv | Cook Islands Second Division | Conferência e frente. O tipo certo é reservas.
    - A RSSSF dá os campeões Titikaveka (1985, 1986, 1998/99), Air Raro (1997) e Takuvaine (2000, 2004, 2005 e 2006).
    - Pelo pacote cok-1, o Takuvaine estava na 1ª divisão em 2000, 2004, 2005 e 2006. Nesses anos o campeão era o time B dele.
    - Em 2000 o vice foi o "Sokattack Nikao B" (RSSSF, cook01).
    - Só em 1998/99 foi divisão de verdade: o Titikaveka não estava na Round Cup de cinco clubes.
    - A coleta já a chamou de "liga de reservas extinta" ao pular a cok-2 (23/12). A Round Cup é a liga nacional, então a de reservas dela é nacional e entra pela seção 3, item 5.
    - tipo: liga → reservas. divisao: 2 → vazio.
    - Na observação, trocar "2ª divisão de Rarotonga, quase sempre de times B dos clubes da Round Cup" por "Liga de reservas de Rarotonga, de times B dos clubes da Round Cup (o Takuvaine dos títulos de 2000 e 2004-2006 estava na Round Cup nesses anos, e em 2000 o vice foi o Sokattack Nikao B)".
    Fonte: https://www.rsssf.org/tablesc/cookchamp.html

18. MANTER | van-cok-sam.csv | CIFA Charity Shield | Frente (início). O início fica 2000. A RSSSF de 2000 tem o "Charity Shield [Aug 29]", Nikao 2-2 Avatiu (6-5 nos pênaltis), entre dois clubes da Round Cup. É um jogo com o mesmo nome e o mesmo papel. O "first ever edition" da RSSSF de 2015 fica na observação, que já o cita. Fonte: https://www.rsssf.org/tablesc/cook01.html

19. SAI | van-cok-sam.csv | Cook Islands Games | Mesmo critério das decisões 13 e 14 (jogos multiesportivos). A CIFA tem o próprio campeonato de seleções de distritos e ilhas, a linha Cook Islands National Football Championship, que fica. Fonte: https://www.rsssf.org/tablesc/cook2024.html

#### Samoa

20. CORRIGE | van-cok-sam.csv | Champ of Champs | Conferência e frente (parte de confiança média). Não vira parte.
    - De 1997 a 1999, "Championship of Champions" era o nome do playoff final da própria liga. Ele não era uma competição à parte. A RSSSF de 1999 traz "Championship of Champions [Playoff for Championship]", com os dois primeiros dos grupos Norte e Sul. A sam-1 já conta esses anos como as edições de 1997 a 1999 dela.
    - De 2000 a 2008 o nome passou a uma copa à parte, em grupos e mata-mata, com clubes de todos os níveis ("Premier League Cup Champ of Champs 2003", "Champ of Champs league 2008"). A RSSSF a lista entre as copas desde 2000.
    - A linha passa a ser a da copa.
    - inicio: 1997 → 2000.
    - Observação nova inteira: "SFSF Champ of Champs / Premier League Cup Champ of Champs em 2003: torneio da federação em grupos e mata-mata com clubes de todos os níveis, de 2000 a 2008 (a RSSSF o lista entre as copas desde 2000) / de 1997 a 1999 o nome (Championship of Champions) era o do playoff final que deu o título nacional: esses anos são da Samoa National League (RSSSF, Wikipédia e a sam-1), sem parte_de aqui / fora da coleta (fase 4)".
    Fonte: https://www.rsssf.org/tabless/samoa99.html

21. PARTE | van-cok-sam.csv | ANZ Cup → Samoa National League | Conferência e frente. É parte, de confiança boa. O pai é do mesmo país e tem o slug sam-1, cujo nome não muda.
    - Em 2003 a ANZ Cup foi o campeonato: dez clubes da Premier, um turno, "Bottom-3 ... relegated", Lepea campeão.
    - A RSSSF e a Wikipédia dão o título de 2003 ao Lepea. O pacote sam-1 já tem essa edição, com "a ANZ Cup, que a RSSSF e a Wikipédia contam como o título".
    - Em 2002 houve uma ANZ Cup ("Only for clubs from Premier League", sistema de liga, sem campeão conhecido) ao lado da ANZ Premier League, que deu o título ao Lepea. Era um torneio à parte e fica dito na frase.
    - Frase da relacao: "a edição de 2003 é o título samoano de 2003 (RSSSF, Wikipédia e a sam-1, que a conta como a edição de 2003); a de 2002 foi um torneio à parte dos clubes da Premier League, sem título".
    - Acrescentar no fim da observação: " / ANZ é o banco patrocinador (o mesmo da ANZ Premier League de 2002): as fontes não dão nome sem patrocínio".
    Fonte: https://www.rsssf.org/tabless/samoa03.html

22. CORRIGE | van-cok-sam.csv | Samoa National League | Efeito das decisões 20 e 21 (só a observação; o nome e o slug sam-1 ficam). Trocar "títulos de 1997-1999 pelo Champ of Champs e de 2003 pela ANZ Cup (linhas próprias)" por "títulos de 1997-1999 pelo playoff final entre campeões (Championship of Champions, nome que de 2000 a 2008 passou a uma copa à parte, linha Champ of Champs) e de 2003 pela ANZ Cup (parte desta linha)". Fonte: https://www.rsssf.org/tabless/samoachamp.html

23. NOVA | van-cok-sam.csv | Samoa Cup (seleções de zonas) | Frente. Entra pela seção 1 (campeonatos entre seleções regionais de um país, tipo selecoes).
    - A RSSSF de 2018 diz que a Football Federation Samoa estava "reintroducing the Samoa Cup" depois de "7 year absence".
    - Jogaram cinco seleções: quatro zonas de Upolu e Savai'i.
    - Linha:
    `SAM;nacional;;Samoa Cup (seleções de zonas);;selecoes;2011;2018;intermitente;Samoa Cup da Football Federation Samoa entre seleções de zonas: quatro de Upolu (Manu-ali'i do oeste, Manu-fili do norte, Manu-lua do leste e Manu-tagi do sul) e uma de Savai'i (Manu-mea) / edições conhecidas junho de 2011 e 2018 (a RSSSF diz que a FFS a reintroduziu em 2018 depois de 7 anos) / não é a copa de clubes de mesmo nome (linha Samoa Cup);https://www.rsssf.org/tabless/samoa2018.html`
    Fonte: https://www.rsssf.org/tabless/samoa2018.html

24. CORRIGE | van-cok-sam.csv | Samoa Cup | Efeito da decisão 23 (só a observação; o nome e o slug sam-copa ficam). Trocar "as Samoa Cup de junho de 2011 e de 2018 foram entre seleções de zonas e as de 2002 e 2004 convites com a Samoa Americana: fora" por "as Samoa Cup de junho de 2011 e de 2018 foram entre seleções de zonas (linha Samoa Cup (seleções de zonas)) e as de 2002 e 2004 convites com a Samoa Americana (fora)". Fonte: https://www.rsssf.org/tabless/samoacuphist.html

25. CORRIGE | van-cok-sam.csv | Upolu First Division | Frente (ativa?). Não há fonte de que ela siga.
    - A última tabela conhecida é a da temporada 2023. Ela está no arquivo samoa2024 da RSSSF, porque o arquivo não tem o ano da temporada. Nesse ano foram dois grupos, sem campeão (a sam-2 também acaba em 2023).
    - As páginas de 2024 (samoa2025) e de 2025 (samoa2025a) só têm a Upolu Premier League. Em 2024 três clubes têm a marca [P].
    - fim: atual → ?. situacao: ativo → intermitente.
    - Na observação, trocar "/ última tabela conhecida 2024" por "/ última tabela conhecida a da temporada 2023 (arquivo samoa2024 da RSSSF) / as páginas de 2024 e 2025 só têm a Upolu Premier League, com três clubes marcados [P] em 2024".
    Fonte: https://www.rsssf.org/tabless/samoa2025.html

26. MANTER | van-cok-sam.csv | Upolu Second Division | Frente. Fica extinta, com fim 2022. A fusão com a First Division em 2023 bate com a sam-2: a edição de 2023 tem dois grupos e nenhum campeão (D-31). Fonte: https://www.rsssf.org/tabless/samoa2023.html

27. MANTER (sem linha) | van-cok-sam.csv | liga de Savai'i (Savaii League / Savaii First Division), não listada | Frente. A RSSSF de 2018 traz só a tabela do topo (quatro clubes, jogos de 45 minutos). Não há vaga, acesso ou playoff com Upolu. Pela regra da Oceania, entra só a liga de ilha que alimenta o nacional. Fica fora, como já diz a observação da Samoa National League. Fonte: https://www.rsssf.org/tabless/samoa2018.html

28. MANTER (sem linha) | van-cok-sam.csv | Soccer Inter-Island Championship 2008 (Tafa'itaua John Hunt Memorial Cup), não listado | Frente. A RSSSF só tem três jogos num dia (09/08) por uma taça de memória. Não dá organizador nem critério de vaga. Teve uma edição só, e é torneio de convite ou avulso. Fica fora. Fonte: https://www.rsssf.org/tabless/samoa08.html

Resumo: 28 decisões, nenhuma ABERTA.

# Frente: Samoa Americana, Tonga, Tuvalu e Kiribati (asa-tga-tuv-kir.csv)

### Oceania: decisões das dúvidas da frente Samoa Americana, Tonga, Tuvalu e Kiribati (asa-tga-tuv-kir.csv) (25/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". O slug kir-1 fica no Te Runga, e o tga-copa fica na Tonga Cup. Nenhum dos dois muda de nome. As dúvidas da conferência sobre a Biscuit Cup (o nome e a junção com a Tonga Cup) são uma só, a decisão 5. A dúvida do Te Runga x Pro League é a mesma da conferência e da junção, a decisão 17. Conferi ofc.csv e conmebol-mundo.csv (linhas MUNDO) e van-cok-sam.csv: nenhuma linha ASA, TGA, TUV ou KIR se repete. Nenhuma decisão é NOVA.

#### Samoa Americana

1. CORRIGE | asa-tga-tuv-kir.csv | FFAS Senior League | Conferência. O nome de hoje é FFAS National League. A RSSSF usa esse nome em todas as temporadas de 2016 a 2025. A plataforma da federação também: "FFAS National League Senior Men 2025". A en.wikipedia ainda chama o artigo de FFAS Senior League.
   - Nome: "FFAS Senior League" → "FFAS National League".
   - Na observação, trocar "FFAS National League desde 2016" por "FFAS National League desde 2016 (RSSSF de 2016 a 2025 e a plataforma da federação, 'FFAS National League Senior Men 2025', a en.wikipedia ainda usa FFAS Senior League)".
   - O slug asa-1 vem da regra automática (liga nacional de divisão 1), não da mão. A troca de nome não o afeta. A linha não é pai de parte.

   Fonte: https://www.rsssf.org/tablesa/amsamoa2025.html

2. CORRIGE | asa-tga-tuv-kir.csv | FFAS Senior League Division 2 | Efeito da decisão 1. O nome fica, porque era o nome de 2012 a 2015. Na observação, trocar "2º nível da FFAS Senior League," por "2º nível da FFAS Senior League (linha FFAS National League),". Fonte: https://www.rsssf.org/tablesa/amsamoa2013.html

3. MANTER (sem linha) e CORRIGE | asa-tga-tuv-kir.csv | FFAS Senior League (FFAS National League depois da decisão 1) | Frente (o "Shield" de 1992 a 2001).
   - A RSSSF (amsamoa02) diz que o Shield é jogado "during the league season": o dono só o mantém se não perder, e numa derrota ele passa ao adversário. É troféu de desafio dentro dos jogos da liga.
   - A lista "Shield and Cup Winners" da RSSSF dá, de 1992 a 2001, só o nome do vencedor, sem jogos nem formato. Nenhuma fonte o dá como copa à parte nos anos 1990.

   Na observação, trocar "o 'Shield' (troféu de desafio dentro da liga) fica dentro dela" por "o 'Shield' (troféu de desafio jogado nos jogos da liga, vencedores de 1992 a 2019 na RSSSF) fica dentro dela: nenhuma fonte o dá como copa à parte nos anos 1990".

   Fonte: https://www.rsssf.org/tablesa/amsamoa02.html

#### Tonga

4. MANTER e CORRIGE | asa-tga-tuv-kir.csv | Tonga Cup | Frente (as várias copas numa linha só). Fica uma linha só, pela exceção aceita: a lista de copas da RSSSF e a en.wikipedia dão uma série só, e o pacote tga-copa já conta as copas como o mesmo campeonato.
   - A Challenge Cup de 2011 (torneio de preparação antes da liga) e a de 2020 (jogada em grupos no lugar da liga) ficam, porque a RSSSF as dá como a copa do ano.
   - Na observação, trocar "sem unificação oficial conhecida" por "sem unificação oficial conhecida, mas a RSSSF, a en.wikipedia e o pacote tga-copa as contam como uma série só / a Challenge Cup de 2011 foi torneio de preparação antes da liga e a de 2020 foi jogada em grupos no lugar da liga".
   - O nome não muda: o slug tga-copa, dado à mão, continua valendo.

   Fonte: https://www.rsssf.org/tablest/tongacuphist.html

5. MANTER (duas linhas) e CORRIGE | asa-tga-tuv-kir.csv | Friendly Islands Biscuit Cup | Conferência (o nome e a junção com a Tonga Cup) e frente (quem organizava).
   - Fica separada da Tonga Cup. A lista de copas da RSSSF começa em 1981 e não tem a Biscuit Cup. Não há unificação. O escopo da tga-copa, aprovado em 22/12/2026, a deixa para a fase 4 como competição à parte.
   - O nome fica. É o único nome conhecido: a RSSSF, que usa a "Tonga Chronicle" como fonte, não dá outro. É o mesmo caso da Texaco Cup (bloco 5 da Europa, decisão 10 da UEFA), que ficou com o nome do patrocinador e a observação.
   - Não é convite: em 1971 jogaram 17 times em grupos, e em 1972 jogaram 16, entre clubes e colégios de Tongatapu (Tonga College, Tupou College). As fontes não dizem quem organizava. A TFA existia e tinha diretoria em 1971 (RSSSF tonga72).
   - Na observação, trocar "nome da fábrica patrocinadora, organizador a confirmar na RSSSF / anterior à Tonga Chronicle Cup (linha Tonga Cup), sem unificação / a pesquisa da coleta propôs juntá-la à tga-copa" por "nome da fábrica patrocinadora, o único conhecido (RSSSF, pela 'Tonga Chronicle') / organizador não dito, aberta a clubes e colégios de Tongatapu (Tonga College e Tupou College em 1972) / anterior à Tonga Chronicle Cup (linha Tonga Cup), sem unificação: a lista de copas da RSSSF começa em 1981 / a coleta a deixou para a fase 4 como competição à parte (escopo da tga-copa, 22/12/2026)".

   Fonte: https://www.rsssf.org/tablest/tonga72.html

6. MANTER (sem linha) | asa-tga-tuv-kir.csv | West Star Cup (1971), Captain's Cup (1972), Patron's Cup (2003), BP Oil Challenge Cup (1998), o torneio de pré-temporada de 2000 e o King's Birthday Trophy (1978) | Frente. Continuam fora.
   - West Star era um navio: a RSSSF põe o "West Star" entre os "friendlies vs visiting ships". A copa teve uma edição só e parece troféu dado pelo navio.
   - A Captain's Cup era o troféu da Division B em 1970/71, que já está na linha Tonga Division I. Em 1972 foi uma copa de formato desconhecido, só naquele ano.
   - As outras são edição única, pré-temporada ou troféu de um dia, sem organizador federativo conhecido.

   Fonte: https://www.rsssf.org/tablest/tonga71.html

7. CORRIGE | asa-tga-tuv-kir.csv | BP Inter-District Championship | Conferência (nome com patrocinador).
   - Nome: "BP Inter-District Championship" → "Inter-District Championship". A RSSSF dá "British Petroleum Cup (Inter-district championship)" em 1984 e "BP Inter-district Championship" em 1998.
   - Na observação, trocar "British Petroleum Cup / BP Inter-Districts Cup /" por "British Petroleum Cup / BP Inter-Districts Cup / BP Inter-district Championship (nomes do patrocinador, a British Petroleum, a RSSSF o chama de 'Inter-district championship') /". Tirar o trecho " / nome do patrocinador".
   - Na linha Independence Trophy (mesmo arquivo), trocar "BP Inter-District Championship (linha própria)" por "Inter-District Championship (linha própria)".
   - A linha não é pai de parte e não tem slug.

   Fonte: https://www.rsssf.org/tablest/tonga84.html

8. MANTER (separadas) | asa-tga-tuv-kir.csv | Independence Trophy e Inter-District Championship (nome novo da decisão 7) | Frente (podem ser o mesmo campeonato). Nenhuma fonte as liga.
   - A RSSSF dá o Independence Trophy como "Inter-District competition" só em 1971 e 1972. O troféu BP aparece em 1984, 12 anos depois, com outro nome e outros distritos.
   - Pelo critério, antecessora sem unificação oficial fica separada. As duas observações já citam a outra.

   Fonte: https://www.rsssf.org/tablest/tonga71.html

9. MANTER (sem linha) | asa-tga-tuv-kir.csv | Sub-Districts Tournament (1984-1985) | Frente. Fica fora. Era entre os sub-distritos de Tongatapu (Town Western, Town Eastern, Central), abaixo do campeonato entre distritos. Não é campeonato de uma subdivisão do país, nem dá vaga num título nacional. Fonte: https://www.rsssf.org/tablest/tonga85.html

10. MANTER (sem linha) | asa-tga-tuv-kir.csv | liga de clubes de Vava'u (1990) e ligas de Ha'apai e 'Eua | Frente. Ficam fora.
    - A RSSSF dá em 1990 só resultados soltos do "Vava'u inter-club championship", sem campeão e sem vaga no campeonato de Tongatapu, que é o nacional.
    - Pela regra da Oceania, entra a liga de ilha que alimenta o nacional. Aqui não há sinal disso. Para Ha'apai e 'Eua, nenhuma fonte.

    Fonte: https://www.rsssf.org/tablest/tonga90.html

11. MANTER | asa-tga-tuv-kir.csv | Tonga Division III e Tonga Division I | Frente (a Division III em 2026 e o 2º nível em 2006). Nenhuma fonte nova.
    - Não há página da RSSSF de 2024 a 2026 (tonga2025 e tonga2026 dão 404). O site tongafootball.to está fora do ar. A Division III fica com fim "?" e situação "intermitente", como está.
    - A RSSSF tonga06 lista "Premiers Division", "First Division" e "Second Division", com o Lotoha'apai campeão das duas primeiras. Não dá para dizer qual era o 2º nível. A observação da Division I já anota isso.

    Fonte: https://www.rsssf.org/tablest/tonga06.html

#### Tuvalu

12. MANTER e CORRIGE | asa-tga-tuv-kir.csv | NBT Cup | Conferência e frente. O nome fica: não há nome neutro em nenhuma fonte. A RSSSF diz "NBT Cup (sponsored by National Bank of Tuvalu)". A en.wikipedia (Tuvalu A-Division e Football in Tuvalu) só a chama de NBT Cup. Mesmo caso da Texaco Cup (bloco 5).
    - Fica no inventário. A en.wikipedia a põe entre "the major titles in Tuvalu", com os clubes das ilhas, na temporada de Funafuti, ao lado dos Tuvalu Games, cujo futebol é da federação (decisão 13).
    - Na observação, trocar "/ nome sem patrocinador a confirmar no site da federação" por "/ nome do patrocinador, o único conhecido (RSSSF, en.wikipedia) / aberta também a times femininos, em chave à parte".

    Fonte: https://www.rsssf.org/tablest/tuvalucuphist.html

13. MANTER e CORRIGE | asa-tga-tuv-kir.csv | Tuvalu Games | Conferência e frente. Fica. A en.wikipedia (Tuvalu Games) diz que o futebol dos Jogos é "a competition organized by the Tuvalu National Football Association". Não é convite: jogam os clubes das ilhas, os mesmos da A-Division.
    - Na observação, trocar "/ organizador (governo ou comitê olímpico) e reconhecimento da TNFA a confirmar" por "/ o torneio de futebol é organizado pela TNFA (en.wikipedia, Tuvalu Games), que também o chama de Tuvalu Cup / os Jogos são multiesportivos, entre as ilhas".

    Fonte: https://en.wikipedia.org/wiki/Tuvalu_Games

14. MANTER | asa-tga-tuv-kir.csv | Christmas Cup e Knock-Out Cup | Frente (quem organiza). Ficam.
    - A Christmas Cup está entre os "major titles in Tuvalu" da en.wikipedia, com os mesmos clubes e na mesma temporada de Funafuti.
    - O Knock-Out Cup era a copa de clubes de 1980 a 2001, a única nos anos 1980, e está na lista da RSSSF.
    - As fontes não dão organizador para cada copa. A RSSSF cita a TIFA como fonte das listas, e a federação organiza o futebol dos Jogos (decisão 13).

    Fonte: https://en.wikipedia.org/wiki/Tuvalu_A-Division

15. MANTER (sem linha) | asa-tga-tuv-kir.csv | Rothmans Knock-Out Cup, Benson and Hedges Cup (1997), MEYS Cup (2021), Queen's Birthday (2021), Taganoa Cup e Tutokotasi Cup | Frente. A Rothmans fica na observação do Knock-Out Cup, como está. As outras ficam fora.
    - A Benson and Hedges teve uma edição só, em 1997, quando a RSSSF diz que não houve futebol em Funafuti.
    - A MEYS Cup é do ministério (en.wikipedia: "the ministry of education, youth and sports have also organised tournaments").
    - A Taganoa Cup é troféu de desafio dentro da liga (RSSSF).
    - A Tutokotasi Cup foi jogada na Nova Zelândia (Riversdale).

    Fonte: https://www.rsssf.org/tablest/tuvalucuphist.html

16. MANTER | asa-tga-tuv-kir.csv | Tuvalu B-Division | Frente. Fica com tipo reservas e divisão vazia. É liga nacional de segundos times, sem acesso. Pela regra 5 da seção 3, reservas em nível nacional entram. A C-Division, de terceiros times e veteranos, continua sem linha: só há tabela de 2005, e desde 2022 ela é uma chave da NBT Cup (en.wikipedia). Fonte: https://www.rsssf.org/tablest/tuvaluchamp.html

#### Kiribati

17. MANTER (duas linhas) e CORRIGE | asa-tga-tuv-kir.csv | Te Runga e KIFF Pro League | Conferência e junção. A Pro League é linha à parte, sem slug. O Te Runga fica com o slug kir-1, e o nome não muda.
    - A Pro League é a liga de clubes da KIFF, criada em janeiro de 2026 (en.wikipedia), com League 1 e League 2. A página da KIFF a chama de "the top level of men's club football in Kiribati" e não fala do Te Runga.
    - O Te Runga é o torneio das seleções das ilhas e dos conselhos, jogado nos Jogos Nacionais (en.wikipedia, Kiribati National Championship). Formato e times são outros, e não há unificação oficial. Pelo critério, sucessora sem unificação fica separada.
    - Nota para a coleta, sem ação no inventário: a regra automática daria kir-1 à Pro League (liga nacional de divisão 1), mas o slug dado à mão no Te Runga tem prioridade. Quando a Pro League tiver campeão e pacote, ela precisa de outro slug.
    - Na observação da KIFF Pro League, trocar "/ ainda sem campeão (conferido em 23/12/2026) / a coleta ainda decide se é era nova da kir-1 ou competição à parte" por "/ a KIFF a chama de 'the top level of men's club football in Kiribati' / ainda sem campeão (conferido em 25/12/2026: só a 1ª fase na página da KIFF) / competição à parte do Te Runga (linha própria), o campeonato das seleções de ilha nos Jogos Nacionais: formato e times diferentes, sem unificação oficial / antes dela, a RSSSF (kiri2019) tem só os jogos de uma 'Kiribati League Season 2019' de clubes de Tarawa, sem campeão nem organizador, sem linha".
    - Na observação do Te Runga, acrescentar no fim: " / desde 2026 há também a KIFF Pro League (linha própria), a liga nacional de clubes da KIFF, sem unificação com o Te Runga".

    Fonte: https://www.kiri.football/competitions/kiff-pro-league

18. MANTER | asa-tga-tuv-kir.csv | Te Runga | Frente (tipo e divisão). Fica com tipo selecoes e divisão vazia. Os times são as seleções das ilhas e dos conselhos de Tarawa. A seção 1 do guia manda os campeonatos entre seleções de subdivisões do país para o tipo selecoes. Que o pacote kir-1 diga "liga" de nível 1 é coisa da coleta e não muda o inventário. Os clubes de 2025 já estão na observação. Fonte: https://www.rsssf.org/tablesk/kirichamp.html

19. MANTER (sem linha) | asa-tga-tuv-kir.csv | Tarawa Champions League, National Day Tournament 2025, Tekinati Cup 2024, Tarawa Cup 2004, BKL Cup 2006, KIFF Business Runga 2026 e Kiribati League Season 2019 | Frente. Continuam fora.
    - São competições de clubes de Tarawa (ou de empresas) que não dão vaga no Te Runga. Nenhuma foi o campeonato de fato do país, que era o Te Runga (regra 4 da seção 3).
    - A "Kiribati League Season 2019" (RSSSF kiri2019) só tem calendário de clubes de Tarawa, com árbitros das associações locais (STFA, BIFA), sem campeão nem organizador. Ela vai para a observação da Pro League (decisão 17).

    Fonte: https://www.rsssf.org/tablesk/kiri2019.html

20. MANTER (sem linha) | asa-tga-tuv-kir.csv | Second Kiribati League | Frente. Fica sem linha. A en.wikipedia só diz que "the league is divided into the Kiribati National Championship and the Second Kiribati League", sem fonte, ano nem clubes. O único 2º nível com fonte é a League 2 da Pro League, que já tem linha (KIFF Pro League League 2). Fonte: https://en.wikipedia.org/wiki/Kiribati_National_Championship

ABERTA: nenhuma.

(Arquivo gravado em C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\ofc-rev\asatga\decisoes.md)
