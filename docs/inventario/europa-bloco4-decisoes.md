# Europa, bloco 4: decisões da revisão das dúvidas (24/12/2026)

Um workflow só, por frente: um revisor decidiu as dúvidas e, em seguida, um aplicador as pôs no bruto da frente (só nele).
Abaixo está o que cada revisor decidiu, como devolveu. Tudo foi aplicado, menos as ABERTA. Na junção: o Prvenstvo Srbije
1945-46 ficou com pais YUG (o juntar só liga partes dentro do mesmo país), a Liga Báltica de 1990 entrou em uefa.csv, as
notas pedidas para cro-svn.csv, swe-sco.csv e ukr-aze.csv foram aplicadas, e o título da RSFSR dos clubes de mestres e o
título armênio de 1990-1991 (tipo turno) ficaram ligados ao campeonato da república pelo PAI_DO_TURNO.

## Europa, bloco 4: decisões das dúvidas da frente Sérvia e Iugoslávia (srb-yug.csv) (24/12/2026)


Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri o que a junção decidiu:
- os campeonatos das podsavezi de Sarajevo e de Banja Luka ficam só em bih-kvx.csv;
- o Prvenstvo Jugoslavije 1945 é PARTE da Prva savezna liga.

Conferi uefa.csv, cro-svn.csv, ukr-aze.csv e sui-aut.csv: nenhuma linha SRB, YUG, MKD ou MNE se repete neles. A dúvida da conferência sobre MKD e MNE é a mesma da 1ª dúvida da frente. Ela aparece uma vez só, na decisão 2.

### Podsavezi do reino (1920-1941)

1. MANTER | srb-yug.csv | Prvenstvo Kragujevačkog loptačkog podsaveza, Prvenstvo Niškog loptačkog podsaveza, Prvenstvo Velikobečkerečkog loptačkog podsaveza e Prvenstvo Cetinjskog loptačkog podsaveza | Frente. Ficam.
   - A RSSSF lista 15 podsavezi com campeões: Banja Luka, Beograd, Cetinje, Kragujevac, Ljubljana, Niš, Novi Sad, Osijek, Sarajevo, Skopje, Split, Subotica, Sušak, Veliki Bečkerek e Zagreb.
   - Os campeões iam ao campeonato estatal ou às qualificatórias dele (seção 3, item 3).
   - Os anos de início batem com a RSSSF: Kragujevac e Niš 1931-32, Novi Sad e Veliki Bečkerek 1929-30, Skopje 1927-28.
   - Todas têm linha, menos Sušak (decisão 4).
   - A divisao 1 fica como nas outras podsavezi (formato da junção).

   Fonte: https://rsssf.org/tablesj/joegregchamp.html
2. MANTER (recado) | srb-yug.csv | Prvenstvo Skopskog loptačkog podsaveza e Prvenstvo Cetinjskog loptačkog podsaveza | Conferência e frente. As duas linhas ficam aqui, com pais MKD e MNE. As uf SKP e CLP já estão em subdivisoes.csv. Recado em duvidas.md para as frentes da Macedônia do Norte e de Montenegro (bloco 5):
   - não criar linha para os campeonatos de Skopje e de Cetinje (1922-1940): já existem;
   - cobrir as ligas das repúblicas de 1946 a 1991 (as linhas YUG e SRB só as citam) e as copas das repúblicas, se houver;
   - cobrir a liga da república de Montenegro de 1992 a 2006, no 3º nível, ao lado da Srpska liga;
   - não repetir a 1ª e a 2ª divisões da RF Iugoslávia e de Sérvia e Montenegro (1992-2006), que tinham clubes montenegrinos: estão nas linhas SRB Superliga Srbije e Prva liga Srbije.

   Fonte: https://rsssf.org/tablesj/joegregchamp.html
3. CORRIGE | srb-yug.csv | Prvenstvo Cetinjskog loptačkog podsaveza | Frente (sobreposição com Split). Não é repetida.
   - A en.wikipedia dá uma lista só de campeões montenegrinos de 1922 a 1940.
   - De 1922 a 1930, era o campeonato da parte montenegrina. O Splitski nogometni podsavez o organizava, abaixo do campeonato da própria podsavez.
   - A en.wikipedia o chama de 3º nível, com duas temporadas por ano (primavera e outono). A lista de Split da RSSSF não o inclui.
   - De 1930-31 a 1939-40, foi o campeonato da Cetinjski loptački podsavez, logo abaixo do campeonato estatal.

   Na observação, trocar "1922-1930 organizado pelo Splitski nogometni podsavez (Prvijenstvo Zetske i Primorske banovine, a parte montenegrina, ver a linha CRO Prvenstvo Splitskog nogometnog podsaveza), Cetinjski loptački podsavez desde 1930-31" por "1922-1930 campeonato da parte montenegrina (Prvijenstvo Zetske i Primorske banovine), organizado pelo Splitski nogometni podsavez abaixo do campeonato da podsavez (linha CRO Prvenstvo Splitskog nogometnog podsaveza, que não o inclui), com duas temporadas por ano (primavera e outono), 3º nível para a en.wikipedia / Cetinjski loptački podsavez desde 1930-31, logo abaixo do campeonato estatal (a RSSSF lista os campeões da podsavez de 1930-31 a 1939-40) / a en.wikipedia dá uma lista só de campeões de 1922 a 1940".

   Na linha CRO Prvenstvo Splitskog nogometnog podsaveza (cro-svn.csv), trocar "/ anos a confirmar" por "/ anos a confirmar / de 1922 a 1930 a parte montenegrina teve campeonato próprio abaixo deste, organizado pela podsavez (linha MNE Prvenstvo Cetinjskog loptačkog podsaveza)".

   Fonte: https://en.wikipedia.org/wiki/Montenegrin_Football_Championship_(1922–1940)
4. ABERTA | cro-svn.csv | Prvenstvo Sušačkog nogometnog podsaveza (não listado) | Frente.
   - A RSSSF confirma a podsavez ("formed early 1940 by HNS"), com campeão só em 1939-40. A temporada de 1940-41 não terminou.
   - Ela só existiu sob a Banovina da Croácia. Por isso, nunca levou direto ao campeonato estatal.
   - A en e a hr.wikipedia não têm página dela (404).
   - Falta saber se o campeão ia às qualificatórias da Hrvatska liga de 1940-41 (linha CRO Prvenstvo Banovine Hrvatske u nogometu).

   O que fazer em cada hipótese:
   - (a) se ia, entra em cro-svn.csv a linha `CRO;estadual;SUNP;Prvenstvo Sušačkog nogometnog podsaveza;1;liga;1939;1940;extinto;campeonato do Sušački nogometni podsavez (Sušak, hoje parte de Rijeka) / criado pelo HNS no começo de 1940 / temporadas 1939-40 e 1940-41 (não terminada) / o campeão ia às qualificatórias da Hrvatska liga (linha Prvenstvo Banovine Hrvatske u nogometu) / a 15ª podsavez da lista da RSSSF;https://rsssf.org/tablesj/joegregchamp.html`. A uf SUNP entra em subdivisoes.csv: "Subassociação de futebol de Sušak (Sušački nogometni podsavez), 1940-1941, código criado;subassociação".
   - (b) se não ia, fica sem linha.

   Onde buscar: as páginas da Hrvatska liga de 1940-41 na hr.wikipedia e na RSSSF (joeg41.html). Fonte: https://rsssf.org/tablesj/joegregchamp.html

### Iugoslávia: liga

5. NOVA e PARTE | srb-yug.csv | Prvenstvo Srbije 1945-46 (nova) | Conferência. Ganha linha própria, PARTE da YUG Prva savezna liga, como o torneio de 1945.
   - Em 1945-46, as repúblicas jogaram campeonatos regionais. Os vencedores iriam a uma fase nacional que nunca foi jogada.
   - Em maio de 2019, a FSS reconheceu como oficial o título sérvio da Crvena zvezda. Para a FIFA e a UEFA, a FSS é a sucessora da federação iugoslava.
   - O pacote yug-1 já conta essa edição como 1945/46 do campeonato iugoslavo (exceção aceita do critério de partes). Uma nota só não basta.

   A linha: `SRB;nacional;;Prvenstvo Srbije 1945-46;1;liga;1945;1945;extinto;Првенство Србије 1945/46 / Prvenstvo NR Srbije / campeonato da Sérvia de 1945-46, sem os clubes da Voivodina / fase preliminar em Belgrado e em quatro zonas (desde setembro de 1945) e grupo final de 6 clubes em 1946 / qualificatória da 1ª liga federal de 1946-47 e de uma fase nacional entre os campeões das repúblicas que nunca foi jogada / em maio de 2019 a FSS (para a FIFA e a UEFA, a sucessora da federação iugoslava) reconheceu o título como oficial, e o recurso do Partizan foi rejeitado pela corte constitucional sérvia em fevereiro de 2020 / a RSSSF o põe em nota na lista de campeões iugoslavos, fora dos títulos tradicionais / o pacote yug-1 tem o grupo final como edição de 1945/46 / os campeonatos das outras repúblicas nesse ano ficam nas linhas delas (como CRO Hrvatska republička nogometna liga), sem título iugoslavo;https://www.rsssf.org/tablesj/joeg46.html`.

   Frase da relação: "Campeonato da Sérvia de 1945-46, qualificatória de uma fase nacional que nunca foi jogada; a federação sérvia reconheceu o título em maio de 2019, e o pacote yug-1 o conta como edição do campeonato iugoslavo." Pacote: True. Ver também as decisões 6 e 7. Fonte: https://www.rsssf.org/tablesj/joeg46.html
6. CORRIGE | srb-yug.csv | Srpska republička liga | Conferência (efeito da decisão 5). O "Prvenstvo NR Srbije em 1946" é o mesmo campeonato de 1945-46 da decisão 5, e sai desta linha. O inicio 1946 fica, mas passa a ser a temporada 1946-47, quando a liga foi o 2º nível. Na observação, trocar "Prvenstvo NR Srbije (People's Republic of Serbia League) em 1946, qualificatória da 1ª liga federal de 1946-47" por "o campeonato da Sérvia de 1945-46 (Prvenstvo NR Srbije, qualificatória da 1ª liga federal de 1946-47) fica em linha própria (Prvenstvo Srbije 1945-46, parte da linha YUG Prva savezna liga)". Fonte: https://www.rsssf.org/tablesj/joeg46.html
7. CORRIGE | srb-yug.csv | Prva savezna liga | Conferência (efeito da decisão 5). Na observação, trocar "/ o torneio de 1945 entre seleções das repúblicas fica em linha própria e não entra na contagem /" por "/ o torneio de 1945 entre seleções das repúblicas e o campeonato da Sérvia de 1945-46 (título reconhecido pela FSS em 2019) ficam em linhas próprias, partes desta (o pacote yug-1 os tem como edições) /". Fonte: https://www.rsssf.org/tablesj/joeg46.html
8. CORRIGE | srb-yug.csv | Druga savezna liga | Frente (as ligas inter-republicanas depois de 1953). Elas ficam como grupos desta linha, sem linha própria (decisão 6 do bloco 3).
   - A en.wikipedia confirma que as ligas inter-republicanas foram só de 1952-53.
   - Em 1953-54 e 1954-55 houve liga única, e as zonas começaram em 1955-56.
   - A hr.wikipedia não tem página da Hrvatsko-slovenska liga (404).

   Na observação, trocar "1952-53 em ligas inter-republicanas (Međurepubličke lige, como a Hrvatsko-slovenska liga, que a frente da Croácia dá até 1955, a confirmar), grupos desta linha / 1953-54 liga única" por "1952-53 em ligas inter-republicanas (Međurepubličke lige, como a Hrvatsko-slovenska liga), grupos desta linha, só nessa temporada / 1953-54 e 1954-55 liga única (a frente da Croácia dá a Hrvatsko-slovenska liga até 1955: se seguiu, foi abaixo desta, a confirmar)". Fonte: https://en.wikipedia.org/wiki/Yugoslav_Second_League

### Iugoslávia: copas de antes da guerra

9. MANTER (separadas) | srb-yug.csv | Kup Jugoslavenskog nogometnog saveza, Kup kralja Aleksandra e Savezni kup | Frente. Ficam em linhas separadas do Kup maršala Tita.
   - A en.wikipedia diz que a copa de antes da guerra "was held irregularly" e "sometimes involved only regional selections, sometimes only clubs".
   - Ela não cita unificação oficial, e a RSSSF lista essas copas à parte.
   - Antecessora sem unificação fica separada (seção 4).

   Fonte: https://en.wikipedia.org/wiki/Yugoslav_Cup
10. CORRIGE | srb-yug.csv | Kup Jugoslavenskog nogometnog saveza | Frente. A tabela da en.wikipedia marca a edição de 1923 como "Zagreb clubs only". Na observação, trocar "/ reconhecimento oficial a confirmar" por "/ só com clubes de Zagreb, pela tabela da en.wikipedia / reconhecimento oficial a confirmar". Fonte: https://en.wikipedia.org/wiki/Yugoslav_Cup
11. CORRIGE | srb-yug.csv | Kup kralja Aleksandra | Frente (a edição de 1927). Fica uma linha só, de 1924 a 1927.
   - A en.wikipedia dá o nome oficial "King Alexander Cup" de 1924 a 1927, com "squads from the regional subassociations".
   - A RSSSF separa a edição de 1927 só porque Zagreb ganhou a taça de ouro em definitivo em 1926, depois do 3º título seguido.

   Na observação, trocar "(a RSSSF lista à parte um Kup Jugoslavenski de 1927, seleção de Belgrado x seleção de Subotica, a confirmar se é a mesma)" por "(a RSSSF lista à parte o Kup Jugoslavensko de 1927, seleção de Belgrado x seleção de Subotica, porque Zagreb ficou com a taça de ouro depois do 3º título seguido, em 1926 / a en.wikipedia dá o nome King Alexander Cup de 1924 a 1927: mesma competição, uma linha só)". Fonte: https://www.rsssf.org/tablesj/joegcuphist.html
