# Inventário: decisões das dúvidas da CONCACAF, bloco 1 (25/12/2026)

Revisão das 123 dúvidas do bloco 1 da etapa 4 (CONCACAF), feita por um workflow: em cada frente, um revisor decidiu as
dúvidas com fonte e um aplicador pôs as decisões no bruto da frente. O resumo está em `duvidas.md`, "Revisão das dúvidas
do bloco 1 da CONCACAF".

# Frente: CONCACAF (concacaf.csv)

#### CONCACAF, bloco 1: decisões das dúvidas da frente CONCACAF (continentais e internacionais) (concacaf.csv) (25/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf1-rev\concacaf\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção", porque nenhuma é de concacaf.csv. As dúvidas da conferência sobre a North American Club Championship, a ABC Cup, a Kopa ABC e os torneios centro-americanos de convite são as mesmas das notas da frente. Por isso aparecem uma vez só. Conferi conmebol-mundo.csv e ofc.csv (linhas MUNDO). Nenhuma linha de concacaf.csv se repete lá. A Coupe D.O.M. fica separada da Coupe des clubs champions de l'Outre-Mer (MUNDO), como pedia o recado da Oceania. Nenhuma linha de concacaf.csv tem slug nem é pai de parte. Não há pacote continental da CONCACAF em data/coleta.

Critério usado, o mesmo da Europa e da Oceania:
- fica a competição com vagas por título ou por posição na liga, mesmo sem organizador conhecido. Precedentes: a Champions Cup irlandesa, a Copa Ibérica e a Royal League, em uefa.csv;
- sai a que tem clubes escolhidos, mesmo com organizador oficial. Precedente: a OFC President's Cup.

##### Torneios antigos da América Central

1. MANTER e CORRIGE | concacaf.csv | Campeonato Centroamericano de Clubes | Conferência e frente (organizador e convite). Fica.
   - A en.wikipedia diz que foi "organized by CCCF and NAFC, the two predecessor confederations of CONCACAF".
   - Jogaram os campeões nacionais. Quando a CONCACAF diz que ele "convidava campeões nacionais", é convite por título, sem promotor.
   Na observação, trocar "/ a CONCACAF cita a competição de 1959-1961 que convidava campeões nacionais, mas não a conta / organizador não citado nas fontes (CCCF? a confirmar)" por "/ organizado pela CCCF e pela NAFC em 1959 e pela CCCF em 1961, as duas confederações que se fundiram na CONCACAF em 1961 (en.wikipedia) / a CONCACAF diz que ele 'convidava campeões nacionais' e não o conta / fica no corte: as vagas eram dos campeões nacionais, sem promotor".
   Fonte: https://en.wikipedia.org/wiki/Campeonato_Centroamericano

2. MANTER (sem linha nova) | concacaf.csv | "Copa de Campeones de Centroamérica" (não listada) | Frente. Ela não aparece como competição à parte nas fontes. O nome cobre o Campeonato Centroamericano de 1959-1961 ou a Copa Fraternidad, que já têm linha. A RSSSF lista só quatro torneios centro-americanos independentes: Fraternidad, Grandes, UNCAF e Copa Centroamericana.
   Fonte: https://rsssf.org/tablesu/uncaf-club.html

3. MANTER e CORRIGE | concacaf.csv | Copa Fraternidad | Conferência e frente (amistosa ou não). Fica.
   - Não é convite. A página da edição de 1971 dá o "qualifying method" de cada clube pela liga nacional (campeões de 1970 e de 1970-71).
   - A en.wikipedia (UNCAF Interclub Cup) a chama de "friendly", mas não diz por quê. A RSSSF tem página própria, com as 13 edições.
   - O fim fica em 1984 (edição não terminada), como o fim de 1998 da Recopa da CONCACAF.
   Na observação, trocar "/ organizador não citado (a confirmar)" por "/ organizador não citado nas fontes / vagas pela posição nas ligas nacionais (en.wikipedia, edição de 1971), sem convite: fica no corte".
   Fonte: https://en.wikipedia.org/wiki/1971_Copa_Fraternidad

4. SAI | concacaf.csv | Torneo Grandes de Centroamérica | Conferência e frente (convite). Sai.
   - A es.wikipedia diz que "sería por invitación y entrarían únicamente los clubes más ganadores y arraigados de Centroamérica".
   - A UNCAF só deu o aval, "sin la organización de ella".
   - É o caso da OFC President's Cup: clubes escolhidos, sem classificação.
   Fonte: https://es.wikipedia.org/wiki/Copa_Interclubes_de_la_UNCAF

5. CORRIGE | concacaf.csv | Copa Interclubes UNCAF | Vem da decisão 4. Na observação, trocar "a es.wikipedia junta numa tabela histórica a Copa Fraternidad (1971-1984) e o Torneo Grandes de Centroamérica (1996-1998), mas o palmarés conta só 1999-2007 e a RSSSF trata os torneios como independentes (linhas próprias)" por "a es.wikipedia junta numa tabela histórica a Copa Fraternidad (1971-1984, linha própria) e o Torneo Grandes de Centroamérica (1996-1998, fora do inventário: clubes convidados), mas o palmarés conta só 1999-2007 e a RSSSF trata os torneios como independentes".
   Fonte: https://rsssf.org/tablesu/uncaf-club.html

6. MANTER e CORRIGE | concacaf.csv | CONCACAF Giants Cup | Não era dúvida: entra para ficar coerente com a decisão 4. Fica.
   - A en.wikipedia diz que era "organized by CONCACAF" para "the 12 teams with the highest attendance in their respective national leagues".
   - É um critério fixo da confederação, não a escolha de um promotor. Foi o caso da FAW Premier Cup, no bloco 5 da Europa.
   - O campeão e o vice ganhavam vaga na CONCACAF Clubs Cup.
   Na observação, trocar "edição única em 2001 entre os clubes de maior torcida e tradição da região, escolhidos pela CONCACAF" por "edição única em 2001 entre os 12 clubes de maior público nas ligas nacionais (critério fixo da CONCACAF, sem convite de promotor) / o campeão e o vice ganhavam vaga na CONCACAF Clubs Cup".
   Fonte: https://en.wikipedia.org/wiki/CONCACAF_Giants_Cup

##### Caribe

7. MANTER | concacaf.csv | CFU Club Championship | Frente (unificação com a Caribbean Cup). As duas linhas ficam, sem parte.
   - A en.wikipedia diz que a Caribbean Cup "is the successor of the Caribbean Club Championship".
   - Mas as tabelas de títulos e a caixa "most championships" só contam desde 2023.
   - A lista de campeões do Caribe põe as duas em seções separadas.
   - É sucessora sem unificação, como a Copa da UEFA depois da Copa das Feiras.
   Fonte: https://en.wikipedia.org/wiki/CONCACAF_Caribbean_Cup

8. MANTER e CORRIGE | concacaf.csv | ABC Cup | Conferência e frente (promotor ou não). Fica.
   - Não é convite: a RSSSF diz que jogavam "the local champions and runners-up as well as the champions of Bonaire and Curaçao".
   - O organizador não aparece. A Champions Cup irlandesa (uefa.csv) também não tinha organizador conhecido e ficou.
   Na observação, trocar "/ organizador não citado (a confirmar)" por "/ organizador não citado na RSSSF / vagas por título (campeão e vice de Aruba, campeões de Bonaire e de Curaçao), sem convite: fica no corte".
   Fonte: https://www.rsssf.org/tablesa/abcaruba.html

9. CORRIGE | concacaf.csv | Kopa ABC | Conferência e frente (o fim em 2024, o organizador e o outro nome). Fica, porque as vagas eram por título ("champions host runners-up of another island"). Mas:
   - a série da RSSSF tem só 2018 e 2019;
   - a ABC Cup de 2024 em Bonaire teve quatro clubes (os dois de Bonaire e os campeões de Aruba e de Curaçao), como o torneio de Rincon de 2015 e 2017, e nenhuma fonte a liga à série de 2018;
   - "ABC Cup" sai dos outros nomes, para não confundir com a linha de 1992-1993.
   As mudanças:
   - fim: de "2024" para "2019";
   - situacao: de "intermitente" para "extinto";
   - observação nova (texto inteiro): "Kopa ABC (ABC Islands) na RSSSF / campeões e vices de Aruba, Bonaire e Curaçao, em jogos nas três ilhas (vagas por título, sem convite) / tentativa de reviver a Kopa Antiano (campeonato das Antilhas Holandesas até 2010, frente ANT) / duas edições, 2018 e 2019 / organizador não citado na RSSSF / sem ligação com a ABC Cup de Aruba de 1992-1993 (linha própria), segundo a RSSSF / o torneio de Rincon (Bonaire) de 2015 e 2017 e a ABC Cup de 2024 em Bonaire não são desta série".
   Fonte: https://rsssf.org/tablesa/abc2018.html

10. ABERTA | concacaf.csv | Kopa ABC (Rincon) de 2015 e 2017 e ABC Cup de 2024 em Bonaire (não listadas) | Vem da decisão 9.
   - A frente as tirou por ter "clube convidado de Curaçao".
   - A RSSSF diz que jogavam "the champions and runners-up of all three islands". Mas lista só quatro clubes por edição, o que não bate com os seis do texto.
   - A notícia do governo de Aruba de 2024 dá os quatro clubes pelo título (Real Rincon e Vespo, de Bonaire; Young Colombia, de Curaçao; Britannia, de Aruba). Não diz o organizador.
   Falta saber quem organizou e se os clubes vinham por título. O que fazer em cada hipótese:
   - (a) se foi torneio de um clube de Bonaire (o Real Rincon), com clubes chamados por ele, fica fora (promotor);
   - (b) se as vagas eram por título e uma federação organizou, NOVA `CONCACAF;internacional;;Kopa ABC (Rincon);;copa;2015;2024;intermitente;torneio de clubes de Aruba, Bonaire e Curaçao em Rincon (Bonaire) / edições em 2015, 2017 e 2024 (ABC Cup de 2024, com os dois de Bonaire e os campeões de Aruba e de Curaçao) / sem ligação com a Kopa ABC de 2018-2019 nem com a ABC Cup de 1992-1993 (linhas próprias);https://rsssf.org/tablesa/abc2015.html`.
   Recomendo (a) até aparecer o organizador.
   Fontes: https://rsssf.org/tablesa/abc2015.html, https://www.gobierno.aw/en/sv-britannia-champion-of-the-abc-cup-bonaire

##### América do Norte

11. MANTER e CORRIGE | concacaf.csv | North American Club Championship | Conferência e frente (promotor e patrocinador). Fica.
   - Os dois clubes vinham por título. O Vancouver 86ers "qualified by winning the 1989 Canadian Soccer League Championship", e o Maryland Bays ganhou a APSL de 1990.
   - É o caso da Champions Cup irlandesa, que ficou: edição única, campeão contra campeão, sem organizador conhecido.
   - O nome já está sem o patrocinador (a Pepsi Cup está na observação).
   Na observação, trocar "jogo único entre o campeão da Canadian Soccer League e o da American Professional Soccer League (Vancouver 86ers x Maryland Bays, 1990) / organizador não citado /" por "jogo único entre o campeão da Canadian Soccer League de 1989 e o da American Professional Soccer League de 1990 (Vancouver 86ers x Maryland Bays) / organizador não citado nas fontes / fica no corte: vagas por título, sem convite /".
   Fonte: https://en.wikipedia.org/wiki/1990_North_American_Club_Championship

12. MANTER e CORRIGE | concacaf.csv | Campeones Cup | Frente (sem chancela da CONCACAF). Fica, com pais CONCACAF e escopo internacional (EUA e Canadá contra o México).
   - É uma parceria das duas ligas, com vagas por título: o campeão da MLS Cup e o vencedor do Campeón de Campeones.
   - A Copa Ibérica e a Royal League também ficaram sem ser da confederação. A chancela da CONCACAF não é exigida.
   - Houve edições também em 2025 e 2026.
   Na observação, trocar "/ sem chancela da CONCACAF citada nas fontes" por "/ sem chancela da CONCACAF citada nas fontes / fica no corte: organizada pelas duas ligas, com vagas por título (como a Copa Ibérica, em uefa.csv)".
   Fonte: https://en.wikipedia.org/wiki/Campeones_Cup

##### Formato

13. MANTER | concacaf.csv | escopo das continentais e das sub-regionais | Frente. O critério bate com o da UEFA, o da OFC e a tabela 5.2 ("internacional": vários países, menos que um continente inteiro).
   - Ficam "continental" a Champions Cup, a Recopa, a Giants Cup e a CONCACAF League. A CONCACAF League cobria as três zonas, com clubes do Canadá, da América Central e do Caribe.
   - Ficam "internacional" as sub-regionais, mesmo as da CONCACAF (Copa Centroamericana, Caribbean Cup, Caribbean Club Shield), e as das ligas (Leagues Cup, Campeones Cup, SuperLiga).
   - Na OFC, a Coupe T.O.M. é internacional, com pais OFC. Na UEFA, a Intertoto é continental, e as copas de região são internacionais.
   Fonte: https://en.wikipedia.org/wiki/CONCACAF_League

Resumo da frente: 13 decisões.
- 1 SAI: o Torneo Grandes de Centroamérica, que era de convite.
- 8 correções de observação ou de anos.
- 1 ABERTA: os torneios de Rincon e o de 2024 em Bonaire, sem organizador conhecido.

# Frente: México (mex.csv)

#### CONCACAF bloco 1: decisões das dúvidas da frente México (mex.csv) (25/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção": a Primera Fuerza e a Liga Nacional (1920-1922) seguem como partes da Liga MX, e os turnos da Liga de Expansión MX seguem com o pai em PAI_DO_TURNO. A dúvida da conferência sobre a Premier A e a Premier B é a mesma das notas da frente, por isso aparece uma vez só (itens 3 a 5). Nenhuma decisão muda o nome da Liga MX (slug mex-1) nem o de um pai de parte. Conferi concacaf.csv, ven-complemento.csv e as linhas MUNDO de conmebol-mundo.csv: nenhuma linha de mex.csv se repete lá.

##### Era amadora

