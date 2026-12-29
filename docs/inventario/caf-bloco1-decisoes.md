# Inventário: decisões das dúvidas da CAF, bloco 1 (29/12/2026)

Revisão das 122 dúvidas do bloco 1 da etapa 6 (CAF), feita por um workflow: em cada frente, um revisor decidiu as
dúvidas com fonte e um aplicador pôs as decisões no bruto da frente. O resumo está em `duvidas.md`, "Revisão das dúvidas
do bloco 1 da CAF".

# Frente: CAF (caf.csv)

#### CAF, bloco 1: decisões das dúvidas da frente CAF (continentais e internacionais) (caf.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf1-rev\caf\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção": a CAF Champions League segue numa linha só desde 1964, e as Éliminatoires zone Océan Indien seguem com pais CAF.

As dúvidas da conferência sobre caf.csv são as mesmas da frente. Por isso aparecem uma vez só.

Conferi os outros brutos do bloco (egy-sdn, mar, alg-tun, rsa, tan-zan, ang-cod, oeste), o afc.csv (as árabes, pais MUNDO), o conmebol-mundo.csv (MUNDO, com a Afro-Asian Club Championship) e o ofc.csv (a Coupe des clubs champions de l'Outre-Mer). Nenhuma linha de caf.csv se repete neles. A fase argelina de 1956-1962 do Championnat e da Coupe d'Afrique du Nord já tem linhas ALG em alg-tun.csv e não aparece duas vezes.

Nenhuma linha de caf.csv tem slug nem é pai de parte. Não há pacote continental da CAF em data/coleta (os pacotes da África são só as ligas nacionais). Nenhuma decisão vira PARTE: as linhas ALG e CAF são de países diferentes.

Critério usado, o mesmo da CONCACAF e da AFC:
- fica a competição com vaga por título ou por posição, ou com critério fixo da confederação, mesmo sem organizador conhecido (CONCACAF Giants Cup, Champions Cup irlandesa);
- sai a que tem clubes escolhidos por um promotor (OFC President's Cup, Torneo Grandes de Centroamérica);
- a edição começada e não terminada conta no fim (Recopa da CONCACAF, Copa Fraternidad);
- um torneio curto, jogado numa sede e num mês, usa o ano em que foi jogado (como a Copa Latina, 1949-1957).

##### Continentais da CAF

1. MANTER e CORRIGE | caf.csv | African Football League | Conferência e frente (convite ou não). Fica.
   - A CAF escolheu "the best-ranked teams from three regions": os mais bem colocados no ranking de clubes dentro de três blocos regionais (Norte 3, Centro-Oeste 2, Sul-Leste 3). É critério fixo da confederação, sem promotor, como a CONCACAF Giants Cup (decisão 6 da CONCACAF, bloco 1).
   - A organização é da CAF (en.wikipedia), com a FIFA.
   - Na observação, trocar "edição única em 2023 com 8 clubes escolhidos pela CAF pelo ranking de clubes e pela distribuição regional (critério fixo, sem promotor) / anunciada como anual, não foi disputada depois de 2023" por "edição única em 2023 com 8 clubes: os mais bem colocados no ranking de clubes da CAF dentro de três blocos regionais (Norte 3, Centro-Oeste 2, Sul-Leste 3), critério fixo da confederação e sem promotor, como a CONCACAF Giants Cup / o plano era de 24 clubes, reduzido a 8 em junho de 2023 / anunciada como anual, não foi disputada depois de 2023".
   Fonte: https://www.myjoyonline.com/no-ghanaian-club-as-caf-confirms-eight-teams-for-maiden-african-football-league/

##### Regionais de hoje

2. MANTER e CORRIGE | caf.csv | CECAFA Nile Basin Cup | Frente (organizador e formato). Fica.
   - A en.wikipedia diz "a football club tournament organised by CECAFA".
   - A RSSSF diz que era "for national cup winners from CECAFA countries". Vaga por título, sem promotor.
   - 11 clubes, em Omdurman, Cartum e Shendi, de 23/05 a 04/06/2014. O Sudão, sede, teve dois.
   - Na observação, trocar "organizador não citado na RSSSF (a Wikipédia a põe entre as competições da CECAFA)" por "organizada pela CECAFA (en.wikipedia) / 11 clubes de Sudão (2, o país-sede), Sudão do Sul, Uganda, Quênia, Tanzânia, Zanzibar, Burundi, Ruanda, Etiópia e Djibuti, de 23/05 a 04/06/2014 em Omdurman, Cartum e Shendi / nenhuma edição depois de 2014".
   Fonte: https://en.wikipedia.org/wiki/CECAFA_Nile_Basin_Cup

3. MANTER | caf.csv | Coupe de l'UNAF des clubs | Frente (só 2015). Fica com 2015-2015.
   - A en.wikipedia dá só a edição de 2015 ("took part for the first time"). Ela foi organizada pela UNAF, com vaga pelos 3 primeiros das ligas e pelos finalistas das copas. A página não cita edição depois disso.
   - A observação já diz "edição única em 2015".
   Fonte: https://en.wikipedia.org/wiki/UNAF_Club_Cup

4. MANTER | caf.csv | Supercoupe de l'UNAF | Frente. Fica com 2010-2010. A final de 2011 foi anulada, e a observação já diz isso.
   Fonte: https://fr.wikipedia.org/wiki/Supercoupe_de_l%27UNAF

5. MANTER e CORRIGE | caf.csv | Coupe UNIFFAC des clubs | Frente (poucas edições e membros). Fica com 2004-2006.
   - A fr.wikipedia dá três edições (2004, 2005, 2006), entre "les clubs champions des pays membres de l'UNIFFAC". Vaga por título.
   - A UNIFFAC tem 8 membros (fr.wikipedia da UNIFFAC).
   - Na observação, trocar "(a Wikipédia cita Camarões, Chade, Congo, RD Congo, Guiné Equatorial e Gabão) / a volta anunciada em 2011 não aconteceu" por "(os 8 membros: Camarões, Congo, Gabão, Guiné Equatorial, República Centro-Africana, RD Congo, São Tomé e Príncipe e Chade) / nenhuma edição depois de 2006 nas fontes (a volta anunciada em 2011 não aconteceu)".
   Fonte: https://fr.wikipedia.org/wiki/Union_des_f%C3%A9d%C3%A9rations_de_football_d%27Afrique_centrale

6. MANTER e CORRIGE | caf.csv | Coupe des clubs champions de l'océan Indien | Frente (Reunião e Mayotte). Fica com pais CAF e o período 2011-2016.
   - Pais CAF, não MUNDO: 4 dos 6 países (Comores, Madagascar, Maurício, Seychelles) são da CAF. A organizadora é a UFFOI, que reúne as federações do Oceano Índico ("lancée en 2011 par l'UFFOI", fr.wikipedia). É o mesmo critério das Éliminatoires zone Océan Indien. Reunião e Mayotte ficam de fora só nas linhas próprias delas.
   - O fim fica 2016: a edição começou e foi abandonada sem final ("abandoned edition 2016", RSSSF; "Finale non jouée", fr.wikipedia).
   - Na observação, trocar "a final de 2016 não foi jogada e a competição acabou" por "a edição de 2016 foi abandonada sem final (RSSSF e fr.wikipedia) e a competição acabou / pais CAF, não MUNDO: 4 dos 6 países são da CAF e a organizadora é a UFFOI, como nas Éliminatoires zone Océan Indien".
   Fonte: https://fr.wikipedia.org/wiki/Coupe_des_clubs_champions_de_l%27oc%C3%A9an_Indien

7. MANTER (sem linha) | caf.csv | (copa de clubes da COSAFA, não listada) | Frente. Sem linha. A RSSSF só tem a COSAFA Cup de seleções. A liga dos campeões da COSAFA é feminina (fora do escopo).
   Fonte: https://rsssf.org/tablesc/cosafa.html

##### Copas do Maghreb (UMF)

8. CORRIGE | caf.csv | Coupe du Maghreb des clubs champions | Frente (datas).
   - Cada edição foi um torneio curto numa sede (a de 1971 em ida e volta). A RSSSF dá os anos em que foram jogadas: 1970, 1971, 1972, dezembro de 1972, janeiro de 1974, setembro de 1974 e outubro de 1975. Não é temporada que cruza o ano: vale o ano do jogo, como na Copa Latina.
   - inicio: 1969 → 1970. O fim fica 1975.
   - Na observação, trocar "7 edições, de 1969/70 a 1975/76 (a Wikipédia em inglês dá 1970-1976 pelo ano do fim)" por "7 edições, cada uma um torneio curto numa sede (a de 1971 em ida e volta), jogadas de 1970 a outubro de 1975 (RSSSF) / a fr.wikipedia as chama de 1969-70 a 1975-76 e a en.wikipedia de 1970 a 1976".
   - fonte: https://www.rsssf.org/tablesm/maghchamp.html (no lugar da fr.wikipedia).
   Fonte: https://www.rsssf.org/tablesm/maghchamp.html

9. CORRIGE | caf.csv | Coupe du Maghreb des vainqueurs de coupe | Frente (datas). Mesmo critério da decisão 8.
   - A RSSSF dá 1969 (Casablanca), dezembro de 1970 (Túnis), dezembro de 1971 (Argel), dezembro de 1972 (Casablanca), janeiro de 1974 (Túnis) e 1975 (Casablanca).
   - O inicio fica 1969. fim: 1974 → 1975.
   - Na observação, trocar "6 edições, de 1969/70 a 1974/75" por "6 edições, cada uma um torneio curto numa sede, jogadas de 1969 a 1975 (RSSSF: 1969, dezembro de 1970, 1971 e 1972, janeiro de 1974 e 1975) / a fr.wikipedia as chama de 1969-70 a 1974-75".
   - fonte: https://www.rsssf.org/tablesm/maghcwc.html (no lugar da fr.wikipedia).
   Fonte: https://www.rsssf.org/tablesm/maghcwc.html

##### Era colonial: Norte da África (ULNA)

10. MANTER e CORRIGE | caf.csv | Championnat d'Afrique du Nord | Frente (datas e a fase argelina). O período fica 1920-1954.
    - A RSSSF dá a 1ª edição oficial em 1920/21 ("made an official tournament in 1920") e a última em 1954/55. Em 1955/56 não houve fase final ("No final tournament held"). Então o fim é 1954, como está.
    - A fase de 1957/58 a 1960/61, só com os campeões das ligas argelinas, já é a linha ALG "Championnat d'Algérie (1957-1962)" (alg-tun.csv), e as datas dela estão certas: 1956/57 sem fase final e 1961/62 abandonado. As duas ficam separadas, sem parte: são de países diferentes, e nenhum pacote conta a fase argelina.
    - Na observação, trocar "de 1957 a 1962 continuou só com as ligas da Argélia, como Championnat d'Algérie (é ALG, não desta linha)" por "de 1957/58 a 1960/61 continuou só entre os campeões das ligas da Argélia, como Championnat d'Algérie (linha ALG à parte, não desta linha; 1956/57 sem fase final, 1961/62 abandonado)".
    Fonte: https://rsssf.org/tablesn/nafrchamp.html

11. MANTER e CORRIGE | caf.csv | Coupe d'Afrique du Nord | Frente (a fase argelina). O período fica 1930-1955.
    - A RSSSF dá a 1ª final em 1930/31 e a última edição jogada em 1954/55. A de 1955/56 começou, mas a final não foi jogada. Ela conta no fim (1955), como está.
    - A fase argelina vai de 1956/57 a 1960/61, mais a de 1961/62, que não terminou. Ela é a linha ALG "Coupe d'Algérie (1957-1962)" (alg-tun.csv), separada desta, sem parte.
    - Na observação, trocar "sem edição de 1939/40 e de 1942 a 1946 (guerra)" por "sem edição em 1939/40 e de 1942/43 a 1945/46 (guerra), e a de 1940/41 parece abandonada (RSSSF)".
    - Na observação, trocar "de 1957 a 1962 continuou só com os clubes da Argélia, como Coupe d'Algérie (é ALG, não desta linha)" por "de 1956/57 a 1961/62 continuou só com os clubes da Argélia, como Coupe d'Algérie (linha ALG à parte, não desta linha; a de 1961/62 não terminou)".
    Fonte: https://rsssf.org/tablesn/nafrcwc.html

12. CORRIGE | alg-tun.csv | Coupe d'Algérie (1957-1962) | Vem da decisão 11 (a dúvida da frente alg-tun pedia esta conferência). Aplicar só se a frente da Argélia e da Tunísia não decidir outra coisa para a mesma linha.
    - inicio: 1957 → 1956. A RSSSF dá a 1ª edição só argelina em 1956/57 (AS Marine d'Oran). O fim fica 1961 (a de 1961/62 começou e não terminou).
    - Na observação, trocar "anos a confirmar na RSSSF" por "edições de 1956/57 a 1960/61 e a de 1961/62, que não terminou (RSSSF, Coupe d'Afrique du Nord)".
    - O nome tem "(1957-1962)" só para separar da copa de hoje. Se a frente da Argélia quiser, pode virar "Coupe d'Algérie (1956-1962)". A linha não tem slug nem é pai de parte.
    - A linha "Championnat d'Algérie (1957-1962)" fica como está: 1957 a 1961 bate com a RSSSF.
    Fonte: https://rsssf.org/tablesn/nafrcwc.html

##### Era colonial: África Ocidental e Equatorial Francesas

13. MANTER e CORRIGE | caf.csv | Coupe de l'A.O.F. | Frente (Togo e organizador de 1960). Fica numa linha só, de 1947 a 1960, com pais CAF.
    - A Coupe Interfédérale de 1960 é a última edição da mesma copa, depois do fim da AOF: a RSSSF a lista na mesma página, como "final edition".
    - O Togo (território sob tutela, fora da AOF) jogou as 5 últimas edições, de 1955/56 a 1960. A RSSSF não diz por quê. Isso não muda o país da linha: ela já é CAF, porque juntava vários países de hoje.
    - Era copa aberta, organizada pela Ligue d'AOF, com fases de distrito, de região e de território.
    - Na observação, trocar "Coupe du Sénégal em 1947 (só clubes do Senegal)" por "Coupe du Sénégal em 1947 (só clubes de Dakar, Gorée, Rufisque e Saint-Louis, e já chamada Coupe d'AOF pela imprensa em abril de 1947)".
    - Na observação, trocar "Coupe Interfédérale em 1960, depois do fim da AOF" por "Coupe Interfédérale em 1960, a última edição, depois do fim da AOF em 1959 (sem as regiões da Guiné e da Costa do Marfim, organizador não citado)".
    - Na observação, trocar "e do Togo (fora da AOF) desde 1955/56" por "e do Togo (fora da AOF) nas 5 últimas edições, de 1955/56 a 1960 / a Mauritânia não entrou / copa aberta, com fases de distrito, de região e de território".
    Fonte: https://rsssf.org/tablesa/aof.html

14. MANTER e CORRIGE | caf.csv | Coupe de l'A.E.F. | Frente (edição única). Fica, com 1958-1958.
    - A RSSSF dá só a edição de 1958/59 (final em 04/01/1959, em Brazzaville), com um clube de cada território: Gabão, Médio Congo, Ubangui-Chari e Chade. Ela diz que talvez seja a única edição e cita uma final entre 1945 e 1950, sem dados.
    - Fica pelo mesmo motivo da Coupe de l'A.O.F.: é a competição de clubes de toda a AEF, com um clube por território e sem promotor conhecido. Não é o caso das copas haitianas de edição única que saíram, porque o formato é conhecido.
    - Na observação, trocar "organizador não citado na RSSSF / a RSSSF diz que talvez só tenha havido essa edição" por "organizador e modo de vaga não citados na RSSSF (um clube por território) / a RSSSF diz que talvez só tenha havido essa edição, e cita uma final entre 1945 e 1950 (Renaissance de Poto-Poto x um clube de Libreville) sem dados / pais CAF porque juntava quatro países de hoje".
    Fonte: https://rsssf.org/tablesa/aef.html

##### Era colonial: Federação da Rodésia e Niassalândia

15. NOVA | caf.csv | Professional Rhodesia and Nyasaland Football League | Frente (a busca que faltou). Entra.
    - A RSSSF tem a liga profissional da Federação em 1961, com clubes de Salisbury e Bulawayo (Rodésia do Sul), de Lusaka (Rodésia do Norte) e de Blantyre (Niassalândia). Foi abandonada no meio do ano.
    - Juntava três países de hoje (Zimbábue, Zâmbia e Malawi), por isso pais CAF. Os pacotes zim-1 e zam-1 começam em 1962 e não a contam.
    Linha: `CAF;internacional;;Professional Rhodesia and Nyasaland Football League;;liga;1961;1961;extinto;liga profissional da Federação da Rodésia e Niassalândia, com clubes de Salisbury e Bulawayo (Rodésia do Sul, hoje Zimbábue), de Lusaka (Rodésia do Norte, hoje Zâmbia) e de Blantyre (Niassalândia, hoje Malawi) / edição única em 1961, abandonada depois da saída do Nyasa United (12/05/1961) e do fim de dois clubes de Salisbury por falta de patrocínio / organizador não citado na RSSSF / antes das ligas nacionais da Rodésia e da Zâmbia de 1962 (pacotes zim-1 e zam-1, que não a contam) / pais CAF porque juntava três países de hoje;https://rsssf.org/tablesr/rhodnyas61.html`
    Fonte: https://rsssf.org/tablesr/rhodnyas61.html

16. NOVA | caf.csv | Inter-Rhodesia Castle Cup | Frente (a busca que faltou). Entra.
    - A RSSSF dá um jogo em 1961 "between the winners of the Castle Cups of North Rhodesia (now Zambia) and South Rhodesia (now Zimbabwe)". Vaga por título, sem promotor.
    - Castle é marca de cerveja (patrocínio), mas é o único nome conhecido. Fica, com a nota.
    Linha: `CAF;internacional;;Inter-Rhodesia Castle Cup;;supercopa;1961;1961;extinto;jogo entre os vencedores das Castle Cups da Rodésia do Norte (hoje Zâmbia) e da Rodésia do Sul (hoje Zimbábue) / Castle é marca de cerveja (patrocínio), o único nome conhecido / edição única conhecida, em 1961 / organizador não citado na RSSSF / pais CAF porque juntava dois países de hoje;https://rsssf.org/tablesz/zimbcuphist.html`
    - A Governors Cup de 1936 fica fora. Era aberta aos clubes das duas Rodésias, com final em Ndola, mas é anterior à Federação, teve uma edição só e não tem organizador nem formato conhecidos, como as copas haitianas de edição única.
    - Recado para o bloco 2 (Zâmbia e Zimbábue, e o Malawi depois): as Castle Cups de cada Rodésia antes de 1962 e os campeonatos das colônias entram no país de hoje, pela regra da era colonial.
    Fonte: https://rsssf.org/tablesz/zimbcuphist.html

##### Fontes fora do ar

17. MANTER | caf.csv | (nota dos endereços fora do ar) | Frente. Nada a fazer. As linhas já usam os endereços que funcionam (as páginas por competição da RSSSF, a fr.wikipedia da UNIFFAC e a página aof.html da RSSSF).
    Fonte: https://rsssf.org/tablesa/aof.html

Resumo: 17 decisões.
- 2 NOVA: a liga profissional da Rodésia e Niassalândia de 1961 e a Inter-Rhodesia Castle Cup.
- 2 CORRIGE de datas: as copas do Maghreb, pelo ano em que foram jogadas.
- 1 CORRIGE em alg-tun.csv: o início da Coupe d'Algérie colonial.
- 8 MANTER com observação nova e 4 MANTER.
- Nenhuma SAI, nenhuma PARTE, nenhuma ABERTA.

# Frente: Egito e Sudão (egy-sdn.csv)

#### CAF, bloco 1: decisões das dúvidas da frente Egito e Sudão (egy-sdn.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf1-rev\egysdn\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". Nenhuma das 5 partes da junção é do Egito ou do Sudão.

As dúvidas da conferência sobre o Egito e o Sudão são as mesmas das da frente e aparecem uma vez só:
- a Khartoum League ativa com divisao 1 (decisão 12);
- a Governor-General's Challenge Cup (decisão 16).

Conferi os outros brutos do bloco (caf, mar, alg-tun, rsa, tan-zan, ang-cod, oeste), o afc.csv, o conmebol-mundo.csv e o ofc.csv. Nenhuma linha EGY ou SDN se repete neles. Os "Soudan" do oeste.csv são do Sudão Francês (Mali), outro país. A CECAFA Nile Basin Cup (caf.csv) é internacional, com pais CAF, e não repete nada daqui.

Nenhuma decisão muda o nome de uma linha com slug (Egyptian Premier League, egy-1; Sudan Premier League, sdn-1). Nenhuma linha destes países é pai de parte.

##### Egito: a 2ª divisão

1. NOVA | egy-sdn.csv | Egyptian Second Division | A antiga 2ª divisão ganha linha própria. A EFA a extinguiu em 09/07/2023 e a trocou por duas ligas novas, a A e a B. A en.wikipedia trata a A como competição nova ("the first professional second-tier league"), em artigo separado. É sucessora sem unificação (seção 4): linhas separadas.
   Linha nova (depois da Egyptian Premier League):
   `EGY;nacional;;Egyptian Second Division;2;liga;1948;2022;extinto;Dawri Al-Qism Al-Thani (دوري القسم الثاني المصري) / 2º nível de 1948/49 a 2022/23, semiprofissional, em grupos regionais (3 grupos de 16 em 2022/23) / a en.wikipedia dá 1948 como fundação e começa a história na reforma de 1977 / organizada pela EFA / extinta pela EFA em 09/07/2023, depois da temporada 2022/23, e trocada pela Second Division A (2º nível) e pela Second Division B (3º nível), sem unificação;https://en.wikipedia.org/wiki/Egyptian_Second_Division`
   Fonte: https://en.wikipedia.org/wiki/Egyptian_Second_Division

2. CORRIGE | egy-sdn.csv | Egyptian Second Division A | O nome fica. Mudam o início e a observação.
   - inicio: 1948 → 2023.
   - Observação nova inteira: "Dawri Al-Muhtarifin (Professionals League) / 2º nível desde 2023/24, a primeira 2ª divisão profissional do Egito, em grupo único / criada pela EFA na reforma de 2023, que extinguiu a Egyptian Second Division (linha própria, 1948-2022/23) e a trocou por esta e pela Second Division B, sem unificação / a en.wikipedia dá 1948 como fundação oficial, contando a antiga / organizada pela EFA".
   Fonte: https://en.wikipedia.org/wiki/Egyptian_Second_Division_A

3. CORRIGE | egy-sdn.csv | Egyptian Second Division B | Só a observação, para citar a linha nova. Trocar o trecho "criado na reforma de 2023 no lugar da Third Division nesse nível" por "criado na reforma de 2023, que extinguiu a Egyptian Second Division (linha própria), no lugar da Third Division nesse nível".
   Fonte: https://en.wikipedia.org/wiki/Egyptian_football_league_system

4. MANTER | egy-sdn.csv | Egyptian Fourth Division | Fica com o início vazio. Não há artigo próprio na en nem na ar.wikipedia. O artigo do sistema de ligas só diz que é a única liga amadora da pirâmide (5º nível) e não dá o ano de criação. A observação já diz "ano de início a confirmar".
   Fonte: https://en.wikipedia.org/wiki/Egyptian_football_league_system

##### Egito: as ligas de zona

5. CORRIGE | egy-sdn.csv | Bahary League | Fica, com os anos vazios. Muda a observação, porque a zona que a RSSSF dá parece trocada.
   - A RSSSF diz "Bahary (for Upper Egypt)" e "no information available". Mas bahari, no Egito, é o norte (Wagh Bahari, o Baixo Egito, o Delta). O grupo Bahary da 2ª divisão de 1955/56 tinha o Tanta, do Delta.
   - A RSSSF põe a Bahary entre as três ligas que a EFA assumiu em 1938 junto com a do Cairo. Por isso ela já existia em 1938. O início fica vazio, porque 1938 não é a 1ª edição.
   - Observação nova inteira: "Dawri Mantiqat Bahari / Bahary Zone League / uma das quatro ligas de zona (Cairo, Alexandria, Canal, Bahary) que a EFA organizava desde 1938, antes da liga nacional / a RSSSF diz que cobria o Alto Egito e que não há informação, mas bahari, no Egito, quer dizer o norte (Wagh Bahari, o Baixo Egito e o Delta): o grupo Bahary da 2ª divisão de 1955/56 tinha o Tanta, do Delta / zona e anos a confirmar (já existia em 1938) / não contada no egy-1".
   Fontes: https://www.rsssf.org/tablese/egychamp.html (a da linha) e https://www.marefa.org/Tanta_SC (o grupo Bahary de 1955/56).

6. CORRIGE | egy-sdn.csv | Canal League | O fim fica 1949, a última edição citada (1949/50, na en.wikipedia). As ligas do Cairo e de Alexandria também seguiram ao lado da liga nacional depois de 1948. Só muda um trecho da observação.
   - Trocar "a RSSSF dá 1927-1948, a Wikipédia dá o fim em 1953 e um título do Ismaily em 1949/50" por "a RSSSF dá 1927-1948 (última edição 1947/48) e a en.wikipedia lista ainda a de 1949/50 (o quadro dá o fim em 1953 e a categoria, 1948): o fim fica na última edição citada, como nas ligas do Cairo e de Alexandria, que seguiram ao lado da liga nacional".
   Fonte: https://en.wikipedia.org/wiki/Canal_Zone_League

##### Egito: o campeonato da U.I.S.S.E. e a Egypt's Love Cup

7. MANTER e CORRIGE | egy-sdn.csv | Challenge Bolanachi | Fica. A U.I.S.S.E. não era federação rival: era a federação nacional da época, antes da EFA (1921), e inscreveu o Egito nos Jogos Olímpicos de 1920 (RSSSF). Foi a principal competição do país em 1912-1914. O não reconhecimento pela EFA fica na observação, como nas eras da USFSA no Magrebe.
   - Na observação, trocar "/ a EFA (1921) não o reconhece" por "/ a U.I.S.S.E. foi a primeira federação nacional de esportes, antes da EFA, e inscreveu o Egito nos Jogos Olímpicos de 1920 / a EFA (1921) não o reconhece".
   Fonte: https://www.rsssf.org/tablese/egychamp.html

8. MANTER (fora) | egy-sdn.csv | (sem linha) Egypt's Love Cup | Fica fora. Foi um torneio beneficente de 1986, do Ministério da Juventude com a EFA, para arrecadar dinheiro para a dívida externa. É comemorativo, de uma edição só, e sai mesmo com organizador oficial (revisões da AFC: torneio comemorativo sai).
   Fonte: https://en.wikipedia.org/wiki/Egypt%27s_Love_Cup

##### Sudão: a pirâmide

9. MANTER | egy-sdn.csv | Al-Dawri Al-Wasit | Fica com divisao 2, desde 2020/21. A Kooora (27/12/2020) descreve a liga nova entre a Premier League e as de baixo: o 15º e o 16º caem para ela, e o 14º joga o playoff com o 3º dela. O nome fica transliterado (escrita latina), com o inglês na observação, porque não há forma latina oficial.
   Fonte: a da linha (Kooora, 27/12/2020).

10. CORRIGE | egy-sdn.csv | Al-Dawri Al-Tahili | Fica com divisao 3 e os anos vazios. Só a observação ganha o que se achou.
   - A RSSSF de 2009 tem a fase final ("Final Tournament" do "Second Level", 5 campeões regionais, com o "Promotion Playoff"). Em 2018 o Al-Mourada voltou à Premier League pelo "Qualifying League for the Premier" (الدوري التأهيلي للممتاز).
   - Trocar "/ anos de início e fim a confirmar" por "/ existe pelo menos desde 2009 (fase final de 5 campeões regionais na RSSSF) e seguia em 2018 / ano de início e situação durante a guerra a confirmar".
   Fonte: https://rsssf.org/tabless/soed09.html

11. CORRIGE | egy-sdn.csv | Sudan Local Leagues | divisao 4 → 3. As ligas locais e o Al-Dawri Al-Tahili são o mesmo nível: o torneio é a fase final nacional entre os campeões das ligas locais. A RSSSF diz "the second level in Sudan is organised on a regional basis". Com a liga nova de 2020/21 (o Wasit), esse nível passou a ser o 3º. É o mesmo tratamento das ligas regionais do Mali, que têm o nível da fase nacional.
   - Na observação, trocar "/ os campeões vão ao torneio de acesso nacional /" por "/ 2º nível até 2019/20 e 3º desde 2020/21 (a RSSSF: 'the second level in Sudan is organised on a regional basis') / os campeões vão ao torneio de acesso nacional (linha Al-Dawri Al-Tahili, a fase final deste nível) / a Khartoum League tem linha própria até 1991, quando era a principal ou dava vaga no título nacional /".
   Fonte: https://rsssf.org/tabless/soed2champ.html

##### Sudão: a Khartoum League (também da conferência)

12. CORRIGE | egy-sdn.csv | Khartoum League | A linha fecha no período em que a liga foi a principal do país ou deu vaga no título nacional: 1951 a 1991. O resto da vida dela vai na observação. Hoje ela já cabe na linha Sudan Local Leagues, e uma linha ativa à parte seria repetida. Mesmo tratamento da Colombo City League (bloco 3 da AFC).
   - O porquê do fim: o pacote sdn-1 conta o Shield (playoff dos campeões provinciais) até 1991 e a liga nacional desde 1992. A RSSSF diz que a liga nacional veio "in the early 1990s".
   - fim: ? → 1991. situacao: intermitente → extinto. A divisao 1 fica (o nível mais alto que teve).
   - O início fica 1951. A RSSSF diz que a Khartoum Premier League foi fundada em 1951. A en.wikipedia lista edições de 1952 a 2020/21, e a RSSSF de 1953 a 2018.
   - Observação nova inteira: "Dawri Al-Khartoum / Khartoum Premier League (desde 1951) / liga das três cidades da capital (Cartum, Omdurman, Bahri), a mais antiga e a principal do país antes do campeonato nacional (liga provincial de Cartum desde os anos 1920, 1936 em outras fontes, sem lista de edições antes de 1951) / de 1962 a 1991 o campeão ia ao Shield, o playoff dos campeões provinciais que dava o título nacional (sdn-1) / a linha cobre só 1951-1991: desde a liga nacional de 1992 é uma das ligas locais de acesso (linha Sudan Local Leagues), com edições conhecidas até 2020/21 / Al-Hilal e Al-Merreikh saíram em 1997, quando surgiu a Omdurman League".
   Fontes: https://www.rsssf.org/tabless/soedchamp.html (1951 e a liga nacional) e https://en.wikipedia.org/wiki/Khartoum_League (as edições até 2020/21).

13. MANTER (fora) | egy-sdn.csv | (sem linha) Omdurman League | Fica fora, só na observação. Nasceu em 1997 já como liga local de acesso, nunca foi a principal e cabe na linha Sudan Local Leagues.
   Fonte: https://rsssf.org/tabless/soed2champ.html

14. MANTER | egy-sdn.csv | (ligas do sul antes de 2011) | Ficam só na observação da Sudan Local Leagues, com o "a confirmar". Nenhuma fonte foi achada. As do Sudão do Sul depois de 2011 são de outro país.
   Fonte: https://rsssf.org/tabless/soed2champ.html

##### Sudão: a Super League de 2024

15. MANTER e CORRIGE | egy-sdn.csv | Sudan Super League | Fica, como linha própria fora do sdn-1. Não é torneio de promotor: a federação (SFA) a organizou no lugar da liga parada pela guerra, a CAF a aprovou (pelo comitê de licenciamento de clubes) e ela deu as vagas do Sudão nas copas da CAF de 2024/25.
   - Na observação, trocar "/ não oficial como campeonato, fora do sdn-1" por "/ organizada pela federação sudanesa (SFA) e aprovada pela CAF / a RSSSF não a conta como campeonato oficial, e o sdn-1 também não".
   Fonte: https://allafrica.com/stories/202407090221.html

##### Sudão: as copas

16. MANTER e CORRIGE | egy-sdn.csv | Governor-General's Challenge Cup | Fica, com o fim "?" e situação extinto. A RSSSF a põe entre as copas "held prior to World War II", disputada desde 1918 por times de Cartum, Omdurman, Atbara e Wad Medani. Era a copa principal do Sudão Anglo-Egípcio, como a Sultan Hussein Cup no Egito, que também teve times militares. Nenhuma fonte liga esta copa à Sudan Cup: fica separada, sem unificação. A busca em árabe não achou mais nada.
   - Observação nova inteira: "copa da era colonial (Sudão Anglo-Egípcio), disputada desde 1918 por times de Cartum, Omdurman, Atbara e Wad Medani, entre eles times de repartições do governo (Education Department) / a RSSSF só a cita entre as copas de antes da Segunda Guerra / último ano a confirmar / sem ligação conhecida com a Sudan Cup (antecessora sem unificação)".
   Fonte: https://www.rsssf.org/tabless/soedcuphist.html

17. MANTER e CORRIGE | egy-sdn.csv | Sudan Cup | O início fica 1951, a 1ª edição da lista da en.wikipedia (com finais e estádios desde 1951). A RSSSF começa em 1963. A introdução da en.wikipedia e a Kooora dão 1990 como a criação da copa da federação. Isso parece um relançamento, não outra competição.
   - Na observação, trocar "/ a Wikipédia lista edições desde 1951 e a RSSSF desde 1963 /" por "/ a en.wikipedia lista edições desde 1951 e a RSSSF desde 1963 / a introdução da en.wikipedia e a Kooora dão 1990 como a criação da copa da federação, que parece um relançamento: fica o 1º ano da lista /".
   Fonte: https://en.wikipedia.org/wiki/Sudan_Cup

18. MANTER (fora) | egy-sdn.csv | (sem linha) Sudan Super Cup | Fica fora. A en.wikipedia só a cita no quadro de navegação, com link vermelho, e a busca em árabe não achou edição.
   Fonte: https://en.wikipedia.org/wiki/Football_in_Sudan

##### Egito e Sudão: internacionais

19. MANTER | egy-sdn.csv | (sem linha) | Não há competição oficial de clubes só entre o Egito e o Sudão. As árabes da UAFA estão no afc.csv (pais MUNDO) e a CECAFA Nile Basin Cup está no caf.csv.
   Fonte: https://rsssf.org/tablesn/nijlbassin2014.html

Nenhuma ABERTA.

# Frente: Marrocos (mar.csv)

#### CAF, bloco 1: decisões das dúvidas da frente Marrocos (mar.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf1-rev\mar\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção": o Championnat du Maroc (LMFA) segue PARTE da Botola Pro. Isso responde à dúvida da frente sobre juntar as duas linhas: fica como está.

As duas dúvidas da conferência sobre o Marrocos são as mesmas da frente e aparecem uma vez só:
- a Coupe de l'Excellence (decisão 1);
- a Première Division (LMFA) e a Botola Pro 2 (decisões 2 e 3).

Conferi os outros brutos do bloco (caf, egy-sdn, alg-tun, rsa, tan-zan, ang-cod, oeste), o afc.csv, o conmebol-mundo.csv e o ofc.csv. Nenhuma linha MAR se repete neles. As copas do Norte da África (Championnat e Coupe d'Afrique du Nord, Coupes du Maghreb) estão só em caf.csv, com pais CAF.

Nenhuma decisão muda o nome da Botola Pro (slug mar-1, pai da parte Championnat du Maroc (LMFA)). A decisão 2 muda o nome da Première Division (LMFA), que não tem slug nem é pai de parte.

##### Coupe de l'Excellence

1. SAI | mar.csv | Coupe de l'Excellence | Frente e conferência. É competição de base. O regulamento da LNFP exige pelo menos 10 jogadores sub-23 na súmula e 6 em campo durante o jogo inteiro (vale mesmo com expulsão). Só 5 jogadores de cada time podem ter mais de 23 anos. O objetivo declarado é integrar os sub-23 ao time principal e observar jogadores para as seleções de base. É o mesmo caso da Gibraltar Intermediate League (sub-23 com até 5 acima da idade), que saiu na Europa, e da regra das revisões: liga ou copa com limite de idade, sub-23 para baixo, é base e sai. Ela não dá vaga em nada nem alimenta a pirâmide.
   Fonte: https://en.wikipedia.org/wiki/Moroccan_Excellence_Cup

##### A 2ª divisão: protetorado e independência

2. MANTER separadas e CORRIGE | mar.csv | Première Division (LMFA) | Frente e conferência. As duas linhas ficam separadas, sem PARTE. A fr.wikipedia põe a 2ª divisão do protetorado e a de depois de 1956 na mesma lista, mas nenhuma fonte diz que a FRMF unificou, e o projeto não tem pacote da 2ª divisão. Vale a regra da antecessora sem unificação oficial. O caso é diferente do Championnat du Maroc, que a FRMF conta no palmarès.
   - nome: `Pré-Honneur (LMFA)`. É o nome da RSSSF ("Pré-Honneur (Second Level)", temporada 1952/53) e da infobox da fr.wikipedia ("Division Pré-honneur"). "Première Division" foi o nome do começo, segundo o texto da fr.wikipedia, e vai para a observação. A linha não tem slug nem é pai de parte.
   - fim: `1954`. A última temporada foi 1954/55. Em 1955/56 houve só um critérium (o palmarès da fr.wikipedia diz "Système du critérium"), e a 1ª divisão não teve edição nesse ano. A Coupe de l'Indépendance, de abril de 1956, distribuiu os clubes pelas divisões de 1956/57.
   - observação nova inteira: `Division Pré-honneur / Première Division (nome do começo, segundo a fr.wikipedia) / 2ª divisão do protetorado francês, abaixo da Division d'Honneur (Championnat du Maroc) / FMSA (com a USFSA) e depois a LMFA (desde 1919 segundo a fr.wikipedia) / desde 1924 em dois grupos (Nord e Sud), com semifinais entre os dois primeiros de cada para a promoção / de 1915/16 a 1921/22 sem resultados conhecidos / última edição 1954/55: em 1955/56 houve só um critérium / a fr.wikipedia a conta na mesma lista da Botola Pro 2 (linha própria), sem unificação oficial conhecida, por isso ficam separadas`
   Fonte: https://rsssf.org/tablesm/maro53.html (o CSV segue com a fonte https://fr.wikipedia.org/wiki/Championnat_du_Maroc_de_football_D2)

3. CORRIGE | mar.csv | Botola Pro 2 | Só a observação. O início em 1956 fica: a lista da RSSSF e o palmarès da fr.wikipedia começam em 1956/57.
   - Trocar "a fr.wikipedia data a criação em 1915 (linha própria para a 2ª divisão do protetorado) / início pós-independência a confirmar" por "a fr.wikipedia data a criação em 1915 e põe a 2ª divisão do protetorado na mesma lista (aqui, linha própria: Pré-Honneur (LMFA), sem unificação oficial) / 1ª edição pós-independência em 1956/57 (lista da RSSSF e palmarès da fr.wikipedia), depois da Coupe de l'Indépendance de abril de 1956".
   Fonte: https://rsssf.org/tablesm/maro2champ.html

##### As copas da era colonial

4. MANTER e CORRIGE | mar.csv | Coupe du Sultan e Coupe du Maroc | Frente. As duas ficam em linhas separadas. A RSSSF as dá em duas listas, com os anos de 1928 a 1931 sem dados entre elas, e nenhuma fonte diz que uma é a outra com nome novo. As fr e en.wikipedia da Coupe du Trône nem citam as copas coloniais. Vale a regra da antecessora sem unificação. O organizador segue "a confirmar" nas duas, porque nenhuma fonte o dá.
   - Na Coupe du Maroc, trocar "1953-55 sem dados e final de 1956 não jogada" por "1942-43 e 1953-55 sem dados e final de 1956 não jogada / a lista da RSSSF de 1946 a 1956 tem clubes ligados à Ligue libre, a conferir pela coleta". Os anos de 1942-43 sem dados estão na própria lista da RSSSF.
   Fonte: https://www.rsssf.org/tablesm/marocuphist.html

5. MANTER (sem linha) | mar.csv | Coupe Gil e Coupe Genna (não listadas) | Frente. Não entram. A RSSSF as põe entre os "Various Pre-Independence Cup Tournaments", sem organizador. A Coupe Gil (1934-1948) tinha quase só clubes de Casablanca e Marrakech, e em 1934 até uma "Selection Régionale". A Coupe Genna teve uma edição só (1941). São torneios de cidade ou de convite, fora do corte (seção 3, itens 4 e 6).
   Fonte: https://www.rsssf.org/tablesm/maroothcuphist.html

6. MANTER (sem linha) | mar.csv | Ligue libre (1946-1956) e a copa dela (não listadas) | Frente. Ficam de fora. Era uma liga paralela dos clubes marroquinos, e a FRMF não a conta no palmarès (guia comum-africa, seção 5, Marrocos). Vale a regra das revisões: federação paralela sem reconhecimento sai. A copa dela, de 1946, só é citada como precursora da Coupe du Trône, sem unificação. As observações da Coupe du Trône e do Championnat du Maroc (LMFA) já a citam.
   Fonte: https://en.wikipedia.org/wiki/Moroccan_Throne_Cup

7. MANTER (sem linha em MAR) e CORRIGE | esp.csv | Campeonato Regional Hispanomarroquí | Frente. Fica só em ESP. Era uma federação regional da federação espanhola desde 11/1932, com vaga no Campeonato de España (Copa del Rey), como os outros regionais espanhóis. Também juntava Ceuta e Melilla, que hoje são Espanha, com o protetorado, que hoje é Marrocos. Não é campeonato da colônia francesa nem vai com pais CAF, porque não fazia parte da estrutura africana.
   - Na observação, trocar "protetorado espanhol no Marrocos" por "protetorado espanhol no Marrocos (Tetuán, Larache e o Rif são Marrocos hoje, Ceuta e Melilla são Espanha) / fica só em ESP, não se repete em MAR: era federação regional da federação espanhola desde 11/1932, com vaga no Campeonato de España / a es.wikipedia só cobre de 1931/32 a 1939/40, o resto a confirmar".
   Fonte: https://es.wikipedia.org/wiki/Campeonato_Regional_Hispanomarroquí

8. MANTER (sem linha) | mar.csv | campeonato da zona internacional de Tânger (não listado) | Frente. Não entra. Nenhuma fonte o cita. Segundo a es.wikipedia, os clubes de Tânger jogavam o Campeonato Regional Hispanomarroquí (esp.csv). Uma liga só da cidade entraria apenas se fosse o campeonato de fato do país (seção 3, item 4), e não era.
   Fonte: https://es.wikipedia.org/wiki/Campeonato_Regional_Hispanomarroquí

##### Supercopa e pirâmide

9. CORRIGE | mar.csv | Supercoupe du Maroc | Só a observação. Início 1959, fim 1975 e situação extinto ficam. A edição de "1975" e a de "março de 1976" da fr.wikipedia são a mesma: Laâyoune, os mesmos dois clubes, temporada 1975/76. O texto da fr.wikipedia fala em "34 anos sem edição" até 2010, o que bate com 1976. A "1ª edição em 1989" é erro do texto: a infobox e o palmarès dão 1959.
   - Trocar "edições em 1959, 1960, 1961, 1962, 1963 e 1975 (a fr.wikipedia é contraditória: cita também 1976 e 1989) / extinta" por "edições em 1959, 1960, 1961, 1962, 1963 e 1975 (a de 1975/76, jogada em março de 1976 em Laâyoune: a fr.wikipedia dá as duas datas para a mesma edição) / a 'primeira edição em 1989' do texto da fr.wikipedia contradiz a infobox e o palmarès (1959) e não foi adotada / a FRMF tentou recriá-la em 2010 e em 2014, sem jogo / extinta".
   Fonte: https://fr.wikipedia.org/wiki/Supercoupe_du_Maroc_de_football

10. CORRIGE | mar.csv | National, Amateurs I e Amateurs II | Frente (início dos níveis 3 a 5). Só a observação. O início do National fica 1956 (palmarès desde 1956/57). O das Amateurs I e II segue vazio, porque nenhuma fonte dá o ano.
    - No National, trocar "palmarès desde 1956-57 na fr.wikipedia" por "palmarès desde 1956-57 na fr.wikipedia (1re Division Amateurs até 1957, depois Rabita du Football Amateur sob a FRMF) / a en.wikipedia dá fundação em 1922 sem explicar (não adotado)".
    - Nas Amateurs I, trocar "/ início a confirmar" por "/ nome Amateurs I desde 2017-18 / já existia antes de 2004 (Rabita du Football Amateur 2) / ano de criação não achado (a fr.wikipedia não dá data e o palmarès dela começa em 2019)".
    - Nas Amateurs II, trocar "/ início a confirmar" por "/ já existia antes de 2004 (Rabita du Football Amateur 3) / ano de criação não achado".
    Fonte: https://fr.wikipedia.org/wiki/Championnat_du_Maroc_de_football_D3 (D4 e D5 para as outras duas)

11. ABERTA | mar.csv | Division Excellence des Ligues Régionales | Frente (6º nível hoje: foi o 5º ou mais alto?). As fontes não dão o ano em que a pirâmide amadora nacional ganhou o 2º e o 3º níveis (Rabita 2 e Rabita 3). A fr.wikipedia (D3, D4, D5), a en.wikipedia (Amateur National e Moroccan football league system) e as páginas de temporada da RSSSF não têm a data. O que se sabe: em 1956/57 havia três níveis nacionais (Division 1, Division 2 e 1re Division Amateurs). Antes de 2004 já havia as Rabita 1, 2 e 3, e com elas a Excellence regional já era o 6º nível.
    - Se uma fonte (site da LNFA, lnfa.ma, ou da FRMF) mostrar um período em que a Rabita tinha uma ou duas divisões, a linha fica como nível histórico (4º ou 5º), com o período na observação, como as Provincial leagues do Irã.
    - Se a Rabita teve as três divisões desde o começo (1957), a Excellence sempre foi o 6º nível ou mais baixo, e a linha sai.
    - Recomendação: manter a linha, porque o mais provável é que a Rabita tenha começado com uma divisão só, como a 1re Division Amateurs de 1956/57. Na observação, trocar "data a confirmar" por "período a confirmar: em 1956/57 só havia três níveis nacionais, e antes de 2004 já eram cinco".
    Fonte: https://fr.wikipedia.org/wiki/Championnat_du_Maroc_de_football_D3

Total: 11 decisões. 1 SAI, 6 MANTER (3 com CORRIGE e 3 sem linha), 3 CORRIGE e 1 ABERTA.

# Frente: Argélia e Tunísia (alg-tun.csv)

#### CAF, bloco 1: decisões das dúvidas da frente Argélia e Tunísia (alg-tun.csv) (29/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção": o Championnat de Tunisie (LTFA) e o Championnat de Tunisie (USFSA) seguem PARTE da Ligue Professionnelle 1 tunisiana.

As dúvidas da conferência sobre a Argélia são as mesmas das da frente e aparecem uma vez só:
- o Championnat d'Algérie de 1957-1962 e a fase só argelina do Championnat d'Afrique du Nord (decisões 1 a 3);
- os Championnats USFSA d'Alger, d'Oranie e de Constantine (decisões 4 a 7).

Conferi os outros brutos do bloco (caf, egy-sdn, mar, rsa, tan-zan, ang-cod, oeste), o afc.csv, o conmebol-mundo.csv e o ofc.csv. Nenhuma linha ALG ou TUN se repete neles. O caf.csv só cita as fases argelinas de 1957-1962 na observação das duas linhas do Norte da África, sem linha própria.

Nenhuma decisão muda o nome de uma linha com slug (Ligue Professionnelle 1, alg-1 e tun-1) nem o de um pai de parte. A decisão 8 só acrescenta um trecho na observação da Ligue Professionnelle 1 argelina.

##### O futebol colonial de 1957 a 1962 (com a frente da CAF)

1. MANTER | alg-tun.csv | Championnat d'Algérie (1957-1962) | Fica como linha própria de ALG. Não repete o Championnat d'Afrique du Nord (caf.csv): a linha CAF termina em 1954 e diz que de 1957 a 1962 "é ALG, não desta linha". Também não vira parte: pai e filho seriam de países diferentes (CAF e ALG), e a RSSSF põe os campeões de 1957-58 a 1960-61 numa seção à parte ("National Champions"). O pacote alg-1 não conta estes anos, e isso já está na observação. Nada a trocar no caf.csv.
   Fonte: https://www.rsssf.org/tablesa/algchamp.html

2. CORRIGE | alg-tun.csv | Coupe d'Algérie (1957-1962) | Fica como linha própria de ALG, pelo mesmo motivo da decisão 1. A RSSSF da Coupe d'Afrique du Nord lista 5 edições jogadas, de 1956-57 a 1960-61, e diz que em 1961-62 só houve as fases preliminares.
   - inicio: 1956 (era 1957).
   - Na observação, trocar o trecho "anos a confirmar na RSSSF" por "edições de 1956-57 a 1960-61, e em 1961-62 só as fases preliminares (RSSSF) / a RSSSF a põe numa seção própria, fora da contagem da Coupe d'Afrique du Nord".
   - fonte: https://rsssf.org/tablesn/nafrcwc.html (a página algcuphist só tem um link para ela).
   Fonte: https://rsssf.org/tablesn/nafrcwc.html

3. MANTER | caf.csv | Championnat d'Afrique du Nord e Coupe d'Afrique du Nord | Da frente da CAF (e da Argélia). As fases de 1957 a 1962 estão listadas na frente da Argélia (decisões 1 e 2). As observações das duas linhas CAF já mandam para ALG. Nada muda.
   Fonte: https://rsssf.org/tablesn/nafrchamp.html

##### As ligas da USFSA e as Divisions d'Honneur das ligas coloniais

4. MANTER | alg-tun.csv | Championnat USFSA d'Alger, Championnat USFSA d'Oranie e Championnat USFSA de Constantine | Da conferência e da frente. Ficam em linhas próprias, sem parte_de, separadas das Divisions d'Honneur.
   - É o critério das partes: antecessora sem unificação oficial fica separada. Nenhum pacote conta estes títulos: o alg-1 começa em 1962-63.
   - A en.wikipedia separa as eras: na liga de Oran, a "1ère Série (CRO / USFASA)" de 1900-01 a 1919-20 vem à parte da "Division d'honneur LOFA"; na de Alger, só há a DH desde 1920-21. A RSSSF põe tudo numa tabela só, mas avisa que antes da liga a competição era da USFSA.
   - É o que se fez na França: o Championnat USFSA de Paris e a Division d'Honneur de la Ligue de Paris (fra.csv) são linhas separadas, na mesma passagem da USFSA para as ligas da FFFA em 1919-20.
   - O tratamento só parece desigual. No Marrocos, a era USFSA ficou na mesma linha da LMFA porque a FRMF e o pacote mar-1 contam desde 1915-16. Na Tunísia, a USFSA é parte porque o pacote tun-1 e a contagem oficial a incluem. Na Argélia, ninguém conta: a exceção do critério (o pacote conta as duas) não se aplica.
   Fontes: https://en.wikipedia.org/wiki/League_of_Oran_Football_Association e https://www.rsssf.org/tablesa/algchamp.html

5. CORRIGE | alg-tun.csv | Championnat USFSA d'Alger | Só a observação. Trocar o trecho "(linha própria, sem unificação oficial)" por "(linha própria, sem unificação oficial: a en.wikipedia lista só a DH desde 1920-21, o pacote alg-1 não conta a era colonial, e a França faz o mesmo com o Championnat USFSA de Paris e a DH da Ligue de Paris)".
   Fonte: https://en.wikipedia.org/wiki/League_Algiers_Football_Association

6. CORRIGE | alg-tun.csv | Championnat USFSA d'Oranie | Só a observação. Trocar o trecho "a en.wikipedia e a RSSSF listam os campeões à parte da DH (linha própria)" por "a en.wikipedia lista os campeões à parte da DH, como 1ère Série (CRO / USFASA), e a RSSSF na mesma tabela, com a nota de que antes da liga a competição era da USFSA / linha própria, sem unificação oficial: o pacote alg-1 não conta a era colonial".
   Fonte: https://en.wikipedia.org/wiki/League_of_Oran_Football_Association

7. CORRIGE | alg-tun.csv | Championnat USFSA de Constantine | Só a observação. Trocar o trecho "(a RSSSF lista os campeões na mesma coluna da DH)" por "(a RSSSF lista os campeões na mesma tabela da DH, com a nota de que antes da liga a competição era da USFSA) / linha própria, sem unificação oficial: o pacote alg-1 não conta a era colonial".
   Fonte: https://www.rsssf.org/tablesa/algchamp.html

8. NOVA | alg-tun.csv | Championnat d'Algérie USFSA | Achado na revisão. A RSSSF tem uma seção "Algerian Championships 1904-1908": uma fase final da USFSA entre os campeões regionais, o título mais alto da colônia na época. Entra pelo item 3 do corte (foi o topo do país). Pela regra colonial, vai no país de hoje.
   Linha: `ALG;nacional;;Championnat d'Algérie USFSA;1;liga;1904;?;extinto;fase final da USFSA entre os campeões regionais de Alger, Oran e da região de Constantine (RSSSF: Algerian Championships 1904-1908) / 1906-07 sem edição e 1908 a 1912 sem dados / a RSSSF põe nesta lista uma final de 1913, que coincide com as edições não oficiais do Championnat d'Afrique du Nord da USFSA (1911-12 a 1919-20, na observação da linha CAF) / ninguém conta: o pacote alg-1 começa em 1962-63 / fim e anos a confirmar;https://www.rsssf.org/tablesa/algchamp.html`
   - Na observação da Ligue Professionnelle 1 (ALG, slug alg-1, o nome não muda), trocar o trecho "(ligas de Alger, Oran e Constantine e o Championnat d'Algérie de 1957-1962)" por "(ligas de Alger, Oran e Constantine, o Championnat d'Algérie USFSA e o Championnat d'Algérie de 1957-1962)".
   Fonte: https://www.rsssf.org/tablesa/algchamp.html

##### Copas coloniais

9. MANTER | alg-tun.csv | (copa da Ligue de Constantine) | Fica sem linha. A RSSSF só tem a Coupe Forconi (Alger) e a Coupe d'Oranie, e não há artigo da liga de Constantine na en nem na fr.wikipedia. Sem nome nem anos, não entra, como as copas das viloyats uzbeques (AFC, bloco 2).
   Fonte: https://www.rsssf.org/tablesa/algcuphist.html

##### Os níveis de hoje na Argélia

10. MANTER | alg-tun.csv | Régionale 2 | Fica uma linha regional. A fr.wikipedia dá "18 groupes" de 16 clubes e não diz como eles se dividem pelas 9 ligas. É a regra das revisões: os níveis abaixo do topo regional entram com uma linha por nível (Lebanese Fourth Division, Viloyat chempionatlari). As Régionale 1 seguem em 9 linhas estaduais, porque cada uma é o topo da sua liga regional.
    Fonte: https://fr.wikipedia.org/wiki/Championnat_d%27Alg%C3%A9rie_de_football_D5

11. MANTER | alg-tun.csv | Division Nationale Amateur e Inter-Régions | Ficam em linhas separadas. A en.wikipedia mostra a Inter-Régions jogada como D4 de 2010-11 a 2016-17, ao mesmo tempo que a Division Nationale Amateur era a D3. São duas ligas que correram juntas, então não podem ser uma linha só. A fr.wikipedia só junta as duas na história do nível 3, sem dizer que são a mesma competição. A diferença 2020 x 2022 já está na observação das Régionale 1.
    Fontes: https://en.wikipedia.org/wiki/Inter-Régions_Division e https://fr.wikipedia.org/wiki/Championnat_d%27Alg%C3%A9rie_de_football_D3

12. MANTER | alg-tun.csv | Régionale 1 (Alger), Régionale 1 (Blida), Régionale 1 (Oran), Régionale 1 (Saïda), Régionale 1 (Béchar), Régionale 1 (Constantine), Régionale 1 (Annaba), Régionale 1 (Batna), Régionale 1 (Ouargla) e Régionale 2 | O início segue vazio, com o "início a confirmar" da observação. A fr.wikipedia só dá a história do nível (Promotion d'Honneur 1966-1988, Division d'Honneur 1988-2003, Régional 1 2004-2010 e desde 2022), não o ano de criação de cada liga regional.
    Fonte: https://fr.wikipedia.org/wiki/Championnat_d%27Alg%C3%A9rie_de_football_D4

13. MANTER | alg-tun.csv | (campeonato e Coupe de la Ligue de reservas) | Ficam fora. As reservas dos clubes profissionais jogam na categoria sub-21 (a "U21 League" argelina), e a federação tem também uma Algerian U21 Cup para os times sub-21 das duas primeiras divisões. É base (sub-23 para baixo) e sai, como a Coupe de l'Excellence marroquina. A observação da Coupe de la Ligue já diz que a edição de reservas fica fora.
    Fontes: https://fr.soccerway.com/algerie/u21-league e https://en.wikipedia.org/wiki/Algerian_U21_Cup

##### Tunísia

14. MANTER | alg-tun.csv | (ligas regionais da LTFA até 1939) | Ficam sem linha. Nem a RSSSF nem a Wikipédia dão os nomes e os períodos dessas ligas: a RSSSF só lista o campeão de cada ano. Sem nome nem anos, não entram. A observação do Championnat de Tunisie (LTFA) já diz que até 1939 o título saía de uma fase final entre os campeões regionais.
    Fonte: https://www.rsssf.org/tablest/tunchamp.html

15. MANTER | alg-tun.csv | Ligue Professionnelle 2 | O início segue em 1955. A en.wikipedia dá 1921 no quadro, mas não diz o que houve em 1921 e só começa a lista em 1955-56. Uma 2ª divisão da LTFA sem nome nem anos não ganha linha. A observação já cita o 1921.
    Fonte: https://en.wikipedia.org/wiki/Tunisian_Ligue_Professionnelle_2

16. MANTER | alg-tun.csv | Ligue 3, Ligue 4 e as 12 Ligue régionale (Tunis, Nabeul, Sousse, Monastir, Bizerte, Sfax, Gabès, Kairouan, Sidi Bouzid, Le Kef, Médenine, Gafsa) | Ficam como estão, com os nomes da en.wikipedia e o "a confirmar na FTF" da observação. A ordem dos níveis bate: a Ligue 3 no 3º, a Ligue 4 no 4º e as ligas regionais no 5º, cada uma o topo da sua liga regional. O site da FTF não foi aberto, por causa da cota de buscas.
    Fonte: https://en.wikipedia.org/wiki/Football_in_Tunisia

17. MANTER | alg-tun.csv | (torneio Hamda Laouani, 1977-78) | Fica fora. Foi jogado uma vez, no lugar da Coupe de Tunisie, por causa da Copa do Mundo de 1978. Tem nome de pessoa, teve uma edição só e não conta como título da copa (a en.wikipedia não dá campeão da copa em 1977-78). É torneio comemorativo e sai, como a September 26 Cup do Iêmen. A observação da Coupe de Tunisie já o cita.
    Fonte: https://en.wikipedia.org/wiki/Tunisian_Cup

##### Entre países

18. MANTER | alg-tun.csv | (competições entre a Argélia ou a Tunísia e um vizinho) | Nada a fazer. As do Norte da África (ULNA, UMF, UNAF) estão no caf.csv, e as árabes no afc.csv (pais MUNDO).
    Fonte: https://fr.wikipedia.org/wiki/Union_nord-africaine_de_football

##### Resumo

- Entra 1 linha: o Championnat d'Algérie USFSA (1904 a ?).
- Muda o início de 1 linha: a Coupe d'Algérie (1957-1962) passa a começar em 1956.
- Mudam só observações: as três ligas da USFSA, a Coupe d'Algérie (1957-1962) e a Ligue Professionnelle 1 argelina.
- Nenhuma linha sai e não há parte nova.
- Nenhuma ABERTA.

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf1-rev\algtun\decisoes.md

# Frente: África do Sul (rsa.csv)

#### CAF, bloco 1: decisões das dúvidas da frente África do Sul (rsa.csv) (29/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção":
- a National Soccer League e a National Professional Soccer League seguem PARTES da South African Premiership;
- as ligas do apartheid seguem como linhas próprias de divisão 1, com a nota de que o pacote rsa-1 não as conta.

As dúvidas da conferência sobre a RSA são as mesmas das da frente e aparecem uma vez só:
- o Coca-Cola Challenge de 1996 (decisão 1);
- a NPSL de 1968-1969 (decisão 2);
- os nomes de patrocinador (decisões 4 a 9);
- Sales House Cup x Castle Challenge (decisão 7);
- o fim da O'Reilly Cup, da Transvaal Challenge Cup e da Natal Challenge Cup (decisões 12 a 14);
- o fim da Natal Football League (decisão 15).

Conferi os outros brutos do bloco (caf, egy-sdn, mar, alg-tun, tan-zan, ang-cod, oeste), o afc.csv, o conmebol-mundo.csv e o ofc.csv. Nenhuma linha RSA se repete neles.

Nenhuma decisão muda o nome de uma linha com slug (a South African Premiership, rsa-1) nem o de um pai de parte. Muda o nome de uma linha só: Castle Challenge passa a Champion of Champions Challenge (decisão 7). Ela não tem slug nem partes. O id do juntar muda de rsa-nac-castle-challenge para rsa-nac-champion-of-champions-challenge.

##### O ano de transição de 1996

1. SAI | rsa.csv | Coca-Cola Challenge (1996) | Sai como linha própria. Não é liga à parte: a RSSSF a põe como "Coca Cola Challenge Cup (League Cup)", a fase de liga da Coca-Cola Cup de 1996, seguida do mata-mata dos 16 primeiros ("Top 16 qualified for knock-out phase"). Também não vira PARTE: o 1º da fase de liga não leva título de nada, e a RSSSF e o pacote rsa-1 não a contam. O conteúdo vai para duas observações:
   - na Carling Knockout Cup (decisão 5);
   - na National Soccer League: trocar o trecho "virou a Premier Soccer League em 1996" por "virou a Premier Soccer League em 1996 / em 1996, ano de transição para a temporada de julho a junho, não houve liga: só a Coca-Cola Cup, com fase de liga (ver Carling Knockout Cup)". A linha é parte da South African Premiership e não muda de nome.
   Fonte: https://www.rsssf.org/tablesz/zaf96.html

##### Ligas do apartheid

2. MANTER e CORRIGE | rsa.csv | National Professional Soccer League (1968-1969) | Fica com escopo nacional e divisão 1. A RSSSF põe um campeão por ano na coluna "NPSL (blacks)" da lista de campeões nacionais, ao lado da NFL e da SASL/FPL. Ela mesma diz que "apparently were amateur regional leagues", sem dizer as regiões. Nenhuma outra fonte resolve: a en.wikipedia da NPSL começa em 1971 e a página zaf68 da RSSSF só traz a NFL.
   - Observação nova inteira: "NPSL amadora de 1968 e 1969, da South African Bantu Football Association (SABFA) / a RSSSF põe um campeão por ano na coluna NPSL (blacks) da lista de campeões nacionais, mas diz que 'apparently were amateur regional leagues' / fica com escopo nacional por estar nessa lista, como topo do futebol negro da época, mas a região e o formato ficam a confirmar (os dois campeões são de Soweto) / antes, em 1961, a SABFA lançou uma 1ª NPSL que fechou no ano seguinte (SAHO), sem campeão nas fontes / o pacote rsa-1 NÃO a conta (decisão do Guilherme de 24/11)".
   Fonte: https://www.rsssf.org/tablesz/zafchamp.html

3. MANTER | rsa.csv | National Football League, South African Soccer League, Federation Professional League, National Professional Soccer League (1985-1995) | Já decidido na junção: as ligas do apartheid ficam como linhas próprias de divisão 1, cada uma o topo da sua federação, ao mesmo tempo. A sobreposição de 1959 a 1995 não é erro. Conferi o período da SASL: a en.wikipedia dá "formed in 1961", última temporada em 1967, e a FPL em 1969. Fica como está.
   Fonte: https://en.wikipedia.org/wiki/South_African_Soccer_League

##### Nomes de patrocinador e copas da liga

4. MANTER e CORRIGE | rsa.csv | Nedbank Cup | Fica o nome atual. Todos os nomes desde 1971 são de patrocínio (Life Challenge, Benson and Hedges, Mainstay, Bob Save Superbowl, ABSA, Nedbank). Não há nome neutro oficial: a en.wikipedia só a agrupa na caixa de navegação como "South African Cup". Mesmo caso da NBT Cup e da Texaco Cup.
   - Na observação, trocar "todos os nomes são de patrocínio" por "todos os nomes são de patrocínio, sem nome neutro oficial (a en.wikipedia a agrupa como South African Cup), por isso fica o atual".
   Fonte: https://en.wikipedia.org/wiki/Nedbank_Cup

5. MANTER e CORRIGE | rsa.csv | Carling Knockout Cup | Fica o nome atual. Todos os nomes desde 1982 são de patrocínio. A en.wikipedia só a chama de "League Cup" na caixa de navegação, e a RSSSF de "NSL/PSL League Cup Competition", que são descrições, não nomes.
   - Na observação, trocar "(todos de patrocínio)" por "(todos de patrocínio, sem nome neutro oficial, por isso fica o atual / a en.wikipedia a chama de League Cup)".
   - Na observação, trocar "/ sem edição de 2020 a 2022" por "/ sem edição de 2020 a 2022 / em 1996, ano de transição para a temporada de julho a junho, a Coca-Cola Cup teve uma fase de liga em turno único com 18 clubes (Coca Cola Challenge Cup na RSSSF), cujo 1º foi à CAF Champions Cup de 1997, e um mata-mata dos 16 primeiros / a RSSSF e o pacote rsa-1 não contam essa fase de liga como título nacional (decisão do Guilherme de 24/11)".
   Fonte: https://en.wikipedia.org/wiki/Carling_Knockout_Cup

6. MANTER e CORRIGE | rsa.csv | MTN 8 | Fica o nome atual. BP Top Eight, SAA Super Eight e MTN 8 são todos de patrocínio; "Top Eight" é só o formato (os 8 primeiros da liga). Não há nome neutro oficial.
   - Na observação, trocar "MTN 8 desde 2008 (patrocínio)" por "MTN 8 desde 2008 (todos de patrocínio, sem nome neutro oficial, por isso fica o atual / Top Eight é o formato) / lema Wafa Wafa".
   Fonte: https://en.wikipedia.org/wiki/MTN_8

7. REPETIDA e CORRIGE | rsa.csv | Castle Challenge (fica) e Sales House Cup (sai) | É a mesma competição listada duas vezes. A RSSSF tem duas listas: Sales House Cup (1971-1985, a de 1978 "known as 'Champions of Champions'") e Castle Champion of Champions Challenge (1971-1992, "various (unknown) official names" de 1974 a 1985). De 1975 a 1985 os campeões das duas listas são os mesmos, e a final de 1985 (Arcadia 2-1, 0-0) está nas duas. A en.wikipedia do Kaizer Chiefs chama o troféu de "Sales House Champ of Champs". Fica uma linha só, sem patrocinador no nome.
   - Sai a linha Sales House Cup.
   - A linha Castle Challenge muda de nome para Champion of Champions Challenge. Ela não tem slug nem partes; o id muda para rsa-nac-champion-of-champions-challenge.
   - Fica tipo supercopa, 1971 a 1992, extinto.
   - Observação nova inteira: "Champions of Champions / Sales House Champ of Champs / Castle Champion of Champions Challenge (RSSSF) / nomes de patrocínio: Sales House Cup até 1985, Panasonic Cup 1986, Ohlsson's Challenge Cup 1987-1989 e Castle Challenge 1990-1992 / UTC Super Team Competition 1971-1973 (com interrogação na RSSSF) / torneio de campeões da NPSL e depois da NSL / a RSSSF o lista duas vezes (Sales House Cup 1971-1985 e Castle Champion of Champions Challenge 1971-1992), com os mesmos campeões de 1975 a 1985 / de 1971 a 1973 as duas listas não batem: a confirmar se a Sales House desses anos era outra copa / formato e classificação a confirmar / não é o Champions of Champions Trophy da NFL (linha própria)".
   Fonte: https://www.rsssf.org/tablesz/zafcuphist.html

8. MANTER e CORRIGE | rsa.csv | UTC Bowl | Fica o nome, o único conhecido. A RSSSF a lista como "other NFL cup", entre as copas da NFL ("cups below are arranged according to responsible federation"), sem convite conhecido.
   - Na observação, trocar "UTC = United Tobacco Company (patrocínio) / formato a confirmar na RSSSF" por "UTC = United Tobacco Company / nome do patrocinador, o único conhecido / a RSSSF a lista entre as copas da NFL ('other NFL cup') / formato a confirmar".
   Fonte: https://www.rsssf.org/tablesz/zafcuphist.html

9. MANTER e CORRIGE | rsa.csv | Coca-Cola Shield | Fica o nome, o único conhecido. A RSSSF a lista entre as copas da NFL, com finais em 2 jogos.
   - Na observação, trocar "(patrocínio)" por "/ nome do patrocinador, o único conhecido (RSSSF: Coca Cola Shield (NFL))".
   Fonte: https://www.rsssf.org/tablesz/zafcuphist.html

10. NOVA | rsa.csv | Osman Spice Works Cup | A RSSSF a lista entre as copas da SASF/FPL, de 1985 a 1990, como 2ª copa da federação. É o mesmo caso da UTC Bowl (2ª copa da NFL), que ficou. Entra por coerência, com o formato a confirmar.
    `RSA;nacional;;Osman Spice Works Cup;;copa;1985;1990;extinto;2ª copa da Federation Professional League (FPL), ao lado da SASF Cup / nome do patrocinador (Osman Spice Works), o único conhecido / a RSSSF a lista entre as copas da SASF/FPL, sem os campeões de 1988 e 1989 / formato a confirmar / o pacote rsa-1 não conta a FPL;https://www.rsssf.org/tablesz/zafcuphist.html`

11. MANTER | rsa.csv | (copas fora: TNSC Trophy, Floodlight Bowl, Stylo Cup, Rogue Cup, Ohlsson Challenge, Ohlssons Cup, Mainstay League Cup de 1977; Carling Black Label Cup, Telkom Charity Cup, Iwisa Maize Meal Soccer Spectacular, Charity Spectacular, Vodacom Challenge) | Seguem fora. As primeiras têm de 1 a 3 edições, só com o campeão. As outras são exibição ou pré-temporada: a RSSSF diz da Carling Black Label Cup que era "an annual pre-season meeting between the two biggest clubs", com clubes votados em 2022. Mesma regra da AFC (pré-temporada e convite saem).
    Fonte: https://www.rsssf.org/tablesz/zafcuphist.html

##### Copas provinciais antes da liga nacional

12. CORRIGE | rsa.csv | O'Reilly Cup | fim: 1958. Entra por ter sido a copa principal da região antes da copa nacional (NFL Cup, 1959). Depois seguiu como copa amadora provincial ao lado do profissional, fora do corte (seção 1 e seção 3, item 3).
    - Observação nova inteira: "copa principal da Western Province FA (Cidade do Cabo) / principal copa da região até a copa nacional (NFL Cup, 1959) / fim = 1958, a temporada anterior / depois seguiu como copa amadora provincial, com campeões na RSSSF até 1986, fora do corte".
    Fonte: https://www.rsssf.org/tablesz/zafchamp.html

13. CORRIGE | rsa.csv | Transvaal Challenge Cup | fim: 1958. Mesmo caso.
    - Observação nova inteira: "copa principal da Transvaal FA ('their main competition', RSSSF) / troféu também chamado Ward and Salomons Cup / principal copa da região até a copa nacional (NFL Cup, 1959) / fim = 1958, a temporada anterior / depois seguiu como copa amadora provincial, com campeões na RSSSF até 1987, fora do corte".
    Fonte: https://www.rsssf.org/tablesz/zafchamp.html

14. CORRIGE | rsa.csv | Natal Challenge Cup | fim: 1958. Mesmo caso.
    - Observação nova inteira: "copa da Natal Football Association (Natal Cup, doada por E. L. St John Greaves em 1883) / principal copa da província até a copa nacional (NFL Cup, 1959) / fim = 1958, a temporada anterior / depois seguiu como copa amadora provincial, com último campeão conhecido em 1982 (RSSSF), fora do corte".
    Fonte: https://www.rsssf.org/tablesz/zafchamp.html

##### Ligas provinciais

15. CORRIGE | rsa.csv | Natal Football League | fim: 1968. Ela entra até quando alimentou a pirâmide. A en.wikipedia da NFL diz: "A promotion play-off for the Champions of the various State Leagues was introduced in 1962" e "An NFL Division II was established in 1969, with the Champions promoted to Division I". De 1969 em diante o acesso à NFL passou pela Division II, e não há fonte de que a liga de Natal desse vaga nela. O resto da vida amadora vai na observação.
    - situacao segue extinto.
    - Observação nova inteira: "liga da Natal Football Association, criada com ela em 1882 (4 clubes) / topo do futebol da província antes da liga nacional de 1959 / de 1962 a 1968 o campeão ia ao playoff de acesso à NFL entre os campeões das ligas provinciais (en.wikipedia, National Football League) / fim = 1968: com a NFL Division II de 1969, o acesso deixou de passar pelo playoff / depois seguiu como liga amadora provincial, com campeões na RSSSF até 1993 (Natal Premier League nos anos 1980 e 1990, a confirmar), fora do corte".
    Fonte: https://www.rsssf.org/tablesz/zafchamp.html

16. CORRIGE | rsa.csv | Transvaal League | fim: 1957. A RSSSF lista campeões de 1919 a 1957. O fim fica no último ano conhecido, antes da liga nacional.
    - Na observação, trocar "campeões conhecidos até 1957 / fim a confirmar na RSSSF" por "campeões na RSSSF de 1919 a 1957 (fim = o último ano conhecido)".
    Fonte: https://www.rsssf.org/tablesz/zafchamp.html

17. MANTER | rsa.csv | Western Province Senior League, Kimberley Senior League, East London Senior League, Frontier Challenge Shield, Bloemfontein Senior League, Orange Free State Challenge Cup, Port Elizabeth Senior League | Ficam como estão, com fim "?". A RSSSF só traz os anos até 1899 ou 1900. A Charity Cup e a Frontier Association Cup da Eastern Province e a Rand League de 1909 seguem sem linha (um ano só cada).
    Fonte: https://www.rsssf.org/tablesz/zafchamp.html

18. MANTER | rsa.csv | (ligas e copas das associações negras, indianas e mestiças antes de 1959: Johannesburg Bantu FA, Wemmer Cup, Robinson Cup, NRC Challenge Cup, Pretoria District FA Division One) | Seguem fora. São ligas e copas de cidade ou de distrito, que não foram o campeonato de fato do país nem davam vaga num nacional (seção 3, item 4). A RSSSF só tem dois anos da NRC Challenge Cup (1920 e 1932). O topo das comunidades fica nos torneios interprovinciais (decisões 19 a 21).
    Fonte: https://www.rsssf.org/tablesz/zafchamp.html

##### Torneios interprovinciais

19. CORRIGE | rsa.csv | Currie Cup | fim: 1990. A RSSSF tem página própria: "The Currie Cup, an inter-provincial competition, was first held in 1892 and last in 1990" (a lista vai até 1989).
    - Observação nova inteira: "torneio entre as seleções das associações provinciais (brancas), de 1892 a 1990 (a lista da RSSSF vai até 1989) / com a Rodésia desde 1959 e times de fora das províncias (Defence, SADF, Bunkers Hill) nos anos 1970 e 1980 / par da Moroka-Baloyi Cup (africanos) e da Sam China Cup (indianos)".
    - fonte: https://rsssf.org/tablesz/zafcurrie.html
    Fonte: https://rsssf.org/tablesz/zafcurrie.html

20. CORRIGE | rsa.csv | Moroka-Baloyi Cup | fim: 1955. A RSSSF tem página própria, com o último ano em 1955 (lista incompleta), e dá o organizador.
    - Observação nova inteira: "Bakers Cup 1932-1936 / torneio entre as seleções das comunidades africanas do Transvaal, do Estado Livre de Orange e de Natal, da South African African Football Association (SAAFA) / com times da Basutolândia (Lesoto) e da Bechuanalândia (Botsuana) / último ano na RSSSF: 1955 (lista incompleta) / par da Currie Cup (brancos) e da Sam China Cup (indianos)".
    - fonte: https://www.rsssf.org/tablesz/zafbaloyi.html
    Fonte: https://www.rsssf.org/tablesz/zafbaloyi.html

21. NOVA | rsa.csv | Sam China Cup | O torneio interprovincial das comunidades indianas, par da Currie Cup e da Moroka-Baloyi Cup, que já estão. A RSSSF tem página própria. Entra pela mesma regra das seleções estaduais. A Kajee Cup, citada pela frente, não aparece em nenhuma fonte e fica sem linha.
    `RSA;nacional;;Sam China Cup;;selecoes;1903;1973;extinto;torneio entre as seleções das comunidades indianas das províncias, da South African Indian Football Association (SAIFA) / de 1903 a 1973, com várias interrupções (sem edição em 1958, 1960 e 1970) / par da Currie Cup (brancos) e da Moroka-Baloyi Cup (africanos);https://rsssf.org/tablesz/zafchina.html`

##### Divisões de acesso

22. MANTER e CORRIGE | rsa.csv | NSL Second Division | Fica separada da National First Division. A en.wikipedia diz que "it became the new National First Division" em 1996, mas o artigo da NFD dá 1996 como fundação, e ninguém unifica os títulos (antecessora sem unificação, seção 4). O 2º nível da NPSL de 1978 a 1984 não ganha linha: a en.wikipedia só diz que o acesso "apparently still happened from a Second Level league structure, divided into whites/blacks/coloureds", sem nome.
    - Na observação, trocar "sucedida pela National First Division em 1996-97 (linha própria)" por "sucedida pela National First Division em 1996-97 (linha própria): a en.wikipedia diz 'it became the new National First Division', sem unificar os títulos / antes, de 1978 a 1985, o 2º nível ainda era separado por raça, sem nome nas fontes".
    Fonte: https://en.wikipedia.org/wiki/NSL_Second_Division

23. CORRIGE | rsa.csv | FPL Second Division | inicio: 1978. É o único ano com fonte: a página de 1978 da RSSSF traz "FPL - First Division" e "FPL - Second Division". O fim segue "?".
    - Na observação, trocar "a RSSSF traz a tabela de 1978 / anos a confirmar na RSSSF" por "a RSSSF só traz a tabela de 1978 (início = o único ano conhecido) / outros anos a confirmar".
    Fonte: https://www.rsssf.org/tablesz/zaf78.html

24. MANTER | rsa.csv | SAFA Second Division | Fica como está. O 3º nível antes de 1998 não aparece nas fontes e não ganha linha. A RSSSF confirma: "The provincial leagues form the third level of the South African league pyramid since 1998".
    Fonte: https://rsssf.org/tablesz/zafprovchamp.html

25. CORRIGE | rsa.csv | SAFA Regional League | O início segue vazio: a en.wikipedia não dá o ano.
    - Na observação, trocar "ano de início a confirmar na Wikipédia" por "ano de início não dito na en.wikipedia (a tabela por temporada só começa em 2016-17)".
    Fonte: https://en.wikipedia.org/wiki/SAB_Regional_League

26. MANTER | rsa.csv | (PSL Reserve League) | Sem linha. A en.wikipedia dá a PSL Reserve League como a própria DStv Diski Challenge, fundada em 2014, sub-21 até 2019/20 e sub-23 desde 2020/21. É base e sai (seção 1). Não há fonte de liga de reservas adulta antes.
    Fonte: https://en.wikipedia.org/wiki/PSL_Reserve_League

27. MANTER | rsa.csv | (internacionais com vizinhos) | Nada a passar para a frente da CAF: nenhuma fonte traz competição oficial de clubes da RSA só com um país vizinho.
    Fonte: https://www.rsssf.org/tablesz/zafcuphist.html

Nenhuma ABERTA.

Contas da frente: saem 2 linhas (Coca-Cola Challenge (1996) e Sales House Cup) e entram 2 (Osman Spice Works Cup e Sam China Cup). A África do Sul segue com 38 competições e 2 partes.

# Frente: Tanzânia e Zanzibar (tan-zan.csv)

#### CAF, bloco 1: decisões das dúvidas da frente Tanzânia e Zanzibar (tan-zan.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf1-rev\tanzan\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção": Zanzibar (ZAN) segue dentro.

As dúvidas da conferência sobre a Tanzânia e Zanzibar aparecem uma vez só:
- as duas ligas de divisão 1 (decisões 1 e 2);
- a liga de Dar es Salaam como local (decisão 3);
- a Mapinduzi Cup (decisão 4).

Conferi os outros brutos do bloco (caf, egy-sdn, mar, alg-tun, rsa, ang-cod, oeste), o afc.csv, o conmebol-mundo.csv e o ofc.csv. Nenhuma linha TAN ou ZAN se repete neles. A única competição com clubes tanzanianos lá é a CECAFA Club Championship (caf.csv), que é outra coisa.

Nenhuma decisão muda o nome de uma linha com slug (a Ligi Kuu Tanzania Bara, tan-1) nem cria parte. O único pacote é o tan-1. As duas linhas Ngao ya Jamii (TAN e ZAN) têm o mesmo nome, mas são de países diferentes e têm ids diferentes.

##### As duas ligas de divisão 1

1. MANTER | tan-zan.csv | Ligi Kuu Tanzania Bara | Fica como está: divisao 1, slug tan-1, nome sem mudança. A RSSSF dá o cabeçalho "national (mainland) league" desde 1965, e a en.wikipedia confirma National League (1965), First Division e Premier League desde 1997. O pacote tan-1 conta o campeão do continente em todos os anos, como a TFF e os clubes. Fontes: https://www.rsssf.org/tablest/tanzchamp.html e https://en.wikipedia.org/wiki/Tanzanian_Premier_League

2. MANTER | tan-zan.csv | Ligi ya Muungano | Fica linha própria, divisao 1, sem parte_de. Os títulos dela não contam como da Ligi Kuu Tanzania Bara: o pacote tan-1 conta o campeão do continente, e não há unificação. É uma competição à parte, a fase final entre o continente e Zanzibar (1982-2003), cancelada quando Zanzibar entrou na CAF em 2004. A sobreposição de duas divisao 1 é real, como nas ligas do apartheid. A observação já diz tudo isso. Fonte: https://www.rsssf.org/tablest/tanzchamp.html

##### A liga de Dar es Salaam

3. MANTER | tan-zan.csv | Dar es Salaam League | Fica com escopo local, uf 02 (TAN;02 já está em subdivisoes.csv), divisao 1 e fim 1964. Entra pela seção 3, item 4: foi o campeonato de fato de Tanganica (a RSSSF lista os campeões dela de 1921 a 1964 e começa a "national (mainland) league" em 1965). Só a 1ª divisão. O resto da vida dela, como liga regional, já está na observação, como manda a regra da copa antiga que deixou de ser a principal. Sem parte: o pacote tan-1 não a conta. É o mesmo tratamento pedido para a liga de Lagos (oeste.csv). Fonte: https://www.rsssf.org/tablest/tanzchamp.html

##### Torneios que ficaram fora

4. MANTER fora | tan-zan.csv | (Mapinduzi Cup, sem linha) | Segue fora. É da ZFF, mas é comemorativa: a 1ª edição, em 2004, comemorou os 40 anos da Revolução de Zanzibar, com 4 clubes, e a final é no dia da revolução (12/01). Os clubes são convidados, inclusive do Quênia, de Uganda, do Burundi, de Ruanda e do Sudão do Sul. Não dá vaga. Desde 2025 é de seleções. Pela regra da revisão da OFC e da AFC, torneio comemorativo e com convidados sai mesmo com organizador oficial. Fontes: https://www.rsssf.org/tablesz/zanzcuphist.html e https://en.wikipedia.org/wiki/Mapinduzi_Cup

5. MANTER fora | tan-zan.csv | (Muungano Cup, sem linha) | Segue fora. São 4 clubes convidados (2024 e 2025), do continente e de Zanzibar, sem classificação, comemorando a União. Mesmo que a TFF e a ZFF a tratem como oficial, a regra é a mesma da decisão 4. A en.wikipedia só a cita no quadro do futebol tanzaniano, sem artigo. Fontes: https://www.rsssf.org/tablesz/zanz2025.html e https://en.wikipedia.org/wiki/Football_in_Tanzania

6. MANTER fora | tan-zan.csv | (Tusker Cup, sem linha) | Segue fora. É troféu de patrocinador (cervejaria), e a edição de 2005 teve dois convidados do Quênia e de Uganda. A ligação com a Ngao ya Jamii já está na observação dela. Fonte: https://www.rsssf.org/tablest/tanzcuphist.html

7. MANTER fora | tan-zan.csv | (copas menores, sem linha) | Seguem fora a Higgynson, a Pall Mall e a Janmohamed Cup (anos 40), a Nargis (1950, só clubes de Tanga), a Healtho (1957), a Mwafrika (1958), a BIMA (1971, da seguradora estatal), a Ofuma (1976) e a AICC Cup (1987, com um clube da Zâmbia). A RSSSF só as dá como "cup tournaments held in colonial times" ou como copas de uma edição, sem organizador. Mesmo que as três dos anos 40 fossem copas da liga de Dar es Salaam, de liga de cidade só entra a 1ª divisão (revisão da AFC). O mesmo vale, em Zanzibar, para as copas coloniais da página da RSSSF (Darugar e Samachar de 1924, Kettles-Roy/Ziegler, Jinnah, Rankine e Crofton Cup), com poucos anos e sem organizador: não entram. Fontes: https://www.rsssf.org/tablest/tanzcuphist.html e https://www.rsssf.org/tablesz/zanzcuphist.html

##### Copas da Tanzânia

8. CORRIGE | tan-zan.csv | Taifa Cup | Fica com tipo selecoes. A RSSSF diz que a Taifa Cup é "contested by teams representing regions" e que é a continuação da Sunlight Cup. Na Sunlight Cup alguns representantes foram escolas (Tabora Boys School), não clubes. Na observação, trocar o trecho "a RSSSF chama a Sunlight Cup de torneio para clubes de 8 províncias, mas os vencedores são províncias (a confirmar)" por "a RSSSF chama a Sunlight Cup de torneio para clubes de 8 províncias, mas os representantes eram das províncias (alguns, escolas, como a Tabora Boys School) e diz que a Taifa Cup, continuação dela, é disputada por times que representam as regiões". Fonte: https://www.rsssf.org/tablest/tanzcuphist.html

9. MANTER | tan-zan.csv | Federation Cup | Fica uma linha só com a FAT Cup (1967-2002), e a Nyerere Cup segue em linha própria. A RSSSF trata a Federation Cup como a continuação da FAT Cup. As duas são só de clubes do continente, e Zanzibar tem a própria copa desde 2004. A en.wikipedia (Tanzania FA Cup) põe a Nyerere Cup, que tinha clubes de Zanzibar, como antecessora, mas sem unificação oficial. A observação já cita as duas versões. Fontes: https://www.rsssf.org/tablest/tanzcuphist.html e https://en.wikipedia.org/wiki/Tanzania_FA_Cup

##### A pirâmide do continente

10. MANTER | tan-zan.csv | Championship | Ficam o início 1997, o nome e a nota "a confirmar". A en.wikipedia confirma que a 1ª divisão virou Premier League em 1997. A data da troca de First Division League para Championship não aparece nas fontes: a en.wikipedia lista as temporadas de 2013/14 a 2016/17 como First Division League, e o Daily News fala da NBC Championship em 09/2023. O "começo dos anos 2020" da observação fica. Fontes: https://en.wikipedia.org/wiki/Tanzanian_Championship_League e https://en.wikipedia.org/wiki/Tanzanian_Premier_League

11. MANTER | tan-zan.csv | First League | Fica como está, com o início 1997 a confirmar. A en.wikipedia (Tanzanian First League) dá o 3º nível, Ligi Daraja la Pili, com acesso à Championship e rebaixamento à Regional Champions League. Fonte: https://en.wikipedia.org/wiki/Tanzanian_First_League

12. MANTER | tan-zan.csv | Regional Champions League | Fica como está, com o início 1998 a confirmar. Fonte: https://en.wikipedia.org/wiki/Football_in_Tanzania

13. MANTER | tan-zan.csv | (Second League, sem linha) | Não entra linha nova. O quadro da en.wikipedia só tem a Premier League, a Championship, a First League e a Regional Champions League (e ligas de base, que não entram). O nome Second Division League na en.wikipedia é o antigo da First League, não um nível a mais. Fonte: https://en.wikipedia.org/wiki/Football_in_Tanzania

14. MANTER | tan-zan.csv | Ligi ya Mkoa | Fica uma linha regional, divisao 5, com o início vazio. O nível antes de 1997 não está nas fontes. Hoje é o 5º nível, então fica pela seção 3, item 1. As ligas de distrito (6º nível) seguem fora. Fonte: https://en.wikipedia.org/wiki/Football_in_Tanzania

##### Zanzibar

15. MANTER | tan-zan.csv | Ligi Kuu ya Zanzibar | As zonas de Unguja e de Pemba seguem como fases da liga, só na observação. A RSSSF não dá nenhum ano em que o título fosse uma final entre os campeões das duas ilhas. A 1ª edição (1926, 9 clubes) e a exclusão das mini-ligas de 2011 e 2012 batem com a RSSSF. Fonte: https://www.rsssf.org/tablesz/zanzchamp.html

16. MANTER | tan-zan.csv | Ligi Daraja la Kwanza | A pirâmide de Zanzibar fica com 2 níveis. A RSSSF não cita níveis abaixo da 1ª divisão, e não há fonte para uma linha nova. A observação já diz "a confirmar". Fonte: https://www.rsssf.org/tablesz/zanz2015.html

17. MANTER | tan-zan.csv | Zanzibar FA Cup | O nome fica. A RSSSF usa "FA of Zanzibar Cup" e confirma a 1ª edição em 1926, com 9 clubes da cidade de Zanzibar. Os outros nomes já estão na observação. Fonte: https://www.rsssf.org/tablesz/zanzcuphist.html

##### Os nomes

18. MANTER | tan-zan.csv | (todas as linhas) | Os nomes ficam como estão. O suaíli e o inglês são línguas oficiais da Tanzânia, e a TFF usa as duas formas. O suaíli fica onde é o nome atestado (Ligi Kuu Tanzania Bara, Ligi ya Muungano, Ligi Kuu ya Zanzibar, Ngao ya Jamii). O inglês da TFF fica onde é o nome usado (Championship, First League, Regional Champions League, Federation Cup). Os patrocinadores (NBC, Vodacom, Azam, CRDB, PBZ, Grand Malt) já estão fora dos nomes, só nas observações. Fonte: https://en.wikipedia.org/wiki/Football_in_Tanzania

Total: 18 decisões (1 CORRIGE, 17 MANTER). Nenhuma ABERTA.

# Frente: Angola e RD Congo (ang-cod.csv)

#### CAF, bloco 1: decisões das dúvidas da frente Angola e RD Congo (ang-cod.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf1-rev\angcod\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". Nenhuma das 5 partes da junção é de Angola ou da RD Congo.

As dúvidas da conferência sobre ANG e COD são as mesmas das da frente e aparecem uma vez só:
- a Coupe du Congo de 1964-1989 e 1992-1997 (decisões 1 a 3);
- o par Distrital e Provincial de Luanda e de Benguela, com a EPFKIN para comparar (decisões 4 a 6).

Conferi os outros brutos do bloco (caf, egy-sdn, mar, alg-tun, rsa, tan-zan, oeste), o afc.csv, o conmebol-mundo.csv, o ofc.csv, o bel.csv e o por.csv. Nenhuma linha ANG ou COD se repete neles, e nenhum tem o Stanley Pool nem o Kivu colonial.

Nenhuma decisão muda o nome de uma linha. A Linafoot Ligue 1 (slug cod-1) e o Girabola (slug ang-1) só mudam de observação (a Ligue 1, na decisão 1).

##### A Coupe du Congo e o campeonato nacional

1. CORRIGE | ang-cod.csv | Linafoot Ligue 1 | Só a observação. A Coupe du Congo NÃO vira parte (opção a da conferência).
   - Motivo: a RSSSF lista a Coupe du Congo/Zaïre numa linha só de 1964 a 2025 e diz que ela "also served as the national championship" de 1964 a 1989 e de 1992 a 1997. A en.wikipedia diz o mesmo. Os títulos desses anos contam nas duas: como campeão nacional (cod-1) e como copa. Uma parte esconderia a copa, que segue viva desde 1998.
   - Trocar o trecho "(linha da Coupe du Congo, parte deste campeonato nesses anos)" por "(a Coupe du Congo, linha própria e não parte: esses títulos contam também como de copa)".
   Fonte: https://www.rsssf.org/tablesz/zairecuphist.html

2. CORRIGE | ang-cod.csv | Coupe du Congo | Só a observação. Fica copa, de 1964 a atual, sem parte_de.
   - Trocar o trecho "copa nacional desde 1998" por "copa nacional desde 1998 / a RSSSF e a en.wikipedia contam as edições de 1964 a 1997 também como da copa, numa lista só desde 1964 (a en.wikipedia começa em 1958, com a Coupe de l'ARSC, linha própria) / não é parte da Linafoot Ligue 1: os títulos desses anos contam nas duas linhas".
   Fonte: https://en.wikipedia.org/wiki/Coupe_du_Congo_(DR_Congo)

3. CORRIGE | ang-cod.csv | Coupe de l'ARSC | Só a observação. Fica linha própria, COD, nacional.
   - A en.wikipedia diz que a copa foi rebatizada Coupe du Congo em 1964 e põe 1958 na lista dela. A RSSSF a lista à parte, com 1960 a 1963 sem edição, e o organizador mudou (a ARSC colonial, depois a FASCO). É antecessora sem unificação oficial (seção 4).
   - Fica COD, e não CAF: a edição de 1958, a única terminada, só teve clubes do Congo Belga. Os de Usumbura só jogaram a de 1959, que não acabou.
   - Acrescentar no fim da observação: " / a en.wikipedia a dá como a mesma copa, rebatizada Coupe du Congo em 1964, mas a RSSSF a lista à parte (sem edição de 1960 a 1963) e o organizador mudou: antecessora sem unificação da Coupe du Congo".
   Fonte: https://en.wikipedia.org/wiki/Coupe_du_Congo_(DR_Congo)

##### Distrital e Provincial: o critério

4. MANTER | ang-cod.csv | Campeonato Distrital de Luanda | Fica separado do Campeonato Provincial de Luanda.
   - Critério para as duas (Angola e RD Congo): uma linha só quando uma fonte dá uma lista única e seguida do mesmo organizador. Linhas separadas quando nenhuma fonte dá essa lista.
   - Em Angola não há lista assim. A RSSSF só tem o campeonato da colônia (1941-1975) e o Girabola (desde 1979). Não lista nenhum campeão distrital nem provincial. A FAF só nasceu em 1979, e há um vazio de 1975 a 1978. Os provinciais de hoje contam as edições de novo: a RSSSF chama o do Huambo de 2025/26 de "5th edition".
   - Acrescentar no fim da observação: " / com 1ª e 2ª divisões distritais (RSSSF, 1954) / linha separada do provincial de hoje porque nenhuma fonte dá uma lista única dos dois".
   Fonte: https://rsssf.org/tablesa/ango54.html

5. MANTER | ang-cod.csv | Campeonato Distrital de Benguela | Fica separado do Campeonato Provincial de Benguela, pelo critério da decisão 4. Acrescentar no fim da observação: " / linha separada do provincial de hoje porque nenhuma fonte dá uma lista única dos dois".
   Fonte: https://www.rsssf.org/tablesa/angochamp.html

6. MANTER | ang-cod.csv | Entente Provinciale de Football de Kinshasa | Fica uma linha só, com o Championnat de Léopoldville colonial. A RSSSF dá uma lista única e numerada (edições 1 a 106) de 1917/18 a 2023/24. É o caso de "lista única" do critério. A RSSSF também diz que ela correu ao lado do campeonato nacional até 2011 e que, desde 2011/12, é liga de nível de baixo. Isso já está na observação.
   Fonte: https://www.rsssf.org/tablesz/zaire-regchamp.html

##### As ligas provinciais das duas

7. MANTER | ang-cod.csv | (as 18 linhas Campeonato Provincial de ..., de Bengo a Zaire) | Ficam todas, com divisao 3. Na África, a pirâmide da federação entra mesmo amadora. Elas mandam o campeão ao Campeonato Nacional da 2ª Divisão e recebem os rebaixados do Girabola. O início fica vazio: as fontes não dão o ano. Em 2025/26, a RSSSF só tem a fase de liga de 9 províncias (Bengo, Bié, Cabinda, Cunene, Huambo, Huíla, Cuanza Sul, Malanje e Lunda Sul). As outras mandaram representantes à 2ª divisão. Fica a situação ativo.
   Fonte: https://www.rsssf.org/tablesa/ango2026.html

8. CORRIGE | ang-cod.csv | Campeonato Provincial de Huambo | Só a observação. Trocar o trecho "início a confirmar" por "início a confirmar (a RSSSF chama o de 2025/26 de 5ª edição, contagem nova)".
   Fonte: https://www.rsssf.org/tablesa/ango2026.html

9. MANTER | ang-cod.csv | (as 11 linhas Ligue de Football ... e a Entente Provinciale de Football de Kinshasa) | Ficam com divisao 3, com os códigos das províncias de antes de 2015. A fr.wikipedia (2024) diz que o futebol segue com as 11 ligas antigas. Não achei liga provincial nova (Haut-Katanga, Lualaba) na RSSSF: as listas seguem pelas 11 antigas.
   Fonte: https://fr.wikipedia.org/wiki/Structure_pyramidale_des_ligues_de_football_en_r%C3%A9publique_d%C3%A9mocratique_du_Congo

10. MANTER | ang-cod.csv | (supertaças e taças provinciais de Angola) | Seguem fora, sem linha. Angola tem 18 províncias (21 desde 2024), um caso de subdivisões numerosas: entra só a copa principal de cada uma. A RSSSF não tem taça provincial à parte. O que há é a fase provincial da Taça de Angola, que é fase da copa nacional. As supertaças provinciais (Abreu Leal no Bengo, João Custódio da Silva no Bié, Hélio Machado Lafayette no Cuanza Sul) são supercopas, não a copa principal. Os torneios de abertura (pré-temporada) e o Torneio Quadrangular da Polícia (convite) também ficam fora.
   Fonte: https://www.rsssf.org/tablesa/ango2026.html

11. MANTER | ang-cod.csv | (províncias novas de Angola de 2024) | Icolo e Bengo, Cuando, Cubango e Moxico Leste ficam só na observação das províncias de onde saíram. Em 2025/26, a RSSSF só as cita na fase provincial da Taça (Icolo e Bengo) e na nota da 2ª divisão (as outras três), sem campeonato provincial próprio. Quando houver um, entram como linha nova.
   Fonte: https://www.rsssf.org/tablesa/ango2026.html

12. MANTER | ang-cod.csv | Campeonatos Distritais de Angola | Fica a linha de conjunto, regional, com divisao 1. É um nível histórico, numa linha só, como a regra da AFC manda. A RSSSF diz que de 1922 a 1940 só havia os campeonatos distritais, mas não lista os campeões. Uma linha por distrito precisaria de fonte que não existe.
   Fonte: https://www.rsssf.org/tablesa/angochamp.html

13. MANTER | ang-cod.csv | (divisões abaixo dos provinciais de Angola) | Sem linha nova. Nenhuma fonte confirma uma 2ª divisão provincial ou ligas municipais com acesso. A "1ª Divisão" da Lunda Sul de 2025/26 é o próprio campeonato provincial. Isso já está na observação dela.
   Fonte: https://www.rsssf.org/tablesa/ango2026.html

##### Datas de Angola

14. MANTER | ang-cod.csv | Taça de Angola | Fica com início em 1982. A RSSSF dá as finais de 1980 e 1981 como não oficiais. A en.wikipedia começa em 1981, com Huíla x Malanje, que podem ser seleções provinciais. A divergência já está na observação.
   Fonte: https://www.rsssf.org/tablesa/angocuphist.html

15. MANTER | ang-cod.csv | Campeonato Nacional da 2ª Divisão | Fica com início em 1980, como a pt.wikipedia (1º vencedor, o Petro do Huambo). A numeração da RSSSF (2025/26 é a XXXXIII edição) cabe nesse início com os anos sem edição. A divergência já está na observação.
   Fonte: https://pt.wikipedia.org/wiki/Campeonato_Nacional_da_2.%C2%AA_Divis%C3%A3o_de_Seniores

16. MANTER | ang-cod.csv | Campeonato Provincial da 2ª Divisão | Fica, com início vazio e fim em 1974. A RSSSF só dá a temporada de 1973/74 (o campeão, Recreativo da Jamba, e a final de 12/01/1975). Era nacional: a final juntou clubes de Luanda e do Huambo.
   Fonte: https://www.rsssf.org/tablesa/angochamp.html

##### Era colonial da RD Congo e os torneios de dois países

17. NOVA | caf.csv | Stanley Pool Championship | Liga dos clubes europeus de Léopoldville e de Brazzaville. Pela regra do bloco, o que juntava dois países de hoje vai com pais CAF. Era o topo dos clubes europeus das duas cidades. Os africanos de Léopoldville jogavam o campeonato que é hoje a EPFKIN. O pacote cgo-1 já o deixa de fora, e o cod-1 também não o conta. O bloco do Congo não deve repetir a linha.
   `CAF;internacional;;Stanley Pool Championship;;liga;1923;1950;extinto;Championnat du Stanley Pool / organizado pela Fédération de Football Association du Pool entre os clubes europeus de Léopoldville (hoje Kinshasa, Congo Belga) e de Brazzaville (Congo Francês), as duas cidades do Pool Malebo / talvez também clubes de Cabinda / topo dos clubes europeus das duas cidades na era colonial (os clubes africanos de Léopoldville jogavam o campeonato hoje da EPFKIN, linha COD) / pais CAF porque juntava dois países de hoje / os pacotes cod-1 e cgo-1 não o contam / formato a confirmar;https://www.rsssf.org/tabless/stanleypool.html`

18. NOVA | caf.csv | Stanley Pool Cup | A copa da mesma federação, de 1928 a 1938. Fica pela mesma regra.
   `CAF;internacional;;Stanley Pool Cup;;copa;1928;1938;extinto;Coupe du Stanley Pool / organizada pela Fédération de Football Association du Pool entre os clubes europeus de Léopoldville (hoje Kinshasa) e de Brazzaville / talvez também clubes de Cabinda / 1933 sem vencedor / pais CAF porque juntava dois países de hoje / copa do Stanley Pool Championship (linha própria);https://www.rsssf.org/tabless/stanleypoolcup.html`

19. SAI | ang-cod.csv | (Coupe de Noël de Brazzaville-Léopoldville) | Segue fora, sem linha. A Wikipédia não tem artigo e a RSSSF não dá o organizador. Só tem as edições de 1953 e 1954 ("possibly later"), com clubes africanos das duas cidades. Pelo nome e pela data, é um torneio festivo de Natal, sem critério de vaga conhecido. Torneio comemorativo sai.
   Fonte: https://www.rsssf.org/tabless/stanleypool.html

20. NOVA | caf.csv | Championnat de l'Est | A liga colonial do Kivu, com clubes de Costermansville (hoje Bukavu) e de Usumbura (hoje Bujumbura, Burundi). Pela regra do bloco, vai com pais CAF. Era o topo regional, como o Championnat du Katanga, que já está em ang-cod.csv. O pacote bdi-1 começa em 1963 e o cod-1 em 1964, e nenhum dos dois o conta. O bloco do Burundi não deve repetir a linha.
   `CAF;internacional;;Championnat de l'Est;;liga;1946;1959;extinto;Championnat du Kivu / liga colonial do Kivu (Congo Belga), com clubes de Costermansville (hoje Bukavu, RD Congo) e de Usumbura (hoje Bujumbura, Burundi, então Ruanda-Urundi) / campeões de 1946 a 1949 desconhecidos, conhecidos até 1958/59 / 1959/60 abandonado (independência) / topo regional da era colonial / pais CAF porque juntava dois países de hoje / os pacotes cod-1 e bdi-1 não o contam;https://www.rsssf.org/tablesz/zaire-regchamp.html`

21. SAI | ang-cod.csv | (Coupe du Bas Congo de 1935) | Segue fora, sem linha. Teve uma edição só. A RSSSF também a chama de Championnat Matadi-Boma-San Salvador e diz que foi organizada por um clube, a Association Sportive de Matadi, com clubes europeus e um de São Salvador do Congo (hoje M'banza Kongo, Angola). Torneio de clube, sem federação, sai. A observação da Ligue de Football du Kongo Central já cita o torneio.
   Fonte: https://www.rsssf.org/tablesz/zaire-regchamp.html

22. MANTER | ang-cod.csv | (Jeux Congolais/Zaïrois) | Seguem fora, sem linha. Foram três edições (1967, 1972 e 1974) do futebol dentro de jogos multiesportivos. A de 1967 foi entre seleções. É o mesmo caso dos National Games do Paquistão, que saíram no bloco 3 da AFC.
   Fonte: https://www.rsssf.org/tablesz/zairecuphist.html

23. CORRIGE | ang-cod.csv | Championnat du Katanga | O palmarès da RSSSF começa em 1914. A Ligue de Football du Katanga é de 1911.
   - inicio: 1914.
   - Na observação, trocar o trecho "campeões conhecidos de 1925 a 1960" por "palmarès da RSSSF de 1914 a 1960: campeões de 1914 a 1924 desconhecidos (em 1914 a Coupe Pieters, em 1918 a liga com a Coupe du Chemin de Fer), conhecidos de 1925 a 1960".
   Fonte: https://www.rsssf.org/tablesk/katanga.html

24. CORRIGE | ang-cod.csv | Coupe Gillet | Fica, porque a RSSSF a chama de a maior competição do Katanga nos anos 1950. A fonte não dá nenhum ano.
   - fim: ?
   - Na observação, trocar o trecho "período a confirmar" por "a RSSSF só a cita nos anos 1950, sem lista de anos: início e fim a confirmar". As outras copas da liga (Buttgenbach, só 1957, e Challenge Cup, só 1957) e as dos anos 1930 (Croix Bleue, Brasseries du Katanga) seguem fora: só têm um ou dois anos citados.
   Fonte: https://www.rsssf.org/tablesk/katanga.html

25. CORRIGE | ang-cod.csv | Division 1 des Ententes Urbaines | Só a observação. As ligas de cidade não ganham linha própria. Pela regra 4, só entraria a 1ª divisão de uma liga de cidade que foi o campeonato do país ou que dava vaga direta no nacional, e a fonte não mostra isso.
   - Trocar o trecho "algumas ligas de cidade (Lubumbashi, Matadi, Bukavu) têm listas de campeões desde os anos 1950" por "algumas ligas de cidade têm listas de campeões na RSSSF: Lubumbashi (1947-2009), Matadi (1950-2020/21), Bukavu (1952-2008/09) e Mbuji-Mayi (1966-2016/17) / sem linha própria: nunca foram o campeonato do país, e a fonte não mostra vaga direta delas no nacional".
   Fonte: https://www.rsssf.org/tablesz/zaire-regchamp.html

26. MANTER | ang-cod.csv | Coupe de l'Indépendance | Fica. O organizador não está em nenhuma fonte aberta, e isso já está na observação ("organizador a confirmar"). Ela era a copa ao lado da Coupe du Zaïre, que nesses anos era o campeonato, e dava vaga na Super Coupe du Zaïre de 1994 e 1995.
   Fonte: https://www.rsssf.org/tablesz/zairecuphist.html

# Frente: Mali, Costa do Marfim e Nigéria (oeste.csv)

#### CAF, bloco 1: decisões das dúvidas da frente Mali, Costa do Marfim e Nigéria (oeste.csv) (29/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". Nenhuma das 5 partes da junção é desta frente.

As dúvidas da conferência sobre MLI, CIV e NGA são as mesmas da frente e aparecem uma vez só:
- os 8 Championnats Régionaux do Mali como partes da Deuxième Division (decisão 1);
- o Championnat du District de Bamako de 1966 a 1980 (decisões 3 e 4);
- a Lagos League e a Mulford Cup com escopo estadual (decisões 9 e 10);
- a Amachree Gold Cup de 1971 em divisão 1 (decisão 11).

Conferi os outros brutos do bloco (caf, egy-sdn, mar, alg-tun, rsa, tan-zan, ang-cod), o afc.csv, o conmebol-mundo.csv e o ofc.csv. Nenhuma linha MLI, CIV ou NGA se repete neles. A Coupe de l'A.O.F. já está no caf.csv (decisão 8).

Nenhuma decisão muda o nome de uma linha com slug (a Ligue 1 do Mali, mli-1; a Ligue 1 da Costa do Marfim, civ-1; a Nigeria Premier Football League, nga-1) nem o de um pai de parte. Na Ligue 1 do Mali só muda um trecho da observação (decisão 4).

##### Mali: os campeonatos regionais e o 2º nível

1. MANTER | oeste.csv | Championnat Régional de Kayes, Championnat Régional de Koulikoro, Championnat Régional de Sikasso, Championnat Régional de Ségou, Championnat Régional de Mopti, Championnat Régional de Tombouctou, Championnat Régional de Gao, Championnat Régional de Kidal | Conferência (partes de confiança média) e frente. Ficam como linhas próprias, com divisao 2 e sem parte_de.
   - A RSSSF divide o 2º nível em duas fases: "Regional Stage" (uma liga por Ligue Régionale de Football) e "Tournoi de Montée" (a fase final, em dois grupos, em Bamako e em Bougouni em 2025/26).
   - O título de cada uma é da região, não da Deuxième Division. Pelo critério de partes, não vira parte.
   - Precedente: os campeonatos das voblasts da Belarus, fase regional da Druhaya Liga, ficaram como linhas próprias, com a divisão da liga e sem parte_de (europa-bloco5-decisoes.md, decisão 1).
   Fonte: https://www.rsssf.org/tablesm/mali2026.html

2. CORRIGE | oeste.csv | Deuxième Division | Só a observação. O início fica vazio.
   - Trocar "Second Level / Tournoi de Montée (fase final)" por "Second Level / Championnat National de 2ème Division (RSSSF, 1999/2000) / Tournoi de Montée (fase final)".
   - Trocar "/ início a confirmar na RSSSF" por "/ atestada desde 1999/2000 (RSSSF mali00: promovidos e playoff de acesso com os vices dos dois grupos), início a confirmar nas páginas da RSSSF de 1981 a 1999 / a RSSSF divide o 2º nível em Regional Stage (os campeonatos regionais e o do Distrito de Bamako, linhas próprias sem parte_de, porque o título é da região, como as voblasts da Belarus) e Tournoi de Montée".
   Fonte: https://www.rsssf.org/tablesm/mali00.html

##### Mali: o Distrito de Bamako e o título de 1966 a 1979

3. CORRIGE | oeste.csv | Championnat du District de Bamako | Conferência e frente. Fica linha própria, estadual (BKO), com divisao 2 (o nível de hoje), início 1966 e sem parte_de.
   - Não vira parte da Ligue 1: a liga segue ativa no 2º nível, e a parte esconderia esse papel. Precedente: a Dhaka First Division League ficou sem parte_de, com os anos que o pacote conta na observação, porque seguiu em outro nível (afc-bloco3-decisoes.md, Bangladesh, decisão 2; como a Liga Leumit).
   - Não vira parte da Deuxième Division, pela decisão 1.
   - As fontes não dizem se o título disputado só entre os clubes de Bamako (1966-1979) é a mesma competição que a liga do distrito de hoje. A RSSSF só diz "titles before 1980 apparently were contested between clubs from Bamako only". O pacote mli-1 chama as edições de 1966 a 1979 de "Championnat de Bamako" e a de 1980 já de "Championnat National Première Division". Não fica ABERTA porque as duas hipóteses dão as mesmas linhas: esses anos já estão na Ligue 1. A dúvida vai na observação.
   - Observação nova inteira: "liga da Ligue de Football du District de Bamako (Ligue Régionale de Football de Bamako na RSSSF) / de 1966 a 1979 o título nacional era disputado só entre os clubes de Bamako ('apparently', RSSSF): o pacote mli-1 conta esses anos como Championnat de Bamako, dentro da Ligue 1 (linha própria, que já começa em 1966) / sem parte_de, porque a linha segue ativa no 2º nível (como a Dhaka First Division League) / as fontes não dizem se o campeonato de 1966-1979 é a mesma competição da liga do distrito de hoje: se não for, o início fica vazio e as duas frases anteriores saem / hoje a fase regional do 2º nível (em 2025/26, Poules A e B e Carré d'As), com vaga no Tournoi de Montée da Deuxième Division".
   Fontes: https://www.rsssf.org/tablesm/malichamp.html e https://www.rsssf.org/tablesm/mali2026.html

4. CORRIGE | oeste.csv | Ligue 1 (MLI, slug mli-1) | Consequência da decisão 3. O nome não muda. Na observação, trocar "de 1966 a 1980 o título era disputado só entre os clubes de Bamako (linha Championnat du District de Bamako), desde 1980/81 nacional" por "de 1966 a 1979 o título era disputado só entre os clubes de Bamako (Championnat de Bamako no pacote, 'apparently' na RSSSF, a mesma competição da linha Championnat du District de Bamako a confirmar), desde 1980/81 nacional".
   Fonte: https://www.rsssf.org/tablesm/malichamp.html

5. MANTER | oeste.csv | Championnat Régional de Kayes ... Championnat Régional de Kidal (início vazio); e as regiões novas (Ménaka, Taoudénit e as outras criadas depois de 2016) | Frente. O início fica vazio, porque a RSSSF não dá a 1ª edição. As regiões novas não ganham linha: a RSSSF de 2025/26 só traz as 9 Ligues Régionales (as 8 regiões e Bamako).
   Fonte: https://www.rsssf.org/tablesm/mali2026.html

##### Mali: copas que ficaram fora da lista

6. NOVA | oeste.csv | Coupe de la FEMAFOOT | Frente. Entra pela seção 3, item 2 (copa da federação). A RSSSF a lista com título próprio e uma edição, e o nome diz que é da FEMAFOOT. Nada indica que seja comemorativa ou de convite: os finalistas são clubes de Koulikoro e de Kayes.
   `MLI;nacional;;Coupe de la FEMAFOOT;;copa;1999;1999;extinto;copa da Fédération Malienne de Football (FEMAFOOT, pelo nome) com uma edição só conhecida, em 1999 (final AS Nianan de Koulikoro x AS Sigui de Kayes) / formato e motivo não citados na RSSSF / sem relação conhecida com a Coupe du Mali;https://www.rsssf.org/tablesm/malicuphist.html`
   Fonte: https://www.rsssf.org/tablesm/malicuphist.html

7. MANTER (fora, sem linha) | oeste.csv | Coupe Baba Cissouma, Coupe des Anciens Combattants, Coupe Dossolo Traoré, Coupe du Gouverneur Louveau | Frente. Ficam fora.
   - A Coupe Baba Cissouma (2016-2019) é "for lower level clubs Bamako and Kati" (RSSSF): só clubes de baixo de duas cidades, fora da pirâmide da federação, e com nome de pessoa.
   - As três coloniais têm uma edição cada (1959, 1949/50 e 1952/53) e nenhum organizador citado. A copa da colônia já está na linha Coupe du Soudan Français.
   Fonte: https://www.rsssf.org/tablesm/malicuphist.html

8. MANTER | caf.csv | Coupe de l'A.O.F. | Frente (recado para a frente da CAF). A copa já está no caf.csv, com pais CAF (1947-1960). Nada a fazer no oeste.csv.
   Fonte: https://rsssf.org/tablesa/aof.html

##### Nigéria: Lagos

9. CORRIGE | oeste.csv | Lagos League | Conferência e frente. Passa a escopo local. O uf LA continua, e o código já existe em subdivisoes.csv. É a liga da cidade, como a Dar es Salaam League (tan-zan.csv), e entra pela seção 3, item 4, porque foi o campeonato de fato do país: a RSSSF a põe no início da lista de campeões da Nigéria.
   - escopo: local.
   - fim: 1970, o ano anterior à Amachree Gold Cup (1971), a 1ª disputa nacional do título. A Dar es Salaam League também termina no ano anterior à liga nacional. A RSSSF cita títulos até 1956.
   - situacao: extinto (não muda).
   - Observação nova inteira: "liga de Lagos da Lagos Amateur Football Association (depois Lagos and District Amateur Football Association, LDAFA) / formada em 1930 ou 1931 (outra fonte dá o 1º título em 1923, que a RSSSF atribui à Lagos City Cup) / liga da cidade, o campeonato de fato da Nigéria antes da disputa nacional (a RSSSF a põe no início da lista de campeões do país) / seções sênior e júnior unidas em 1940, em 1945 três divisões sem acesso nem rebaixamento entre elas (só a 1ª aqui) / títulos conhecidos até 1956 (o Railway ganhou 9 entre 1943 e 1956) / fim no ano anterior à Amachree Gold Cup (1971), como a Dar es Salaam League / depois, liga do estado de Lagos, fora do corte (6º nível) / o pacote nga-1 não a conta / a copa da cidade (Lagos War Memorial Cup, depois Mulford Cup, 1918-1952) e o Roger Shield da liga (1948-1956) ficam fora, pela regra das ligas de cidade".
   Fontes: https://www.rsssf.org/tablesn/nigchamp.html e https://rsssf.org/tablesn/nig31.html

10. SAI | oeste.csv | Mulford Cup | Conferência e frente. É a copa da cidade de Lagos: "the equivalent of the FA Cup for Lagos football", diz a RSSSF. Com Lagos como local, a seção 3, item 4, só deixa entrar a 1ª divisão da liga da cidade. Ela não foi a copa principal do país: antes de 1945 cada província tinha os seus troféus (decisão 13). A Governor's Cup de 1945, a 1ª copa nacional, já está na linha Federation Cup. A Mulford Cup fica citada na observação da Lagos League (decisão 9).
    Fonte: https://www.rsssf.org/tablesn/nigcuphist.html

##### Nigéria: a Amachree Gold Cup e as divisões

11. CORRIGE | oeste.csv | Amachree Gold Cup | Conferência e frente. Fica linha própria, com divisao 1, tipo liga e sem parte_de. Ela deu o título nacional de 1971: a RSSSF o conta, e o pacote nga-1 não. O formato de mata-mata tem precedente: o His Majesty's League (KSA) e o Mongolian National Championship são campeonatos nacionais decididos em mata-mata e estão com tipo liga e divisao 1.
    - Observação nova inteira: "torneio nacional de clubes de 1971, em mata-mata ad hoc de 8 clubes (Lagos, Onikan, 1 a 15/03/1971), jogado para escolher o clube da Nigéria na Copa dos Campeões da África (RSSSF) / organizador não citado / o campeão foi o Rangers International / a RSSSF o conta na lista de campeões, o pacote nga-1 não / tipo liga e divisão 1 por ser a disputa do título nacional, como outros campeonatos nacionais em mata-mata / antecessor da National League (1972), sem unificação com a Nigeria Premier Football League".
    Fonte: https://www.rsssf.org/tablesn/nig72.html

12. MANTER | oeste.csv | Nigeria Nationwide League Division Three | Frente. O início fica vazio. A en.wikipedia (Nigerian football league system) não dá o ano de criação das divisões da Nationwide League, e a Division Three não tem artigo próprio.
    Fonte: https://en.wikipedia.org/wiki/Nigerian_football_league_system

13. MANTER (fora, sem linha) | oeste.csv | Comet Cup, UNAFRICO Cup, Pilot Cup, Trenchard Cup, Beverley Cup, Thermogene Cup, Roger Shield, Walwyn Cup (Kaduna Amateur Football League), Lagos City Cup | Frente. Ficam fora.
    - As copas provinciais de antes de 1945 (a Comet no Norte, a UNAFRICO no Leste, a Pilot em Lagos e a Thermogene no Oeste) só aparecem na RSSSF como "provincial trophies". Não têm anos nem organizador, e o nome é de patrocinador ou de doador. A Thermogene talvez fosse entre seleções de cidades. Sem período e sem organizador, não há linha a propor.
    - A Beverley Cup (desde 1906, trocada pela Trenchard Cup em 1939) era de Calabar, entre times militares e de escolas: é copa de cidade.
    - O Roger Shield (1948-1956) e a Lagos City Cup (1923 e 1932) são copas da cidade de Lagos (decisão 10).
    - A Walwyn Cup tem uma edição só, em 1934. Era da liga da cidade de Kaduna, que nunca foi o topo do país.
    Fontes: https://www.rsssf.org/tablesn/nigcuphist.html e https://www.rsssf.org/tablesn/nigchamp.html

##### Costa do Marfim

14. CORRIGE | oeste.csv | Championnat d'Abidjan | Frente. O escopo estadual (AB) e a divisao 1 continuam, porque a liga juntava Abidjan e Grand-Bassam.
    - fim: 1957 (a temporada 1957/58, a última que a RSSSF cita).
    - Na observação, trocar "nome oficial, início e fim a confirmar na RSSSF" por "a RSSSF a chama de 'district league of Abidjan' e cita temporadas de 1947 a 1957/58 / em 1956 e 1958 o campeão ia ao campeonato da colônia (linha Championnat de Côte d'Ivoire) / nome oficial a confirmar".
    Fonte: https://www.rsssf.org/tablesi/ivochamp.html

15. CORRIGE | oeste.csv | Division 3 | Frente. O início fica vazio: a fr.wikipedia não dá o ano de criação, e a seção de história dela está vazia. Na observação, trocar "início a confirmar na FIF" por "36 clubes / atestada desde 2007 (resultados de 2007 e 2008 citados na fr.wikipedia), início a confirmar na FIF".
    Fonte: https://fr.wikipedia.org/wiki/Championnat_de_C%C3%B4te_d%27Ivoire_de_football_de_troisi%C3%A8me_division

16. CORRIGE | oeste.csv | Championnat de District | Frente. Fica, como o 5º nível da pirâmide da FIF: na África a pirâmide da federação entra mesmo amadora. A existência não vem só do plano de 2023. A FIF diz que vai "relancer les championnats de Division Régionale et de District qui n'avaient pas été organisés depuis quelques années", ou seja, eles já existiam. Na observação, trocar "relançado com a Division Régionale em 2023" por "existia antes e estava sem edição havia alguns anos, quando o COMEX da FIF decidiu relançá-lo com a Division Régionale (24/02/2023, com orçamento aprovado), edições depois disso a confirmar".
    Fonte: https://www.koaci.com/article/2023/02/27/cote-divoire/sport/cote-divoire-voici-le-plan-strategique-du-comex-fif-pour-relancer-totalement-le-football-ivoirien_167429.html

17. CORRIGE | oeste.csv | Coupe de la Ligue | Frente. Fica: é copa nacional, com 8 edições na RSSSF (2014 a 2020 e 2025). A RSSSF não cita o organizador. Na observação, trocar "da FIF, criada em 2013" por "organizador não citado na RSSSF (a FIF ou a sua liga profissional, a confirmar), criada em 2013". Trocar também "edições até 2019/20 e em 2024/25, 2021-2024 sem dados (a confirmar na RSSSF)" por "edições até 2019/20 e em 2024/25, 2021-2024 'not known' na RSSSF".
    Fonte: https://www.rsssf.org/tablesi/ivoleagcuphist.html

ABERTA: nenhuma.

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf1-rev\oeste\decisoes.md