12. NOVA | srb-yug.csv | Liga kup (nova) | Frente.
   - A RSSSF diz que o campeonato de 1934 foi "cancelled; instead the seven top teams of the country competed for a 'league cup'".
   - Ela foi jogada no lugar do campeonato nacional, com os principais clubes, e não por convite de um promotor.
   - Entra como copa da federação, com o organizador a confirmar, como o Savezni kup.
   - Não conta como título de campeão: o pacote yug-1 pula de 1933 para 1934/35.

   A linha: `YUG;nacional;;Liga kup;;copa;1934;1934;extinto;Лига куп / League Cup / jogada em 1934 em formato de liga, no lugar do campeonato estatal, que foi cancelado / os sete principais clubes do país: BSK, BASK e Jugoslavija (Belgrado), Hajduk (Split), Građanski, HAŠK e Konkordija (Zagreb) / a en.wikipedia a põe na lista da Yugoslav Cup e a RSSSF entre as copas de antes da guerra / não conta como título de campeão (sem campeonato em 1933-34, linha Prva savezna liga) / organizador (JNS) a confirmar;https://rsssf.org/tablesj/joeg34.html`.

   Na Prva savezna liga, trocar "/ sem edição em 1933-34 /" por "/ sem edição em 1933-34 (em 1934 os sete principais clubes jogaram no lugar a Liga kup, linha própria, sem título de campeão) /". Fonte: https://rsssf.org/tablesj/joeg34.html
13. MANTER (sem linha) | srb-yug.csv | Opozicioni kup 1936, Zimski kup 1938 e 1938-40, e a copa de 1941 de Belgrado (não listados) | Frente. Nem a RSSSF nem a en.wikipedia dão o organizador.
   - O Opozicioni kup ("copa da oposição") foi jogado por clubes de fora do campeonato de 1936, sem federação conhecida. Sem reconhecimento, é como as federações paralelas (o ATSB), que saem.
   - Os Zimski kup são torneios de inverno, fora da temporada, sem classificação conhecida: contam como amistosos.
   - A copa de 1941 foi só da região de Belgrado, sob a ocupação alemã, também sem organizador.
   - Se uma fonte der a JNS como organizadora de uma delas, ela entra como copa YUG, como a Liga kup.

   Fonte: https://www.rsssf.org/tablesj/joegcuphist.html

### Sérvia: ligas

14. MANTER (separadas) e CORRIGE | srb-yug.csv | Srpska republička liga e Srpska liga | Frente. As fontes não batem:
   - a sr.wikipedia diz "Српска лига постоји још од 50-их година 20. века", sempre no 3º nível, mas sem lista de campeões;
   - a en.wikipedia (Serbian League North) trata o grupo Sever de 1962-1968 e o de 1992-1995 como seções da mesma Serbian League;
   - a en.wikipedia (Serbian League) dá "Founded 1992", no lugar da "Yugoslav Third League" (a Međurepublička liga).

   Não há lista única de campeões nem unificação. Por isso, ficam separadas, como antecessora e sucessora (seção 4). A fusão eslovena do bloco 3 só foi feita porque havia uma lista só de campeões.
   - Na Srpska republička liga, trocar "a sr.wikipedia trata a Srpska liga desde 1992 (linha própria) como continuação, a en.wikipedia como liga nova de 1992" por "a sr.wikipedia diz que a Srpska liga existe desde os anos 1950, e a en.wikipedia (Serbian League North) trata os grupos Sever de 1962-1968 e de 1992-1995 como seções da mesma liga, mas a en.wikipedia (Serbian League) a dá como fundada em 1992, e nenhuma fonte dá lista única de campeões: fica separada da Srpska liga desde 1992 (linha própria), sem unificação".
   - Na Srpska liga, trocar "a sr.wikipedia a dá como existente desde os anos 1950 (ver a linha Srpska republička liga)" por "a en.wikipedia dá a fundação em 1992, no lugar da Međurepublička liga / a sr.wikipedia diz que existe desde os anos 1950, sem lista de campeões de antes de 1992: a liga da república de antes fica na linha Srpska republička liga, sem unificação".

   Fontes: https://sr.wikipedia.org/wiki/Српска_лига_у_фудбалу e https://en.wikipedia.org/wiki/Serbian_League
15. MANTER (sem linha nova) | srb-yug.csv | liga provincial do Kosovo de antes de 1992 (não listada) | Frente.
   - Ela já está em bih-kvx.csv, na linha KVX Liga e Krahinës së Kosovës (1945-1990), e não se repete em srb-yug.csv. A Srpska republička liga só a cita ("o Kosovo também (frente KVX)").
   - Para a dúvida da frente KVX sobre o lado sérvio do Kosovo: de 1991 a 1999, os clubes do Kosovo jogaram nos grupos da pirâmide da RF Iugoslávia. O grupo Kosovo da Srpska liga em 1997-98 já está na observação.
   - Depois de 1999, os clubes sérvios do Kosovo ficaram com o FS Kosova i Metohije, um dos 5 saveza regionais da FSS (decisão 18).
   - Não há liga própria que peça linha.

   Fonte: https://en.wikipedia.org/wiki/Serbian_League
16. MANTER (inicio vazio) | srb-yug.csv | Zonska liga e Okružne lige | Frente. As fontes não dão o ano de início. As zonas e as ligas das podsavezi já existiam na Iugoslávia, em outros níveis. Fica como na Slovenska conska liga (decisão 11 do bloco 3): uma linha por nível, inicio vazio, a confirmar na Wikipédia sr. Fonte: https://en.wikipedia.org/wiki/Serbian_football_league_system

### Sérvia: copas

17. ABERTA | srb-yug.csv | copa da República Socialista da Sérvia (antes de 1992, não listada) | Frente. É o mesmo caso da copa croata (decisão 16 do bloco 3).
   - Nenhuma fonte cita uma copa da república: nem a sr.wikipedia (Куп Србије у фудбалу, que antes de 1992 só cita o Srpski olimpijski kup de 1914), nem a en.wikipedia, nem a RSSSF.
   - A copa eslovena existia e dava vaga na Copa da Iugoslávia, então a sérvia é provável.

   O que fazer em cada hipótese:
   - (a) se uma fonte confirmar uma copa do FS Srbije que dava vaga no Kup maršala Tita, entra a linha `SRB;nacional;;Kup Srbije (SR Srbija);;copa;<início>;1991;extinto;copa da República Socialista da Sérvia na Iugoslávia / FS Srbije / classificava para o Kup maršala Tita (linha YUG) / sem unificação com o Kup Srbije desde 1992 (linha própria);<fonte>`;
   - (b) se a fase sérvia era feita pelas copas das podsavezi, sem final da república, fica sem linha.

   Onde buscar: as páginas de temporada da Copa da Iugoslávia na sr.wikipedia e o arquivo da FSS. Fonte: https://sr.wikipedia.org/wiki/Куп_Србије_у_фудбалу
18. MANTER e CORRIGE | srb-yug.csv | Kupovi regionalnih fudbalskih saveza | Frente. Fica numa linha só, como a CRO Kupovi županijskih nogometnih saveza. A sr.wikipedia confirma a regra da vaga: "Прелиминарна рунда: У ову рунду улазе победници 5 регионалних купова".

   Observação nova inteira: "copas dos 5 saveza regionais da FSS: Kup FS Beograda, Kup FS Vojvodine, Kup FS regiona Istočne Srbije, Kup FS regiona Zapadne Srbije e Kup FS Kosova i Metohije (clubes sérvios do Kosovo, nome a confirmar) / os 5 vencedores entram na rodada preliminar do Kup Srbije (sr.wikipedia) / uma linha para o conjunto / nomes oficiais e anos de cada uma a confirmar no site da FSS e dos saveza".

   Fonte nova: https://sr.wikipedia.org/wiki/Куп_Србије_у_фудбалу
19. MANTER (sem linha) | srb-yug.csv | supercopa da RF Iugoslávia, de Sérvia e Montenegro ou da Sérvia (não listada) | Frente. Nem a sr.wikipedia do Kup Srbije nem a en.wikipedia citam supercopa depois de 1992. Nada a acrescentar. Fonte: https://sr.wikipedia.org/wiki/Куп_Србије_у_фудбалу

### Internacionais

20. MANTER (sem linha) | uefa.csv | (nenhuma linha) | Frente. Não falta no uefa.csv nenhuma internacional com clubes sérvios ou iugoslavos. A Međurepublička liga e as ligas inter-republicanas são da pirâmide iugoslava (decisão 19 do bloco 3). Fonte: https://en.wikipedia.org/wiki/Yugoslav_Second_League

Ficaram 2 ABERTA (decisões 4 e 17).


## Europa, bloco 4: decisões das dúvidas da frente Rússia e União Soviética (rus-urs.csv) (24/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.
Não reabri o que a junção decidiu: a Kubok PFL é PARTE da Vtoraya liga Divizion A; os campeonatos dos entes da Federação Russa ficam com divisao 6.
As duas dúvidas da conferência (Superkubok SSSR e o pai do turno da RSFSR) são as mesmas da frente: decisões 9 e 6. Nenhuma linha RUS ou URS se repete em uefa.csv, ukr-aze.csv, cro-svn.csv ou sui-aut.csv. A Copa da CEI fica só em uefa.csv.

### Rússia: Império e ligas de cidade

1. MANTER (fim 1913) e CORRIGE | rus-urs.csv | Chempionat Rossiyskoy imperii po futbolu | Origem: frente. A ru.wikipedia diz que só a edição de 1912 conta como jogada. A de 1913 foi declarada não disputada pela ВФС, e a de 1914 "не окончен", sem jogos nem participantes citados. O fim fica 1913. Na observação, trocar "a ru.wikipedia marca uma edição de 1914 não terminada (a confirmar)" por "a de 1914 aparece na ru.wikipedia como não terminada, sem jogos nem participantes citados (fica fora dos anos) / participaram São Petersburgo, Moscou, Kharkiv e Kiev em 1912, e Odessa, São Petersburgo, Kharkiv e Moscou em 1913" | https://ru.wikipedia.org/wiki/Чемпионат_Российской_империи_по_футболу
2. MANTER (pais RUS) e CORRIGE | ukr-aze.csv | Kyivska futbolna liha, Odeska futbolna liha, Kharkivska futbolna liha | Origem: frente. O campeonato do Império fica em RUS. Nas três linhas, trocar "(1912-1913, frente URS)" por "(1912-1913, linha RUS)". As outras menções a "frente URS" em ukr-aze.csv (linhas 2, 15 e 28) falam da liga soviética e ficam | https://ru.wikipedia.org/wiki/Чемпионат_Российской_империи_по_футболу
3. MANTER (fim 1935) | rus-urs.csv | Chempionat Moskvy po futbolu e Chempionat Sankt-Peterburga po futbolu | Origem: frente. O período soviético fica. Até 1936 não houve campeonato de clubes da URSS (o de 1923-1935 era de seleções), então as ligas de cidade seguiram como o topo do futebol de clubes. A observação já diz isso. A Kyivska liha termina em 1920 só porque a lista da RSSSF de lá para nesse ano | https://ru.wikipedia.org/wiki/Чемпионат_Москвы_по_футболу
4. MANTER (inicio 1910) | rus-urs.csv | Chempionat Moskvy po futbolu | Origem: frente. A edição de 1909 não foi oficial, e a observação já diz isso | https://ru.wikipedia.org/wiki/Чемпионат_Москвы_по_футболу
5. MANTER (sem linha) | rus-urs.csv | outras ligas de cidade do Império na Rússia de hoje (não listadas) | Origem: frente. A ru.wikipedia só cita como membros da ВФС as ligas de São Petersburgo, Moscou, Odessa, Kiev e Kharkiv, a liga estudantil de São Petersburgo e três clubes (Nikolaev, Sevastopol, Tver). A liga estudantil era paralela à da cidade, e os clubes não eram ligas. Nenhuma linha nova | https://ru.wikipedia.org/wiki/Чемпионат_Российской_империи_по_футболу

### Rússia: era soviética (RSFSR)

6. PARTE (troca o jeito de ligar) e CORRIGE | rus-urs.csv | Pervenstvo RSFSR po futbolu sredi klubnykh komand | Origem: conferência e frente. A ru.wikipedia separa três campeonatos da RSFSR:
   - o de seleções de cidades (1920-1934);
   - o de КФК (1948-1959 e 1976-1991);
   - o dos clubes de mestres (1959-1991), nas zonas russas da класс «Б» e da вторая лига, com torneio final próprio em 1970 e desde 1976.

   São títulos diferentes, e em 1976-1991 correram juntos. O pai certo seria a liga soviética, mas ela é linha URS, e o juntar só liga partes do mesmo país. O que fazer:
   - a linha fica tipo turno, divisao 2, ligada ao Pervenstvo RSFSR po futbolu sredi KFK;
   - sai de PAI_DO_TURNO "RUS" e entra em PARTES "RUS": `("", "Pervenstvo RSFSR po futbolu sredi klubnykh komand", "Pervenstvo RSFSR po futbolu sredi KFK", "Título de campeão da RSFSR dos clubes de mestres, disputado nas zonas russas da liga soviética (Classe B e Segunda Liga, linhas URS) e num torneio final; fica ligado ao campeonato da república, que deu o título em 1948-1959 e correu à parte, num nível abaixo, em 1976-1991.", False)`;
   - na observação, trocar "parte da Pervaya liga SSSR e da Vtoraya liga SSSR (frente URS)" por "torneio final próprio em 1970 e desde 1976 (em 1959-1969 era a final de acesso dos russos da класс «Б», e em 1971-1975 saía dos jogos entre russos nas finais de acesso à первая лига) / título à parte do Pervenstvo RSFSR sredi KFK, que correu junto em 1976-1991 / as zonas são da Pervaya liga SSSR e da Vtoraya liga SSSR (linhas URS)".

   Fonte: https://ru.wikipedia.org/wiki/Первенство_РСФСР_по_футболу_среди_клубных_команд