1. MANTER | mex.csv | Primera Fuerza | Frente (escopo). Fica com escopo nacional, sem uf.
   - O projeto (mex-1) e a RSSSF a contam como o campeonato mexicano.
   - É o mesmo tratamento da liga de Buenos Aires (Primera División e FAF, nacional) e da Liga Uruguaya de Montevidéu (nacional) no inventário.
   - É parte da Liga MX, e a parte precisa ser do mesmo país. Com escopo nacional, isso não muda.
   - A Copa Tower e a Copa Eliminatoria seguem com escopo nacional pelo mesmo motivo (MANTER as duas).
   Fonte: https://www.rsssf.org/tablesm/mexchamp.html

2. NOVA | mex.csv | Primera Ordinaria | Frente (categorias de baixo da era amadora). A Primera Ordinaria entra.
   - A en.wikipedia diz que, depois de 1930-31, a liga virou Liga Mayor, com o Campeonato Preferente e "the Primera Ordinaria, that served as a promotion division", com até 16 clubes.
   - É o 2º nível de fato do campeonato que o projeto conta como nacional, como a División Intermedia argentina (1911-1932, divisao 2).
   - A Segunda Fuerza e as categorias de antes de 1931 ficam de fora: nenhuma fonte diz que davam acesso.
   `MEX;nacional;;Primera Ordinaria;2;liga;1931;1942;extinto;Campeonato de Primera Ordinaria de la Liga Mayor / divisão de acesso da Liga Mayor do Distrito Federal, abaixo do Campeonato Preferente (Primera Fuerza, linha própria), de 1931-32 a 1942-43 / clubes da Cidade do México e arredores, até 16 / entra como o 2º nível de fato da era amadora, como a División Intermedia argentina / depois da Liga Mayor profissional de 1943 o amador da capital fica fora do corte / fim a confirmar na RSSSF / a Segunda Fuerza fica de fora, sem fonte de acesso;https://en.wikipedia.org/wiki/Primera_Fuerza`

##### Liga Premier (3º nível)

3. MANTER e CORRIGE | mex.csv | Liga Premier | Conferência e frente (qual linha continua a Serie A).
   - A linha 24 segue a linhagem do título da Liga Premier. O campeão da subdivisão de cima (Serie A até 2026, Primera Premier desde 2026) é o campeão da liga.
   - A Premier A e a Premier B dão "campeões secundários" (en.wikipedia). Ficam em linhas próprias, sem parte_de, porque o título delas não conta como o da Liga Premier.
   Na observação, trocar "Apertura e Clausura com Campeón de Campeones / as subdivisões Premier A e Premier B têm linha própria" por "o título é o da subdivisão de cima (Serie A até 2026, Primera Premier desde 2026), com acesso à Liga de Expansión só para ela / torneios curtos Invierno e Verano (1997-2002) e Apertura e Clausura (2002-2025) em linhas próprias, com torneio único em 2018-19, 2020-21, 2023-24 e desde 2025-26 / as subdivisões Premier A e Premier B têm linha própria (campeões secundários)".
   Fonte: https://en.wikipedia.org/wiki/Liga_Premier_de_México

4. MANTER e CORRIGE | mex.csv | Premier A | Conferência e frente (divisao). Fica divisao 3.
   - A FMF e a Wikipédia põem a Liga Premier inteira no 3º nível e a Liga TDP no 4º. São 48 clubes: 18 na Primera Premier, 20 na Premier A e 10 na Premier B.
   - Numerar as subdivisões como 4 e 5 bateria com a Liga TDP.
   Na observação, trocar "nível a confirmar (a FMF põe a Liga Premier inteira no 3º nível)" por "3º nível: a FMF e a Wikipédia põem a Liga Premier inteira, com as três subdivisões, no 3º nível / na prática abaixo da Primera Premier (um clube sobe por ano) e sem acesso à Liga de Expansión / recebe os campeões regionais da Liga TDP que cumprem os requisitos".
   Fonte: https://es.wikipedia.org/wiki/Liga_Premier_de_México

5. MANTER e CORRIGE | mex.csv | Premier B | Conferência e frente (divisao). Fica divisao 3.
   - A es.wikipedia chama a Serie B de "torneo de tercer nivel" e a põe na Segunda División, junto com a Primera Premier e a Premier A.
   - Nenhuma fonte a põe no 4º nível.
   - Ela rebaixa para a Liga TDP, então fica acima dela.
   Na observação, trocar "nível a confirmar (a FMF põe a Liga Premier inteira no 3º nível)" por "3º nível: a FMF e a Wikipédia põem a Liga Premier inteira no 3º nível / na prática abaixo da Premier A, e rebaixa para a Liga TDP / recebe os campeões regionais da Liga TDP sem os requisitos e os vices regionais / desde 2026-27 também com os times reservas de clubes da Primera Premier e da Premier A".
   Fonte: https://es.wikipedia.org/wiki/Serie_B_de_México

6. NOVA | mex.csv | Torneo de Invierno (Liga Premier) | Frente (turnos da Liga Premier). Entram os 4 turnos da subdivisão de cima, como os do Ascenso MX.
   - Cada torneio curto teve campeão próprio, e o Campeón de Campeones da Liga Premier era jogado entre eles.
   - Os turnos da Premier B (Serie B) não ganham linha, porque o título é secundário.
   - Pai: a Liga Premier, a primeira liga da divisao 3 em mex.csv. Se a ordem mudar, pôr em PAI_DO_TURNO.
   `MEX;nacional;;Torneo de Invierno (Liga Premier);3;turno;1997;2001;extinto;torneio do 2º semestre da Segunda División de México / parte da Liga Premier: cada Invierno é um título da Segunda / virou o Apertura em 2002;https://es.wikipedia.org/wiki/Liga_Premier_de_México`

7. NOVA | mex.csv | Torneo de Verano (Liga Premier) | Mesmo motivo do item 6.
   `MEX;nacional;;Torneo de Verano (Liga Premier);3;turno;1998;2002;extinto;torneio do 1º semestre da Segunda División de México / parte da Liga Premier: cada Verano é um título da Segunda / virou o Clausura em 2003;https://es.wikipedia.org/wiki/Liga_Premier_de_México`

8. NOVA | mex.csv | Torneo Apertura (Liga Premier) | Mesmo motivo do item 6.
   `MEX;nacional;;Torneo Apertura (Liga Premier);3;turno;2002;2024;extinto;torneio do 2º semestre da Segunda División, da Liga Premier de Ascenso e da Serie A da Liga Premier / parte da Liga Premier: cada Apertura é um título da liga / sem torneios curtos em 2018-19, 2020-21 e 2023-24 / torneio único desde 2025-26;https://es.wikipedia.org/wiki/Liga_Premier_de_México`

9. NOVA | mex.csv | Torneo Clausura (Liga Premier) | Mesmo motivo do item 6.
   `MEX;nacional;;Torneo Clausura (Liga Premier);3;turno;2003;2025;extinto;torneio do 1º semestre da Segunda División, da Liga Premier de Ascenso e da Serie A da Liga Premier / parte da Liga Premier: cada Clausura é um título da liga / sem torneios curtos em 2018-19, 2020-21 e 2023-24 / torneio único desde 2025-26;https://es.wikipedia.org/wiki/Liga_Premier_de_México`

10. MANTER e CORRIGE | mex.csv | Campeón de Campeones de la Liga Premier | Frente (continua depois de 2026?). Fica extinto, com fim 2025.
    - A en.wikipedia diz que ele "was held between 1953 and 2025".
    - A liga joga torneio único desde 2025-26, então não há mais os dois campeões para o jogo.
    Na observação, trocar "a Wikipédia dá 1953-2025: continuidade depois da reforma de 2026 a confirmar" por "a Wikipédia dá 1953-2025 / acabou com a volta ao torneio único em 2025-26".
    Fonte: https://en.wikipedia.org/wiki/Liga_Premier_de_México

11. CORRIGE | mex.csv | Copa de la Segunda División | Frente (última edição). Na observação, trocar "intermitente, última edição em 2015 a confirmar" por "intermitente, última edição em 2015 (a Wikipédia dá 1950-2015) / hoje os clubes da Liga Premier jogam a Copa Conecta e a Copa Promesas MX (linhas próprias)".
    Fonte: https://en.wikipedia.org/wiki/Liga_Premier_de_México

12. NOVA | mex.csv | Copa Promesas MX | Achada na pesquisa dos itens 3 a 11.
    - É copa da FMF, apresentada em 2024 pela Liga MX, pela Liga Premier e pela Liga TDP.
    - Os clubes da Liga Premier e da Liga TDP entram com o time principal; os da Liga MX, com o sub-21.
    - É copa oficial de adultos, com vaga pela liga, como a Copa Conecta.
    `MEX;nacional;;Copa Promesas MX;;copa;2024;atual;ativo;Copa Promesas LMX-LP-TDP / da FMF, com a Liga MX, a Liga Premier e a Liga TDP / os clubes da Liga Premier e da Liga TDP com o time principal e os da Liga MX com o sub-21 / 64 times em 2026-27 (18 sub-21 da Liga MX, 15 da Liga Premier e 31 da Liga TDP), grupos regionais e mata-mata / ao lado da Copa Conecta;https://es.wikipedia.org/wiki/Copa_Promesas_MX`

##### Liga TDP e o setor amador

13. MANTER | mex.csv | Liga TDP | Frente (nível por época). Fica divisao 4. A observação já dá o 3º nível em 1967-1982 e o 4º desde a Segunda B. A Segunda División B (1982-1994, linha própria) ficava entre a Segunda e a Tercera, então os "3º nível até 1994" da Wikipédia não batem com a pirâmide da época.
    Fonte: https://es.wikipedia.org/wiki/Segunda_División_B_de_México

14. MANTER | mex.csv | Liga TDP | Frente (setor amador abaixo da TDP). Nenhuma linha do setor amador entra.
    - A en.wikipedia põe a pirâmide nacional até o 4º nível (Liga TDP) e o setor amador da FMF (33 associações) à parte, sem acesso.
    - É amador sem acesso: sai pela seção 3, item 6.
    - A observação da Liga TDP já diz até onde a pirâmide vai.
    Fonte: https://en.wikipedia.org/wiki/Mexican_football_league_system

##### Copas

15. CORRIGE | mex.csv | Copa México | Frente (volta?). Fica extinta, com fim 2019. A es.wikipedia dá a edição 2020-21 como cancelada pela pandemia e diz "2020-26: No se disputó", sem volta anunciada.
    Na observação, trocar "não jogada desde 2020" por "a de 2020-21 foi cancelada pela pandemia e não houve edição até 2026, sem volta anunciada".
    Fonte: https://es.wikipedia.org/wiki/Copa_México

16. CORRIGE | mex.csv | Copa Presidente Adolfo López Mateos | Frente (organizador e convite). A linha fica.
    - A RSSSF tem a página do torneio de 1963. Os 14 participantes são os 14 clubes da Primera División de 1962-63, então não é convite.
    - O organizador não aparece.
    Três correções:
    - nome: "Torneo Presidente Adolfo López Mateos", o título da página da RSSSF. Assim não se confunde com a Copa México de 1962-63, que também se chamou Copa Presidente Adolfo López Mateos.
    - inicio e fim: 1963 e 1963. Foi jogado só em fevereiro de 1963, sem temporada que cruze o ano.
    - observação nova inteira: "Copa Adolfo López Mateos (lista de copas da RSSSF) / torneio extraordinário de uma edição, em fevereiro de 1963, no meio da liga de 1962-63, com os 14 clubes da Primera División, sem convidados / organizador não citado na RSSSF / não confundir com a Copa México de 1962-63, também chamada Copa Presidente Adolfo López Mateos".
    Fonte: https://rsssf.org/tablesp/presmateo63.html

17. MANTER | mex.csv | (sem linha) Torneo de Nuevos Valores e Copa Federación | Frente. Ficam de fora, sem linha.
    - A RSSSF só diz que são torneios extraordinários de uma edição, sem organizador nem critério de vaga.
    - O de 1978 pode ser de base.
    - A Copa Federación de 1983 foi um jogo entre dois clubes de divisões de baixo.
    Fonte: https://www.rsssf.org/tablesm/mexcuphist.html

18. MANTER | mex.csv | (sem linha) Copa de Oro de Occidente | Frente. Fica de fora: é torneio de convite. A es.wikipedia diz que ela foi criada "para cubrir el receso entre el torneo de copa y el de liga" e que clubes "fueron invitados". A página não diz o organizador.
    Fonte: https://es.wikipedia.org/wiki/Copa_de_Oro_de_Occidente

19. MANTER | mex.csv | (sem linha) Selectivo Pre-Libertadores | Frente. Fica sem linha.
    - É a fase mexicana da Copa Pre-Libertadores, que é linha CONMEBOL em ven-complemento.csv.
    - Não pode ser parte dela, porque o país é diferente.
    - A observação daquela linha já cita o Selectivo.
    Fonte: https://en.wikipedia.org/wiki/Pre-Libertadores_tournament

##### Abertas

20. ABERTA | mex.csv | (sem linha) Liga del Bajío e outras ligas regionais antes de 1943 | Frente.
    - A en.wikipedia cita a Liga del Bajío entre as ligas regionais com clubes fortes, ao lado da Veracruzana e da de Jalisco, que entraram.
    - Não há página própria nem lista da RSSSF (mexbajiochamp.html deu 404).
    - Puebla, Nuevo León e a Copa Pachuca também ficam sem fonte.
    O que fazer em cada caso:
    - Se uma fonte der o período e o organizador, a Liga del Bajío entra como as outras duas: escopo estadual, uf GUA (Guanajuato, a incluir no subdivisoes.csv), divisao 1, extinta em 1943.
    - Sem fonte, não entra.
    Fonte: https://en.wikipedia.org/wiki/Primera_Fuerza

21. ABERTA | mex.csv | (sem linha) campeonato nacional de reservas | Frente.
    - Não achei campeonato nacional de reservas da Primera División (uma busca, sem resultado).
    - O sub-23, o sub-21 e o sub-20 de hoje são base e ficam fora.
    O que fazer em cada caso:
    - Se a RSSSF ou a Wikipédia mostrarem um torneio de reservas da FMF ou da liga, ele entra com tipo reservas.
    - Sem fonte, não entra.
    Fonte: https://en.wikipedia.org/wiki/Liga_MX

# Frente: Estados Unidos (usa.csv)

#### CONCACAF, bloco 1: decisões das dúvidas da frente Estados Unidos (usa.csv) (25/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção": as partes da MLS (NASL 1968-1984, United Soccer Association, NPSL de 1967 e ASL 1921-1933), o Soccer Bowl como turno da NASL, os nomes com período (NASL e ASL), a uf MO de St. Louis e o escopo nacional da USISL. Da conferência, sobram para esta frente a National Amateur Cup e as três ligas do 4º nível. Cada uma é igual a uma dúvida da frente e aparece uma vez só. A única linha com slug é a Major League Soccer (usa-1): o nome dela não muda, só a observação (decisão 3). Conferi concacaf.csv, can.csv e as linhas MUNDO de conmebol-mundo.csv: nenhuma linha de usa.csv se repete lá.

##### Amadores e o 4º nível

1. SAI | usa.csv | USL League Two, National Premier Soccer League e United Premier Soccer League | Conferência e frente (4º nível num país sem acesso). As três saem.
   - A US Soccer só define três divisões. A en.wikipedia diz: "U.S. Soccer does not designate a division number nor directly sanction anything below Division 3". O "4º nível" é um rótulo das próprias ligas, que a federação não reconhece.
   - São ligas amadoras: a NPSL é da USASA, a entidade do futebol amador; a USL League Two é a liga amadora (pré-profissional) da USL; a UPSL é National Affiliate. A nota de que pagam alguns jogadores tem "citation needed".
   - Pela regra dos amadores (seção 3, item 6), a liga amadora entra se dá acesso ou rebaixa, ou se dá vaga numa disputa de título nacional. Estas não dão acesso a nada e só dão vaga nas fases abertas da U.S. Open Cup, o que não basta. O acesso interno da UPSL (Premier e Division 1) fica dentro da própria liga amadora.
   - A falta de acesso no país inteiro não muda o critério. As ligas do 1º ao 3º nível entram por serem as divisões que a federação define (seção 3, item 1), não pelo acesso. Abaixo delas, o futebol amador é um sistema à parte, que corre ao lado do profissional: é o caso que a regra tira. A regra da CONCACAF para os EUA diz o mesmo: a liga amadora só entra se foi o topo de fato numa época, e estas nunca foram.
   - Precedentes: saíram as ligas sênior irlandesas e a liga amadora lituana (amadoras, sem acesso).
   - Se o Guilherme preferir que "liga nacional sancionada" baste, as três voltam como estão, com divisao 4.
   Fonte: https://en.wikipedia.org/wiki/United_States_soccer_league_system

2. SAI | usa.csv | National Amateur Cup | Conferência e frente. Sai. É a copa só dos clubes amadores da USASA ("open to all amateur teams affiliated with the United States Soccer Federation through" USASA). Corre ao lado da U.S. Open Cup desde a 1ª edição (1922-23) e nunca foi a copa principal do país. O vencedor ganha só uma vaga na U.S. Open Cup, o que não basta (seção 3, item 6). Precedentes: a UEFA Amateur Cup e a copa amadora da URSS ficaram fora. A menção vai para a U.S. Open Cup (decisão 9). | https://en.wikipedia.org/wiki/National_Amateur_Cup

##### Títulos internos da MLS e playoffs

3. SAI | usa.csv | Supporters' Shield | Frente. Sai e fica só na observação da MLS.
   - Não é título de campeão nem competição própria. A ideia veio de um torcedor em 1997, e os grupos de torcedores compraram o troféu porque "MLS refused to fund the idea". A MLS o reconhece "as a major trophy", não como campeonato.
   - Os anos de 1996 a 1998 foram dados depois, de forma retroativa.
   - Precedentes: o 1º da temporada regular da NZFC ficou só na observação (Oceania, decisão 22 de nzl.csv). O 1º da fase regular da NASL também está só na observação.
   Efeito na linha Major League Soccer (slug usa-1; o nome não muda): na observação, trocar "melhor campanha = Supporters' Shield (linha própria)" por "melhor campanha = Supporters' Shield (troféu criado pelos torcedores e entregue desde 1999, com 1996-1998 dados depois, que a MLS reconhece como troféu maior mas não como título de campeão / vaga na Copa dos Campeões da CONCACAF desde 2006 / sem linha própria)".
   Fonte: https://en.wikipedia.org/wiki/Supporters%27_Shield

4. MANTER | usa.csv | MLS Cup | Frente (efeito da decisão 5). Fica como turno, parte da Major League Soccer. É o mesmo caso do Soccer Bowl, decidido na junção: a final que dá o título, com nome e troféu próprios, pela qual o título é conhecido. O pacote usa-1 usa o vencedor da MLS Cup como campeão. | https://en.wikipedia.org/wiki/MLS_Cup

5. MANTER (sem linha nova) | usa.csv | USL Championship, MLS Next Pro, North American Soccer League (2011-2017), USL First Division, USL Second Division | Frente (playoffs que dão o título). Nenhum playoff ganha linha tipo turno. A USL Championship Final, a MLS Next Pro Cup, o The Championship da NASL de 2011-2017 e os playoffs da USL First Division e da USL Second Division ficam só na observação, que já os cita. Os playoffs da USL League Two e da NPSL saem com as ligas (decisão 1). Precedente: a Süper Final turca de 2011-12 ficou só na observação, por ser a fase final da própria liga, sem título à parte. A MLS Cup e o Soccer Bowl são a exceção só por serem o título da 1ª divisão com nome próprio, ligados ao pacote usa-1. | https://en.wikipedia.org/wiki/USL_Championship

##### Níveis e linhas históricas

6. MANTER e CORRIGE | usa.csv | American Soccer League (1933-1983) | Frente (nível). Fica com divisao 1 e escopo regional. Numa extinta, a divisao é o nível mais alto que teve (seção 5.2). De 1933 a 1967 foi o topo de fato do Nordeste, num país sem liga nacional, como as Oberligen alemãs, que também ficaram com 1. Não vira parte: não está na lista Division I da RSSSF, e o pacote usa-1 não a conta. Na observação, trocar "/ o projeto a deixou fora do usa-1 (regional e depois 2º nível)" por "/ não está na lista Division I da RSSSF (usachamp.html), e o pacote usa-1 não a conta (regional e depois 2º nível) / a International Soccer League (1960-1965), torneio de verão com clubes estrangeiros convidados, fica fora (convite), embora a RSSSF a ponha na página Division I". | https://www.rsssf.org/tablesu/usachamp.html

7. MANTER e CORRIGE | usa.csv | Eastern Professional Soccer League | Frente (nível). Fica com divisao 1, sem parte_de. A USFA a criou em 1928 contra a ASL, que estava em conflito com ela. Em 1928-29 foi a liga profissional sancionada, com três clubes que saíram da ASL (Bethlehem Steel, Newark Skeeters e New York Giants). Esteve no topo de fato, ao lado da ASL, até a fusão de novembro de 1929. A RSSSF conta só a ASL I nesses anos, e o pacote usa-1 também: por isso não é parte. Na observação, trocar "/ o projeto não a conta no usa-1 (a confirmar na RSSSF)" por "/ topo de fato ao lado da ASL I em 1928-29 / não está na lista Division I da RSSSF (usachamp.html), que conta só a ASL I, e o pacote usa-1 também não a conta". | https://en.wikipedia.org/wiki/Eastern_Professional_Soccer_League_(1928%E2%80%9329)

8. MANTER e CORRIGE | usa.csv | Lone Star Soccer Alliance | Frente (nível). Fica com divisao 3. A en.wikipedia não dá a divisão: diz só que a US Soccer a aprovou "as a regional league" em 1989 e que ela era uma "development league". O país não tinha 1ª divisão (1985-1995), e a Western Soccer Alliance e a ASL de 1988-89 estavam acima dela. Por isso 3 é o nível de fato. Na observação, trocar "/ nível a confirmar na RSSSF" por "/ liga de desenvolvimento, sem divisão oficial da US Soccer / 3º nível de fato, abaixo da Western Soccer Alliance e da ASL de 1988-89 (a confirmar na RSSSF)". | https://en.wikipedia.org/wiki/Lone_Star_Soccer_Alliance

9. CORRIGE | usa.csv | U.S. Open Cup | Efeito da decisão 2. Acrescentar no fim da observação: "/ a National Amateur Cup (USASA, desde 1922-23), copa só de amadores cujo vencedor vai à U.S. Open Cup, fica fora do corte (amadora)". | https://en.wikipedia.org/wiki/National_Amateur_Cup

10. CORRIGE | usa.csv | USL League One | Efeito da decisão 1. Acrescentar no fim da observação: "/ abaixo do 3º nível a US Soccer não define divisão: as ligas nacionais amadoras (USL League Two, NPSL, UPSL) e as ligas da USASA ficam fora do corte (amadoras, sem acesso, só com vaga na U.S. Open Cup)". | https://en.wikipedia.org/wiki/United_States_soccer_league_system

11. CORRIGE | usa.csv | United States Interregional Soccer League | Efeito da decisão 1. Na observação, trocar "e na USISL Premier League (ver USL League Two)" por "e na USISL Premier League (hoje USL League Two, amadora, fora do corte)". | https://en.wikipedia.org/wiki/United_States_Interregional_Soccer_League

12. CORRIGE | usa.csv | National Independent Soccer Association | Frente (fim e situação). Ficam o fim 2024, a divisao 3 e a situação intermitente. A en.wikipedia diz três coisas: a liga não teve sanção profissional para 2025; nesse ano jogou só a NISA Pro Cup (outubro de 2025, oito clubes de seis ligas, parte do pedido de nova sanção); e "started play again in August 2026 with five teams". Não há fonte de que essa volta tenha a Division III. Na observação, trocar "/ perdeu a filiação em 2025 e ficou parada nesse ano, com plano de voltar no outono de 2026 (a confirmar)" por "/ sem sanção profissional para 2025: só jogou a NISA Pro Cup (outubro de 2025, oito clubes de seis ligas, torneio do pedido de nova sanção, fora) / voltou a jogar em agosto de 2026 com cinco clubes, sem Division III confirmada: se a US Soccer der a sanção, o fim passa a atual e a situação a ativo". | https://en.wikipedia.org/wiki/National_Independent_Soccer_Association

##### Supercopas de edição única

13. CORRIGE | usa.csv | American Professional Soccer Championship | Frente (existe e conta?). Fica como supercopa de edição única. Não é convite: entraram por direito o vencedor da copa da liga da ASL e o campeão da St. Louis Soccer League, num formato que a SLSL propôs e a ASL aceitou. Mas o ano é 1925, não 1926: o jogo foi na temporada 1924-25, no boicote da ASL à National Challenge Cup. Início e fim: 1926 → 1925. Fonte nova: https://en.wikipedia.org/wiki/1924%E2%80%9325_American_Soccer_League. Observação nova: "jogo de 1925 entre o vencedor da copa da liga da ASL (Lewis Cup, linha própria) e o campeão da St. Louis Soccer League, pelo título de campeão profissional do país / proposto pela St. Louis Soccer League em novembro de 1924, quando a ASL boicotou a National Challenge Cup de 1924-25 / edição única / antecedente da Guerra do Futebol (1928-1929) / a RSSSF não o lista na página Division I". | https://en.wikipedia.org/wiki/1924%E2%80%9325_American_Soccer_League

14. MANTER | usa.csv | National Professional Soccer Championship | Frente. Fica. Foi um jogo único em 1989 entre os campeões das duas ligas profissionais do país (ASL e Western Soccer League), que entraram por direito. Não é convite. A página da ASL de 1988-89 lista só a edição de 1989. O organizador não é citado, e a observação já diz o que basta. | https://en.wikipedia.org/wiki/American_Soccer_League_(1988%E2%80%9389)

##### Fora do bruto (sem linha)