7. CORRIGE | rus-urs.csv | Pervenstvo RSFSR po futbolu sredi KFK | Origem: conferência. Trocar "sucedido em 1992 pelo Pervenstvo Rossii sredi LFK (linha própria)" por "sucedido em 1992 pelo Pervenstvo Rossii sredi LFK (linha própria) / em 1959-1991 o título dos clubes de mestres russos foi o Pervenstvo RSFSR sredi klubnykh komand (linha própria, parte desta)" | https://ru.wikipedia.org/wiki/Чемпионат_РСФСР_по_футболу
8. ABERTA | rus-urs.csv | Chempionaty subyektov Rossiyskoy Federatsii | Origem: frente. O inicio 1992 é o começo da pirâmide da Federação Russa. Falta o ano em que os campeonatos de oblast da RSFSR passaram a ficar abaixo do Pervenstvo RSFSR sredi KFK. Pela conta dos níveis, estavam no corte em 1948-1959 (4º nível) e em 1976-1989 (5º). Nenhuma fonte dá o ano. Hipóteses:
   - (a) com fonte, o inicio passa a esse ano, e a observação ganha "4º nível em 1948-1959 e 5º em 1976-1989, abaixo do Pervenstvo RSFSR sredi KFK";
   - (b) sem fonte, fica 1992, e trocar "(4º ou 5º nível, ano inicial a confirmar)" por "(4º nível em 1948-1959 e 5º em 1976-1989 pela conta dos níveis, sem fonte para o ano inicial)".

   Recomendação: (b), decidida junto com a ABERTA 17 do bloco 3 (UKR), que é o mesmo caso | https://ru.wikipedia.org/wiki/Система_футбольных_лиг_России

### União Soviética: copas e supercopa

9. SAI | rus-urs.csv | Superkubok SSSR | Origem: conferência e frente. A ru.wikipedia diz que "считался неофициальным и никогда не состоял под эгидой Федерации футбола СССР": a copa era do jornal Комсомольская правда. Fica só o que uma federação organizou ou reconheceu (seção 3, item 6). A Taça Brahma e a TSYD Kupası saíram pelo mesmo motivo. Em 1986, o Shakhtar entrou como finalista da copa. Na linha Kubok SSSR po futbolu, acrescentar no fim da observação: " / o Кубок сезона (1977-1989), campeão x vencedor da copa, era do jornal Комсомольская правда, não oficial, e fica sem linha" | https://ru.wikipedia.org/wiki/Суперкубок_СССР_по_футболу
10. MANTER | rus-urs.csv | Kubok Pervoy ligi SSSR | Origem: frente. Era "под эгидой Федерации футбола страны", e as fases finais eram na temporada. É o caso da Coupe de la Ligue de 1963-1965, que ficou | https://ru.wikipedia.org/wiki/Кубок_Первой_лиги_СССР_по_футболу
11. NOVA | rus-urs.csv | Priz Vsesoyuznogo komiteta po delam fizkultury i sporta | Origem: frente. É o torneio oficial de 1952 da Seção de Futebol, para a класс «А». `URS;nacional;;Priz Vsesoyuznogo komiteta po delam fizkultury i sporta;;copa;1952;1952;extinto;Приз Всесоюзного комитета / All-Union Committee of Physical Culture and Sports Tournament / torneio oficial da Seção de Futebol da URSS (antecessora da federação), decidido em 06/01/1952, para os times de mestres da класс «А» / edição única, de abril a julho de 1952: quatro grupos (Kharkiv, Kiev, Baku e Tbilisi) e fase final em Moscou / feito para ajudar a preparar a seleção para a Olimpíada de 1952 / a en.wikipedia o dá como o primeiro exemplo de copa da liga na URSS;https://en.wikipedia.org/wiki/All-Union_Committee_of_Physical_Culture_and_Sports_Tournament`
12. CORRIGE | rus-urs.csv | Kubok Federatsii futbola SSSR | Trocar "sem linha (ver dúvidas)" por "sem linha: a en.wikipedia só dá os nomes, sem formato nem organizador, e não há sinal de que tenham sido competições da temporada como a de 1986-1990 / o Приз Всесоюзного комитета de 1952 tem linha própria" | https://en.wikipedia.org/wiki/USSR_Federation_Cup
13. ABERTA | rus-urs.csv | Kubok Federatsii futbola i TsK VLKSM (1965), Podsnezhnik (1967-1969) e Kubok Federatsii i Sovetskogo sporta (1977), não listados | As fontes só dão os nomes. A en.wikipedia põe o Podsnezhnik entre as copas da liga do 2º nível. Hipóteses:
   - (a) se forem oficiais e da temporada, entram como copa URS, uma linha cada;
   - (b) se forem de pré-temporada, ficam sem linha, como os torneios de inverno ucranianos.

   Recomendação: (b) até haver fonte (o livro de Kazakov, ou a footballfacts) | https://en.wikipedia.org/wiki/USSR_Federation_Cup
14. SAI (sem linha) | rus-urs.csv | Kubok VTsSPS (não listado) | Era a copa do conselho central dos sindicatos, das sociedades sindicais. É o caso do ATSB, do DFV e da Dinamíada. Volta como copa URS se uma fonte mostrar que era da seção de futebol e aberta aos times de mestres. A ru.wikipedia dá 404 | https://ru.wikipedia.org/wiki/Система_футбольных_лиг_СССР

### União Soviética: seleções, reservas e amadores

15. NOVA | rus-urs.csv | Pervenstvo Zakavkazya po futbolu | Origem: frente, recado do bloco 3. `URS;regional;;Pervenstvo Zakavkazya po futbolu;;selecoes;1926;1935;intermitente;Первенство Закавказья по футболу / Trans-Caucasian Championships (RSSSF) / campeonato da RSFS da Transcaucásia (1922-1936), hoje Geórgia, Azerbaijão e Armênia / cinco edições: 1926, 1927, 1928, 1934 e 1935, sem edição em 1929-1933 / seleções das três repúblicas, com o clube Progress de Baku em 1926 / jogado em Tbilisi e em Baku / organizador não citado pela RSSSF (a confirmar);https://www.rsssf.org/tablest/transcauc.html`
16. NOVA | rus-urs.csv | Turnir po futbolu Spartakiady narodov SSSR | `URS;nacional;;Turnir po futbolu Spartakiady narodov SSSR;;selecoes;1956;1979;intermitente;Турнир по футболу Спартакиады народов СССР / Football at the Spartakiad of the Peoples of the USSR / seleções das repúblicas e das cidades de Moscou, Leningrado, Kiev e Minsk / duas edições adultas: 1956 (preparação para a Olimpíada, com jogadores da liga principal) e 1979 / a de 1983 foi entre seleções júniores (base, fora do corte) e a de 1986 tem a idade a confirmar (se adulta, o fim passa a 1986) / sem futebol em 1990 / o torneio da Espartaquíada de 1928 é edição do Pervenstvo SSSR po futbolu sredi sbornykh komand gorodov (linha própria);https://en.wikipedia.org/wiki/Football_at_the_Spartakiads_of_Peoples_of_the_USSR`
17. NOVA | rus-urs.csv | Pervenstvo dublyorov Pervoy ligi SSSR | `URS;nacional;;Pervenstvo dublyorov Pervoy ligi SSSR;;reservas;1971;1991;extinto;Первенство дублёров первой лиги СССР / times reservas dos clubes da первая лига / a en.wikipedia dá a tabela de 1971 a 1991, com vários anos sem campeão conhecido (organizador e anos a confirmar na footbook.ru, fonte da ru.wikipedia) / as reservas da высшая лига jogavam o Pervenstvo dublyorov SSSR po futbolu (linha própria);https://en.wikipedia.org/wiki/Soviet_First_League`
18. CORRIGE | rus-urs.csv | Pervenstvo dublyorov SSSR po futbolu | Trocar "a ru.wikipedia cita um torneio de reservas da первая лига, sem página nem anos (ver dúvidas)" por "o torneio de reservas da первая лига (1971-1991) tem linha própria (Pervenstvo dublyorov Pervoy ligi SSSR)" | https://ru.wikipedia.org/wiki/Первенство_дублёров_СССР_по_футболу
19. MANTER (sem linha) | rus-urs.csv | Kubok SSSR sredi KFK e um campeonato da URSS de КФК em liga | Esse campeonato em liga não existiu: o acesso vinha das repúblicas, que já estão no inventário. A copa amadora fica fora, como a Kubok URSR de КФК | https://en.wikipedia.org/wiki/Soviet_Amateur_Cup

### Rússia de hoje: copas fora do corte

20. SAI (sem linha) | rus-urs.csv | Kubok FNL e Kubok PFL "Pereprava" | São torneios de inverno, como os da PFL ucraniana (bloco 3, decisão 15) | https://ru.wikipedia.org/wiki/Кубок_ПФЛ
21. MANTER (fora) e CORRIGE | rus-urs.csv | Kubok Rossii sredi lyubitelskikh komand | A en.wikipedia diz só, sem nota, que o vencedor "is eligible for promotion". O acesso regular vem da liga amadora, como no caso da KNVB Districtsbeker. Na linha Pervenstvo Rossii sredi LFK, trocar "sucessor do Pervenstvo RSFSR sredi KFK (linha própria)" por "sucessor do Pervenstvo RSFSR sredi KFK (linha própria) / a copa amadora (Кубок России среди любительских команд) fica fora: a en.wikipedia diz que o vencedor pode pedir acesso, mas o acesso regular vem desta liga" | https://en.wikipedia.org/wiki/Russian_football_league_system
22. MANTER (fora) | rus-urs.csv | Molodyozhnoe pervenstvo e Molodyozhnaya futbolnaya liga | Têm limite de idade, então são base | https://ru.wikipedia.org/wiki/Турнир_дублёров_РФПЛ
23. MANTER | uefa.csv | Commonwealth of Independent States Cup | Nenhuma internacional nova | https://en.wikipedia.org/wiki/Commonwealth_of_Independent_States_Cup

Pedidos para outros arquivos, a aplicar na junção: ukr-aze.csv (decisão 2) e relacoes_inventario.py (decisão 6).

## Europa, bloco 4: decisões das dúvidas da frente Islândia e Irlanda (isl-irl.csv) (24/12/2026)


Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.
Não reabri o que a junção decidiu: as ligas sênior irlandesas saíram (amadoras, sem acesso) e a League of Ireland Cup ficou extinta, com fim 2019.
A dúvida da conferência sobre a Irlanda é a mesma da frente (decisões 1 e 2). Nenhuma linha ISL ou IRL se repete em uefa.csv, cro-svn.csv, ukr-aze.csv ou sui-aut.csv.

### Irlanda: as ligas provinciais e a FAI National League

1. MANTER (fora) | isl-irl.csv | Leinster Senior League, Munster Senior League, Connacht Senior League, Ulster Senior League (saíram na junção) | Origem: conferência e frente. A National League não muda a saída, por ora:
   - em 2026 não há subida nem descida, e os clubes entraram por candidatura;
   - o plano fala em rebaixamento "into existing provincial competitions", mas sem regra publicada;
   - a en.wikipedia diz que não há relação formal de acesso entre as ligas provinciais e a League of Ireland;
   - a Ulster Senior League acabou em 2023, e a Connacht Senior League está extinta.

   Se a FAI publicar uma regra de acesso entre a National League e as ligas provinciais, entram a Leinster Senior League Senior Division e a Munster Senior League Senior Premier Division. As duas teriam divisao 4 e início no 1º ano com acesso. A observação da National League muda junto (decisão 2).
   As dúvidas da frente sobre os níveis e o início das divisões Senior 1 e 1A da Leinster e Senior First e Second da Munster caem com a saída.
   Fonte: https://en.wikipedia.org/wiki/Republic_of_Ireland_football_league_system
2. CORRIGE | isl-irl.csv | FAI National League | Origem: conferência e frente. A "League of Ireland Second Division North e South", que a página do sistema de ligas põe no 4º nível em 2026, não ganha linha. A página da própria liga dá as divisões Norte e Sul como da National League, a partir de 2027. A 1ª subida possível é para 2028: o campeão de 2027 precisa ter a licença (Irish Times, 26/08/2026).
   Observação nova inteira: "3º nível de fato desde 2026, criado pela FAI (anunciado em dezembro de 2024) / amador e, oficialmente, fora da League of Ireland / clubes escolhidos por candidatura (instalações, governança e finanças): clubes de fora da liga, equipes reservas de clubes da League of Ireland e clubes de base / 2026 temporada curta (agosto a novembro) com 15 clubes em três grupos de cinco e semifinais e final / a partir de 2027 divisões Norte e Sul da própria liga, cujos campeões fazem a final, e o campeão disputa repescagem com o último da First Division se tiver licença (1ª subida possível para 2028, Irish Times de 26/08/2026) / a 'League of Ireland Second Division North e South' da en.wikipedia do sistema de ligas são essas divisões, sem linha própria / o rebaixamento para as ligas provinciais está previsto, sem regra publicada: enquanto não houver acesso, as ligas sênior provinciais (Leinster, Munster) ficam fora, como amadoras / a pirâmide listada vai até aqui"
   Fonte: https://en.wikipedia.org/wiki/FAI_National_League