15. MANTER (sem linha) | usa.csv | International Soccer League (1960-1965), não listada | Frente. Fica fora. Era um torneio de verão do promotor William Cox, com clubes estrangeiros convidados. A regra tira os torneios com convidados ou de promotor, mesmo com sanção oficial (como a OFC President's Cup). A RSSSF a põe na página Division I, mas o pacote usa-1 também a deixou fora. A nota vai na ASL de 1933-1983 (decisão 6). | https://www.rsssf.org/tablesu/usachamp.html

16. MANTER (sem linha) | usa.csv | North American Soccer Football League (1946-1947), não listada | Frente. Fica fora. A en.wikipedia diz só que ela teve duas temporadas, com clubes de Chicago, Detroit, Pittsburgh, St. Louis e Toronto. Não diz que foi profissional nem que foi o topo de fato, e a ASL de 1933-1983 corria ao mesmo tempo. Se uma fonte mostrar que foi o topo do Meio-Oeste (como a St. Louis Soccer League antes dela), entra como liga regional extinta, com divisao 1 e pais USA (binacional). | https://en.wikipedia.org/wiki/North_American_Soccer_Football_League

17. MANTER (sem linha) | usa.csv | San Francisco Soccer Football League e ligas de Chicago antes de 1921, não listadas | Frente. Ficam fora. São amadoras ou étnicas, e não há fonte de que foram o topo de fato (regra da CONCACAF para os EUA). | https://en.wikipedia.org/wiki/San_Francisco_Soccer_Football_League

18. MANTER (sem linha aqui) | usa.csv | Pacific Coast Soccer League, não listada | Frente. A liga tem base na Colúmbia Britânica. Fica com a frente do Canadá (can.csv), que a decide. | https://en.wikipedia.org/wiki/Pacific_Coast_Soccer_League

19. MANTER | usa.csv | St. Louis Soccer Football League | Frente. A Association Foot Ball League de St. Louis (1890-1910) e a Federal Park Soccer League (1913-1915) ficam só na observação desta linha, que já as cita. A linha de 1907-1914 e a de 1915-1938 cobrem o período em que St. Louis teve a liga profissional de topo. | https://en.wikipedia.org/wiki/St._Louis_Soccer_Football_League

20. MANTER (sem linha) | usa.csv | Professional Cup (1992), não listada | Frente (APSL Professional Cup). Fica fora. Teve uma edição só, com oito clubes de três ligas, uma delas de futebol indoor (a National Professional Soccer League). As fontes não dão critério de vaga: é torneio de convite. A North American Club Championship (Pepsi Cup, 1990) está em concacaf.csv, e quem a decide é aquela frente. | https://en.wikipedia.org/wiki/Professional_Cup

21. MANTER (sem linha) | usa.csv | NISA Nation, American Premier Soccer League e The League for Clubs, não listadas | Frente. Ficam fora, pela regra da decisão 1: são amadoras, sem divisão da US Soccer e sem acesso. | https://en.wikipedia.org/wiki/United_States_soccer_league_system

Abertas: 0.

Contagem: saem 5 linhas (USL League Two, NPSL, UPSL, National Amateur Cup e Supporters' Shield). Nenhuma entra. São 9 corrigidas: Major League Soccer, ASL 1933-1983, Eastern Professional Soccer League, Lone Star Soccer Alliance, U.S. Open Cup, USL League One, USISL, NISA e American Professional Soccer Championship. Os EUA vão de 34 competições e 7 partes para 30 competições e 6 partes (sai o turno Supporters' Shield).

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf1-rev\usa\decisoes.md

# Frente: Canadá (can.csv)

#### CONCACAF, bloco 1: decisões das dúvidas da frente Canadá (can.csv) (25/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção": as partes da CPL (CPSL de 1983 e CSL de 1987-1992) e os nomes com período das duas Canadian Soccer League. A dúvida da conferência sobre os dois nomes "Canadian Soccer League" (linhas 4 e 12) já foi resolvida na junção e não volta. Quando a dúvida da conferência é a mesma de uma frente, ela aparece uma vez só. Conferi usa.csv, concacaf.csv e as linhas MUNDO: nenhuma linha de can.csv se repete lá. Nenhuma decisão abaixo muda o nome da Canadian Premier League (slug can-1) nem das linhas que são partes dela.

##### Challenge Trophy e as copas provinciais

1. CORRIGE | can.csv | Challenge Trophy | Conferência e frente (inteiro, só até 1962 ou fora). Entra só até 1962.
   - De 1913 a 1926 só jogavam amadores, mas era o título nacional da era amadora: entra (seção 1).
   - "In 1927, the previously amateur-only tournament opened to professional teams." Até 1962 foi o principal título do país.
   - "Since 1963, only amateur clubs have participated in the competition." Desde então é o campeonato amador ao lado do profissional (NSL, NASL, CSL, CPL, Canadian Championship) e não dá vaga em nada. Fica fora (seção 1 e seção 3, item 6), como a National Amateur Cup dos EUA.
   - Mesmo modelo do National Club Championship de Papua-Nova Guiné (revisão da Oceania): a linha cobre só o período dentro do corte.
   Campos: fim atual → 1962; situacao ativo → extinto.
   Observação nova inteira: "campeonato nacional da Canada Soccer (Dominion of Canada Football Championship / Canadian National Challenge Cup / Connaught Cup até 1926 e Challenge Trophy desde então / Carling Cup em 1954-1961) / só de amadores até 1926 e aberto a profissionais em 1927 / foi o principal título nacional do país até 1962 / vagas pelas copas ou ligas de cada província / a linha cobre só 1913-1962: desde 1963 só jogam amadores, e ele é o campeonato amador nacional, ao lado das ligas profissionais e do Canadian Championship, fora do corte (seção 3, item 6) / o People's Shield de 1906-1912 era extraoficial e não ganha linha"
   Fonte: https://en.wikipedia.org/wiki/Challenge_Trophy

2. CORRIGE | can.csv | Ontario Cup | Conferência e frente. Efeito da decisão 1: entra só até 1962.
   - Antes de 1913 era o topo da província, sem campeonato nacional. Até 1962 dava a vaga de Ontário no título nacional (Challenge Cup Ontario Section em 1947-1959).
   - Desde 1963 a vaga é só no Challenge Trophy amador. Hoje é copa amadora ao lado da OPL e da OPL Cup: fora do corte.
   - A regra da "copa nova só para os de cima" (fim = ano anterior à OPL Cup, 2013) não se aplica: de 1963 a 2013 a copa já era amadora.
   Campos: fim atual → 1962; situacao ativo → extinto.
   Observação nova inteira: "copa provincial da Ontario Soccer (Ontario Football Association) desde 1901 / topo da província antes do campeonato nacional (1913) e depois a vaga de Ontário nele (Challenge Cup Ontario Section em 1947-1959, o modo de antes a confirmar) / a linha cobre só 1901-1962: desde 1963 o campeão adulto vai só ao Challenge Trophy, o campeonato amador nacional, e a copa segue amadora, ao lado da OPL e da OPL Cup, fora do corte (seção 3, item 6)"
   Fonte: https://en.wikipedia.org/wiki/Ontario_Cup

3. CORRIGE | can.csv | Province Cup | Conferência e frente. Efeito da decisão 1: entra só até 1962, como a Ontario Cup.
   - A BC Soccer a põe entre as competições amadoras. O vencedor do torneio "A" vai às "Canada Soccer's National Championships" (Challenge Trophy).
   - Não há fonte de que os clubes da BCPL a joguem.
   Campos: fim atual → 1962; situacao ativo → extinto.
   Observação nova inteira: "BC Provincial Soccer Championship / British Columbia Cup (1892-1909), McBride Shield (1911-1921) e Province Cup desde 1922 / BC Soccer / topo da província antes do campeonato nacional (1913) e depois a via para ele (o modo de vaga antes de 1963 a confirmar) / a linha cobre só 1892-1962: desde 1963 é copa amadora, que só dá vaga no Challenge Trophy, o campeonato amador nacional, fora do corte (seção 3, item 6)"
   Fonte: https://en.wikipedia.org/wiki/British_Columbia_Provincial_Soccer_Championship

4. CORRIGE | can.csv | Coupe du Québec | Conferência e frente (vaga de Quebec e a Ligue1 desde 2026). Fica a linha inteira (1911-atual, intermitente). Só a observação muda.
   - "The 2026 season was the first edition of the Coupe du Québec with the teams from Ligue1." A Ligue1 é "semi-professional". Hoje a copa é disputada por clubes semiprofissionais, então entra pela seção 3, item 3.
   - De 1963 a 2025 só jogavam amadores (Ligue2 e de baixo): esse período fica fora do corte e vai na observação.
   - A vaga de Quebec no Challenge Trophy é hoje do campeão da Ligue2 (decisão 6).
   Observação nova inteira: "Quebec Cup / copa provincial da Soccer Québec desde 1911 / sem edições em 1941-1945, 2020 e 2021 (1963 e 1985 sem edição conhecida, pela RSSSF) / topo da província antes do campeonato nacional (1913) e via para ele até 1962 (a confirmar) / de 1963 a 2025 só de amadores (até 2025, Ligue2 e de baixo), período fora do corte / desde 2026 com os clubes semiprofissionais da Ligue1 Québec, por isso entra (seção 3, item 3) / o campeão ia ao Challenge Trophy até 2025, quando a vaga passou ao campeão da Ligue2 Québec"
   Fonte: https://en.wikipedia.org/wiki/Ligue1_Qu%C3%A9bec

5. SAI | can.csv | Alberta Cup, MSA Cup, Sask Cup, Soccer NB Cup, Soccer Nova Scotia Cup, PEI Cup e Newfoundland and Labrador Challenge Cup (7 linhas) | Conferência e frente. Saem.
   - São copas amadoras. Hoje dão vaga só no Challenge Trophy, o campeonato amador nacional desde 1963 (seção 3, item 6).
   - Em Alberta a copa corre ao lado da Alberta Premier League (3º nível), cujo campeão vai ao Canadian Championship.
   - Não há fonte do início nem de que fossem a via da província para o título nacional antes de 1963. A única fonte é a lista de vagas de hoje.
   - Se aparecer fonte de que uma delas era a eliminatória provincial do título nacional antes de 1963, ela volta com fim 1962, como a Ontario Cup.
   Fonte: https://en.wikipedia.org/wiki/Challenge_Trophy

##### Quebec

6. CORRIGE | can.csv | Ligue2 Québec | Frente (vaga de Quebec no Challenge Trophy e a LSEQ). Na observação, trocar "o campeão vai ao Challenge Trophy (regra da Canada Soccer, a confirmar desde quando)" por "o campeão representa Quebec no Challenge Trophy, o campeonato amador nacional (pela fonte de janeiro de 2026 citada na en.wikipedia, até 2025 a vaga era da Coupe du Québec) / a Ligue de soccer élite du Québec (LSEQ, 1992-2024, a maior liga amadora da província, com 1ª e 2ª divisões, sem acesso à PLSQ) foi fundida à LS Pro em 2025 e não ganha linha".
   Fonte: https://en.wikipedia.org/wiki/Challenge_Trophy

7. MANTER (não entra) | can.csv | Ligue de soccer élite du Québec (sem linha) | Frente (4º e 5º nível históricos?). Não entra.
   - A en.wikipedia diz: "the top amateur league in Quebec", abaixo da Ligue1 semiprofissional. A página não cita acesso nem rebaixamento entre a LSEQ e a Ligue1. O sobe e desce era só com as ligas regionais AA.
   - Não há fonte de vaga do campeão em nada nacional.
   - É amadora, sem acesso, e corria ao lado da PLSQ: sai pelo precedente da Europa e da Oceania ("amadoras sem acesso saem").
   - Antes de 2012 era a principal de Quebec, mas amadora ao lado do profissional (Montreal Impact). Também fica fora.
   - A ligação vai na observação da Ligue2 (decisão 6).
   Fonte: https://en.wikipedia.org/wiki/Ligue_de_soccer_%C3%A9lite_du_Qu%C3%A9bec

8. CORRIGE | can.csv | Coupe L1QC | Efeito da decisão 4. Fica com fim atual. Na observação, trocar "edições recentes a confirmar na RSSSF" por "a RSSSF lista 2013-2025 (sem 2020 e 2021) / com a entrada da Ligue1 na Coupe du Québec em 2026, a en.wikipedia fala da Coupe L1QC no passado, mas a tabela da página tem 2026: fim a confirmar".
   Fonte: https://rsssf.org/tablesq/quebechonours.html

##### Canadian Soccer League (1998) e a Second Division

9. CORRIGE | can.csv | Canadian Soccer League (1998) | Conferência e frente. O nome não muda (decidido na junção). A divisao fica 3, o nível mais alto que teve (sancionada como 3ª divisão). Antes de 2010 era só sancionada pela Ontario Soccer Association.
   - "It gained full CSA membership in 2010 as a Division 3 sanctioned professional league." Em 2013, um árbitro manteve a sanção até a temporada seguinte.
   - Em 28/02/2014 a Canada Soccer a expulsou. Desde então é liga privada fora da FIFA: liga dissidente, que sai como as federações paralelas (revisões da Europa e da Oceania, como a liga rebelde de PNG).
   - Mesmo modelo da decisão 1: a linha cobre só o período sancionado.
   Campos: fim atual → 2013; situacao ativo → extinto.
   Observação nova inteira: "Canadian Professional Soccer League (CPSL) de 1998 a 2005 e Canadian Soccer League (CSL) desde 2006 / criada pela CNSL e pela Ontario Soccer Association, reivindica a história da National Soccer League (a RSSSF põe os campeões das duas numa tabela só) / clubes de Ontário (e de Quebec em alguns anos) / sancionada pela Canada Soccer como 3ª divisão em 2010 (aprovação condicional em maio de 2009), com a sanção mantida em 2013 por decisão de árbitro / a linha cobre só 1998-2013: expulsa da Canada Soccer em 28/02/2014, segue como liga privada fora da FIFA (Soccer Federation of Canada), com quatro clubes de Toronto em 2025 e só a final em 2026, fora do corte (liga dissidente) / a Reserve Division (2008-2010), depois Second Division, de times reservas e clubes de entrada, não ganha linha (reservas regionais)"
   Fonte: https://en.wikipedia.org/wiki/Canadian_Soccer_League

10. SAI | can.csv | CSL Second Division | Conferência e frente. Sai.
    - A Wikipédia en diz que ela nasceu como Reserve Division em 2008. Em 2011 virou "a reserve and entry-level division".
    - É liga de reservas de uma liga regional: sai pela seção 3, item 5 (só os reservas nacionais entram).
    - Desde 2014 está fora da federação, como a CSL (decisão 9).
    - A fonte da linha estava errada: a página rsssf.org/usadave/csl2.html é da própria CSL de 1998 ("Canadian Soccer League II", divisões National e International de 2006 a 2012), não da Second Division.
    - O registro fica na observação da CSL (decisão 9).
    Fonte: https://en.wikipedia.org/wiki/Canadian_Soccer_League

##### Ligas provinciais e Prairies

11. MANTER | can.csv | Ontario Premier League 1, Ligue1 Québec, British Columbia Premier League, Alberta Premier League e Prairies Premier League (divisao 3) e as de baixo (OPL 2 e Ligue2 Québec com 4, OPL 3 e Ligue3 Québec com 5) | Frente (o nível das ligas provinciais). Ficam como estão.
    - A divisao segue a pirâmide oficial. A en.wikipedia põe essas ligas em "Pro-am (Tier 3)", e a nota da League1 Canada diz "There are no tier-2 leagues or clubs in Canada".
    - A Canada Soccer as sanciona como 3ª divisão. Subir todas um nível criaria um 2º nível que a federação não reconhece.
    - O corte do 5º nível segue: OPL 3 e Ligue3 são o 5º.
    Fonte: https://en.wikipedia.org/wiki/Canadian_soccer_league_system

12. CORRIGE | can.csv | Prairies Premier League | Conferência e frente (2026 oficial ou exibição). Fica. A página da liga diz que ela estreou em 10/05/2026, "sanctioned by the Canadian Soccer Association as a third division pro–am league", e dá campeão em 2026 (Thunder Bay Chill). A notícia de novembro de 2025 sobre série de exibição ficou para trás. A vaga no Canadian Championship só vem com a liga plena (2028).
    Campo fonte: https://en.wikipedia.org/wiki/League1_Canada → https://en.wikipedia.org/wiki/Prairies_Premier_League
    Observação nova inteira: "PPL / anunciada como League1 Prairies em junho de 2023 e lançada com o nome atual em 27/01/2026 / três clubes de Manitoba, três de Saskatchewan e um do noroeste de Ontário (Thunder Bay Chill) / membro da Premier Soccer Leagues Canada, sancionada pela Canada Soccer como 3ª divisão pro-am (não há 2º nível no Canadá) / 1ª temporada em 2026 (desde 10/05), com campeão, embora uma notícia de nov/2025 falasse em série de exibição e liga plena só em 2028 / o campeão deve ir ao Canadian Championship quando a liga estiver plena (previsão: 2028)"
    Fonte: https://en.wikipedia.org/wiki/Prairies_Premier_League

##### National Soccer League e as copas dela

13. CORRIGE | can.csv | National Soccer League | Frente (início em 1926 ou 1922). O início fica 1926, a fundação pela Wikipédia en ("existed from 1926 to 1997").
    - A RSSSF abre a tabela "Canadian National Soccer League" em 1922: Toronto Ulster United de 1922 a 1924 e 1925 "not known". Não diz que liga era nesses anos.
    - A RSSSF dá 1927 como "not held". A frente pôs "1927 incompleta".
    Na observação, trocar "sem jogos em 1942-1946, 1927 incompleta" por "sem jogos em 1942-1946 / 1927 incompleta pela Wikipédia en e não disputada pela RSSSF". Trocar também "(a lista começa em 1922: a confirmar)" por "(a lista da RSSSF começa em 1922, com 1922-1924 e 1925 desconhecido, sem dizer que liga era: a linha fica com 1926, a fundação pela Wikipédia en)".
    Fonte: https://www.rsssf.org/tablesc/canchamp.html

14. MANTER e CORRIGE | can.csv | NSL Cup, NSL Canada Cup e Canadian Open Cup | Frente (o que é cada copa da NSL). As três ficam como linhas separadas.
    - A tabela de honras da Wikipédia en tem colunas próprias para a NSL Cup (1926 e 1969-1992), a NSL Canada Cup (1986-1989 e 1991) e a Canadian Open Cup (1971-1975), com campeões diferentes.
    - A "NSL Canadian Championship" (1986-1990) fica sem linha. Desde 1984 o campeão da NSL saía dos playoffs (RSSSF), e ela é a decisão do título da liga.
    - A Dominion Cup (1951) e a Arnold Cup (1952) só têm uma edição cada, sem formato conhecido. Ficam só na observação da NSL Cup.
    Na NSL Cup, trocar na observação "edições listadas em 1926 e de 1969 a 1997 (outras a confirmar)" por "a tabela da Wikipédia en lista edições em 1926 e de 1969 a 1992 (1993-1997 e outras a confirmar)".
    Fonte: https://en.wikipedia.org/wiki/Canadian_National_Soccer_League

15. MANTER | can.csv | Pacific Coast Soccer League | Frente dos EUA (deixada para o Canadá). A linha já existe em can.csv (BC, 1908-1972, uma das quatro grandes ligas dos anos 1960). Não falta nada em usa.csv. A PCSL atual, de 1995, é outra liga, amadora e sem acesso, e fica fora, como a observação já diz.
    Fonte: https://en.wikipedia.org/wiki/Pacific_Coast_Soccer_League_(1908%E2%80%931973)

16. ABERTA | can.csv | ligas provinciais adultas de antes de 1926 (sem linha) | Frente (topo de fato de uma época?).
    - O que falta: uma fonte com as ligas de Toronto e de Ontário, a PQFA de Quebec e as de Manitoba e de Alberta, com o período e o papel de cada uma. A RSSSF (canchamp) só cita as associações provinciais: Manitoba 1896, Ontário 1901, Alberta e Saskatchewan 1906, Colúmbia Britânica 1910, Quebec 1911.
    - Critério:
      - de 1913 em diante, o título nacional era o Connaught Cup/Challenge Trophy (decisão 1), e as ligas provinciais só entram se o campeão delas representava a província no campeonato nacional (seção 3, item 3);
      - antes de 1913, sem competição nacional, entra a principal liga de cada província, uma linha por liga, só a 1ª divisão.
    - Se a fonte mostrar que a via para o título nacional era a copa provincial, as ligas não entram (as copas já estão nas decisões 2 a 4).
    - Se as ligas davam a vaga, entram com fim no ano em que deixaram de dá-la (no máximo 1962). Seriam umas 5 a 8 linhas, por província.
    - O que fazer: abrir as páginas de Ontário, Quebec e Manitoba na RSSSF (tablesc) ou a Wikipédia en de cada associação provincial.
    Fonte: https://www.rsssf.org/tablesc/canchamp.html

Total: 16 decisões (1 ABERTA). Saem 8 linhas: as 7 copas provinciais da decisão 5 e a CSL Second Division. Ficam com fim cortado: o Challenge Trophy, a Ontario Cup e a Province Cup em 1962, e a Canadian Soccer League (1998) em 2013. O Canadá vai de 35 para 27 competições, com 2 partes.

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf1-rev\can\decisoes.md

# Frente: Panamá e Costa Rica (pan-crc.csv)

#### CONCACAF, bloco 1: decisões das dúvidas da frente Panamá e Costa Rica (pan-crc.csv) (25/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as decididas na junção: a LINFUNA e o campeonato da Asofútbol de 1961 seguem como partes. A dúvida da conferência sobre Colón x Liga Atlántica é a mesma da frente, por isso aparece uma vez só (decisão 1). Conferi concacaf.csv, ofc.csv e as linhas MUNDO de conmebol-mundo.csv: nenhuma linha do Panamá nem da Costa Rica se repete lá. Nenhum nome de pai com slug muda: a Liga Panameña de Fútbol e a Primera División de Costa Rica só ganham texto na observação.

Fonte nova e importante: o regulamento de ajudas às ligas provinciais da FEPAFUT (2021). Ele lista as ligas provinciais oficiais com o nome exato. São 11, mais a liga distritorial de San Miguelito. Na lista há Chiriquí Occidente e Panamá Este, e não há Panamá nem Guna Yala.

##### Panamá: era amadora (antes de 1988)

1. MANTER e CORRIGE | pan-crc.csv | Liga Atlántica de Football e Liga Provincial de Fútbol de Colón | Conferência e frente (é a mesma liga?). As duas linhas ficam, ligadas na observação. Não é PARTE: os títulos de uma não contam como da outra.
   - A FEPAFUT (artigo dos 70 anos, 2007) dá 1933 como fundação da liga de Colón. É o ano e a cidade da Liga Atlántica, fundada por Justiniano Cárdenas. É provável que seja a mesma entidade, mas nenhuma fonte diz isso.
   - Se uma fonte confirmar, a Liga Atlántica vira REPETIDA: sai, e a Liga Provincial de Fútbol de Colón fica com divisao 4 (o nível de hoje) e uma nota "topo do país, ao lado da liga da capital, de 1933 a 1937".
   - Na Liga Provincial de Fútbol de Colón, trocar a observação inteira por: "liga provincial da federação (fútbol aficionado) / a FEPAFUT dá a fundação da liga de Colón em 1933, o ano e a cidade da Liga Atlántica de Football (linha própria, topo do país ao lado da liga da capital de 1933 a 1937): é provável que seja a mesma entidade, mas nenhuma fonte diz isso / dá as vagas da província no torneio nacional do 3º nível (Copa Rommel Fernández até 2021) / nome da lista de ligas provinciais da FEPAFUT de 2021".
   - Na Liga Atlántica de Football, trocar "topo do país ao lado da Liga Nacional de Football até a fusão de 1937" por "topo do país ao lado da Liga Nacional de Football até 1937, quando as duas se uniram para fundar a federação (FEPAFUT, 29/8/1937)". E trocar "ver a linha da Liga Provincial de Fútbol de Colón (fundação dada em 1933)" por "a FEPAFUT dá 1933 como fundação da liga provincial de Colón (linha própria): provável a mesma entidade, sem fonte que o diga".
   Fonte: https://web.archive.org/web/20080203203815/http://www.fepafut.com/noticiasdetail.asp?id=944

2. MANTER e CORRIGE | pan-crc.csv | Liga Nacional de Football | Frente (a liga nacional da fusão de 1937). Não há linha nova. A fusão de 1937 não criou uma liga: as duas ligas se uniram para fundar a federação, a Federación Nacional de Football Association de Panamá (hoje FEPAFUT), em 29/8/1937. A frase "formed a national league" da RSSSF quer dizer isso.
   Na observação, trocar "topo do país até 1937, quando se fundiu com a Liga Atlántica de Colón numa liga nacional" por "topo do país até 1937, quando se uniu à Liga Atlántica de Colón para fundar a federação (Federación Nacional de Football Association de Panamá, hoje FEPAFUT, 29/8/1937), sem liga nacional à parte".
   Fonte: https://es.wikipedia.org/wiki/Liga_Nacional_de_Football

3. CORRIGE | pan-crc.csv | Isthmian League | Fim. A FEPAFUT diz que a liga "funcionó por tres temporadas" desde 1921. A Wikipédia es dá o fim em 1924.
   - nome: Isthmian League → Isthmian Football League (é o nome nas fontes; a linha não tem slug nem partes).
   - fim: ? → 1923.
   - observação: trocar "Isthmian Football League / primeira liga" por "Isthmian League / primeira liga", e "fim a confirmar na RSSSF" por "três temporadas (1921 a 1923), extinta em 1924, segundo a FEPAFUT".
   - fonte: https://es.wikipedia.org/wiki/Isthmian_Football_League

4. MANTER e CORRIGE | pan-crc.csv | Campeonato Nacional de Fútbol (clubes) | Frente (nome e período). Fica 1938-1967, intermitente, divisao 1. A própria FEPAFUT cita "los interclubes provinciales de 1938 a 1967". A RSSSF só conhece a edição de 1951.
   - observação: trocar "campeonatos interclubes entre os clubes das ligas provinciais de 1938 a 1967 (Wikipédia es)" por "interclubes provinciales: campeonatos entre os clubes das ligas provinciais de 1938 a 1967, citados pela FEPAFUT (2007)", e trocar "nome e período a confirmar" por "nome formal não achado".
   - fonte: https://web.archive.org/web/20080203203815/http://www.fepafut.com/noticiasdetail.asp?id=944

5. MANTER e CORRIGE | pan-crc.csv | Campeonato Nacional de Fútbol (selecciones provinciales) | Frente (organizador e nome). Fica com tipo selecoes. A FEPAFUT cita "los campeonatos nacionales entre selecciones provinciales de 1971 a 1985" como etapa do seu próprio futebol de clubes. Os campeonatos entre seleções estaduais entram (seção 1).
   - observação: trocar "organizador e nome exato a confirmar" por "da federação (FEPAFUT), que os cita como etapa antes da ANAPROF / nome formal não achado".
   - fonte: https://web.archive.org/web/20080203203815/http://www.fepafut.com/noticiasdetail.asp?id=944

##### Panamá: liga nacional e copas

6. CORRIGE | pan-crc.csv | Liga Panameña de Fútbol | Frente (Copa Bayer). Não é torneio à parte. "Copa Bayer" (1988) e "Copa JVC" (1989) são os nomes de patrocínio da própria ANAPROF, segundo a lista de patrocinadores da liga. O nome da linha não muda (pai com slug pan-1).
   Na observação, depois de "primeira partida em 26/2/1988", acrescentar: "/ Copa Bayer (1988) e Copa JVC (1989) eram nomes de patrocínio da própria liga, não torneios à parte / a ANAPROF foi fundada em 1987, com um torneio de exibição / antes, a FEPAFUT cita tentativas de ligas não amadoras em 1967, 1977, 1980, 1984, 1986-87 e 1993, sem nome nem período nas fontes".
   Fonte: https://es.wikipedia.org/wiki/Primera_División_de_Panamá

7. CORRIGE | pan-crc.csv | Gran Final de la ANAPROF | Frente (2006 ou 2007). O fim fica em 2006. A RSSSF lista as finais de 2001 a 2006: só houve jogo em 2002, 2005 e 2006. Em 2001, 2003 e 2004 o mesmo clube ganhou os dois turnos. O pacote pan-1 conta o Apertura e o Clausura de 2007 como títulos, sem final. A Wikipédia en diz "From 2001 to 2007", mas a lista de campeões dela dá o Apertura e o Clausura de 2007 como títulos separados.
   - inicio: 2001 → 2002.
   - observação: trocar "decisão entre os campeões do Apertura e do Clausura de 2001 a 2006 (a Wikipédia en diz até 2007, a confirmar)" por "decisão entre os campeões do Apertura e do Clausura, jogada em 2002, 2005 e 2006 (em 2001, 2003 e 2004 o mesmo clube ganhou os dois turnos) / a Wikipédia en diz 2001 a 2007, mas a RSSSF não dá final em 2007".
   Fonte: https://www.rsssf.org/tablesp/panamachamp.html

8. MANTER e CORRIGE | pan-crc.csv | Liga Nacional de Ascenso | Frente (LNA x Liga Prom). Ficam separadas, como sucessora sem unificação. A Wikipédia es tem uma página para cada uma e diz que a Liga Prom foi criada pela LPF em 2021, na reestruturação, para substituir a Liga de Ascenso. A Wikipédia en junta as duas numa página, mas como histórico de 2ª divisão, não como unificação oficial.
   Na observação, trocar "sucedida pela Liga de Promoción em 2021, sem unificação oficial (a Wikipédia en junta as duas numa página)" por "sucedida pela Liga de Promoción em 2021, criada pela LPF na reestruturação, sem unificação oficial (a Wikipédia en junta as duas numa página) / a Wikipédia es dá o início em 1997 e uma pausa em 2007, mas a lista da FEPAFUT começa em 1989/90".
   Fonte: https://es.wikipedia.org/wiki/Liga_de_Ascenso_de_Panamá

9. MANTER | pan-crc.csv | Copa Rommel Fernández | Frente (tipo). Fica como liga, divisao 3, 1996-2021. Foi a 3ª divisão nacional, com acesso e rebaixamento ("fue la tercera división de Panamá"). A volta prevista para 2027 não é desta linha: a Wikipédia es diz que a copa que vai voltar com o nome Copa Rommel Fernández é o Torneo de Copa (decisão 10).
   Fonte: https://es.wikipedia.org/wiki/Copa_Rommel_Fernández

10. CORRIGE | pan-crc.csv | Torneo de Copa de Panamá | Frente (Copa LPF, Supercopa, volta em 2027). Não há Copa LPF nem Supercopa nas fontes. A linha fica.
    Na observação, trocar "volta prevista em 2027 com o nome Copa Rommel Fernández" por "volta prevista em 2027 com o nome Copa Rommel Fernández: se voltar, entra nesta linha, e o nome leva o período para não bater com a Copa Rommel Fernández de 1996-2021 (3º nível, linha própria)".
    Fonte: https://es.wikipedia.org/wiki/Torneo_de_Copa_(Panamá)

##### Panamá: ligas provinciais e distritais

11. CORRIGE | pan-crc.csv | as 9 ligas provinciais que levam o texto "nome exato a confirmar na federação" (Bocas del Toro, Coclé, Chiriquí, Darién, Herrera, Los Santos, Panamá, Veraguas, Panamá Oeste) | Frente (nomes). Os nomes batem com a lista oficial da FEPAFUT de 2021 ("Liga Provincial de Futbol de X"), menos o da Liga Provincial de Fútbol de Panamá, que não está nela (decisão 13). Os anos de fundação são os da FEPAFUT (2007).
    Em cada uma, trocar "nome exato a confirmar na federação" por "nome da lista de ligas provinciais da FEPAFUT de 2021". Na Liga Provincial de Fútbol de Panamá, não trocar (veja a 13). Na Liga Provincial de Fútbol de Chiriquí, acrescentar no fim: "/ o oeste da província tem liga provincial à parte, a de Chiriquí Occidente (linha própria)". As siglas (LIPROFUTCO, LIFUTVEC, LIFUTCHO) seguem "a confirmar".
    Fonte (a das linhas não muda): https://fepafut.com/wp-content/uploads/2021/06/reglamento-de-aporte-economico-a-ligas-provinciales-periodo-2021.pdf

12. NOVA | pan-crc.csv | Liga Provincial de Fútbol de Chiriquí Occidente | Faltava. Está na lista da FEPAFUT de 2021. A Wikipédia es da Copa Rommel diz que Chiriquí tinha 4 vagas por ser dividida nas províncias esportivas de Chiriquí e Chiriquí Occidente.
    `PAN;estadual;4;Liga Provincial de Fútbol de Chiriquí Occidente;4;liga;;atual;ativo;liga provincial da federação (fútbol aficionado) no oeste de Chiriquí, província esportiva à parte da Liga Provincial de Fútbol de Chiriquí (linha própria) / dá as vagas no torneio nacional do 3º nível (Copa Rommel Fernández até 2021, com 2 das 4 vagas de Chiriquí) / nome da lista de ligas provinciais da FEPAFUT de 2021 / fundação a confirmar;https://fepafut.com/wp-content/uploads/2021/06/reglamento-de-aporte-economico-a-ligas-provinciales-periodo-2021.pdf`

13. ABERTA | pan-crc.csv | Liga Provincial de Fútbol de Panamá | A lista da FEPAFUT de 2021 não tem liga provincial "de Panamá". Na província de Panamá, ela lista a Liga Provincial de Futbol de Panamá Este e a liga distritorial de San Miguelito. Falta saber se a liga de 1940 virou a de Panamá Este ou se acabou e a de Panamá Este é outra.
    - Hipótese A (a mesma liga, com outro nome): CORRIGE nome para "Liga Provincial de Fútbol de Panamá Este", com "Liga Provincial de Fútbol de Panamá (fundada em 1940)" na observação e o mesmo trecho da decisão 11.
    - Hipótese B (outra liga): na linha de 1940, situacao extinto e fim ?, com a nota "não está na lista de ligas provinciais da FEPAFUT de 2021"; e entra NOVA `PAN;estadual;8;Liga Provincial de Fútbol de Panamá Este;4;liga;;atual;ativo;liga provincial da federação (fútbol aficionado) do leste da província de Panamá / dá as vagas no torneio nacional do 3º nível (Copa Rommel Fernández até 2021) / nome da lista de ligas provinciais da FEPAFUT de 2021 / fundação a confirmar;https://fepafut.com/wp-content/uploads/2021/06/reglamento-de-aporte-economico-a-ligas-provinciales-periodo-2021.pdf`.
    - O que fazer: procurar a liga de Panamá Este na FEPAFUT ou na imprensa (La Prensa, Panamá América). Sem fonte, recomendo a hipótese B, que não apaga nada.
    Fonte: https://fepafut.com/wp-content/uploads/2021/06/reglamento-de-aporte-economico-a-ligas-provinciales-periodo-2021.pdf

14. SAI | pan-crc.csv | Liga Provincial de Fútbol de Guna Yala | A FEPAFUT diz que a liga de Kuna Yala (1986) "tuvo muy breve duración". Ela não está na lista de 2021. A observação diz que dá vagas na Copa Rommel Fernández (1996-2021), mas nenhuma fonte diz isso, e não se sabe se classificou para algo. A nota vai para a Copa Rommel Fernández (decisão 16). Com isso, o código KY de subdivisoes.csv fica sem uso: pode sair, ou ficar sem dano.
    Fonte: https://web.archive.org/web/20080203203815/http://www.fepafut.com/noticiasdetail.asp?id=944

15. NOVA | pan-crc.csv | Liga Distritorial de Fútbol de San Miguelito | Faltava, porque tem vaga de liga provincial. A FEPAFUT a lista ao lado das 11 ligas provinciais (2021), e ela mandava campeão e vice à Copa Rommel Fernández. Entra pela seção 3, item 4: liga de cidade que classificava para um campeonato nacional (o 3º nível).
    `PAN;local;8;Liga Distritorial de Fútbol de San Miguelito;4;liga;;atual;ativo;liga do distrito de San Miguelito, na província de Panamá, da federação (fútbol aficionado) / tem as vagas de uma liga provincial: a FEPAFUT a lista ao lado das 11 ligas provinciais (2021), e ela mandava campeão e vice à Copa Rommel Fernández (3º nível, até 2021) / só a 1ª divisão / início a confirmar;https://fepafut.com/wp-content/uploads/2021/06/reglamento-de-aporte-economico-a-ligas-provinciales-periodo-2021.pdf`

16. CORRIGE | pan-crc.csv | Copa Rommel Fernández | Consequência das 12 a 15. Na observação, trocar "entre os campeões e vices das 11 ligas provinciais e da liga distritorial de San Miguelito" por "entre os campeões e vices das 11 ligas provinciais (lista da FEPAFUT de 2021: Bocas del Toro, Coclé, Colón, Chiriquí, Chiriquí Occidente, Darién, Herrera, Los Santos, Panamá Este, Panamá Oeste e Veraguas) e da liga distritorial de San Miguelito (linhas próprias) / a liga da comarca de Guna Yala (1986) teve vida curta e não entra".
    Fonte: https://es.wikipedia.org/wiki/Copa_Rommel_Fernández

17. MANTER e CORRIGE | pan-crc.csv | Ligas Distritoriales de Panamá | Frente (ordem dos níveis). As provinciais ficam no 4º nível e as distritais no 5º. A Copa Rommel diz que os campeões de distrito jogam o torneio provincial e que o campeão e o vice da província vão ao nacional. A Wikipédia en põe as ligas regionais no 4º nível. Desde 2023 a LFN rebaixa direto para as distritais, mas o caminho de subida segue pela província. A FEPAFUT cita, abaixo, as ligas de corregimento (6º nível, fora do corte).
    Na observação, trocar "e a de San Miguelito, que tinha vaga própria na Copa Rommel Fernández" por "e a de San Miguelito, que tem linha própria por ter vaga de liga provincial", e trocar "a pirâmide segue nos torneios de corregimento, fora do corte" por "a pirâmide segue nas ligas de corregimento (citadas pela FEPAFUT em 2021), fora do corte".
    Fonte: https://es.wikipedia.org/wiki/Copa_Rommel_Fernández

##### Costa Rica

18. MANTER e CORRIGE | pan-crc.csv | Primera División de Costa Rica | Frente (antes de 1921). Não entra nada antes de 1921. A federação diz que, antes de fundar a Liga Nacional de Fútbol em 1921, os jogos em La Sabana não tinham regulamento nem registros. A RSSSF só tem o Olympic Club como "national champions" em 1918, numa fonte que ela mesma põe em dúvida. O nome não muda (pai com slug crc-1).
    Na observação, depois de "Campeonato Nacional de Primera División", acrescentar: "/ organizada pela Liga Nacional de Fútbol, fundada em 1921 (hoje a federação) / antes de 1921 não havia campeonato organizado: o Olympic Club, chamado de campeão nacional em 1918 por uma fonte da RSSSF, fica fora".
    Fonte: https://es.wikipedia.org/wiki/Federación_Costarricense_de_Fútbol

19. MANTER | pan-crc.csv | Primera División de Costa Rica | Frente (o campeonato da Federación de 1961). O critério está certo. O torneio da federação de 1961 é a edição da própria liga, que a UNAFUT reconheceu em 2003, e fica dentro da linha. Só o da entidade rival (Asofútbol) é parte, como já decidido na junção. O pacote crc-1 conta as duas edições.
    Fonte: https://www.rsssf.org/tablesc/coschamp.html

20. CORRIGE | pan-crc.csv | Segunda División B de LINAFA | Frente (nomes e anos). Agora as fontes batem, pela Wikipédia es da LINAFA: 1º campeonato oficial de 3ª divisão em 1924; CONAFA fundada em 1968; ANAFA fundada em 18/11/1982; Segunda División B desde 1983; Primera División de ANAFA em 1997/98; LINAFA em 2008/09. O nome fica. Hoje ela também é chamada de Primera División de LINAFA.
    Trocar a observação inteira por: "Tercera División de Costa Rica / Segunda B de LINAFA / Primera División de LINAFA / primeiro campeonato oficial de 3ª divisão em 1924 / organizada pela CONAFA (Comité Nacional de Fútbol Aficionado, desde 1968), pela ANAFA (fundada em 18/11/1982, com a Segunda División B desde 1983 e o nome Primera División de ANAFA desde 1997/98) e pela LINAFA (Liga Nacional de Fútbol Aficionado) desde 2008/09 / acesso e rebaixamento desde 1977 / Apertura e Clausura, com grande final pela vaga na Liga de Ascenso / grupos regionais (5 grupos de 6 em 2025/26) / 2020/21 não disputada (pandemia) / rebaixa para a Tercera División de LINAFA".
    Fonte: https://es.wikipedia.org/wiki/Liga_Nacional_de_Fútbol_Aficionado

21. CORRIGE | pan-crc.csv | Tercera División de LINAFA | Frente (início). A ANAFA começou o campeonato nacional de terceras em 11/4/1982, e a Segunda B de 1983 recebia os classificados dele. Os 10 melhores sobem para a Segunda B, e os últimos de cada grupo dela descem.
    - inicio: 1983 → 1982.
    - observação: trocar "início a confirmar" por "campeonato nacional de terceras da ANAFA desde 11/4/1982 (antes, terceras divisões cantonais e independentes)".
    - fonte: https://es.wikipedia.org/wiki/Liga_Nacional_de_Fútbol_Aficionado

22. MANTER | pan-crc.csv | Torneo de Copa de Costa Rica | Frente (as copas antigas de um só patrocinador seriam convite?). Fica uma linha só. A Wikipédia es diz que todas as copas "son oficiales ya que en su momento tuvieron el aval y amparo de la Federación Costarricense de Fútbol", e hoje a organizadora é a UNAFUT. O nome da linha não tem patrocinador. Os nomes de cada edição ficam na observação.
    Fonte: https://es.wikipedia.org/wiki/Torneo_de_Copa_de_Costa_Rica

23. MANTER | pan-crc.csv | Supercopa de Costa Rica e Recopa de Costa Rica | Frente (Campeón de Campeones nas duas). Fica como está, como a Wikipédia es. A Wikipédia es põe os de 1963 e 1967 na Recopa e os de 1976 e 1979 na Supercopa, e as duas são linhas diferentes (liga contra copa, turno contra turno). As duas observações já citam o nome antigo.
    Fonte: https://es.wikipedia.org/wiki/Recopa_de_Costa_Rica

24. MANTER | pan-crc.csv | Liga de Ascenso | Pedido do recorte (a Costa Rica está completa?). Fica: o 2º nível desde 1921. Com as decisões 18 a 23, a Costa Rica fica completa: a 1ª divisão (com os dois turnos e a parte de 1961), três divisões de acesso (2ª, 3ª e 4ª), a copa, a supercopa e a recopa, e nada antes de 1921. Abaixo do 4º nível há só torneios regionais e cantonais, sem fonte de nível nacional.
    Fonte: https://es.wikipedia.org/wiki/Segunda_División_de_Costa_Rica

Ficou 1 ABERTA (a 13).

Arquivo gravado: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf1-rev\pancrc\decisoes.md

# Frente: Jamaica e Honduras (jam-hon.csv)

#### CONCACAF, bloco 1: decisões das dúvidas da frente Jamaica e Honduras (jam-hon.csv) (25/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf1-rev\jamhon\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção" (os turnos da Liga de Ascenso com o pai). As dúvidas da conferência sobre a KSAFA e a Liga Mayor de Honduras são as mesmas que as frentes anotaram, por isso aparecem uma vez só. Conferi concacaf.csv, ofc.csv e as linhas MUNDO de conmebol-mundo.csv: nenhuma linha de jam-hon.csv se repete lá. Nenhuma decisão muda o nome de uma linha com slug (Jamaica Premier League, Liga Nacional de Fútbol Profesional de Honduras) nem o de um pai de parte.

##### Jamaica

1. MANTER e CORRIGE | jam-hon.csv | KSAFA Division One | Conferência e frente (é a mesma liga da KSAFA Major League?). Ficam as duas linhas, sem repetida nem parte.
   - A RSSSF lista em 1972/73, ao mesmo tempo, a Major League, a Division One, a Division Two e a Division Three da KSAFA. Se fosse a mesma liga com outro nome, as duas não estariam no mesmo ano.
   - A abertura da página dá a linha do 1º nível da KSAFA: "Major League until 2001/02, Super League since". A nota da Division One diz que ela foi o topo de Kingston (e da Jamaica) até o campeonato nacional de 1973.
   - Ou seja: em 1972/73 a Major League entrou acima da Division One. É sucessora sem unificação: linhas separadas que se citam.
   Na observação, trocar "a KSAFA Major League (linha própria) aparece na RSSSF desde 1972/73, sucessão a confirmar" por "em 1972/73 a RSSSF lista ao mesmo tempo a Major League, a Division One, a Division Two e a Division Three: a KSAFA Major League (linha própria) passou a ser o topo da KSAFA, sem unificação".
   Fonte: https://www.rsssf.org/tablesj/jamkchamp.html

2. CORRIGE | jam-hon.csv | KSAFA Major League | Mesma dúvida da decisão 1. Na observação, trocar "topo da KSAFA de 1972/73 a 2001/02 (abaixo da National League)" por "topo da KSAFA de 1972/73 a 2001/02 (em 1972/73, antes da National League, o topo de fato do país, e depois abaixo dela) / criada acima da KSAFA Division One (linha própria), que a RSSSF ainda lista em 1972/73, sem unificação". O resto fica.
   Fonte: https://www.rsssf.org/tablesj/jamkchamp.html

3. MANTER | jam-hon.csv | KSAFA Super League, KSAFA Major League, KSAFA Syd Bartlett League | Frente (a RSSSF se contradiz nos níveis). Ficam com divisao 3, 4 e 5.
   - A divisao é o nível nacional de hoje (seção 5.2). A tabela da Wikipédia en põe as Super Leagues no 3º nível, as Major Leagues no 4º e, no 5º, a Syd Bartlett e as Division 1 das paróquias.
   - A JFF Championship é o 2º nível desde 2022. Ela troca clubes, por acesso e rebaixamento, com as 4 Super Leagues, o que confirma a ordem.
   - As contradições da RSSSF falam de níveis dentro da KSAFA, e já estão nas observações.
   Fontes: https://en.wikipedia.org/wiki/Jamaican_football_league_system e https://en.wikipedia.org/wiki/JFF_Championship

4. MANTER | jam-hon.csv | South Central Confederation Super League, Eastern Confederation Super League, Western Confederation Super League | Frente (ano de início). Ficam com o início vazio e "ano de início a confirmar". Nenhuma fonte dá o ano: a Wikipédia en só lista elencos de 2014, 2016-17 e 2020, e a RSSSF não fala das confederações. A falta do ano não muda a linha.
   Fonte: https://en.wikipedia.org/wiki/South_Central_Confederation_Super_League

5. MANTER | jam-hon.csv | as 24 ligas de paróquia (Clarendon Major League a Westmoreland Major League, St James Senior League, Clarendon Division One a Westmoreland Division One) | Frente e pedido do recorte (passam do corte? fonte única). Ficam as 24, uma linha por liga.
   - Passam do corte: as 12 Major Leagues (a de St James é a Senior League) estão no 4º nível e as 12 Division 1 no 5º. As Second Divisions das paróquias são o 6º nível: ficam fora, como já dizem as observações.
   - Estão na pirâmide: o campeão da paróquia sobe à Super League da confederação, direto ou por um playoff. No Caribe, a pirâmide da federação entra mesmo amadora.
   - Os nomes e os níveis batem com a tabela da página.
   - Não juntar cada nível numa linha regional: a revisão da Oceania usou uma linha por liga.
   - Se uma fonte da JFF ou da imprensa der outro nome, corrige-se só o nome.
   Fonte: https://en.wikipedia.org/wiki/Jamaican_football_league_system

6. MANTER e CORRIGE | jam-hon.csv | All-Island Knockout Championship | Frente. Fica uma linha, separada da JFF Champions Cup, sem parte.
   - A RSSSF põe 1964, 1972 e 1978 sob o título "FA Cup", mas como competições de nomes diferentes, e conta os títulos só desde 1990 ("(24 since 1990)").
   - A Wikipédia en lista as três edições, mas diz que a copa moderna "was established during the 1990–91 season".
   - Sem unificação oficial, é antecessora em linha separada (seção 4).
   Na observação, trocar "/ se são uma competição só, a confirmar" por "/ duas copas nacionais de nomes diferentes, juntas numa linha porque as duas fontes as põem lado a lado / a contagem da RSSSF começa em 1990 e a Wikipédia en dá a copa moderna desde 1990/91".
   Fontes: https://www.rsssf.org/tablesj/jamcuphist.html e https://en.wikipedia.org/wiki/JFF_Champions_Cup

7. MANTER | jam-hon.csv | JFF Champions Cup | Frente (a Popeyes de 2026 e as edições de 2015 a 2021). Fica como está, com a Popeyes Challenge Cup como edição: as duas fontes a põem na mesma lista. A RSSSF dá a copa como "not played since 2014", e as duas listas pulam de 2014 para 2022/23: não houve edição no meio.
   Fontes: https://www.rsssf.org/tablesj/jamcuphist.html e https://en.wikipedia.org/wiki/JFF_Champions_Cup

8. MANTER | jam-hon.csv | JFF President Cup e Arthur McKenzie Trophy | Frente (podem ser supercopas). Ficam como copa, com "formato a confirmar". A RSSSF não dá o formato de nenhuma das duas.
   Fonte: https://www.rsssf.org/tablesj/jamcuphist.html

9. MANTER | jam-hon.csv | JFA Challenge Shield | Frente. Fica como está. A RSSSF só dá a lista de 1898/99 a 1929/30, sem formato nem alcance, e a observação já diz isso.
   Fonte: https://www.rsssf.org/tablesj/jamcuphist.html

10. MANTER (sem linha) | jam-hon.csv | supercopa nacional da Jamaica (não listada) | Frente. Continua sem linha: a RSSSF não tem Charity Shield nem supercopa, e as "Super Cup" achadas são de escolas.
    Fonte: https://www.rsssf.org/tablesj/jamcuphist.html

11. MANTER | jam-hon.csv | KSAFA Jackie Bell Knockout Competition | Frente. Fica com fim "?" e situacao intermitente. A RSSSF vai de 1987/88 a 2017/18 e dá 2018/19 como "not held". A busca não achou edição depois, nem o fim da copa.
    Fonte: https://www.rsssf.org/tablesj/jamcuphist.html

##### Honduras

12. MANTER e CORRIGE | jam-hon.csv | Liga Mayor de Fútbol de Honduras | Conferência e frente (é a continuação da Liga Amateur?). Ficam as duas linhas, sem repetida nem parte.
    - A Liga Amateur (1947-1964) era o mata-mata nacional entre os campeões departamentais, da FNCFD e depois da FNDEH. Acabou "para dar paso a la actual Liga Nacional". Nenhuma fonte diz que virou a Liga Mayor.
    - A Liga Mayor de hoje é a 3ª divisão da FFH: ligas municipais, depois torneios departamentais e 5 regionais.
    Na observação, trocar "/ a Wikipédia es dá fundação em 1947 (ano da Liga Amateur, linha própria) / início como 3º nível a confirmar" por "/ a Wikipédia es dá fundação em 1947, o ano da 1ª Liga Amateur de Honduras (linha própria), mas nenhuma fonte diz que uma continuou a outra: sem unificação / as ligas departamentais que mandavam o campeão à Liga Amateur (linhas próprias até 1964) são hoje a 2ª fase dela / início como 3º nível a confirmar".
    Fontes: https://es.wikipedia.org/wiki/Liga_Mayor_de_Fútbol_de_Honduras e https://es.wikipedia.org/wiki/Liga_Amateur_de_Honduras

13. MANTER | jam-hon.csv | Liga Nacional de Ascenso de Honduras | Frente (início em 1965 ou em 1980?). Fica 1965. A Wikipédia es dá "Fundación: 1965" e diz que de 1965 a 1979 a liga foi regida pela Federación Deportiva Extraescolar, com acesso à Liga Nacional. O primeiro campeão subiu em 1966.
    Fonte: https://es.wikipedia.org/wiki/Liga_de_Ascenso_de_Honduras

14. ABERTA | jam-hon.csv | Liga Intermedia de Honduras | Frente. A Wikipédia en a põe no 4º nível, e a Wikipédia es dá a Liga Intermedia como o destino dos rebaixados da Liga Mayor. Nenhuma fonte diz quem organiza, se é nacional ou municipal, nem se é adulta.
    - Falta um regulamento ou notícia da FENAFUTH, ou da imprensa (La Prensa, El Heraldo).
    - Se for a divisão adulta abaixo da Liga Mayor, com acesso: fica como está.
    - Se for uma categoria de idade: sai (base).
    - Recomendo manter até achar a fonte.
    Fonte: https://en.wikipedia.org/wiki/Honduran_football_league_system

15. CORRIGE | jam-hon.csv | Liga Mayor de Fútbol de Francisco Morazán | Frente. Início: vazio → `1947`. A liga estava entre as três da 1ª Liga Amateur, de 1947, e a Wikipédia es a chama de "Liga Mayor Francisco Morazán". O nome fica.
    Na observação, trocar "/ nome exato e início a confirmar" por "/ Liga Mayor Francisco Morazán na Wikipédia es, Francisco Morazán Major Football League na en / a Wikipédia en dá o nascimento da liga em 1948, mas o campeão dela já jogou a 1ª Liga Amateur, de 1947, onde a linha começa".
    Fontes: https://es.wikipedia.org/wiki/Liga_Amateur_de_Honduras e https://en.wikipedia.org/wiki/Honduran_football_league_system

16. CORRIGE | jam-hon.csv | Liga de Fútbol de Cortés e Liga de Fútbol de Atlántida | Frente. Início: vazio → `1947` nas duas, porque estavam na 1ª Liga Amateur. Nas duas observações, trocar "/ nome exato e início a confirmar" por "/ nome exato a confirmar (a Wikipédia es diz só 'Cortés' e 'Atlántida') / a linha começa na 1ª Liga Amateur, de 1947".
    Fonte: https://es.wikipedia.org/wiki/Liga_Amateur_de_Honduras

17. MANTER | jam-hon.csv | Liga de Fútbol de Yoro, de Valle, de Choluteca, de Colón e de Comayagua | Frente. Ficam as cinco.
    - Mandavam o campeão à Liga Amateur, então passam do corte (seção 3, item 3).
    - Nenhuma fonte dá o ano de entrada ("Conforme pasaron los años"), e o início fica vazio.
    - Depois de 1965 viraram fase da Liga Mayor, então o fim em 1964 está certo.
    Fontes: https://es.wikipedia.org/wiki/Liga_Amateur_de_Honduras e https://es.wikipedia.org/wiki/Liga_Mayor_de_Fútbol_de_Honduras

18. SAI | jam-hon.csv | Campeonato Nacional de Honduras (1928) | Frente. Sai.
    - A RSSSF o chama de "unofficial championship playoff between the champions of the central zone and the north coast", e nenhuma fonte dá organizador.
    - Precedentes: a Coupe Ruinart suíça e a Temporada Nacional colombiana de 1947 também saíram.
    Fonte: https://www.rsssf.org/tablesh/hondchamp.html

19. CORRIGE | jam-hon.csv | Liga Amateur de Honduras | Por causa da decisão 18. Na observação, trocar "/ fora do hon-1 por decisão do projeto" por "/ fora do hon-1 por decisão do projeto / antes dela, o playoff de 1928 entre os campeões da zona central (Olimpia) e da costa norte (Marathón), que a RSSSF dá como não oficial (sem linha)".
    Fonte: https://www.rsssf.org/tablesh/hondchamp.html

20. MANTER (sem linha) | jam-hon.csv | Honduran Liga Nacional Reserves (não listada) | Frente. Continua fora: é de jogadores de 15 a 20 anos (base).
    Fonte: https://en.wikipedia.org/wiki/Honduran_Liga_Nacional_Reserves

21. MANTER | jam-hon.csv | Supercopa de Honduras | Frente. Fica só com as edições oficiais (2017, 2019 e 2026). As amistosas ficam na observação.
    Fonte: https://es.wikipedia.org/wiki/Supercopa_de_Honduras

22. MANTER | jam-hon.csv | Torneo Apertura de la Liga Nacional de Honduras e Torneo Clausura de la Liga Nacional de Honduras | Conferência (divisao vazia). Ficam com a divisao vazia: o juntar já lê o vazio como 1 e acha o pai.
    Fonte: https://www.rsssf.org/tablesh/hondchamp.html

Ficou 1 ABERTA: a Liga Intermedia de Honduras.

# Frente: Curaçao, Antilhas Holandesas e Haiti (cuw-hai.csv)

#### CONCACAF, bloco 1: decisões das dúvidas da frente Curaçao, Antilhas Holandesas e Haiti (cuw-hai.csv) (25/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção": a Coupe Vincent como parte da Ligue Haïtienne, o uf OU de Port-au-Prince, a Terser Divishon intermitente e a Kopa Kòrsou com fim atual. A dúvida da conferência sobre a Kopa Fedeprof é a mesma da frente, por isso aparece uma vez só (item 5). Conferi concacaf.csv, ofc.csv e conmebol-mundo.csv (linhas MUNDO): nenhuma linha de cuw-hai.csv se repete lá, e a Copa Gran Almirante Pedro Luis Brion não está em nenhum bruto. Nenhuma decisão muda o nome da Promé Divishon nem o da Ligue Haïtienne (as duas têm slug).

##### Curaçao

1. CORRIGE | cuw-hai.csv | Promé Divishon | Frente (VESO Premier Division) e Kopa Fedeprof (item 5). O nome "VESO Premier Division" não aparece na Wikipédia en nem na lista da RSSSF, então sai da observação. A RSSSF diz que a liga semiprofissional de 1974 é da C.V.B.: a Fedeprof saiu da C.V.B. no início de 1974 e depois voltou.
   - Trocar "liga semiprofissional da Fedeprof desde 1974/75 (Eerste Divisie, Sekshon Pagá até 2015)" por "liga semiprofissional desde 1974/75 (Eerste Divisie, Sekshon Pagá até 2015): a Fedeprof, criada no início de 1974 por 20 clubes que saíram da C.V.B., voltou à C.V.B., que abriu a liga em 8/9/1974".
   - Trocar "outros nomes: Curaçao Premier League, VESO Premier Division (citado no recorte, a confirmar)" por "outros nomes: Curaçao Premier League".
   - Acrescentar no fim: "/ a Kopa Fedeprof (torneio à parte em 1979, depois o troféu do melhor clube da fase regular, de 1980 a 1984) dava a vaga na Copa Gran Almirante Pedro Luis Brion (linha MUNDO) e não é título".
   - Fonte: https://www.rsssf.org/tablesc/curacaochamp.html

2. MANTER | cuw-hai.csv | Segundo Divishon | Sem dúvida. A página de 2025/26 da RSSSF tem a Segundo Divishon, com rebaixamento. | https://www.rsssf.org/tablesc/curacao2026.html

3. MANTER | cuw-hai.csv | Terser Divishon | Frente (3º nível numa linha só, com lacunas). Fica uma linha por nível, como na Europa e na Oceania. A página de 2025/26 tem a Terser Divishon com fase regular, Kaya 6, Kaya 4 e final. A situação intermitente veio da junção. | https://www.rsssf.org/tablesc/curacao2026.html

4. MANTER | cuw-hai.csv | Kopa Kòrsou | Conferência (fim e situação). Já resolvida na junção (fim atual). A lista de copas da RSSSF (atualizada em 21/12/2026) só tem a edição de 2025, e a página de 2025/26 não traz copa. A observação já diz "se continua depois dela, a confirmar". | https://www.rsssf.org/tablesc/curacaocuphist.html

5. SAI | cuw-hai.csv | Kopa Fedeprof | Conferência e frente (copa ou turno?). Sai, e a nota vai para a Promé Divishon (item 1) e para a Copa Brion (item 6).
   - Em 1979 foi um torneio à parte, de setembro a novembro, com grupos e mata-mata entre os clubes da Eerste Divisie. Foi jogado depois da liga de 1979, que teve campeão próprio (S.U.B.T.). É edição única, como a Curaçao Wisseltrofee de 1962, que ficou fora.
   - De 1980 a 1984 era só o nome da vaga do melhor clube da fase regular ("as best club of regular season"). Não é turno: não dá título, a lista de campeões da RSSSF e o pacote cuw-1 não o contam, e não há notícia de que tenha sido reconhecido como troféu maior. O Supporters' Shield é diferente, porque a MLS o reconhece.
   - A lista de copas de Curaçao da RSSSF não a inclui.
   - Fonte: https://www.rsssf.org/sacups/almirantebrion.html

6. NOVA | cuw-hai.csv | Copa Gran Almirante Pedro Luis Brion | Frente (torneio de Curaçao com outro país, que não foi listado). Entra como linha MUNDO, com escopo internacional, como a Coupe des clubs champions de l'Outre-Mer: junta clubes de duas confederações (CONCACAF e CONMEBOL) e não é de nenhuma delas. Não é convite: as vagas eram por título (o vencedor da Copa Venezuela e o da Kopa Fedeprof). O organizador não é citado.
   `MUNDO;internacional;;Copa Gran Almirante Pedro Luis Brion;;copa;1979;1983;extinto;jogo de ida e volta entre o vencedor da copa da Venezuela (Copa Venezuela, linha VEN) e o representante de Curaçao (o vencedor da Kopa Fedeprof em 1979, depois o melhor clube da fase regular da Eerste Divisie até 1984) / 5 edições: 1979, 1980/81, 1981/82, 1982/83 e 1983/84 / a de 1984/85 foi suspensa porque a copa da Venezuela não foi jogada / vagas por título, sem convite / organizador não citado (a confirmar) / a RSSSF a montou com jornais de Curaçao e da Venezuela;https://www.rsssf.org/sacups/almirantebrion.html`
   Se a revisão da frente concacaf.csv tirar a ABC Cup (1992-1993) por falta de organizador, o mesmo critério vale aqui, e esta linha não entra.

7. MANTER | cuw-hai.csv | Koningin Wilhelmina Wisselbeker | Sem dúvida. A RSSSF dá 1928 a 1945 e 1947 (a final de 1944 foi jogada em 1945), sem edição em 1946. A Jubileumsbeker de 1948 é edição única e fica só na observação. | https://www.rsssf.org/tablesc/curacaocuphist.html

8. MANTER | cuw-hai.csv | Koningin Juliana Wisselbeker | Sem dúvida. A RSSSF não tem informação depois de 1969. | https://www.rsssf.org/tablesc/curacaocuphist.html

9. MANTER (sem linha nova) | cuw-hai.csv | (edições únicas de Curaçao) | Frente. Ficam fora a Curaçao Wisseltrofee 1962, a Kopa Amstel, a Kopa Polar, a Kopa Web, a Kopa Ergilio Hato, a Amstel Cup 2000, a Governors Cup 2000, a Super Kopa Gobernador 2001 e a Super Cup 2007. São edições únicas ou de pré-temporada (seção 3, item 6), e a lista de copas da RSSSF não as põe na série das copas de Curaçao. | https://www.rsssf.org/tablesc/curacaocuphist.html

##### Antilhas Holandesas

10. CORRIGE | cuw-hai.csv | Kopa Antiano | Conferência (como o pacote cuw-1 trata o Kampionato Antiano). A linha fica à parte, com pais ANT e sem parte_de.
    - O pacote cuw-1 a deixa fora ("A Kopa Antiano (Antilhas Holandesas, 1960-2010) fica fora"). Os títulos de Curaçao não contam como dela, nem o contrário. Os pacotes aru-1 e bon-1 também a deixam fora (leem só a seção da ilha).
    - Ela também não pode ser parte da Promé Divishon, porque a parte tem de ser do mesmo país do pai.
    - O nome fica Kopa Antiano, que é o da RSSSF. "Kampionato Antiano" já está na observação.
    - Campo fim: de 2010 para 2009. A última edição é a de 2009/10, e a temporada que cruza o ano usa o ano em que começou.
    - Na observação, trocar "a cuw-1 do projeto o deixa fora: o pacote diz que a Kopa Antiano fica fora e o guia da coleta a trata como regional, para a fase 4" por "os pacotes cuw-1, aru-1 e bon-1 do projeto a deixam fora (o guia da coleta a trata como regional, para a fase 4), por isso não é parte de nenhuma liga / a N.A.V.U. foi fundada em 1958 pelas federações de Aruba e de Curaçao / a última edição foi a de 2009/10".
    - Fonte: https://www.rsssf.org/tablesn/nedantchamp.html

11. MANTER (sem linha nova) | cuw-hai.csv | (torneios das Antilhas) | Frente. O Gouden Jubileumtoernooi N.A.V.U. de 1971 e o Netherlands Antilles Trophy de 2000 ficam fora, porque são edições únicas. A Copa Amistad de 2002 também fica fora, porque é de seleções. A lista da RSSSF diz que a N.A.V.U. "was always restricted to" Aruba, Bonaire e Curaçao e não cita copa da N.A.V.U. | https://www.rsssf.org/tablesn/nedantchamp.html

##### Haiti

12. MANTER | cuw-hai.csv | Ligue Haïtienne | Sem dúvida (tem o slug hai-1, e a Coupe Vincent é parte desde a junção). O nome não muda. | https://www.rsssf.org/tablesh/haitichamp.html

13. MANTER | cuw-hai.csv | Tournoi d'Ouverture | Sem dúvida. A página de 2025/26 é a "Série d'Ouverture 2025/26" da Ligue Haïtienne de Football. | https://www.rsssf.org/tablesh/haiti2026.html

14. MANTER | cuw-hai.csv | Tournoi de Clôture | Sem dúvida. | https://www.rsssf.org/tablesh/haitichamp.html

15. MANTER | cuw-hai.csv | Troisième tournoi 2005/06 | Sem dúvida (é um turno que a RSSSF conta e que o pacote hai-1 tem). | https://www.rsssf.org/tablesh/haiti06.html

16. CORRIGE | cuw-hai.csv | Championnat National D2 | Frente (continua depois de 2019/20?). O fim '?' e a situação intermitente ficam: as páginas de 2025 e de 2025/26 da RSSSF só têm a D1, e a Wikipédia fr não lista nada depois de 2019. O início fica 2000, o primeiro ano visto na RSSSF.
    - Na observação, trocar "a RSSSF o mostra desde 2000 (início anterior a confirmar)" por "a RSSSF o mostra desde 2000, e a Wikipédia fr diz que é jogado com regularidade desde 1999, organizado pela COCHAFOP (comissão do campeonato profissional da F.H.F.)".
    - Trocar "última temporada vista na RSSSF: 2019/20 (depois a confirmar)" por "última temporada vista na RSSSF: 2019/20 / as páginas de 2025 e de 2025/26 não têm 2ª divisão (depois de 2019/20, a confirmar)".
    - Fonte: https://www.rsssf.org/tablesh/haiti2019.html

17. MANTER | cuw-hai.csv | Championnat National D3 | Frente. Mesmo caso da D2: fim '?' e intermitente. As páginas de 2025 e de 2025/26 não a citam. | https://www.rsssf.org/tablesh/haiti2013.html

18. MANTER | cuw-hai.csv | Championnats des ligues régionales | Frente (uma linha ou uma por liga?). Fica uma linha só para o 4º nível, pela regra "uma linha por nível" das revisões da Europa e da Oceania. As ligas regionais e comunais são dezenas, as fontes não trazem a lista delas, e nenhuma é a principal do país hoje. A de Port-au-Prince já tem linha própria, porque foi o título nacional. | https://www.rsssf.org/tablesh/haiti2010.html

19. CORRIGE | cuw-hai.csv | Championnat de Port-au-Prince | Conferência (2ª e 3ª categorias). Fica a 1ª divisão. Na observação, acrescentar no fim: "/ havia 2e catégorie (vista em 1913, 1924, 1931, 1931/32 e 1935, com os clubes da província em 1913) e 3e catégorie (vista em 1931/32), que ficam fora: de uma liga de cidade só entra a 1ª divisão". | https://www.rsssf.org/tablesh/haiti13.html

20. SAI | cuw-hai.csv | Championnat de Port-au-Prince (Deuxième Catégorie) | Conferência e frente. Sai pela seção 3, item 4: de uma liga de cidade só entra a 1ª divisão, mesmo quando ela foi o título nacional. A nota vai para a linha da 1ª divisão (item 19). | https://www.rsssf.org/tablesh/haiti13.html

21. SAI | cuw-hai.csv | Championnat de Port-au-Prince (Troisième Catégorie) | Conferência e frente. Mesmo motivo do item 20. | https://www.rsssf.org/tablesh/haiti32.html

22. CORRIGE | cuw-hai.csv | Coupe d'Haïti | Frente (copas de edição única). A lista de copas da RSSSF tem só duas edições da Coupe d'Haïti: 2005 (com o nome de Super Coupe d'Haïti) e 2010 ("considered the second edition"). A Super Coupe de 1992 (Don Bosco x Tempête, "presumably played late 1993") não tem formato nem organizador conhecidos e não entra na conta.
    - Campo inicio: de 1992 para 2005.
    - Na observação, trocar "Super Coupe d'Haïti (1992, jogada no fim de 1993, e 2005, pelo Trophée de la Primature, '1ª copa oficial em 43 anos'), Coupe d'Haïti (2010)" por "Super Coupe d'Haïti (2005, pelo Trophée de la Primature, '1ª copa oficial em 43 anos'), Coupe d'Haïti (2010, tida como a 2ª edição) / a Super Coupe de 1992 (Don Bosco x Tempête, talvez jogada no fim de 1993) tem formato e organizador desconhecidos e não conta".
    - As copas de edição única continuam sem linha: Coupe la Couronne 1954, Coupe F. Duvalier 1968, Coupe Solange Figaro 1976, Coupe Caterpillar 1978, Coupe du 22 Septembre 1977 e Fraternité Léogâne 1988-89. A Haïti Cup de 2011 também fica sem linha, porque teve times de fora do país e parece convite.
    - Fonte: https://www.rsssf.org/tablesh/haiticuphist.html

23. MANTER | cuw-hai.csv | Coupe Borno | Frente (organizador e alcance). Fica, com "a confirmar". A RSSSF a põe na lista de copas do Haiti (1927-1930), e a Wikipédia en a dá como antecessora da Coupe d'Haïti. Foi jogada nos anos sem o campeonato da capital, que era o título do país. | https://www.rsssf.org/tablesh/haiticuphist.html

24. MANTER | cuw-hai.csv | Super Huit | Sem dúvida. A RSSSF a descreve como "between top-8 of league season" e diz que não foi jogada depois de 2014. | https://www.rsssf.org/tablesh/haiticuphist.html

25. MANTER | cuw-hai.csv | Trophée des Champions | Frente (início). O início fica 2006, como na lista da RSSSF. O Match des Champions de 2003 continua só na observação. | https://www.rsssf.org/tablesh/haiticuphist.html

26. CORRIGE | cuw-hai.csv | Championnat Interrégional | Frente (seleções ou clubes?). Fica com tipo selecoes. A lista da RSSSF dá os vencedores pelo nome da cidade (Jérémie, St-Marc, Gonaïves, Léogâne, Mirebalais), que é a sede das ligas regionais. Não há clube com esses nomes na lista, e em 2015 foram seleções departamentais.
    - Na observação, trocar "campeonato entre as seleções das regiões e departamentos do Haiti" por "campeonato entre as seleções das ligas regionais (vencedores dados pelo nome da cidade-sede da liga: Jérémie, St-Marc, Gonaïves...) e, em 2015, dos departamentos do Haiti".
    - Fonte: https://www.rsssf.org/tablesh/haiticuphist.html

Total: 26 decisões (3 SAI, 1 NOVA, 6 CORRIGE, 16 MANTER), nenhuma ABERTA. Para quem junta: não há parte nova nem subdivisão nova. A linha NOVA tem pais MUNDO dentro de cuw-hai.csv, como a linha MUNDO de ofc.csv.

Arquivo gravado: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf1-rev\cuwhai\decisoes.md