### Irlanda: ligas e copas nacionais

3. CORRIGE | isl-irl.csv | League of Ireland B Division | Origem: frente. Fica fim 1999 e tipo liga. Na observação, trocar " / última temporada a confirmar" por " / o infobox da en.wikipedia dá o fim em 2000 (última temporada 1999-2000), mas o texto diz que ela foi substituída pela U21 Division em 2005, e a tabela de campeões para em 1989-90, embora o texto cite o título do UCD em 1997-98 / se houve temporadas de 2000-01 a 2004-05, o fim passa a 2004"
   Fonte: https://en.wikipedia.org/wiki/League_of_Ireland_B_Division
4. MANTER | isl-irl.csv | League of Ireland Cup | Origem: frente. Fica extinto, com fim 2019, como a junção decidiu. Nenhuma fonte aberta mostra a volta da copa em 2026.
   Fonte: https://en.wikipedia.org/wiki/League_of_Ireland_Cup
5. MANTER | isl-irl.csv | League of Ireland First Division Shield | Origem: frente. Ficam fim 1997 e a nota "fim a confirmar". A en.wikipedia lista as finais de 1985-86 a 1997-98, como "possivelmente incompleta". A página da RSSSF sobre a Shield para em 1972-73 e não cobre esta copa.
   Fonte: https://en.wikipedia.org/wiki/League_of_Ireland_First_Division_Shield
6. MANTER | isl-irl.csv | Top Four Cup e LFA President's Cup | Origem: frente.
   - A Top Four Cup fica como copa nacional: a League of Ireland a jogava com os quatro primeiros.
   - A LFA President's Cup fica estadual (L), como supercopa: a organizadora era a Leinster FA, só com os clubes filiados a ela. A observação já diz que ela era vista como supercopa nacional de fato.
   - A sucessora (President of Ireland's Cup, 2014) tem linha própria, sem unificação.

   Fonte: https://en.wikipedia.org/wiki/LFA_President%27s_Cup

### Irlanda: copas provinciais

7. MANTER (fora) | isl-irl.csv | Ulster Senior Cup (Ulster FA, Knockalla Caravans Cup; não listada) | Origem: frente. Era a copa da Ulster FA (da FAI) para os clubes amadores de Donegal, da Ulster Senior League, que acabou em 2023. A fonte não cita o Finn Harps nem o Derry City nessa copa com o time principal. Os dois só jogavam a liga com times reservas. Não cabe no item 3 do corte.
   Fonte: https://en.wikipedia.org/wiki/Ulster_Senior_League_(association_football)
8. MANTER (fora) | isl-irl.csv | Metropolitan Cup, Charlie Cahill Cup, Noel Ryan Cup, Keane Cup, Donie Forde Cup e Ulster Senior League Cup (não listadas) | Origem: frente. São copas internas das ligas sênior provinciais, que saíram como amadoras. As copas de cada província que entram são as Senior Cups (Leinster, Munster e Connacht), que os clubes da League of Ireland jogam.
   Fonte: https://en.wikipedia.org/wiki/Leinster_Senior_Cup_(association_football)

### Internacionais

9. CORRIGE | swe-sco.csv | Scottish Challenge Cup | Origem: frente. É copa escocesa e não ganha linha nova. A observação deve citar os convidados de fora. No fim da observação, acrescentar " / com clubes convidados da Irlanda do Norte, de Gales e da Inglaterra de 2016-17 a 2019-20, e da League of Ireland de 2017-18 a 2019-20". Não falta nenhuma internacional com clubes da ISL ou da IRL em uefa.csv: a Atlantic Cup, a Setanta, a Texaco, a Blaxnit, a Tyler, a North-South, a Inter-City e a Champions Cup estão lá.
   Fonte: https://en.wikipedia.org/wiki/Scottish_Challenge_Cup

### Islândia

10. MANTER (fora) | isl-irl.csv | Reykjavíkurmót (não listado) | Origem: frente. É o torneio da cidade de Reykjavík, da KRR, hoje de pré-temporada e sem vaga em nada. Nunca foi o topo do país, porque o Íslandsmót é nacional desde 1912, nem classificava para ele. Pelo item 4 do corte (ligas de cidade), fica fora.
    Fonte: https://en.wikipedia.org/wiki/Reykjavik_Tournament
11. MANTER (fora) | isl-irl.csv | Norðurlandsmót (não listado) | Origem: frente. É um torneio regional do norte, sem anos e sem organizador nas fontes. Nada mostra que classificava para o Íslandsmót ou para a pirâmide.
    Fonte: https://en.wikipedia.org/wiki/Football_in_Iceland
12. CORRIGE | isl-irl.csv | 2. deild karla | Origem: frente. Na observação, trocar "em grupos regionais (NA/SV) até a fusão num grupo nacional (1987 segundo a en.wikipedia 2. deild karla, 1990 segundo a en.wikipedia Football in Iceland, a confirmar)" por "começou em 1966 com dois grupos / a fusão dos dois grupos numa liga nacional única de 10 clubes foi decidida em 1987, pela en.wikipedia 2. deild karla, e a 1ª temporada de grupo único deve ser 1988 / a en.wikipedia Football in Iceland dá 1990 / a confirmar na RSSSF"
    Fonte: https://en.wikipedia.org/wiki/2._deild_karla
13. CORRIGE | isl-irl.csv | Mjólkurbikarinn | Origem: frente. A is.wikipedia dá os nomes de patrocínio por ano. Na observação, trocar "outros nomes de patrocínio (a confirmar na KSÍ): VISA-bikarinn, Borgunarbikarinn / Mjólkurbikarinn é o nome atual" por "sem patrocínio 1960-1985 / nomes de patrocínio (is.wikipedia): Mjólkurbikarinn 1986-1996, Coca-Cola bikarinn 1997-2002, VISA-bikarinn 2003-2010, Valitor-bikarinn 2011, Borgunarbikarinn 2012-2017 e Mjólkurbikarinn de novo desde 2018"
    Fonte: https://is.wikipedia.org/wiki/Bikarkeppni_karla_%C3%AD_knattspyrnu
14. MANTER e CORRIGE | isl-irl.csv | Fótbolti.net bikarinn | Origem: frente. Fica no corte: é a copa nacional das divisões de baixo (32 clubes da 2. à 4. deild, desde 2023). A is.wikipedia não nomeia o organizador e só cita a página do torneio no site da KSÍ. A busca não achou outra fonte. Na observação, trocar "referência da KSÍ (organizador a confirmar na ksi.is)" por "torneio que aparece no site da KSÍ (stakt mót), organizador a confirmar na ksi.is / a fonte não cita vaga em outra competição"
    Fonte: https://is.wikipedia.org/wiki/F%C3%B3tbolti.net_bikarinn

Abertas: 0. A regra de acesso entre a National League e as ligas provinciais (decisão 1) fica como hipótese escrita. Quando a FAI publicar o regulamento de 2027 ou 2028, a Leinster e a Munster Senior League voltam a ser avaliadas.

## Europa, bloco 4: decisões das dúvidas da frente Armênia e Letônia (arm-lva.csv) (24/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.
Não reabri o que a junção decidiu: o campeonato letão de 1921-1926 é PARTE da Virslīga (pacote lva-1).
As duas dúvidas da conferência sobre LVA (o título de 1991 e a Ziemas kauss) aparecem uma vez só, com as duas origens.
Os pacotes: arm-1 só tem a liga desde 1992. O lva-1 tem 1922-1926, 1927 a 1939-40 e 1991 até hoje, sem 1942-1943 nem 1945-1990.

### Armênia

1. CORRIGE | arm-lva.csv | Hayastani Yerkrord khumb | Frente (último ano). Campo fim: de `?` para `1993`. A en.wikipedia dá acessos vindos da Second League para 1993 (Zangezour, Sipan, FIMA) e para 1994 (BKMA). As páginas da RSSSF de 1993 e 1994 só trazem dois níveis, e nenhuma fonte cita edição depois de 1993. Situação fica `extinto`. Na observação, trocar "/ último ano a confirmar na RSSSF" por "/ edições de 1992 e 1993 (acessos para 1993 e 1994) / a RSSSF não traz 3º nível em 1993 e 1994 e nenhuma fonte cita edição depois de 1993" | https://en.wikipedia.org/wiki/1994_in_Armenian_football
2. MANTER | arm-lva.csv | Siroghakan A Liga | Frente (1º ano). Fica com início 2022 (temporada 2022-23) e divisao 3. Nenhuma fonte aberta dá a 1ª temporada: a RSSSF não a traz em 2021-22 e a traz em 2022-23. A observação já diz "a confirmar". A en.wikipedia (Armenian First League) dá rebaixamento para ela | https://www.rsssf.org/tablesa/arme2023.html
3. CORRIGE | arm-lva.csv | Siroghakan B Liga | Frente (nível). divisao 4 fica: a tabela da pirâmide de 2026-27 da en.wikipedia põe a A Liga no 3º nível e a B Liga no 4º, e a B Liga dá acesso à A. O início 2023 fica, a confirmar. Na observação, trocar "4º nível na tabela da pirâmide da en.wikipedia (a RSSSF a chama também de terceiro nível)" por "4º nível na tabela da pirâmide de 2026-27 da en.wikipedia (Football in Armenia), abaixo da Siroghakan A Liga / a RSSSF chama as duas ligas amadoras de 'Third Level'" | https://en.wikipedia.org/wiki/Football_in_Armenia
4. CORRIGE | arm-lva.csv | Haykakan KhSH futboli arrajnutyun | Frente (1990-1991 e níveis). A en.wikipedia (1990 Soviet Second League B) mostra que a II Zona (Armênia) da Vtoraya nizshaya liga tinha só clubes armênios, e a lista de campeões da Armênia dá o título de 1990 e 1991 ao primeiro dessa zona. É o caso das RSS da Rússia e do Cazaquistão: o título dado na zona vira linha de tipo turno (decisão 5). Campos ficam. Na observação, trocar "/ a en.wikipedia liga as edições de 1990 e 1991 à zona armênia da Segunda Liga B soviética (a confirmar) / nível soviético de cada época a confirmar na RSSSF" por "/ em 1990 e 1991 o título foi dado ao primeiro da II Zona (só clubes armênios) da Vtoraya nizshaya liga soviética, 4º nível (linha própria, tipo turno) / se não houve campeonato de КФК à parte nesses anos, o fim passa a 1989 (a confirmar) / nível soviético: abaixo dos grupos da liga soviética em 1936-1940, 3º nível em 1945-1962 (abaixo das Classes A e B) e 4º ou mais baixo depois (abaixo da Vtoraya liga)" | https://en.wikipedia.org/wiki/Armenian_Premier_League
5. NOVA | arm-lva.csv | Haykakan KhSH futboli arrajnutyun (zona Armenii vtoroi nizshei ligi) | Frente (1990-1991). Linha: `ARM;nacional;;Haykakan KhSH futboli arrajnutyun (zona Armenii vtoroi nizshei ligi);4;turno;1990;1991;extinto;Чемпионат Армянской ССР (зона Армении второй низшей лиги) / título de campeão da RSS da Armênia dado ao primeiro da II Zona (só clubes armênios) da Vtoraya nizshaya liga soviética, 4º nível, em 1990 e 1991 / as zonas são parte da liga soviética (frente URS), que não é listada aqui;https://en.wikipedia.org/wiki/1990_Soviet_Second_League_B`. Pedido para a junção: em relacoes, `PAI_DO_TURNO` desta linha = `Haykakan KhSH futboli arrajnutyun` (sem isso, a divisao 4 a liga à Siroghakan B Liga) | https://en.wikipedia.org/wiki/1990_Soviet_Second_League_B
6. MANTER | arm-lva.csv | Hayastani Supergavat | Frente. Início 1996 fica: é o "Founded" e o 1º ano da tabela da en.wikipedia | https://en.wikipedia.org/wiki/Armenian_Supercup
7. MANTER (sem linha em ARM) | arm-lva.csv | Campeonato Transcaucasiano de 1926-27, não listado | Frente. Não entra em ARM. A en.wikipedia (Football in Armenia) só diz que foi em Tbilisi, com Armênia, Azerbaijão e Geórgia: são seleções de república, e não dá o organizador. É a mesma dúvida da frente URS (recado do bloco 3, decisão 20 de Ucrânia e Azerbaijão): se a federação da RSFS da Transcaucásia o organizou, entra lá, com pais URS, escopo `regional` e tipo `selecoes`. A frente URS não achou fonte | https://en.wikipedia.org/wiki/Football_in_Armenia

### Copas das RSS (Armênia e Letônia)

8. MANTER (linhas próprias) e CORRIGE | arm-lva.csv | Haykakan KhSH gavat | Frente. Fica linha própria, como a Azərbaycan SSR Kuboku, a Kubok Kazakhskoi SSR e a Kubok URSR. A en.wikipedia junta as finais soviéticas na página da copa nacional, mas é uma lista de compilação: nenhuma fonte fala em unificação pela FFA. Na observação, trocar "/ antecessora da Hayastani Gavat sem unificação clara (linha própria)" por "/ antecessora da Hayastani Gavat sem unificação (a en.wikipedia só lista as finais na mesma página) / a confirmar se os times de mestres jogavam: se ela virou copa só de КФК (como a Kubok URSR desde 1957), o fim passa ao último ano com eles" | https://en.wikipedia.org/wiki/Armenian_Cup
9. MANTER (linhas próprias) e CORRIGE | arm-lva.csv | Latvijas PSR kauss | Frente. Fica linha própria pelo mesmo motivo. A en.wikipedia e a lv.wikipedia listam as finais de 1946-1991 com as da Latvijas kauss, sem citar a LFF. A en.wikipedia diz só que na ocupação soviética a copa "served as a qualification tournament for the Soviet Cup". Na observação, trocar "sem unificação oficial clara (linha própria)" por "sem unificação oficial (as duas Wikipédias só listam as finais juntas, sem citar a LFF) / a confirmar se os times de mestres jogavam: se ela virou copa só de КФК (como a Kubok URSR desde 1957), o fim passa ao último ano com eles" | https://en.wikipedia.org/wiki/Latvian_Football_Cup

### Letônia

10. CORRIGE | arm-lva.csv | Latvijas PSR futbola Augstākā līga | Conferência (título de 1991) e frente (nível e 1941). Fica sem parte_de: o pacote lva-1 só tem a edição de 1991, e as de 1941-1990 não contam como títulos letões. Basta a nota nas duas linhas (decisão 11). Início 1941 fica: a RSSSF diz que a edição começou em junho de 1941 e parou com a invasão alemã. A RSSSF chama a liga de "Republikas A klase" desde 1963. Na observação, trocar "Republikas A klase em parte da era soviética (RSSSF)" por "Republikas A klase desde 1963 (RSSSF)". E trocar "/ o de 1991 conta como título da Letônia independente (RSSSF) / nível soviético de cada época a confirmar" por "/ a lv.wikipedia e a en.wikipedia dão 1945 como início (a 1ª edição completa) / o de 1991 conta como título letão: o pacote lva-1 tem essa edição (Campeonato Letão, Augstākā līga da RSS), sem parte_de porque as de 1941-1990 não contam / nível soviético: 3º em 1941-1962 (abaixo das Classes A e B) e 4º ou mais baixo depois (abaixo da Vtoraya liga)" | https://www.rsssf.org/tablesl/lethist.html
11. CORRIGE | arm-lva.csv | Virslīga | Conferência (título de 1991 e Ziemas kauss). Na observação, trocar "/ de 1945 a 1991 o título foi o da liga da RSS (linha própria), e a de 1991 conta como título letão /" por "/ de 1945 a 1991 o título foi o da liga da RSS (linha própria), e a de 1991 conta como título letão / o pacote lva-1 tem 1922-1926, 1927 a 1939-40 e 1991 até hoje, sem 1942-1943 nem 1945-1990 /". No fim, acrescentar: "/ a Virslīgas Ziemas kauss (2013-2018), torneio de inverno dos clubes da Virslīga, fica fora (pré-temporada)" | https://en.wikipedia.org/wiki/Virsligas_Winter_Cup
12. SAI | arm-lva.csv | Virslīgas Ziemas kauss | Conferência e frente. Sai como torneio de pré-temporada. A en.wikipedia a chama de "league cup", mas diz que era jogada no começo do ano e por isso se chamava Winter Cup: em 2016, de 18/01 a 20/02, com os oito clubes da Virslīga, semanas antes da liga. Nenhuma fonte dá o organizador. É o caso do Carlsberg Cup dinamarquês e da Würth Cup norueguesa, das ligas e de pré-temporada, que saíram no bloco 2 | https://en.wikipedia.org/wiki/2016_Virsligas_Winter_Cup
13. ABERTA | arm-lva.csv | níveis de baixo do entreguerras (1. klase de Riga e campeonatos das províncias, 1927-1940), não listados | Frente. A RSSSF (lethist) só cita a "1. grupas A apakšgrupa" de Riga em 1921-1925 e o grupo das províncias de 1923-1926, que já estão na observação do campeonato letão (parte da Virslīga). A lv.wikipedia da Virslīga e a da 1. līga não falam de níveis de baixo antes de 1992. O que falta: o nome e o período do 2º nível de 1927-1940 e se ele dava acesso à Virslīga. Se houver um 2º nível nacional com acesso, entra `LVA;nacional;;<nome>;2;liga;<início>;1940;extinto;2º nível do entreguerras, abaixo da Virslīga / acesso à Virslīga;<fonte>`. Se os campeonatos das províncias (Kurzeme, Vidzeme, Latgale, Zemgale) davam acesso, entram numa linha regional só, `LVA;regional;;<nome>;2;liga;...`, com as províncias na observação. Se não davam acesso, ficam fora. Onde buscar: as páginas de temporada da lv.wikipedia ou um livro da LFF | https://www.rsssf.org/tablesl/lethist.html
14. ABERTA | arm-lva.csv | níveis de baixo da RSS da Letônia (B klase e outros), não listados | Frente. Pelo critério do bloco 1 (uma linha por nível histórico dentro do 5º nível nacional), a B klase da RSS entraria: era o 4º nível em 1945-1962 e o 5º depois. Mas nenhuma fonte aberta dá o nome nem os anos: a en.wikipedia, a lv.wikipedia e a página da temporada de 1980 da ru.wikipedia não citam nível abaixo da liga da RSS. Os brutos da Ucrânia e do Azerbaijão também não têm essa linha (a Ucrânia ficou com uma linha regional de oblasts, sem início). Se uma fonte confirmar, entra `LVA;nacional;;Latvijas PSR futbola čempionāts B klasē;4;liga;<início>;<fim>;extinto;2º nível da RSS da Letônia, abaixo da Augstākā līga (A klase) / 4º nível soviético em 1945-1962 e 5º depois;<fonte>`. Se não, fica sem linha | https://en.wikipedia.org/wiki/Football_Championship_of_the_Latvian_SSR
15. ABERTA | arm-lva.csv | campeonato nacional de reservas (2015-2021), não listado | Frente. A lv.wikipedia confirma que os reservas jogaram a 1. līga até 2014 e voltaram em 2022, sem citar outra competição. A RSSSF de 2016 não traz reservas. Uma busca achou uma notícia da Delfi de 2015, citada na en.wikipedia, sobre o time reserva do Gulbene no "dublieru čempionāts" (campeonato de reservas), sem anos nem limite de idade. O que falta: se era da LFF, nacional e sem limite de idade. Se for, entra `LVA;nacional;;<nome>;;reservas;2015;2021;extinto;campeonato dos times reservas dos clubes da Virslīga nos anos em que eles ficaram fora da 1. līga / LFF;<fonte>`. Se for sub-21 ou sub-19, fica fora (base) | https://lv.wikipedia.org/wiki/Latvijas_futbola_1._līga

### Internacionais

16. NOVA | uefa.csv | Baltic League (1990) | Frente ("não achei outra internacional com clubes armênios ou letões"). Achei uma: a liga báltica de 1990, com 18 clubes da Lituânia, da Letônia e da Estônia, mais um clube de Kaliningrado. Não é convite: os clubes vinham das ligas, na saída do campeonato soviético. O organizador não aparece nas fontes. O nome leva o ano para não cair na chave da Baltic League de 2007-2010. Linha: `UEFA;internacional;;Baltic League (1990);;liga;1990;1990;extinto;Балтийская лига / Чемпионат Прибалтики 1990 / Baltijos lyga / Baltijas līga / campeonato em liga de abril a outubro de 1990 entre clubes da Lituânia, da Letônia e da Estônia, mais o Progress Cherniakhovsk (Kaliningrado, convidado) / organizador a confirmar / edição única / para os clubes lituanos foi a fase preliminar do primeiro campeonato da Lituânia / não é a Baltic League de 2007-2010 (linha própria);https://en.wikipedia.org/wiki/1990_Baltic_League`. Recado para o bloco 5: as frentes da Lituânia e da Estônia não repetem esta linha | https://ru.wikipedia.org/wiki/Балтийская_лига_1990

### Sites fora do ar ou com erro

- Páginas que não existem (404): ru.wikipedia Кубок_Латвийской_ССР_по_футболу. Não insisti.

### Resumo

- 16 decisões: 3 MANTER, 7 CORRIGE (duas delas mantêm a linha própria da copa da RSS), 2 NOVA, 1 SAI e 3 ABERTA. Nenhuma REPETIDA nem PARTE.
- ABERTA: os níveis de baixo do entreguerras letão, a B klase da RSS da Letônia e as reservas letãs de 2015-2021.

Arquivo gravado: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\europa4-rev\armlva\decisoes.md


## Europa, bloco 4: decisões das dúvidas da frente Bósnia e Kosovo (bih-kvx.csv) (24/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.
Não reabri o que a junção decidiu:
- a Prva liga NS BiH e o Doigravanje são PARTES da Premijer liga (o pacote bih-1 tem essas temporadas);
- a Kup NS BiH fica linha própria;
- Sarajevo e Banja Luka da frente YUG saíram como repetidas.

A dúvida da conferência sobre o KVX é a mesma da frente (decisão 19). Nenhuma linha BIH ou KVX se repete em uefa.csv, srb-yug.csv, cro-svn.csv, ukr-aze.csv ou sui-aut.csv.

### Bósnia: 1º nível
1. CORRIGE | bih-kvx.csv | Premijer liga Bosne i Hercegovine | Na observação, trocar "a en.wikipedia e a RSSSF contam numa lista só os campeões desde 1994-95 (linhas Prva liga NS BiH e Doigravanje za prvaka Bosne i Hercegovine), sem unificação formal conhecida" por "a en.wikipedia e a RSSSF contam numa lista só os campeões desde 1994-95 (a RSSSF dá a NSBiH como a única federação oficial do país): as linhas Prva liga NS BiH e Doigravanje za prvaka Bosne i Hercegovine são partes desta, e o pacote bih-1 tem essas temporadas" | https://rsssf.org/tablesb/bihchamp.html
2. CORRIGE | bih-kvx.csv | Doigravanje za prvaka Bosne i Hercegovine | Trocar "parte das linhas Prva liga NS BiH e Prva liga Herceg-Bosne" por "reunia os primeiros das linhas Prva liga NS BiH e Prva liga Herceg-Bosne" | https://rsssf.org/tablesb/bihchamp.html

### Bósnia: 2º e 3º níveis
3. MANTER (inicio 1995) e CORRIGE | bih-kvx.csv | Prva liga Federacije Bosne i Hercegovine | O texto da Wikipédia bs diz que a liga "nosila naziv" Druga liga NS BiH em 1995-98 e era "poznata kao" Prva B liga NS BiH em 1998-2000: a mesma competição, uma linha. Trocar "como liga de toda a Federação desde 2000-01 (a en.wikipedia dá fundação em 2000) / a Wikipédia bs a continua da Druga liga NS BiH (1995-96 a 1997-98) e da Prva B liga NS BiH (1998-99 e 1999-2000), 2º nível da NS BiH" por "Druga liga NS BiH de 1995-96 a 1997-98 e Prva B liga NS BiH em 1998-99 e 1999-2000 (2º nível da NS BiH), segundo o texto da Wikipédia bs / liga de toda a Federação desde 2000-01 (a infobox da Wikipédia bs e a en.wikipedia dão fundação em 2000, e a lista de campeões começa em 2000-01)" | https://bs.wikipedia.org/wiki/Prva_liga_FBiH
4. MANTER (inicio 2000) e CORRIGE | bih-kvx.csv | Druga liga Federacije Bosne i Hercegovine | Trocar "a en.wikipedia dá fundação em 1995 (provável conta do 3º nível da NS BiH, a confirmar)" por "a infobox da en.wikipedia dá fundação em 1995, sem texto que a explique (talvez o 3º nível da NS BiH) / em 1995-2000 a Druga liga NS BiH era o 2º nível (linha Prva liga Federacije Bosne i Hercegovine)" | https://en.wikipedia.org/wiki/Second_League_of_the_Federation_of_Bosnia_and_Herzegovina
5. MANTER e CORRIGE | bih-kvx.csv | Prva liga Republike Srpske | Acrescentar no fim " / sem liga da RS em 1993-94 e 1994-95 (a RSSSF lista campeões da Srpska só desde 1995-96, e a Kup RS começou em 1993-94)" | https://rsssf.org/tablesb/bihchamp.html
6. MANTER | bih-kvx.csv | Druga liga Republike Srpske | Mesmo início (decisão 5) | https://sr.wikipedia.org/wiki/Друга_лига_Републике_Српске_у_фудбалу
7. MANTER | bih-kvx.csv | Druga liga Herceg-Bosne | O 3º nível paralelo sem nome fica só na observação | https://hr.wikipedia.org/wiki/Prva_nogometna_liga_Herceg-Bosne

### Bósnia: 4º e 5º níveis
8. CORRIGE | bih-kvx.csv | Međužupanijska liga ZHŽ i HBŽ | nome → "Međužupanijska liga HBŽ i ZHŽ". Observação nova inteira: "Međužupanijska liga HBŽ/ZHŽ / League of West Herzegovina Canton na en.wikipedia / liga intercantonal do Cantão 10 (Hercegbosanska županija, BA-10, Livno) e da Herzegovina Ocidental (Zapadnohercegovačka županija, BA-08) / 4º nível / o campeão sobe para a Druga liga FBiH Jug / início a confirmar". fonte → https://en.wikipedia.org/wiki/League_of_West_Herzegovina_Canton
9. MANTER (uma linha só) | bih-kvx.csv | Četvrta liga Republike Srpske | Liga da FS RS em grupos com nome da entidade; os područni savezi não são subdivisões; não partir | https://sr.wikipedia.org/wiki/Четврта_лига_Републике_Српске_у_фудбалу
10. ABERTA | bih-kvx.csv | as 11 ligas de cantão e a Četvrta liga RS (inícios e 5º nível) | (a) manter início vazio com "início a confirmar" (linhas válidas, como os condados húngaros); (b) preencher quando houver fonte (savezi de cantão, sportdc.net, Wikipédia bs/hr). Cantões são de 1996: nenhuma liga antes de 1996-97, o mais provável 2000-01. Um 5º nível achado em outro cantão entra como linha nova, divisao 5 | https://en.wikipedia.org/wiki/Bosnia_and_Herzegovina_football_league_system

### Bósnia: copas
11. MANTER (uma linha só) | bih-kvx.csv | Superkup Bosne i Hercegovine | A en.wikipedia trata como uma competição da N/FSBiH: fundada 1997, edições 1997-2001, refeita em 2024. Os rótulos da RSSSF só marcam épocas | https://en.wikipedia.org/wiki/Supercup_of_Bosnia_and_Herzegovina
12. SAI | bih-kvx.csv | Kupovi kantonalnih nogometnih saveza FBiH | Só dão vaga na Kup FBiH (qualificatória da Kup BiH, sem campeão), ou seja, nas fases abertas da copa nacional (seção 3, item 6; como as megyei kupák e a KNVB Districtsbeker). Na Kup Federacije Bosne i Hercegovine, acrescentar no fim " / os clubes de baixo entram pelas copas dos 10 savezi de cantão (sem linha: só dão vaga nas fases abertas)" | https://en.wikipedia.org/wiki/Federation_of_Bosnia_and_Herzegovina_Cup
13. MANTER (sem linha) | bih-kvx.csv | copas dos područni savezi da RS (não listadas) | Mesmo critério da 12 | https://en.wikipedia.org/wiki/Republika_Srpska_Cup
14. ABERTA | bih-kvx.csv | copa da República Socialista da BiH (não listada) | Como a decisão 16 do bloco 3. (a) se uma fonte confirmar, entra `BIH;nacional;;Kup SR Bosne i Hercegovine;;copa;<início>;1990;extinto;copa da República da Bósnia e Herzegovina na Iugoslávia / FS BiH / classificava para a fase principal da Copa da Iugoslávia (linha YUG Kup maršala Tita) / sem unificação com a Kup BiH;<fonte>`; (b) se a fase bósnia era das copas das podsavezi, sem linha | https://rsssf.org/tablesb/bihcuphist.html

### Bósnia: era iugoslava
15. ABERTA | bih-kvx.csv | Republička liga Bosne i Hercegovine | sr.wikipedia: 1946 a 1987-88, 3º nível. Trocar já "(2º em 1946-47 e 1952, como nas outras repúblicas, a confirmar)" por "(2º em 1946-47 e 1952, como as ligas das repúblicas da Sérvia e da Croácia)". Fim: (a) se seguiu até 1991-92 abaixo da Međurepublička liga, fim 1991 e "4º nível de 1988 a 1992"; (b) se acabou em 1988, fim 1987 e trocar "depois a confirmar (provável 4º nível abaixo da Međurepublička liga até 1991-92)" por "a última edição foi a de 1987-88; em 1988 veio a Međurepublička liga (linha YUG)" | https://sr.wikipedia.org/wiki/Републичка_лига_Босне_и_Херцеговине_у_фудбалу
16. ABERTA | bih-kvx.csv | Zonske lige (Bosna i Hercegovina) | A linha fica (3º nível 1955-1973, como Zonske lige (Hrvatska)). (a) se seguiram abaixo da liga da república depois de 1973, fim = último ano achado (provável 1991) e níveis na observação; (b) se acabaram em 1973, fim 1972 | mesma fonte
17. CORRIGE | bih-kvx.csv | Prvenstvo Sarajevskog nogometnog podsaveza | Como as podsavezi croatas (fim 1940-41) e o subdivisoes.csv (SARP 1920-1941). fim 1943 → 1940. Trocar "1940-41 não terminada / de 1941 a 1943-44 campeonato de Sarajevo dentro do NDH, que dava vaga ao Prvenstvo NDH (linha CRO), a confirmar se é a mesma" por "1940-41 não terminada / no NDH, os clubes de Sarajevo jogaram o Prvenstvo NDH (linha CRO), direto em 1941 e 1942 e por um campeonato de Sarajevo que dava vaga nele em 1943 e 1943-44 (sem linha própria, como nas podsavezi croatas)" | https://rsssf.org/tablesb/bihchamp.html
18. CORRIGE | bih-kvx.csv | Prvenstvo Banjalučkog nogometnog podsaveza | fim 1943 → 1940. Trocar "em 1943 e 1943-44 campeonato de Banja Luka dentro do NDH, que dava vaga ao Prvenstvo NDH (linha CRO), a confirmar se é a mesma" por "no NDH, houve em 1943 e 1943-44 um campeonato de Banja Luka que dava vaga ao Prvenstvo NDH (linha CRO), sem linha própria, como nas podsavezi croatas (en.wikipedia, seção 'As part of Croatia' da lista de campeões bósnios)" | https://rsssf.org/tablesb/bihchamp.html

### Kosovo
19. MANTER (sem parte_de) e CORRIGE | bih-kvx.csv | Liga e Krahinës së Kosovës | Conferência e frente. KVX nacional, sem repetida em SRB. Sem parte: a RSSSF separa "as part of Yugoslavia" (1945 a 1990-91) de "as independent entity" (desde 1991-92) e o pacote kvx-1 faz o mesmo. fim fica 1990. Trocar "sem edição em 1953 / a sq.wikipedia lista campeões de 1945 a 1989-90 e a RSSSF até 1990-91" por "sem edição no ano de 1953 (de 1952 passou a 1953-54) / a RSSSF lista campeões de 1945 a 1990-91, a sq.wikipedia até 1989-90 / sem parte_de: a RSSSF e o pacote kvx-1 contam os títulos do Kosovo só desde 1991-92 (só a en.wikipedia os junta aos da Superliga)" | https://rsssf.org/tablesk/kosovochamp.html
20. MANTER (inicio 1991) e CORRIGE | bih-kvx.csv | Superliga e Kosovës | Trocar "sem edição em 1997-98 e 1998-99" por "1997-98 abandonada e 1998-99 não disputada (RSSSF)"; trocar "a sq.wikipedia põe a 1ª edição da liga independente em 1990-91" por "a sq.wikipedia põe a 1ª edição da liga independente em 1990-91, mas a RSSSF e o pacote kvx-1 começam em 1991-92 (o campeão de 1990-91 é o da liga da província)"; acrescentar no fim " / os clubes de etnia sérvia do Kosovo jogaram de 1991 a 1999 (e os do norte, depois) na pirâmide sérvia (linhas SRB, como o grupo Kosovo da Srpska liga em 1997-98)" | https://rsssf.org/tablesk/kosovochamp.html
21. MANTER (sem linha) | bih-kvx.csv | liga sérvia paralela no Kosovo | Os clubes sérvios jogavam nas divisões da FSS; fica só a nota da 20 | https://rsssf.org/tablesk/kosovochamp.html
22. CORRIGE | bih-kvx.csv | Liga e Parë e Kosovës | Trocar "houve uma 1ª liga independente nos anos 1990 / início a confirmar" por "nos anos 1990 foi a Liga e Parë e pavarur da FFK (2º nível paralelo, parado pela guerra em 1998-99), e desde 1999 Liga e Parë e Futbollit të Kosovës (sq.wikipedia) / início a confirmar (provável 1991-92, como a Superliga)" | https://sq.wikipedia.org/wiki/Liga_e_Parë_e_Kosovës
23. CORRIGE | bih-kvx.csv | Liga e Tretë e Kosovës | Mesma liga de 2006-07 ("formada de novo" em 2019-20). inicio 2019 → vazio; situacao ativo → intermitente. Trocar "formada de novo em 2019-20 com os clubes que saíram da Liga e Dytë, grupos A (Dukagjin) e B (Kosova) / a sq.wikipedia mostra uma Liga e Tretë em 2 grupos já em 2006-07 (início a confirmar)" por "já existia em 2006-07, em 2 grupos (sq.wikipedia) / parada depois (anos a confirmar) e formada de novo em 2019-20 com os clubes que saíram da Liga e Dytë, grupos A (Dukagjin) e B (Kosova) / início a confirmar" | https://en.wikipedia.org/wiki/Third_Football_League_of_Kosovo
24. ABERTA | bih-kvx.csv | inícios da Liga e Parë, Liga e Dytë e Liga e Tretë, e o 5º nível | (a) manter vazios com "início a confirmar"; (b) preencher com o site da FFK ou a RSSSF (provável 1991-92 a Parë, 1999-2000 a Dytë); (c) 5º nível só com nome e organizador | https://sq.wikipedia.org/wiki/Liga_e_Dytë_e_Kosovës
25. MANTER e CORRIGE | bih-kvx.csv | Kupa e Krahinës së Kosovës | Fica pela seção 3, item 3. Início vazio, fim 1990. Observação nova inteira: "copa da Província Autônoma do Kosovo na Iugoslávia (Kup Kosova) / a sq.wikipedia lista, numa seção à parte da Kupa e Kosovës ('Gjatë Jugosllavisë'), as finais de 1984-85, 1986-87 e 1987-88, sem unificação / 1ª edição, fim e vaga na Copa da Iugoslávia a confirmar" | https://sq.wikipedia.org/wiki/Kupa_e_Kosovës
26. CORRIGE | bih-kvx.csv | Kupa e Kosovës | Trocar "sem edição em 1997-98 e 1998-99" por "sem edição em 1997-98 e 1998-99 / em 1996-97 a final não foi jogada (sq.wikipedia)" | https://sq.wikipedia.org/wiki/Kupa_e_Kosovës

### Internacionais
27. MANTER (sem linha) | uefa.csv | internacionais com clubes bósnios ou kosovares | Nada falta | https://rsssf.org/tablesb/bihcuphist.html

Sites: sq.wikipedia Liga_e_Parë_e_Futbollit_të_Kosovës dá 404 (o certo é Liga_e_Parë_e_Kosovës); a busca por "Kup SR BiH" não achou nada.


## Europa, bloco 4: decisões das dúvidas da frente Finlândia e Cazaquistão (fin-kaz.csv) (24/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri o que a junção decidiu:
- a Mestaruussarja, o Jalkapallon SM-kilpailu (cup) e o Jalkapallon SM-kilpailu (1945-1947) são PARTE da Veikkausliiga (pacote fin-1);
- o título de campeão da RSS do Cazaquistão dado na zona da liga soviética (tipo turno) fica no Chempionat Kazakhskoi SSR.

A dúvida da conferência sobre a linhagem dos níveis de 1970 é a mesma da primeira dúvida da frente. Ela é respondida nas decisões 1 a 9.
Nenhuma linha FIN ou KAZ se repete em uefa.csv, cro-svn.csv, ukr-aze.csv, sui-aut.csv ou rus-urs.csv. A Copa da CEI já está em uefa.csv (Commonwealth of Independent States Cup).

### Finlândia: a linhagem dos níveis 2, 3 e 4 (conferência e frente)

A fi.wikipedia diz com todas as letras que as ligas foram renomeadas, e não substituídas:
- Suomensarja: "Syksyllä 1969 sarja nimettiin sarjauudistuksen yhteydessä II-divisioonaksi". A mesma página trata a B-sarja (1930-1935 e 1940-1941), a Itä–Länsi-sarja (1936-1939, "vastasi toiminnaltaan Suomensarjaa") e a Suomensarja numa página só, com uma lista só de vencedores. Em 1973 a I divisioona foi criada acima, e a II divisioona virou o 3º nível.
- Maakuntasarja: "sen nimeksi vuonna 1970 muutettiin III divisioona". A lista dela inclui a C-sarja de 1940-1941. A página do Kolmonen abre a história com "1936–1972 Maakuntasarja, 3. korkein sarjataso".
- Aluesarja: a tabela do sistema de ligas mostra a Aluesarja como 4º nível até 1969 e a IV divisioona no mesmo nível em 1970-1972, na mesma reforma. Não há frase explícita só para ela, mas o caso é o mesmo das outras duas.

Pela seção 4 (a mesma competição com outro nome é uma linha só), cada nível vira uma linha, com o nome e o nível de hoje. É o mesmo que já se fez na Mestaruussarja, que leva junto a A-sarja de 1930-1935.

1. REPETIDA | fin-kaz.csv | Suomensarja | Sai. Fica o Kakkonen (decisão 4). É a mesma liga, renomeada II divisioona no outono de 1969 e Kakkonen em 1994 | https://fi.wikipedia.org/wiki/Suomensarja_(jalkapallo)
2. REPETIDA | fin-kaz.csv | B-sarja | Sai. Fica o Kakkonen. É o 2º nível de 1930-1935 e 1940-1941, na mesma página e na mesma lista da Suomensarja | https://fi.wikipedia.org/wiki/Suomensarja_(jalkapallo)
3. REPETIDA | fin-kaz.csv | Itä-Länsi-sarja | Sai. Fica o Kakkonen. É o 2º nível de 1936-1939, que a fi.wikipedia diz que "funcionava como a Suomensarja", só sem esse nome oficial | https://fi.wikipedia.org/wiki/Suomensarja_(jalkapallo)
4. CORRIGE | fin-kaz.csv | Kakkonen | inicio: 1930. Observação nova inteira: "Tvåan / mesma liga com outros nomes: B-sarja 1930-1935 e 1940-1941, Itä–Länsi-sarja 1936-1939 (séries Leste e Oeste), Suomensarja (ou Suomi-sarja) 1943-1969, II divisioona 1970-1993 e Kakkonen desde 1994 / a fi.wikipedia trata as três primeiras numa página só e diz que a Suomensarja foi renomeada II divisioona na reforma do outono de 1969 / 2º nível 1930-1972, 3º nível 1973-2023 (com a I divisioona criada acima em 1973, ver Ykkösliiga) e 4º nível desde 2024 / sem edição em 1942 (guerra, a Suomensarja planejada para 1941-42 só começou em 1943) / grupos regionais na maior parte dos anos (série única em 1940-1941, três grupos 1970-1993, quatro em 1994, depois número variável) / conjunta do SPL e da TUL em 1943-44, versões separadas de cada federação 1945-1948 (a da TUL fica fora) e de novo conjunta desde 1948 / organizada pelo SPL, a liga mais baixa que ele organiza diretamente / não confundir com a Suomen sarja de 1926-1929 nem com a A-sarja (Suomen sarja) de 1930-1935, que são do 1º nível" | https://fi.wikipedia.org/wiki/Suomensarja_(jalkapallo)
5. REPETIDA | fin-kaz.csv | Maakuntasarja | Sai. Fica o Kolmonen (decisão 7). É a mesma liga, renomeada III divisioona em 1970 | https://fi.wikipedia.org/wiki/Jalkapallon_Maakuntasarja
6. REPETIDA | fin-kaz.csv | C-sarja | Sai. Fica o Kolmonen. É o 3º nível da temporada de guerra 1940-1941, que a fi.wikipedia põe na lista da Maakuntasarja | https://fi.wikipedia.org/wiki/Jalkapallon_Maakuntasarja
7. CORRIGE | fin-kaz.csv | Kolmonen | inicio: 1936. Isso resolve também a dúvida 1970 x 1973: o 1973 da en.wikipedia é o ano em que a liga passou a 4º nível. Observação nova inteira: "Trean / mesma liga com outros nomes: Maakuntasarja 1936-1939 e 1943-1969, C-sarja na temporada de guerra 1940-1941 (na lista da Maakuntasarja da fi.wikipedia), III divisioona desde 1970 (a Maakuntasarja foi renomeada nesse ano, fi.wikipedia) e Kolmonen desde meados dos anos 1990 / 3º nível 1936-1972, 4º nível 1973-2023 e 5º nível desde 2024 (a en.wikipedia dá o início em 1973, quando passou a 4º nível) / sem edição em 1942 / grupos dos distritos do SPL por qualificação desde 1936 / versões do SPL e da TUL em alguns anos (a da TUL fica fora), unidas em 1954 / grupos regionais: nove seções do SPL 1973-1995, grupos dos 12 distritos do SPL (Helsinki, Uusimaa, Kaakkois-Suomi, Itä-Suomi, Keski-Suomi, Keski-Pohjanmaa, Vaasa, Pohjois-Suomi, Satakunta, Tampere, Turku e Åland FF) 1996-2020, de novo do SPL desde a fusão dos distritos em 2020, hoje 10 grupos (Sul A-C, Oeste A-C, Leste AC1, AC2 e B, Norte) / abaixo, Nelonen (linha própria), Vitonen, Kutonen e Seiska, fora do corte" | https://fi.wikipedia.org/wiki/Jalkapallon_Maakuntasarja
8. REPETIDA | fin-kaz.csv | Aluesarja | Sai. Fica o Nelonen (decisão 9). A Aluesarja (4º nível 1956-1969) passou a IV divisioona na reforma de 1970, a mesma que renomeou a Suomensarja e a Maakuntasarja. Isso resolve também a dúvida do organizador, porque a linha deixa de existir | https://fi.wikipedia.org/wiki/Suomen_jalkapallon_sarjajärjestelmä
9. CORRIGE | fin-kaz.csv | Nelonen | inicio: 1956. Observação nova inteira: "Fyran / mesma liga com outros nomes: Aluesarja 1956-1969 (grupos regionais abaixo da Maakuntasarja), IV divisioona 1970-1993 e Nelonen desde 1994 / a tabela do sistema de ligas da fi.wikipedia dá a Aluesarja e a IV divisioona como o 4º nível antes e depois da reforma de 1970, a mesma que renomeou a Suomensarja e a Maakuntasarja (sem frase explícita só para a Aluesarja) / 4º nível 1956-1972, 5º nível 1973-2023 e 6º desde 2024 (a en.wikipedia dá o início em 1973) / entra por ter sido 4º e 5º nível / organizada pelo SPL até 1986 e pelos distritos (piirit) desde 1987, depois pelas regiões (Sul, Oeste, Leste, Norte) desde a fusão de 2020, numa linha só para todos os grupos / antes de 1956 o 4º nível eram as séries dos distritos (piirisarjat, sem linha) / o 6º nível de antes de 2024 (V divisioona, Vitonen) fica fora" | https://fi.wikipedia.org/wiki/Suomen_jalkapallon_sarjajärjestelmä
10. CORRIGE | fin-kaz.csv | Ykkösliiga | No fim da observação, acrescentar " / não é a sucessora da Suomensarja (a página de desambiguação da fi.wikipedia liga as duas só pelo nível): a Suomensarja virou a II divisioona, ver Kakkonen" | https://fi.wikipedia.org/wiki/Suomensarja_(jalkapallo)

### Finlândia: 1º nível e campeonato

11. MANTER e CORRIGE | fin-kaz.csv | Suomen sarja (1926-1929) | A liga existiu. A fi.wikipedia diz que foi a primeira liga nacional, jogada "propagandatarkoituksessa" (para divulgar o futebol) na temporada 1926-1927, com uns dez clubes do país todo. Em 1928-1929 foi dividida em três regionais por falta de dinheiro. O título seguia no campeonato em copa. Fica separada: é antecessora da A-sarja de 1930, sem unificação. fim: 1928 (a 2ª e última temporada começou em 1928). Observação nova inteira: "primeira liga nacional do SPL, jogada para divulgar o futebol (fi.wikipedia), em duas temporadas: 1926-1927, com uns dez clubes do país todo, e 1928-1929, dividida em três regionais por razões financeiras (Etelä-Suomen sarja, Pohjanmaan sarja e Savon sarja) / não dava o título, que seguia no campeonato em copa (ver Jalkapallon SM-kilpailu) / a fi.wikipedia a põe no começo da lista da Suomensarja / antecessora da A-sarja (Suomen sarja) de 1930-1935, 1º nível da Mestaruussarja, sem unificação" | https://fi.wikipedia.org/wiki/Suomensarja_(jalkapallo)
12. CORRIGE | fin-kaz.csv | Jalkapallon SM-kilpailu (1945-1947) | A fase final foi até 1948. A RSSSF diz "From 1945 to 1948, the Finnish championship was decided in a final tournament". A en.wikipedia diz que em 1948 as ligas do SPL e da TUL correram em dois grupos. Os seis primeiros de cada uma, com os quatro primeiros da Suomensarja, jogaram o grupo final. nome: "Jalkapallon SM-kilpailu (1945-1948)". fim: 1948. Observação nova inteira: "fase final à parte entre os melhores clubes das ligas internas do SPL (Mestaruussarja) e da TUL, que dava o título de campeão finlandês / 1945-1948 pela RSSSF / em 1948 as ligas do SPL e da TUL correram em dois grupos, e os seis primeiros de cada uma, com os quatro primeiros da Suomensarja, jogaram o grupo final (en.wikipedia) / a fi.wikipedia dá 1945-1947 porque trata 1948 como o ano da união das ligas / parte da lista de títulos de campeão finlandês (ver Mestaruussarja)". Na junção: trocar a chave em futebol/relacoes_inventario.py (FIN) para o nome novo e, na frase, "de 1945 a 1947" por "de 1945 a 1948" | https://www.rsssf.org/tablesf/finchamp.html
13. CORRIGE | fin-kaz.csv | Mestaruussarja | Na observação, trocar "em 1945-1947 o título foi decidido no SM-kilpailu à parte (linha própria)" por "em 1945-1948 o título foi decidido no SM-kilpailu à parte (linha própria)" | https://en.wikipedia.org/wiki/1948_Mestaruussarja

### Finlândia: o resto

14. ABERTA | fin-kaz.csv | piirisarjat (séries dos distritos do SPL, não listadas) | Pela regra dos níveis históricos, elas cabem numa linha regional só. Ficavam abaixo das ligas do SPL e davam acesso à Maakuntasarja, que se jogava "11 piirin kesken", por qualificação. Foram o 3º ou 4º nível até 1955 e o 5º até 1972. Mas nem a tabela do sistema de ligas nem a página da Maakuntasarja dão nome ou anos: a tabela só tem "–" abaixo das ligas do SPL. O que fazer em cada hipótese:
   - (a) se uma fonte der o início e o nível: NOVA `FIN;regional;;Piirisarjat;<3 ou 4>;liga;<início>;1972;extinto;séries dos distritos (piirit) do SPL abaixo das ligas nacionais / davam acesso à Maakuntasarja / <nível> até 1955 e 5º nível 1956-1972 / do 6º nível desde 1973 (fora do corte) / os clubes da TUL tinham as suas (ficam fora);https://fi.wikipedia.org/wiki/Jalkapallon_Maakuntasarja` (divisao = o nível mais alto achado);
   - (b) se nada se achar: fica só a nota que já está na observação do Nelonen (decisão 9).
   Recomendação: (b) por agora. Fonte: https://fi.wikipedia.org/wiki/Suomen_jalkapallon_sarjajärjestelmä
15. MANTER (sem linha) | fin-kaz.csv | supercopa nacional, Suomen Regions' Cup e pikkufinaali (não listadas) | Não achei supercopa. A Regions' Cup e a pikkufinaali são dos níveis amadores de baixo e só dão vaga na copa ou na Copa das Regiões da UEFA, o que não basta (seção 3, item 6). A nota já está na Suomen Cup | https://en.wikipedia.org/wiki/Finnish_Cup
16. MANTER (fora) | fin-kaz.csv | campeonatos da TUL (Liittosarja, Suursarja, copa da TUL e as versões TUL das ligas de 1945-1948, não listadas) | A TUL é a federação operária, paralela ao SPL até 1948 (e nos níveis de baixo até 1954). É o mesmo caso do ATSB alemão e do DFV tcheco. O título de 1945-1948, jogado entre clubes das duas, já está no SM-kilpailu | https://fi.wikipedia.org/wiki/Jalkapallon_Maakuntasarja

### Cazaquistão

17. CORRIGE | fin-kaz.csv | Chempionat Kazakhstana sredi lyubiteley | O nome oficial está no site da federação: «Қазақстан әуесқой лигасы» (Kazakhstan Aueskoi League na versão inglesa). nome: "Qazaqstan Äuesqoi Ligasy". Observação nova inteira: "Қазақстан әуесқой лигасы / Kazakhstan Aueskoi League (kff.kz) / campeonato nacional amador da Federação de Futebol do Cazaquistão criado em 2025: qualificação de maio a setembro em cada uma das 20 regiões e fase final no outono, pelo título de campeão do Cazaquistão entre amadores / entra porque o campeão sobe para a Ekinshi Liga (vaga na de 2026) / o campeão vai também à Copa do Cazaquistão e à Copa das Regiões da UEFA / a pirâmide listada vai até aqui". fonte: https://kff.kz/en/news/26886 | https://kff.kz/ru/news/26886
18. MANTER (sem linha) | fin-kaz.csv | campeonato amador com acesso antes de 2025 (não listado) | Não achei nenhum. De 2002 a 2015, a própria Ekinshi Liga era o campeonato amador (ru.wikipedia), e o anúncio de 2025 trata a Äuesqoi Ligasy como um torneio novo | https://ru.wikipedia.org/wiki/Вторая_лига_Казахстана_по_футболу
19. ABERTA | fin-kaz.csv | campeonato nacional de reservas (não listado) | Uma matéria da inform.kz fala de um "чемпионат Казахстана среди дублирующих составов клубов премьер-лиги", com o Sunkar de Kaskelen entre os clubes (anos 2000 ou 2010). A data não aparece, e a página deu 403. Hoje os times M jogam a Ekinshi Liga, e a QJ League (desde 2023) e o antigo campeonato молодёжный são de base. Faltam os anos e saber se havia limite de idade. O que fazer em cada hipótese:
   - (a) sem limite de idade: NOVA `KAZ;nacional;;Chempionat Kazakhstana sredi dublyorov;;reservas;<início>;<fim>;extinto;Чемпионат Казахстана среди дублирующих составов / campeonato de reservas dos clubes da Premer-Ligasy, da Federação de Futebol do Cazaquistão / hoje os times M jogam a Ekinshi Liga;<fonte>`;
   - (b) com limite (sub-21 ou menos): sem linha, por ser base.
   Fonte: https://www.inform.kz/ru/chempion-kazahstana-sredi-dublerov-razgromil-serebryanogo-prizera_a2505848
20. MANTER e CORRIGE | fin-kaz.csv | Liga Kubogy | Fica extinto, com fim 2024, como a League of Ireland Cup nesta junção. A en.wikipedia ainda a dá como ativa, mas só tem a edição de 2024, e a de 2026 é um link vazio. As notícias de 2026 só falam da Qazaqstan Kubogy. Na observação, trocar "edição única em 2024: sem edição em 2025 nem em 2026 na RSSSF / se volta, a confirmar" por "edição única em 2024, criada para a comercialização do futebol profissional / sem edição em 2025 nem em 2026 (RSSSF e notícias da temporada de 2026) / a en.wikipedia ainda a dá como ativa e tem um link vazio para 2026: se voltar, passa a intermitente" | https://en.wikipedia.org/wiki/Kazakhstan_League_Cup
21. MANTER (inicio 1992) | fin-kaz.csv | Birinshi Liga | A ru.wikipedia, na língua usada no país, dá 1992, com as temporadas amadoras de 1992 e 1993. A observação já diz que a en.wikipedia dá 1994 | https://ru.wikipedia.org/wiki/Первая_лига_Казахстана_по_футболу
22. CORRIGE | fin-kaz.csv | Chempionat Kazakhskoi SSR | O campeonato KFK voltou em 1984 e teve edições até 1991: a ru.wikipedia dá vencedor em todos esses anos. Só faltou em 1982-1983, quando se formou a zona 8 da Segunda Liga só com clubes cazaques. Na observação, trocar "sem edição 1939-1945 e 1982-1983 (ru.wikipedia)" por "sem edição 1939-1945 e 1982-1983 (em 1982 formou-se a zona 8 da Segunda Liga só com clubes cazaques) / de volta de 1984 a 1991, ao lado da zona 8 (ru.wikipedia)" | https://ru.wikipedia.org/wiki/Чемпионат_Казахской_ССР_по_футболу
23. MANTER (sem linha) | fin-kaz.csv | copas da AFC com clubes cazaques (1994-2001, não listadas) | São continentais da AFC e ficam para a etapa da Ásia. A Copa da CEI já está em uefa.csv | https://en.wikipedia.org/wiki/Kazakhstan_Premier_League

ABERTA: 2 (decisões 14 e 19).

## Europa, bloco 4: decisões das dúvidas da frente Liechtenstein, Moldávia e Faroé (lie-mda-fro.csv) (24/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.
Não reabri nada da junção: nenhuma decisão dela trata de LIE, MDA ou FRO.
A dúvida da conferência sobre MDA (os campeões da RSS na lista da FMF) é a mesma da frente sobre o início de 1940: as duas estão na decisão 2.
Nenhuma linha LIE, MDA ou FRO se repete em uefa.csv, sui-aut.csv, cro-svn.csv, ukr-aze.csv, rus-urs.csv ou rou-bul.csv. A única linha ligada a elas é a Atlantic Cup (ISL x FRO), em uefa.csv, que fica como está.

### Moldávia

1. MANTER (sem linha nova) | lie-mda-fro.csv | (nenhuma linha: Bessarábia do entreguerras) | Origem: frente. Antes de 1940 os clubes da atual Moldávia jogavam as competições romenas. Eles já estão em rou-bul.csv: a Liga de Est (série de Chișinău) e o Campionatul de război (a Cupa Basarabiei de 1941-42). Nada muda em lie-mda-fro.csv. | https://en.wikipedia.org/wiki/Moldovan_Liga

2. CORRIGE (sem parte_de) | lie-mda-fro.csv | Campionatul RSS Moldovenești | Origem: conferência e frente. Duas coisas.
   - **Não é parte da Liga Moldovei.** Nenhuma fonte diz que a FMF conta esses títulos como de campeão moldavo. A RSSSF usa dados da FMF para a lista de antes de 1992, mas conta os títulos do campeonato moldavo só desde 1992 ("35, since independence"). A en.wikipedia e a ru.wikipedia também não falam em unificação. O pacote mda-1 começa em 1992. Fica linha própria, como antecessora.
   - **inicio passa de 1945 para 1940.** A RSSSF (dados da FMF) e a en.wikipedia ("Founded 1940") têm a edição de 1940, com clubes de Chișinău, Bender, Bălți, Cahul, Orhei e Călărași. Só a ru.wikipedia começa em 1945. A frase "grupo de 2º nível em algumas épocas" estava errada: em 1971 o campeonato teve dois grupos, um de 1º e outro de 2º nível da república.

   Campo inicio: `1940`. Observação nova inteira: "Чемпионат Молдавской ССР по футболу / campeonato da RSS da Moldávia entre coletivos de cultura física (КФК), para os clubes que não jogavam a liga soviética (frente URS) / 1ª edição em 1940, depois da anexação soviética da Bessarábia, com clubes de Chișinău, Bender, Bălți, Cahul, Orhei e Călărași (RSSSF) / sem edição de 1941 a 1944 (guerra) / a ru.wikipedia lista só de 1945 a 1991 / a última edição, 1991-92, terminou em 1992 / nível na pirâmide soviética: 3º nos anos 1940 e 1950, depois 4º (a RSSSF diz 3º ou 4º na maior parte das épocas) / em 1971 em dois grupos, de 1º e de 2º nível da república (RSSSF) / substituído em 1992 pela Liga Națională (linha Liga Moldovei), sem unificação: a RSSSF tem a lista de campeões com dados da FMF, mas conta os títulos do campeonato moldavo só desde 1992, e o pacote mda-1 começa em 1992" | https://www.rsssf.org/tablesm/moldchamp.html

3. MANTER e CORRIGE | lie-mda-fro.csv | Cupa RSS Moldovenești | Origem: frente. A linha fica, e o critério é o mesmo de quatro outras repúblicas: as copas das RSS da Armênia (arm-lva.csv), da Letônia (arm-lva.csv), do Cazaquistão (fin-kaz.csv) e do Azerbaijão (ukr-aze.csv) ficaram com o período inteiro. Era a copa principal da república, a copa da subdivisão cujo campeonato entra (seção 3, item 3). A Ucrânia é um caso à parte. Lá, desde 1960, o título da república foi o da zona ucraniana da liga soviética. A copa dos times de mestres (1972-1976 e 1990-1991) tem linha própria. Por isso a copa de КФК de 1957 a 1991 ficou fora. Não proponho mudar a UKR. No fim da observação, acrescentar: " / fica como as copas das RSS da Armênia, da Letônia, do Cazaquistão e do Azerbaijão (linhas próprias): era a copa principal da república, cujos melhores clubes jogavam a liga soviética / na UKR a copa de КФК de 1957-1991 ficou fora porque lá o título da república era o da zona da liga soviética e a copa dos times de mestres tem linha própria" | https://en.wikipedia.org/wiki/Moldovan_Cup

4. MANTER (sem linha) | lie-mda-fro.csv | (nenhuma linha: Divizia de tineret-rezerve) | Origem: frente. Não entra, porque é base. A sucessora de hoje é a Liga Tineret e a Liga Tineret-2. O regulamento da FMF de 2025-26 as chama de "Campionatul Republicii Moldova la Fotbal Juniori", para jogadores de 16 a 20 anos. Não é um campeonato de reservas sem limite de idade (seção 1, fora do escopo: base). O acesso que ela dá à Liga 2 vai na observação da Liga 2 (decisão 7). | https://www.fmf.md/cdn/docs/Regulamentul%20+%20Anexe%20LT,LT-2%202025-26%20(1).pdf

5. CORRIGE | lie-mda-fro.csv | Campionatele raionale | Origem: frente. O 4º nível está confirmado. No regulamento do campeonato de 2026-27, os campeões dos campeonatos das associações territoriais filiadas à FMF podem pedir vaga na Liga 2. Fica uma linha só para o conjunto: são dezenas de raioane e municípios, mais do que as ~25 linhas que caberiam, e a fonte não dá a lista. O inicio fica vazio, porque nenhuma fonte dá o ano. Observação nova inteira: "Campionatele Asociațiilor Teritoriale de Fotbal (nome do regulamento da FMF) / campeonatos dos raioane e dos municípios (Chișinău, Bălți e outros), uma linha para o conjunto / organizados pelas associações territoriais filiadas à FMF / 4º nível: o campeão de cada um (e mais clubes nos campeonatos com mais de 10 times) pode pedir vaga na Liga 2, num torneio de qualificação com os dois últimos da Liga 2, se tiver a licença (regulamento de 2026-27, art. 4.13 a 4.16) / cada campeonato precisa de ao menos 6 times e 15 jogos / início e lista de associações a confirmar na fmf.md / a pirâmide vai até o 4º nível". Fonte nova: o regulamento. | https://www.fmf.md/cdn/docs/Regulamentul%20Campionatului%20RM%20la%20fotbal%202026-2027%20(ComEx%2019.06.2026)%20.pdf

6. MANTER (nome) e CORRIGE | lie-mda-fro.csv | Liga Moldovei | Origem: frente. O nome fica: "Liga Moldovei" é o título da página da ro.wikipedia, que a dá como nome usual. O nome oficial é Liga 7777 (patrocínio), segundo o regulamento da FMF de 2026-27 e a en.wikipedia ("Moldovan Liga"). Na observação, trocar "Liga desde 2025-26 (Liga 7777 por patrocínio)" por "Liga desde 2025-26 (oficialmente Liga 7777, por patrocínio, no regulamento da FMF de 2026-27)". Trocar também "substituiu o campeonato da RSS da Moldávia (linha Campionatul RSS Moldovenești)" por "substituiu o campeonato da RSS da Moldávia (linha Campionatul RSS Moldovenești), sem unificação: a RSSSF conta os títulos só desde 1992". | https://ro.wikipedia.org/wiki/Divizia_Na%C8%9Bional%C4%83

7. CORRIGE | lie-mda-fro.csv | Liga 2 | Origem: frente (consequência das decisões 4 e 5). No fim da observação, trocar " / abaixo dela os campeonatos raionais (linha própria)" por " / abaixo dela os campeonatos das associações territoriais (linha Campionatele raionale), cujos campeões disputam com os dois últimos da Liga 2 um torneio de qualificação / também podem pedir vaga o campeão da Liga Tineret (juniores, fora do escopo) e os segundos times dos clubes da Liga 7777 e da Liga 1 (regulamento da FMF de 2026-27)". | https://www.fmf.md/cdn/docs/Regulamentul%20Campionatului%20RM%20la%20fotbal%202026-2027%20(ComEx%2019.06.2026)%20.pdf

### Faroé

8. CORRIGE | lie-mda-fro.csv | 3. deild | Origem: frente. O nome antigo continua sem fonte direta. A RSSSF de 2004 só mostra até a 3. deild, que era então o 3º nível. A en.wikipedia da 3. deild dá só a fundação em 1980. O site da FSF hoje lista "3. deild menn". Na observação, trocar "4. deild até 2004 (a confirmar)" por "4. deild até 2004 (nome deduzido: a en.wikipedia da 2. deild diz que em 2005 o 4º nível passou a se chamar 3. deild, e a RSSSF não traz o 4º nível)". | https://en.wikipedia.org/wiki/3._deild

9. MANTER | lie-mda-fro.csv | 1. deild | Origem: frente. A Meðaldeildin (1943-1975) fica nesta linha. A RSSSF a dá como 2º nível, a lista de campeões do 2º nível começa em 1976 e a nota diz que a maioria dos clubes da Meðaldeildin era de times reservas dos clubes do topo. A 2. deild (3º nível) começa em 1976. | https://rsssf.org/tablesf/far2champ.html

10. CORRIGE | lie-mda-fro.csv | 2. deild | Origem: frente (par da decisão 9). No fim da observação, acrescentar: " / a en.wikipedia da 2. deild também liga a ela a Meðaldeildin de 1943, mas a RSSSF a dá como 2º nível de 1943 a 1975 (linha 1. deild)". | https://rsssf.org/tablesf/far2champ.html

11. CORRIGE | lie-mda-fro.csv | Stórsteypadystur | Origem: frente. A en.wikipedia dá "Stórsteypadystur, or simply Stórsteypið". O site da FSF usa Stórsteypið, ao lado da Løgmanssteypið. Campo nome: `Stórsteypið`. Na observação, trocar "Stórsteypið / Faroe Islands Super Cup" por "Stórsteypadystur (en.wikipedia) / Faroe Islands Super Cup" e trocar "organizador não citado na en.wikipedia (anúncios da FSF)" por "FSF (o site da federação a lista como Stórsteypið e a en.wikipedia usa os comunicados dela)". | https://en.wikipedia.org/wiki/Faroe_Islands_Super_Cup

12. MANTER e CORRIGE | lie-mda-fro.csv | FSF-Steypið | Origem: frente. A copa fica (seção 3, item 2: copa da federação). Não era convite: podiam jogar todos os clubes da 1. deild (2º nível) para baixo. O nome é da FSF, e a en.wikipedia usa o site da federação (football.fo) como fonte. A palavra "oficial" não aparece em nenhuma fonte. Na observação, trocar "copa só para os clubes da 2ª divisão para baixo" por "copa só para os clubes da 1. deild (2º nível) para baixo, criada para dar aos clubes menores a chance de um título" e trocar "organizador e status a confirmar na fsf.fo" por "da FSF pelo nome e pelas notícias no site da federação (football.fo), que a en.wikipedia usa como fonte". | https://en.wikipedia.org/wiki/FSF_Trophy

13. MANTER e CORRIGE | lie-mda-fro.csv | Meistaradeildin | Origem: frente. A troca de nome de 2026 está confirmada: a página da FSF se chama "MeistaraDeildin menn" e tem o campeão de 2026. O pacote fro-1 já tem "de novo em 2026". Na observação, trocar "Meistaradeildin menn desde 2026" por "Meistaradeildin menn desde 2026 (site da FSF)". | https://www.fsf.fo/kappingar-og-urslit/menn/meistaradeildin-menn/

### Liechtenstein

14. MANTER (inicio 1945) e CORRIGE | lie-mda-fro.csv | Liechtensteiner Cup | Origem: frente. A de.wikipedia dá a temporada 1945-46 ("Erstaustragung 1945/46"), com a final em 1946 (FC Triesen 3:1 FC Vaduz). Pela regra da seção 5.2, a temporada que cruza o ano usa o ano em que começou: 1945. Na observação, trocar "1ª edição em 1945-46 (a en.wikipedia dá 1945 e 1946)" por "1ª edição na temporada 1945-46, com a final em 1946 (de.wikipedia)". | https://de.wikipedia.org/wiki/Liechtensteiner_Cup

### Recado para a junção (fora do bruto)

- O id da Løgmanssteypið em competicoes.csv saiu `fro-nac-l-gmanssteypi`, porque o script tira o "ø". A FSF-Steypið virou `fro-nac-fsf-steypi` (sem o "ð"). Se o `juntar_inventario.py` passar a trocar ø por o e ð por d, os ids ficam `fro-nac-logmanssteypid` e `fro-nac-fsf-steypid`. Isso não muda o bruto. A decisão 11 muda o id da supercopa: `fro-nac-storsteypadystur` passa a sair do nome Stórsteypið.

ABERTA: nenhuma.

(Arquivo gravado em C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\europa4-rev\liemdafro\decisoes.md)
