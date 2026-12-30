# Inventário: decisões das dúvidas da CAF, bloco 2 (29/12/2026)

Revisão das 100 dúvidas do bloco 2 da etapa 6 (CAF), feita por um workflow: em cada frente, um revisor decidiu as
dúvidas com fonte e um aplicador pôs as decisões no bruto da frente. O resumo está em `duvidas.md`, "Revisão das dúvidas
do bloco 2 da CAF".

# Frente: Líbia e Mauritânia (lby-mtn.csv)

#### CAF, bloco 2: decisões das dúvidas da frente Líbia e Mauritânia (lby-mtn.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf2-rev\lbymtn\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". As subdivisões LBY TRP, CYR e FEZ e a MTN NKC ficam como estão.

As dúvidas da conferência sobre a Troisième Division de Nouakchott e sobre o Championnat mauritanien de 1973-1975 são as mesmas da frente. Por isso aparecem uma vez só (decisões 9 e 10).

Conferi os outros brutos do bloco 2, os do bloco 1 da CAF, o afc.csv e o conmebol-mundo.csv. Nenhum tem linha da Líbia ou da Mauritânia, então não há repetida.

Nenhuma decisão muda o nome de uma linha. As duas linhas com slug (Libyan Premier League = lby-1, Super D1 = mtn-1) só mudam na observação. Nenhuma vira PARTE.

Usei as páginas da RSSSF guardadas nos pacotes (data/coleta/lby-1/rsssf e data/coleta/mtn-1/rsssf), que são as mesmas do site. Todos os trechos a trocar foram conferidos: cada um aparece uma vez só no bruto.

##### Líbia

1. CORRIGE | lby-mtn.csv | Libyan Premier League | Frente (fim das ligas provinciais).
   - A disputa nacional entre os campeões provinciais também aconteceu em 1975/76 e 1976/77, e não só em 1977/78.
   - A página de 1975/76 diz "played between provincial champions".
   - A de 1976/77 tem uma fase final de 3 clubes, um de cada província.
   - A de 1974/75 é uma liga única de 12 clubes.
   - Na observação, trocar "de 1963/64 a 1967/68 e em 1977/78 decidida entre os campeões das ligas provinciais Western, Eastern e Southern Province (linhas próprias) / liga única desde 1968/69," por "de 1963/64 a 1967/68 e de 1975/76 a 1977/78 decidida entre os campeões das ligas provinciais Western, Eastern e Southern Province (linhas próprias) / liga única de 1968/69 a 1974/75 e depois de 1977/78,".
   - A linha tem o slug lby-1: só a observação muda, o nome fica.
   Fonte: https://www.rsssf.org/tablesl/lib76.html

2. MANTER e CORRIGE | lby-mtn.csv | Western Province League (Tripolitania) | Frente (fim).
   - O fim 1977 fica: 1977/78 foi a última fase nacional entre campeões provinciais. A Wikipédia en diz: "reverted to its original format, where the winners of the three regional titles came together".
   - Nenhuma fonte diz que a liga seguiu depois como nível de baixo.
   - Na observação, trocar "o campeão disputou o título nacional de 1963/64 a 1967/68 e em 1977/78 (fim pela última fase nacional entre campeões regionais, a confirmar)" por "o campeão disputou o título nacional de 1963/64 a 1967/68 e de 1975/76 a 1977/78 (RSSSF: 'played between provincial champions' em 1975/76) / fim em 1977/78, a última fase nacional entre campeões provinciais / de 1968/69 a 1974/75 e depois de 1977/78 não se sabe se a liga seguiu como nível de baixo (há acesso ao 1º nível desde 1970/71, sem dizer de que liga vinham os que subiam)".
   Fonte: https://www.rsssf.org/tablesl/lib76.html

3. MANTER e CORRIGE | lby-mtn.csv | Eastern Province League (Cyrenaica) | Frente (fim e início).
   - O fim 1977 fica, pelo mesmo motivo da decisão 2.
   - O início 1949 também fica, mas sem certeza. Ele vem da frase "There were three regional leagues in Libya since 1949", da Wikipédia en. Essa frase cita a página da RSSSF de 1949-1962, que só tem dados da Tripolitânia.
   - Na observação, trocar "o campeão disputou o título nacional de 1963/64 a 1967/68 e em 1977/78 (Al-Ahly Benghazi 1962/63, Al-Hilal Benghazi 1964/65, Darnes 1965/66, Al-Nasr 1977/78) / a Wikipédia dá as três ligas regionais desde 1949, sem dados de edições" por "o campeão disputou o título nacional de 1963/64 a 1967/68 e de 1975/76 a 1977/78 (RSSSF) / fim em 1977/78, a última fase nacional entre campeões provinciais, sem fonte de que tenha seguido como nível de baixo / início em 1949 só pela frase 'three regional leagues in Libya since 1949' da Wikipédia en (Football in Libya), que cita a página da RSSSF de 1949-1962, só com dados da Tripolitânia: início exato desconhecido / na era italiana, a Prima Divisione della Cirenaica (linha própria)".
   Fonte: https://en.wikipedia.org/wiki/Football_in_Libya

4. MANTER e CORRIGE | lby-mtn.csv | Southern Province League (Fezzan) | Frente (fim e início).
   - Mesmo caso da decisão 3.
   - Na observação, trocar "o campeão disputou o título nacional de 1963/64 a 1967/68 e em 1977/78 (Hilal Sabha 1962/63 a 1965/66, Ahli Sabha 1966/68, Al-Korthabea 1977/78) / a Wikipédia dá as três ligas regionais desde 1949, sem dados de edições" por "o campeão disputou o título nacional de 1963/64 a 1967/68 e de 1975/76 a 1977/78 (RSSSF) / fim em 1977/78, a última fase nacional entre campeões provinciais, sem fonte de que tenha seguido como nível de baixo / início em 1949 só pela frase 'three regional leagues in Libya since 1949' da Wikipédia en (Football in Libya), que cita a página da RSSSF de 1949-1962, só com dados da Tripolitânia: início exato desconhecido".
   Fonte: https://www.rsssf.org/tablesl/libpostww2.html

5. CORRIGE | lby-mtn.csv | Libyan First Division | Frente (início 1963).
   - O ano de 1963 vem só da infobox da Wikipédia en, que não cita fonte.
   - De 1963/64 a 1967/68, o topo era um playoff entre os campeões provinciais, sem sinal de uma 2ª divisão nacional.
   - A 1ª edição conhecida na RSSSF é a de 1991/92.
   - Campo inicio: 1991.
   - Na observação, trocar "/ a Wikipédia en dá fundação em 1963, sem fonte / campeões conhecidos desde 1991/92 (RSSSF)" por "/ início pela 1ª edição conhecida, 1991/92 (RSSSF) / a Wikipédia en dá fundação em 1963, na infobox e sem fonte / há acesso e rebaixamento no 1º nível desde 1970/71 (RSSSF), sem dizer de que liga vinham os que subiam".
   Fonte: https://www.rsssf.org/tablesl/lib2champ.html

6. MANTER e CORRIGE | lby-mtn.csv | Libyan Second Division | Frente (ligação do 3º nível antigo com o novo).
   - A ligação está certa.
   - A RSSSF tem uma Third Division com uma só edição conhecida, a de 2007/08.
   - Desde 2022/23, o 3º nível se chama Second Division.
   - É o mesmo nível com outro nome, então fica uma linha só.
   - Na observação, trocar "(RSSSF: campeão 2007/08 Wefaq Ajdabiya, 1ª edição conhecida)" por "(RSSSF: só a edição de 2007/08 é conhecida antes de 2022/23, nenhuma de 2008/09 a 2021/22)".
   Fonte: https://www.rsssf.org/tablesl/lib2023.html

7. SAI (fica fora, sem linha nova) e CORRIGE | lby-mtn.csv | Libyan Cup | Frente (Libyan Trophy).
   - O artigo "Libyan League Cup" da Wikipédia en (2007/08 a 2009/10, todos os clubes da Premier League) não tem fonte nem organizador.
   - As páginas da RSSSF dessas três temporadas não têm essa copa. Por isso ela fica fora.
   - Na observação, acrescentar no fim: "/ a Libyan League Cup ou Libyan Trophy (2007/08 a 2009/10, só clubes da Premier League) aparece só na Wikipédia en, sem fonte nem organizador, e não está nas páginas de temporada da RSSSF: fica fora".
   Fonte: https://en.wikipedia.org/wiki/Libyan_League_Cup

8. MANTER (fora) | lby-mtn.csv | Western Province League (Tripolitania) e Prima Divisione della Cirenaica | Frente (CST, torneios de 1932 e troféus da Cirenaica).
   - Continuam fora, como a frente fez.
   - O campeonato do CST era "restricted to Italian clubs". É uma liga étnica ou paralela, e sai.
   - A Coppa del Decennale, a Coppa Hassuna Pascià e os troféus da Cirenaica são torneios de troféu ou comemorativos. Também saem.
   - A Coppa Arpinati de 1931/32 segue como o título daquele ano, dentro da Prima Divisione della Cirenaica.
   - Nada muda nas linhas.
   Fonte: https://www.rsssf.org/tablesl/libpostww2.html

##### Mauritânia

9. CORRIGE | lby-mtn.csv | Troisième Division de Nouakchott | Conferência e frente.
   - É um nível da pirâmide da FFRIM: 10 clubes de Nouakchott em 2010. Os dois primeiros sobem ("Promoted") no lugar dos dois rebaixados da fase de Nouakchott da 2ª divisão.
   - Pela regra da África, a pirâmide da federação entra mesmo amadora. Por isso a linha fica, como liga da subdivisão.
   - Nenhuma outra página da RSSSF, de 2000 a 2025/26, tem 3º nível.
   - Campos: escopo estadual (a uf NKC fica), fim 2010, situacao extinto.
   - Observação nova inteira: "3º nível, na Zone Spéciale de Nouakchott, abaixo da fase de Nouakchott da Super D2 / torneio de 10 clubes de Nouakchott em 2010, com acesso dos dois primeiros (RSSSF), a única edição conhecida / nenhuma outra página de temporada da RSSSF (2000 a 2025/26) tem 3º nível, nem em Nouakchott nem fora dela: se aparecer fonte de outras edições, o fim e a situação mudam / até onde se sabe a pirâmide não passa do 3º nível".
   Fonte: https://www.rsssf.org/tablesm/maur2010.html

10. MANTER e CORRIGE | lby-mtn.csv | Championnat mauritanien de football (1973-1975) | Conferência e frente (clubes ou seleções).
   - Fica com tipo liga e divisão 1.
   - A lista de campeões da RSSSF diz "the title was decided between the winners of (four) zonal leagues" e conta 1974 e 1975 como épocas do campeonato. "Ligas zonais" sugere clubes.
   - A página de 1973/74, porém, diz que não se sabe se eram clubes ou seleções, e os nomes são de cidades.
   - Se uma fonte mostrar que eram seleções: tipo selecoes e divisão vazia.
   - O fim 1975 fica.
   - Na observação, trocar "não se sabe se jogavam clubes ou seleções regionais (RSSSF) / a RSSSF lista as épocas 1974 e 1975 com campeão desconhecido" por "a lista de campeões da RSSSF diz que o título era decidido 'between the winners of (four) zonal leagues' e conta 1974 e 1975 como épocas com campeão desconhecido / a página de 1973/74 não sabe se jogavam clubes ou seleções regionais (os nomes são de cidades: Kiffa, Rosso, Nouakchott): se forem seleções, o tipo passa a selecoes / a lista usa o ano do fim ('1974' é a 1973/74) e não diz se '1975' é a 1974/75 ou o ano de 1975".
   Fonte: https://www.rsssf.org/tablesm/maurchamp.html

11. MANTER e CORRIGE | lby-mtn.csv | Super D2 | Frente (início 1993).
   - O 1993 fica: a Wikipédia en diz "since at least 1993" e cita a RIM Sport. A RSSSF tem a liga desde 2000.
   - Na observação, trocar "existe desde pelo menos 1993 (Wikipédia en)" por "existe desde pelo menos 1993 (Wikipédia en, pela RIM Sport) / a RSSSF a tem desde 2000".
   - Acrescentar no fim: "/ abaixo, em 2010, a Troisième Division de Nouakchott (linha própria)".
   Fonte: https://en.wikipedia.org/wiki/Super_D2

12. MANTER e CORRIGE | lby-mtn.csv | Supercoupe de Mauritanie | Frente (fim).
   - Fica extinta, com fim 2018. As páginas da RSSSF de 2018/19 a 2025/26 não têm supercopa.
   - Na observação, trocar "sem edição conhecida depois de 2018 (a confirmar)" por "nenhuma edição nas páginas de temporada da RSSSF de 2018/19 a 2025/26 / a tabela da Wikipédia en põe as finais da copa de 2019 a 2021 como se fossem supercopas".
   Fonte: https://www.rsssf.org/tablesm/maurcuphist.html

13. MANTER e CORRIGE | lby-mtn.csv | Coupe de la Ligue Nationale | Frente (fim).
   - Fica extinta, com fim 2018: a última edição na lista da RSSSF é a de 2018/19.
   - Na observação, trocar "sem edição conhecida depois de 2018/19 (a confirmar)" por "nenhuma edição nas páginas de temporada da RSSSF de 2019/20 a 2025/26".
   Fonte: https://www.rsssf.org/tablesm/maur2026.html

14. MANTER (fora) | lby-mtn.csv | Coupe du Président de la République | Frente (Tournoi Mattel e copa de 1974).
   - Os dois continuam fora.
   - O Tournoi de Football Mattel de 2004 tinha 4 clubes e nome de patrocinador, sem vaga nem critério da federação. É torneio de promotor, e sai.
   - A copa de 1974 foi ganha por "Nouakchott (presumably a regional selection)". A RSSSF considera oficial só a partir de 1976.
   - A observação já diz isso. Nada muda.
   Fonte: https://www.rsssf.org/tablesm/maurcuphist.html

ABERTA: 0.

# Frente: Congo e Camarões (cgo-cmr.csv)

#### CAF, bloco 2: decisões das dúvidas da frente Congo e Camarões (cgo-cmr.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf2-rev\cgocmr\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". Nenhuma das partes da junção é do Congo ou dos Camarões (não houve parte proposta no bloco 2).

Três dúvidas da conferência são desta frente. Duas são as mesmas da frente (Brazzaville e Pointe-Noire; o Tournoi Inter-Poules) e aparecem uma vez só. A terceira (o uf DLA de Douala) está na decisão 10.

Conferi os outros brutos do bloco (lby-mtn, austral, gha-tog, sen-gui-nig, ken-uga), os do bloco 1 da CAF (caf, egy-sdn, mar, alg-tun, rsa, tan-zan, ang-cod, oeste), o afc.csv e o conmebol-mundo.csv. Nenhuma linha CGO ou CMR se repete neles. O Stanley Pool Championship e a Stanley Pool Cup estão só em ang-cod.csv (pais CAF), e a Coupe de l'A.E.F. só em caf.csv. O cgo-cmr.csv não as repete.

Nenhuma decisão muda o nome de uma linha com slug. A Ligue 1 (cgo-1) e a Elite One (cmr-1) não mudam. Os pacotes cgo-1 (1961-2025) e cmr-1 (1961-2026) não contam nenhuma competição da era colonial. Por isso nenhuma decisão vira PARTE.

Uma decisão muda o id de uma linha sem slug: o Championnat de Douala passa de uf DLA para LT (decisão 10).

##### Brazzaville e Pointe-Noire: a era colonial e o 3º nível de hoje

Critério, o mesmo do bloco 1 (decisões 4 a 6 da frente Angola e RD Congo): uma linha só quando uma fonte dá uma lista única e seguida do mesmo organizador (a EPFKIN de Kinshasa, numerada de 1 a 106). Linhas separadas quando nenhuma fonte dá essa lista (Luanda e Benguela).

A RSSSF (kongchamp) só lista os campeões nacionais (desde 1961) e o Championship of Moyen-Congo (1953 e 1958). Das ligas de Brazzaville e de Pointe-Noire da era colonial, ela só dá frases soltas (1931, 1945-1950, 1955; 1940, 1945). Não há lista única. Os organizadores mudaram: a fédération autonome indigène (1931), a liga de Brazzaville, a sous-ligue da Ligue de football d'AEF (1955) e a FECOFOOT (1962). Então as duas linhas se separam, como Accra, Dakar, Kampala, Douala, Lourenço Marques e Luanda. O corte é a independência (1960), como em Luanda (1974). A liga colonial é de cidade (escopo local), como a Lagos League e a Accra League.

1. NOVA | cgo-cmr.csv | Championnat de Brazzaville | Conferência e frente. Linha da liga de Brazzaville da era colonial, separada da Division 1 Départementale de Brazzaville.
   `CGO;local;BZV;Championnat de Brazzaville;1;liga;1931;1960;extinto;Ligue de Brazzaville, sous-ligue de Brazzaville da Ligue de football d'AEF (1955) / 1931: 1º campeonato do país, da fédération autonome indigène des sports athlétiques (Etoile de Poto-Poto campeão), depois a liga de Brazzaville (Renaissance de Poto-Poto campeão de 1945 a 1950) / liga de cidade da era colonial, topo dos clubes africanos de Brazzaville e topo de fato do território com a de Pointe-Noire (os clubes europeus jogavam o Stanley Pool Championship, em ang-cod.csv, pais CAF) / dava o campeão de Brazzaville ao Championnat du Moyen-Congo (1953 e 1958) / fim no ano da independência, a confirmar / sucessora sem unificação: a Division 1 Départementale de Brazzaville (linha própria), separada porque nenhuma fonte dá uma lista única das duas / o projeto (cgo-1) não a conta;https://www.rsssf.org/tablesk/kongchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kongchamp.html

2. CORRIGE | cgo-cmr.csv | Division 1 Départementale de Brazzaville | Conferência e frente. O nome fica (não tem slug nem é pai de parte).
   - inicio: 1931 passa a 1961 (o 1º campeonato nacional, de 1961, foi entre os campeões de Brazzaville e de Pointe-Noire, RSSSF).
   - Observação nova inteira: "Ligue de Football de Brazzaville (LIFOBRA), Première Division de Brazzaville, Brazzaville First Division / liga departamental da era independente (FECOFOOT desde 1962): de 1961 a 1978 e de 1995 a 2008 classificava ao campeonato nacional / início em 1961, o 1º campeonato nacional com o campeão de Brazzaville, a confirmar / sucessora sem unificação do Championnat de Brazzaville da era colonial (linha própria, 1931-1960), separada porque nenhuma fonte dá uma lista única das duas / 3º nível hoje (o campeão sobe à Ligue 2) / abaixo: Division 2 e Division 3 de Brazzaville (linhas próprias)".
   Fonte: https://www.rsssf.org/tablesk/kongchamp.html

3. NOVA | cgo-cmr.csv | Championnat de Pointe-Noire | Conferência e frente. Linha da liga de Pointe-Noire da era colonial, pelo mesmo critério.
   `CGO;local;16;Championnat de Pointe-Noire;1;liga;1940;1960;extinto;Ligue de Pointe-Noire / 1ª liga em 1940, com clubes militares e a AS Ponténégrine (Marine campeão em 1940 e 1945) / liga de cidade da era colonial, topo de fato de Pointe-Noire / dava o campeão de Pointe-Noire ao Championnat du Moyen-Congo (final de 1958 com a AS Ponténégrine) / fim no ano da independência, a confirmar / sucessora sem unificação: a Division 1 Départementale de Pointe-Noire (linha própria), separada porque nenhuma fonte dá uma lista única das duas / o projeto (cgo-1) não a conta;https://www.rsssf.org/tablesk/kongchamp.html`
   Fonte: https://www.rsssf.org/tablesk/kongchamp.html

4. CORRIGE | cgo-cmr.csv | Division 1 Départementale de Pointe-Noire | Conferência e frente. O nome fica.
   - inicio: 1940 passa a 1961.
   - Observação nova inteira: "Ligue de Football de Pointe-Noire, Ligue régionale du Kouilou (2002), ligue départementale de Kouilou (2007) / liga departamental da era independente (FECOFOOT desde 1962): de 1961 a 1978 e de 1995 a 2008 classificava ao campeonato nacional / início em 1961, o 1º campeonato nacional com o campeão de Pointe-Noire, a confirmar / sucessora sem unificação do Championnat de Pointe-Noire da era colonial (linha própria, 1940-1960), separada porque nenhuma fonte dá uma lista única das duas / o departamento de Pointe-Noire foi separado do Kouilou nos anos 2000 (Kouilou em linha própria) / 3º nível hoje (o campeão vai à Ligue 2)".
   Fonte: https://www.rsssf.org/tablesk/kongchamp.html

5. CORRIGE | cgo-cmr.csv | Championnat du Moyen-Congo | Só a observação, para citar as linhas novas. Trocar "(final em ida e volta entre os campeões de Brazzaville e de Pointe-Noire)" por "(final em ida e volta entre os campeões de Brazzaville e de Pointe-Noire, do Championnat de Brazzaville e do Championnat de Pointe-Noire, linhas próprias)".
   Fonte: https://www.rsssf.org/tablesk/kongchamp.html

##### Congo: o 2º nível e as copas

6. MANTER | cgo-cmr.csv | Ligue 2 e National B | Frente. Ficam em linhas separadas, sem parte.
   - A RSSSF de 2013 dá as duas na mesma temporada. A Ligue 2 tinha 2 zonas (Brazzaville e Pointe-Noire) e playoff de acesso à Ligue 1. O National B 2013/14 teve 16 clubes das ligas regionais, e os 2 vencedores "are promoted to Ligue 2". Em 2013, o National B era o nível abaixo da Ligue 2. Não é a mesma competição nem parte dela.
   - A página de 2013 não diz que a Ligue 2 é nova. O início fica em 2013, a confirmar, como a observação já diz.
   Fonte: https://www.rsssf.org/tablesk/kong2013.html

7. MANTER | cgo-cmr.csv | Coupe du Congo | Frente. Fica com início em 1982. A RSSSF diz que as edições de 1974 a 1981 são "unofficial or belong to a predecessor tournament", e elas seguem na observação. Não têm organizador nem nome conhecido, por isso não ganham linha própria.
   Fonte: https://www.rsssf.org/tablesk/kongcuphist.html

8. MANTER | cgo-cmr.csv | Coupe de la Fédération Congolaise de Football | Frente. Fica, com 2002-2002. A RSSSF a dá como "first edition; winners qualify for CAF Champions Cup". Era da federação, com 1/8 de final e fase de liga de 4 clubes (Manchester, AS Police, Etoile du Congo e Nico-Nicoyé), em Brazzaville e Pointe-Noire. É copa oficial com vaga continental, não torneio de convite. A observação já diz isso.
   Fonte: https://www.rsssf.org/tablesk/kong02.html

9. MANTER | cgo-cmr.csv | Coupe de la Ligue de Brazzaville | Frente. Fica, e as outras seguem fora.
   - Brazzaville é departamento (uf BZV), e a liga departamental dava vaga ao campeonato nacional. Pela seção 3, item 3, a copa da subdivisão entra. A regra "copa de liga de cidade sai" vale para as ligas locais, não para esta (como a Super Coupe de Kinshasa no bloco 1).
   - Seguem fora: a Coupe de la Ville de Brazzaville (torneio de abertura de temporada, que sai como pré-temporada), a Coupe de la Ligue de Pointe-Noire (só vista em 2010, como fase da Coupe du Congo) e a Coupe Président de la République 2006 (edição única, sem vaga).
   - A Super Coupe du Congo também fica como está (2000 a ?, intermitente): as fontes só dão as edições de 2001, 2007, 2011 e 2019, e a observação já diz isso.
   Fonte: https://www.rsssf.org/tablesk/kong2010.html

##### Camarões: a era colonial

10. CORRIGE | cgo-cmr.csv | Championnat de Douala | Conferência. uf: DLA passa a LT (Littoral). O id passa de cmr-dla-championnat-de-douala a cmr-lt-championnat-de-douala. A linha não tem slug nem é pai de parte.
    - Pela seção 5.2, o uf é o código ISO 3166-2, e o dos Camarões só tem as 10 regiões. Douala fica no Littoral. Na CAF, as ligas de cidade usam o código da subdivisão que as contém: Lagos LA, Accra AA, Dakar DK.
    - Tirar a linha "CMR;DLA;Douala;cidade" de subdivisoes.csv: o Championnat de Douala era o único uso.
    - O escopo local e a divisão 1 ficam. Ela dava representantes ao Championnat Territorial (seção 3, item 4).
    Fonte: https://www.rsssf.org/tablesk/kamchamp.html

11. MANTER | cgo-cmr.csv | Championnat de Douala | Frente (Wouri e Littoral; Yaoundé). Fica uma linha, com fim em 1955.
    - A RSSSF dá o campeonato do Wouri em 1953/54 e o do Littoral em 1955/56, os dois com "Caïman (Douala) [ahead of Léopard]", os mesmos clubes de Douala. Nenhuma fonte diz que são competições diferentes. Seguem na observação, que já diz isso.
    - A liga colonial de Yaoundé segue sem linha. A RSSSF só cita clubes de Yaoundé nas finais territoriais (Canon em 1940/41, Diamant em 1955/56), sem nenhum dado da liga.
    Fonte: https://www.rsssf.org/tablesk/kamchamp.html

12. MANTER | cgo-cmr.csv | West Cameroon League | Frente. Fica regional, sem uf, divisão 1, com início vazio.
    - A RSSSF de 1968 dá a liga do Camarões Ocidental com 16 clubes de topo, em 2 grupos (Coastal ou South Pool e Grassland ou North Pool). Ela diz que "after this season, the Western league was made a second level feeder league" ("another source states this happened in 1972 only"). Foi o topo do Camarões Ocidental: a divisão 1 é o nível mais alto que teve.
    - A RSSSF não tem página própria nem nome oficial. O nome descritivo fica, e a observação já diz "início e nome oficial a confirmar". A liga do Southern Cameroons britânico de antes de 1961 segue sem linha: nenhuma fonte a dá.
    Fonte: https://www.rsssf.org/tablesk/kam68.html

13. MANTER | cgo-cmr.csv | Coupe du Cameroun (1941-1959) | Frente. Fica uma linha só, separada da Coupe du Cameroun. A RSSSF lista os troféus coloniais em sequência, antes da copa de 1960, sem dizer que são a mesma competição. É o mesmo caso da Coupe d'Algérie (1957-1962) do bloco 1. É antecessora sem unificação, e o projeto não tem pacote de copa dos Camarões.
    Fonte: https://www.rsssf.org/tablesk/kamcuphist.html

##### Camarões: a 2ª e a 3ª divisão

14. MANTER | cgo-cmr.csv | Division 2 (1960-1973) e Elite Two | Frente. Ficam separadas, sem parte. A RSSSF diz que "between 1960 and 1973 a nationwide second division ... existed" e que depois ela foi dividida em seções regionais (o Tournoi Inter-Poules, de 1974 a 2006/07). A Elite Two só nasce em 2007/08, 34 anos depois. Não há unificação oficial, e a categoria de 1961 na en.wikipedia não basta.
    Fonte: https://www.rsssf.org/tablesk/kamchamp.html

15. MANTER e CORRIGE | cgo-cmr.csv | Tournoi Inter-Poules | Conferência e frente. Fica linha própria, nacional, divisão 3, sem parte.
    - Motivo: é a fase nacional do nível, com nome e contagem próprios. A RSSSF chama a edição de 2001 de "28th Interpools" (a 1ª foi em 1974). Em 2022, ela dá a "National Interpools" à parte dos "Regional Leagues", com grupos, semifinais e final ("both finalists promoted to MTN Elite Two"). É o mesmo desenho da Deuxième Division do Mali (bloco 1): uma linha nacional para a fase final (o Tournoi de Montée) e os regionais em linhas próprias. Os regionais ficam sem parte_de porque o título regional é da região. O caso de Gana é outro: a Middle League era um playoff sem nome fixo dentro das ligas regionais.
    - Os campeonatos regionais também não viram parte do Inter-Poules.
    - Na observação, trocar "/ parte do 3º nível (os campeonatos regionais, linhas próprias)" por "/ a RSSSF chama a edição de 2001 de 28th Interpools / fase final do 3º nível, com os campeonatos regionais em linhas próprias e sem parte_de, como a Deuxième Division do Mali (Tournoi de Montée)".
    Fonte: https://www.rsssf.org/tablesk/kam01.html

16. MANTER | cgo-cmr.csv | Ligues Départementales | Frente (5º nível). Fica como a última linha da pirâmide, no 4º nível. As fontes não dão as ligas de arrondissement como 5º nível, e a observação já diz isso. Se uma fonte as mostrar depois, entra uma linha regional de 5º nível.
    Fonte: https://www.rsssf.org/tablesk/kam2018.html

##### Congo: os níveis de baixo

17. MANTER | cgo-cmr.csv | Division 2 Départementale de Brazzaville, Division 3 Départementale de Brazzaville e Division 2 Départementale de Pointe-Noire | Frente. Ficam como estão. O 4º nível só aparece nas fontes em Brazzaville e em Pointe-Noire, e o 5º só em Brazzaville. Os 3 departamentos de 2024 (Congo-Oubangui, Djoué-Léfini, Nkéni-Alima) seguem sem linha, e a nota fica na observação dos Plateaux. Sem fonte, não entra linha regional de 4º nível para os outros departamentos.
    Fonte: https://www.rsssf.org/tablesk/kong2014.html

Resumo: 17 decisões: 2 NOVA, 5 CORRIGE (uma delas junto com MANTER) e 11 MANTER. Nenhuma ABERTA.

# Frente: Zâmbia, Botsuana, Moçambique e Essuatíni (austral.csv)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf2-rev\austral\decisoes.md (30 decisões, com o texto completo das trocas).

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte. Não reabri nada da junção. Não há repetidas com os outros brutos nem com caf.csv, afc.csv e conmebol-mundo.csv. Nenhuma decisão vira PARTE, e nenhum nome de linha com slug muda.

ZÂMBIA
1. MANTER e CORRIGE | austral.csv | Zambian Division Two
   - Fica separada da Division One.
   - Pela zamb80 da RSSSF, em 1981 os 6 primeiros da Division Two e os 6 últimos da antiga Division One formaram a nova Division One, o 2º nível. A Division Two passou a 3º nível.
   - A observação ganha isso e a contradição da zamb2champ.
   - Fonte: rsssf.org/tablesz/zamb80.html
2. MANTER e CORRIGE | austral.csv | Zambian Division One
   - Fica 1981-2019. A zamb81 chama a Super League de 1981 de "inaugural season".
   - A observação ganha a origem da liga em 1981.
   - Fonte: rsssf.org/tablesz/zamb81.html
3. CORRIGE | austral.csv | Zambian Division Three
   - inicio 1980 e divisao 3: foi o 3º nível de 1980 a 1982 (zamb2champ) e o 4º depois.
   - A observação nova está no arquivo.
   - Fonte: rsssf.org/tablesz/zamb2champ.html
4. CORRIGE | austral.csv | Zambia Super League
   - Linha com slug zam-1. O nome fica.
   - A observação cita a "inaugural season" de 1981.
   - Fonte: zamb81
5. CORRIGE | austral.csv | as 10 Provincial Division One
   - Trocar "abaixo, ligas distritais (fora do corte)" por "abaixo, as ligas distritais (4º nível, sem linha por falta de fonte)".
   - Fonte: en.wikipedia Zambia_National_League
6. ABERTA | austral.csv | (nova) Zambian District Leagues
   - Falta uma fonte que eu tenha conseguido abrir. A página do Lusaka Times deu erro 403.
   - Com fonte, entra a NOVA `ZAM;regional;;Zambian District Leagues;4;liga;2019;atual;ativo;...;<fonte>`.
   - Sem fonte, fica só a observação da decisão 5.
7. MANTER e CORRIGE | austral.csv | Midlands Football League
   - Fica com uf MID, que já está em subdivisoes.csv. É um código criado, porque a liga juntava duas províncias de hoje (Central e Lusaka).
   - A observação ganha as províncias.
   - Fonte: rsssf.org/tablesz/zambchamp.html
8 a 11. MANTER | austral.csv | Copperbelt League, Copperbelt African Football League, Northern Rhodesia Inter-District Cup, Copperbelt Knock-out Cup
   - A liga africana entra como as ligas do apartheid.
12. MANTER FORA | Rothmans Cup, Katanga Cup, Thesner Charity Cup
   - Patrocinador, jogo contra outro país e copa beneficente.
13 e 14. MANTER | austral.csv | Coca-Cola Cup e ABSA Cup
   - São os únicos nomes conhecidos, como a Nedbank Cup.
   - Fonte: zambcuphist
15. CORRIGE | caf.csv | Inter-Rhodesia Castle Cup
   - fim 1965, situacao extinto (fica), fonte rsssf.org/tablesz/zambcuphist.html.
   - Na observação, trocar "edição única conhecida, em 1961" por "edições de 1961 a 1965, 1964 não jogada / de 1964 em diante entre a Zâmbia e a Rodésia".

BOTSUANA
16. MANTER e CORRIGE | austral.csv | Bechuanaland Union African Soccer League
   - Fica 1949-1977, divisão 1, sem parte.
   - A RSSSF dá a BUASL como topo de 1949 a 1977 e a MLO Cup de 1966 como o 1º campeonato oficial. O pacote bot-1 conta os títulos desde 1967 e deixa a BUASL de fora, então são duas competições.
   - A observação diz que ela correu ao lado do campeonato oficial de 1966 a 1977. A en.wikipedia dá a Premier League como fundada em 1978.
   - Fonte: botschamp
17. CORRIGE | austral.csv | Botswana Premier League
   - Linha com slug bot-1. O nome fica e o início continua 1966.
   - A observação ganha a convivência com a BUASL e o 1978 da Wikipédia.
18 e 19. MANTER | Southern e Northern Protectorate League; as 19 Regional League
   - O 4º nível não entra, por falta de fonte.
20. MANTER FORA | Kabelano Charity Cup, Gilbeys Cup, President Day Cup/Independence Cup, Francistown Independence Cup
   - Convite ou voto, patrocinador, comemorativa e copa de cidade.
21. MANTER e CORRIGE | Botswana Top 8 Cup
   - Fica extinta, 2011-2019. As edições 2020/21 e 2021/22 foram canceladas.
   - Fonte: en.wikipedia Mascom_Top_8_Cup
22. CORRIGE | Botswana FA Challenge Cup
   - Trocar "Lions Cup (até 1991)" por "Lions Cup (1979-1983)".
   - Fonte: botscuphist

MOÇAMBIQUE
23. MANTER | distritais coloniais sem início
24. MANTER FORA | Taças de Honra, Torneio de Abertura, Taça da Cidade de Maputo, Taça 25 de Setembro
   - A Taça de Honra de Maputo é jogada de 1 a 12 de fevereiro, antes do Moçambola: é pré-temporada.
   - Fonte: moz2017
25. MANTER e CORRIGE | Taça da Liga de Moçambique
   - Fica 2015-2016. A página de 2016/17 já não a tem.

ESSUATÍNI
26. MANTER FORA | Charity Cups (entrada por voto), Trade Fair Cup, King Mswati III Cup, Mbabane Mayoral Cup, Sappi/Usuthu Challenge Cup
27 a 30. MANTER | Eswatini Regional Promotion Leagues, Ingwenyama Cup (2015), Swazi Cup (extinta em 2020), Castle Premier Challenge
   - O nome Castle Premier Challenge é o único conhecido.

# Frente: Gana e Togo (gha-tog.csv)

#### CAF, bloco 2: decisões das dúvidas da frente Gana e Togo (gha-tog.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf2-rev\ghatog\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção": a Gold Coast Club Competition continua fora, por ser a mesma Accra League.

Quatro dúvidas da conferência são as mesmas da frente: as ligas regionais do Togo, o Championnat du Togo colonial, a Royals Cup e a copa das Savanes. Por isso aparecem uma vez só.

Conferi os outros brutos do bloco (lby-mtn, cgo-cmr, austral, sen-gui-nig, ken-uga), o caf.csv, os brutos do bloco 1 da CAF, o afc.csv e o conmebol-mundo.csv. Nenhuma linha de gha-tog.csv aparece repetida neles. Os clubes togoleses da Coupe de l'A.O.F. (1955/56 a 1960) estão na linha CAF do caf.csv, que já diz isso. Nada aqui vira PARTE.

As linhas com slug (Ghana Premier League = gha-1, Championnat National de 1ère Division = tog-1) não mudam de nome. Nenhuma linha desta frente é pai de uma parte.

##### Togo

1. CORRIGE | gha-tog.csv | Championnats des Ligues Régionales | Conferência e frente (divisão 1 numa linha ativa; uma linha por liga). Fica numa linha só, mas extinta em 2013.
   - A conferência propôs divisão 4. As fontes não mostram um 4º nível. Em 2023/24, a RSSSF chama a 3ª divisão de "Division 3 (Provincial Leagues)", em grupos por liga: Lomé Golfe, Maritime, Plateaux, Centre, Kara e Savanes. Em 2024/25, a 1ª poule da D3 é a "Ligue Régionale de Football Lomé-Golfe". Logo, desde 2014 os campeonatos das ligas são a fase regional da D3, que tem linha própria.
   - Como a linha fica extinta, a divisão continua 1, o nível mais alto que ela teve (de 1961 a 1980).
   - Fica uma linha só, não uma por liga. As ligas mudaram muito (7 em 1960/61, 9 em 2003/04, 6 hoje), e a RSSSF não tem anos nem edições de cada uma. Isso segue a regra das revisões: um nível histórico abaixo do topo regional entra com uma linha por nível.
   - Campos: inicio `1960`; fim `2013`; situacao `extinto`; divisao `1` (não muda).
   - Observação nova inteira: `os campeonatos das ligas regionais da FTF (em 1960/61: Ligue de Lomé, Ligue d'Aného, Ligue de Tsévié, Ligue d'Atakpamé, Ligue d'Akposso, Ligue du Centre e Ligue des Savanes, com 51 clubes / em 2003/04: Lomé Commune, Maritime Est, Maritime Ouest, Kloto, Plateaux Est, Plateaux Ouest, Centre, Kara e Savanes / hoje Lomé-Golfe, Maritime, Plateaux, Centrale, Kara e Savanes) / 1º nível de cada região até a liga nacional de 1980/81 (os campeões iam à fase final nacional, como o do Lomé Commune Championship de 1978/79) / depois 2º nível, com final de acesso, e em 2003/04 o 2º e o 3º níveis / 3º nível depois que a 2ª divisão ficou nacional (Championnat National de 2ème Division em 2007/08) / desde 2014 são a fase regional da 3ª divisão nacional (linha Championnat National de 3ème Division, chamada Division 3 (Provincial Leagues) em 2023/24), por isso a linha termina em 2013 / não há fonte de um 4º nível abaixo delas / a Coupe de la Ligue Régionale de Football des Savanes (1ª edição em 2019) ficou fora: copa de uma liga que já era só a fase regional da 3ª divisão, sem vaga nacional / início pela página de 1960/61 da RSSSF, anos de cada liga a confirmar`.
   Fonte: https://www.rsssf.org/tablest/togo2024.html (esta passa a ser a fonte da linha; togo61, togo03, togo07 e togo2025 confirmam o resto).

2. SAI | gha-tog.csv | Coupe de la Ligue Régionale de Football des Savanes | Conferência e frente. Sai.
   - A RSSSF só tem a edição de 2019 ("NB: first ever edition"), e só a final: Réal de Mango x Jeunesse Sportive de Dapaong. Não diz que ela dê vaga em nada.
   - Em 2019 a liga das Savanes já era só a fase regional da 3ª divisão (decisão 1). Pela regra 3, a copa de uma subdivisão só entra se a subdivisão foi o topo, deu vaga nacional ou tem clubes profissionais. Em 2019 não vale nenhum desses casos.
   - A copa fica citada na observação das Championnats des Ligues Régionales (decisão 1).
   Fonte: https://www.rsssf.org/tablest/togo2019.html

3. CORRIGE | gha-tog.csv | Championnat du Togo | Conferência e frente (nome igual a outro nome da liga de hoje; nome oficial e formato). Muda o nome.
   - nome: `Championnat du Togo (1934-1960)`, como a "Coupe du Cameroun (1941-1959)". A liga de hoje também é chamada "Championnat du Togo" (título da fr.wikipedia), e esse nome fica na observação dela.
   - A RSSSF não dá o nome oficial nem o formato. Ela só separa "before independence" (1934 a 1960) de "since independence". Em 1952/53 houve semifinal (Excelsior de Kpalimé x Etoile Filante). O Etoile Filante ganhou o campeonato júnior de 1933 antes do seu 1º título adulto, em 1934.
   - Na observação, trocar "em 1933/34 só clubes de Lomé, depois com fase final entre as ligas (em 1952/53, semifinal com o Excelsior de Kpalimé)" por "nome oficial não conhecido (a RSSSF diz só 'before independence') / em 1933/34 só clubes de Lomé, depois com fase final (em 1952/53, semifinal Excelsior de Kpalimé x Etoile Filante)".
   - A linha não tem slug nem é pai de parte.
   Fonte: https://www.rsssf.org/tablest/togochamp.html

4. CORRIGE | gha-tog.csv | Championnat National de 1ère Division | Ligada à decisão 3. Na observação, trocar "a era colonial (Championnat du Togo de 1934 a 1960) é linha própria" por "a era colonial é a linha Championnat du Togo (1934-1960)". O nome "Championnat du Togo", no começo da observação, fica. O nome da linha e o slug tog-1 não mudam.
   Fonte: https://fr.wikipedia.org/wiki/Championnat_du_Togo_de_football

5. MANTER e CORRIGE | gha-tog.csv | Royals Cup | Conferência e frente (patrocinador e organizador). Fica com o nome.
   - A RSSSF diz "played between top level clubs; the 1999 edition was the first" e lista 4 edições (1999 a 2002). Não cita organizador nem patrocinador.
   - Os clubes entram pela divisão (os da 1ª), sem convidados. Pelo critério da CONCACAF e da AFC, fica mesmo sem organizador conhecido.
   - É o único nome conhecido. Fica, como a Nedbank Cup do bloco 1.
   - Na observação, trocar "nome do patrocinador, o único conhecido / organizador a confirmar" por "nome que parece de patrocinador (a RSSSF não diz), o único conhecido / organizador não citado na RSSSF / entra por ter os clubes da 1ª divisão, sem convidados".
   Fonte: https://www.rsssf.org/tablest/togocuphist.html

6. CORRIGE | gha-tog.csv | Championnat National de 2ème Division | Frente (início em 1984). Fica com início 1984.
   - Para 1984, a RSSSF tem uma "Second Division" só com a final de acesso, perdida pelo Foadan Dapaong. Em 2003/04 o 2º nível eram as 9 ligas regionais. A 1ª página com o nome "Championnat National de Deuxième Division" é a de 2007/08 (40 clubes, final em Sokodé).
   - Na observação, trocar "início: a RSSSF cita a Second Division em 1984 (a confirmar)" por "início: a RSSSF tem a Second Division de 1984 só com a final de acesso / o nome Championnat National de Deuxième Division, com 40 clubes, aparece em 2007/08".
   Fonte: https://www.rsssf.org/tablest/togo07.html

7. CORRIGE | gha-tog.csv | Championnat National de 3ème Division | Frente (início em 2014). Fica com início 2014.
   - A página de 2014 da RSSSF tem o "Championnat National de 3ème Division": 5 poules de 4, final em Kégué e acesso para os 2 finalistas. A página de 2011/12 não tem 3º nível.
   - Na observação, trocar "/ início a confirmar" por "/ 1ª edição na RSSSF em 2014 (5 poules de 4 e final), sem 3º nível na página de 2011/12 / em 2023/24 chamada Division 3 (Provincial Leagues), em grupos por liga regional, sem acesso naquele ano / desde 2014 os campeonatos das ligas regionais são a fase regional desta liga (linha Championnats des Ligues Régionales, até 2013)".
   Fonte: https://www.rsssf.org/tablest/togo2014.html

8. CORRIGE | gha-tog.csv | Coupe de la Fédération | Achado no caminho (fim "?"). Fica, com fim 2004.
   - A RSSSF dá a 1ª edição em 2004/05 ("NB: 1st edition"), com oitavas em 20 e 21/11 e quartas sem resultado. A página de 2005/06 não tem a copa.
   - Campo: fim `2004`.
   - Na observação, trocar "outras edições e o vencedor a confirmar" por "edição única conhecida (não está na página de 2005/06 da RSSSF) / a RSSSF para nas quartas, sem vencedor".
   Fonte: https://www.rsssf.org/tablest/togo05.html

9. MANTER (fora) | gha-tog.csv | (sem linha) Coupe de la Campagne, Coupe du 13 Janvier, Coupe Dr. Kaolo, Coupe Sarakawa, Tournoi de l'Amitié, Coupe Centenaire de 1984, Rotaact Tournament | Frente. Seguem fora.
   - A Coupe de la Campagne teve uma edição só (abril de 2005), entre os 4 primeiros depois da 4ª rodada da 2ª fase da liga. A RSSSF não dá o organizador nem os finalistas. A final foi em 20/04/2005, quatro dias antes da eleição presidencial: tudo indica um torneio da campanha eleitoral. Só entra se uma fonte mostrar que foi da FTF.
   - São comemorativas: a Coupe du 13 Janvier (data da tomada do poder de 1967), a Coupe Sarakawa (o acidente de Sarakawa, de 1974) e a Coupe Centenaire de 1984 ("to celebrate liberation from Germany").
   - A Coupe Dr. Kaolo (nome de pessoa) e o Tournoi de l'Amitié são de pré-temporada ou de troféu. O Rotaact Tournament é de um clube de serviço, um promotor.
   - Torneio comemorativo ou de promotor sai mesmo com os clubes do topo (revisões da AFC e do bloco 1 da CAF).
   Fonte: https://www.rsssf.org/tablest/togo05.html

##### Gana

10. MANTER e CORRIGE | gha-tog.csv | Division Three League | Frente (uma linha ou 10). Fica numa linha regional só.
    - O site da GFA confirma a liga nas associações regionais: a Ashanti Regional Division Three League (2025), a Central Regional Division 3 League (2024) e a Division Three Middle League da Greater Accra RFA (a fase final regional). Algumas associações de distrito também têm a sua, como a Tema Metropolitan FA, em três zonas. A GFA diz que as RFAs e as DFAs jogam as 2nd and 3rd Division Leagues em 2025/26.
    - As regiões e os distritos se misturam e não há anos. Uma linha por região seria um chute. Fica uma linha, como as Divisions Régionales Inférieures do Mali (bloco 1).
    - Na observação, trocar "/ quais regiões a jogam e o início a confirmar" por "/ jogada pelas associações regionais (Ashanti, Central e Greater Accra no site da GFA em 2024/25) e por algumas de distrito (Tema Metropolitan FA), com uma Division Three Middle League regional (fase desta liga) / a GFA confirma as 2nd and 3rd Division Leagues das RFAs e DFAs em 2025/26 / início a confirmar".
    Fonte: https://www.ghanafa.org/football-association-confirms-october-start-date-for-regional-and-district-leagues

11. MANTER | gha-tog.csv | Division One League | Frente (linha regional histórica do 2º nível). Não ganha linha nova.
    - Até o fim dos anos 90, o 2º nível eram ligas de cada região, ligadas pela Middle League. Isso já está na observação.
    - Uma linha regional à parte repetiria o mesmo nível no mesmo período, e a GFA trata a Division One como o 2º nível de sempre. É como no Togo: a observação da 2ª divisão de lá também traz a época regional.
    - A en.wikipedia não dá o ano de criação (a lista de campeões começa em 2006/07). O início continua vazio.
    Fonte: https://en.wikipedia.org/wiki/Ghana_Division_One_League

12. MANTER (fora) | gha-tog.csv | (sem linha) SWAG Cup, Ghana Telecom Gala, President's Cup, Annual Republic Day Cup, Homowo Cup, Ghana Olympic Committee Cup | Frente. Seguem fora.
    - A SWAG Cup (1972 a 2015) é da Sportswriters Association of Ghana, não da GFA nem da liga.
    - O Ghana Telecom Gala (1974 a 2005) é um festival de patrocinador.
    - A President's Cup (GHALCA, desde 1969) é um jogo único com clubes "selected", em honra do presidente, perto do Republic Day. Em 2024 o ASEC Mimosas foi convidado. É comemorativa e de convite.
    - A Republic Day Cup (2002 a 2005, sem organizador), a Homowo Cup (festival de Acra) e a Ghana Olympic Committee Cup são comemorativas ou de outro organizador.
    Fonte: https://www.rsssf.org/tablesg/ghacuphist.html

13. MANTER | gha-tog.csv | Top Four Cup | Frente (duvidosa). Fica.
    - A RSSSF tem a "Coca Cola Top Four Cup" de 2002 a 2009, sem anos vazios. Os clubes entram pela posição na liga (os 4 primeiros), sem convidados. A GHALCA é a associação dos clubes da liga.
    - O critério é o mesmo da CONCACAF e da AFC: vaga por posição fica.
    Fonte: https://www.rsssf.org/tablesg/ghacuphist.html

14. MANTER | gha-tog.csv | GHALCA Cup | Frente (duvidosa). Fica, com 2004-2004.
    - A RSSSF só tem a edição de 2004. Era um mata-mata entre os clubes da Premier League, num dos anos sem FA Cup (2002 a 2010). Os clubes entram pela divisão, sem convidados.
    Fonte: https://www.rsssf.org/tablesg/ghacuphist.html

15. MANTER | gha-tog.csv | Elite Cup | Frente (suspensa sem campeão). Fica, com 2014-2014.
    - É da GFA, com os clubes da Premier League e 32 da Division One, escolhidos pela classificação de 2013/14. Começou em dezembro de 2014 e foi suspensa em agosto de 2015, sem campeão.
    - A edição começada e não terminada conta (precedente da Recopa da CONCACAF). A observação já diz tudo.
    Fonte: https://www.rsssf.org/tablesg/gha2015.html

16. MANTER | gha-tog.csv | Normalization Committee Special Competition | Frente (copa ou liga). Fica como copa.
    - Foi organizada pela GFA (Comitê de Normalização) em 2019, no lugar da liga, com grupos Norte e Sul e mata-mata, e deu as vagas da CAF. Nem o pacote gha-1 nem a imprensa a contam como título da liga. A observação já diz isso.
    Fonte: https://www.rsssf.org/tablesg/gha2019.html

17. SAI | gha-tog.csv | Ghana Independence Cup | Frente (seleções, só 1958). Sai.
    - A RSSSF só tem a edição de 1958 ("for regional selections"), com 6 regiões e a final em 09/03/1958, em Acra, perto do 1º aniversário da independência (06/03/1957). A fonte da RSSSF é o anuário da GFA de 1958-59.
    - É uma edição única ligada a uma data, ou seja, um torneio comemorativo, como a Sultan Qaboos Regional Cup de Omã (saiu na revisão do bloco 2 da AFC). Se aparecer outra edição, volta como selecoes.
    Fonte: https://www.rsssf.org/tablesg/gha58.html

18. CORRIGE | gha-tog.csv | Ghana Super Cup | Frente (anos e nome Sly Tetteh). Fica.
    - A RSSSF e a en.wikipedia batem: houve edições em 1997 e 1998, nenhuma de 1999 a 2010 e de novo desde 2011. Não houve edição em 2015, 2019 e 2020, e a de 2022 foi cancelada. A última é a de 2026.
    - A en.wikipedia cita a notícia "Ghana Super Cup Renamed After Icon Sly Tetteh" (peacefmonline, 03/10/2011).
    - Na observação, trocar "em 2011 ganhou o nome de Sly Tetteh (a confirmar)" por "Sly Tetteh Super Cup desde 2011 (peacefmonline, 03/10/2011)".
    - Na observação, trocar "não jogada em vários anos (a en.wikipedia dá 1997, 1998 e de 2011 em diante, a RSSSF tem mais anos), 2022 cancelada" por "jogada em 1997 e 1998 e de novo desde 2011, sem edição em 2015, 2019 e 2020, e 2022 cancelada (a RSSSF e a en.wikipedia batem)".
    Fonte: https://en.wikipedia.org/wiki/Ghana_Super_Cup

Ficaram ABERTA: 0.

# Frente: Senegal, Guiné e Níger (sen-gui-nig.csv)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf2-rev\sengui\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte. Nada das "Decididas na junção" foi reaberto. A dúvida da conferência (Dakar e Saint-Louis como local) é a mesma da frente e aparece uma vez só. Nenhuma repetida nos outros brutos (bloco 2, bloco 1 da CAF, afc.csv, conmebol-mundo.csv). As linhas com slug (Ligue 1 SEN sen-1, Ligue 1 GUI gui-1, Super Ligue NIG nig-1) não mudam de nome. Nenhuma PARTE. Critério das copas coloniais: entra a copa que a fonte dá como a da colônia (com o nome da colônia ou do governo dela, ou a 1ª da lista), como a Coupe du Soudan Français do bloco 1, com o alcance a confirmar. Sai a copa de cidade e a de patrocinador sem organizador.

SENEGAL
1. CORRIGE | sen-gui-nig.csv | Championnat de Dakar | escopo estadual -> local (uf DK continua); fim 1955 -> 1954 (a temporada anterior à do Championnat du Sénégal 1955/56); observação nova inteira: "Championnat du district de Dakar / liga de cidade de Dakar na era colonial, o topo de fato do Senegal, com a de Saint-Louis, antes do Championnat du Sénégal de 1955/56 / escopo local, como a Lagos League e a Accra League: só a 1ª divisão / a RSSSF ainda tem uma rodada de 1955/56, quando a liga seguia ao lado do Championnat du Sénégal (se dava vaga nele, não se sabe) / início desconhecido: a RSSSF não tem página da liga antes de 1955/56 / sem unificação: o pacote sen-1 não a conta" | https://www.rsssf.org/tabless/sene56.html
2. CORRIGE | sen-gui-nig.csv | Championnat de Saint-Louis | escopo estadual -> local (uf SL continua; 1947-1954 continuam); observação nova inteira: "Championnat du district de Saint-Louis / liga de cidade de Saint-Louis na era colonial, o topo de fato do Senegal, com a de Dakar, antes do Championnat du Sénégal de 1955/56 / escopo local, como a Lagos League e a Accra League: só a 1ª divisão / campeões conhecidos de 1947/48 a 1949/50 e vices até 1953/54 / início e fim a confirmar / sem unificação: o pacote sen-1 não a conta" | https://www.rsssf.org/tabless/senechamp.html
3. MANTER (fora) e CORRIGE | sen-gui-nig.csv | Coupe du Sénégal | Ficam fora a Coupe Wiltord, a de la Victoire, a Léo Lagrange, a Eboué, a du Comité Territorial e o Challenge Marzin Sport: todas as edições conhecidas só têm clubes de Saint-Louis, então são copas de cidade, como a Mulford Cup. Ficam fora também a Coupe du Gouverneur de Dakar e a des Départements de Pikine. Na observação da Coupe du Sénégal, acrescentar no fim: " / antes de 1961, as copas da era colonial na RSSSF (Coupe Wiltord, Coupe de la Victoire, Coupe Léo Lagrange, Coupe Eboué, Coupe du Comité Territorial, Challenge Marzin Sport) só têm clubes de Saint-Louis nas edições conhecidas: copas de cidade, fora" | https://www.rsssf.org/tabless/senecuphist.html
4. MANTER e CORRIGE | sen-gui-nig.csv | Coupe de l'Assemblée Nationale | Fica como supercopa, 1976-2016: os 4 primeiros por posição, critério fixo. A RSSSF diz "Last held 2016", e a Wikipédia fr dá a 1ª edição em 1976. Na observação, trocar "a edição de 2001 foi a 25ª, a 1ª conhecida é a de 1979" por "a edição de 2001 foi a 25ª e a Wikipédia fr dá a 1ª em 1976 (a 1ª com vencedor conhecido é a de 1979)". Trocar também "substituída pela Supercoupe (Trophée des Champions)" por "substituída como abertura da temporada pela Supercoupe (Trophée des Champions) depois de 2016, ano em que houve as duas (RSSSF) / a Wikipédia fr lista edições até 2018 e a põe como antecessora da Coupe de la Ligue Amateur (linha própria), mas a RSSSF as separa e os formatos são outros: sem unificação" | https://www.rsssf.org/tabless/senecuphist.html
5. CORRIGE | sen-gui-nig.csv | Coupe du Haut Conseil des Collectivités Territoriales | É copa da LFA, sob a FSF. A 7ª edição (2024) foi cancelada, e a copa voltou em 2026 como Coupe de la Ligue Amateur, "anciennement Coupe HCCT", com a mesma fórmula. Mudanças: nome -> "Coupe de la Ligue Amateur" (a linha não tem slug nem é pai de parte; o id muda); fim 2022 -> atual; situacao extinto -> intermitente. Observação nova inteira: "Coupe du Haut Conseil des Collectivités Territoriales (Coupe HCCT, 2017/18 a 2022/23, com o nome do conselho que dava o prêmio) / Coupe Ousmane Tanor Dieng (2019/20) / Coupe LFA / copa da Ligue Sénégalaise de Football Amateur (LFA), sob a FSF, para 32 clubes do 3º nível para baixo (National 1, National 2 e campeões regionais) / 1ª edição em 2017/18, sem edição em 2021 / a 7ª, marcada para outubro de 2024, foi cancelada / voltou como Coupe de la Ligue Amateur em 2026, com a mesma fórmula / a Wikipédia fr a põe como sucessora da Coupe de l'Assemblée Nationale (linha própria), que a RSSSF separa: sem unificação" | https://fr.wikipedia.org/wiki/Coupe_de_la_Ligue_amateur
6. MANTER e CORRIGE | sen-gui-nig.csv | Championnat Régional de Kolda / Championnat Régional de Kédougou / Championnat Régional de Saint-Louis | As três ficam. Kolda: trocar "sem edição nas páginas da RSSSF, existência a confirmar" por "a liga regional tem campeonato com final (Dakaractu) / sem edição nas páginas da RSSSF"; fonte -> https://www.dakaractu.com/Finale-ligue-regionale-de-Kolda-Moya-club-sacre-champion-regional_a251994.html. Kédougou: trocar o mesmo trecho por "a liga regional existe (Le Soleil, 2025) / sem edição nas páginas da RSSSF"; fonte -> https://lesoleil.sn/sport/accompagnement-des-acteurs-du-football-kedovin-une-association-chinoise-met-a-leur-disposition-300-ballons-de-football-et-300-jeux-dequipements/. Saint-Louis fica como está: a FSF tem uma liga por região e há clubes de Saint-Louis no National 2 | https://fr.wikipedia.org/wiki/Championnat_du_S%C3%A9n%C3%A9gal_de_football_de_quatri%C3%A8me_division
7. MANTER | sen-gui-nig.csv | National 1 | Fica com início em 1960. A Wikipédia fr dá a criação em 1960 como Division 3, da FSF e da LFA, e o nome National 1 desde 2009 | https://fr.wikipedia.org/wiki/Championnat_du_S%C3%A9n%C3%A9gal_de_football_de_troisi%C3%A8me_division
8. CORRIGE | sen-gui-nig.csv | National 2 | inicio vazio -> 2009. Na observação, trocar "na RSSSF desde 2021 / início a confirmar" por "criado em fevereiro de 2009, quando as divisões de baixo viraram National 1 e National 2 / antes, as divisões regionais (Division Régionale, desde 1960 pela Wikipédia fr), hoje os campeonatos regionais (linhas próprias) / na RSSSF desde 2021". fonte -> a de baixo | https://fr.wikipedia.org/wiki/Championnat_du_S%C3%A9n%C3%A9gal_de_football_de_quatri%C3%A8me_division

GUINÉ
9. NOVA | sen-gui-nig.csv | Coupe Vadier | É a 1ª copa da colônia na RSSSF ("In 1932, the Coupe Vadier was first played"). Ficam fora a Bastos, a Kronenbourg e a Air France (patrocinador) e a Lamine Guèye (de pessoa, uma edição), todas sem organizador e com anos que se cruzam. `GUI;nacional;;Coupe Vadier;;copa;1932;1945;extinto;copa da Guiné Francesa (AOF) na era colonial, a 1ª da colônia na RSSSF, jogada desde 1932 / vencedores conhecidos em 1938, 1940, 1941 e 1945, todos de Conakry / organizador e alcance (a colônia ou só Conakry) a confirmar / depois vieram a Coupe Bastos (1947-1953), a Coupe Lamine Guèye (1947), a Coupe Kronenbourg e a Coupe Air France (1954), de patrocinador ou de pessoa e sem organizador conhecido: fora / antecessora da Coupe de Guinée, sem unificação;https://www.rsssf.org/tablesg/guineacuphist.html` | https://www.rsssf.org/tablesg/guineacuphist.html
10. MANTER (fora) | sen-gui-nig.csv | Championnat de Kankan | Fica sem linha. É liga de cidade colonial, e o campeonato de fato do país era o de Guinée (Conakry). Nenhuma fonte dá vaga dele num campeonato da colônia (seção 3, item 4) | https://www.rsssf.org/tablesg/guinea56.html
11. MANTER (fora) | sen-gui-nig.csv | Tournoi Ruski Alumini / Challenge Cup 2013 / Doyen Pathé Diallo-Gassime Sylla | Ficam sem linha: o primeiro é torneio de empresa, sem organizador oficial, e o de promotor sai mesmo com critério de posição; a Challenge Cup é convite de edição única; o último é comemorativo | https://www.rsssf.org/tablesg/guineacuphist.html
12. CORRIGE | sen-gui-nig.csv | Coupe de Guinée | fim ? -> 2019 (segue intermitente). Na observação, trocar "última edição conhecida em 2019 (a confirmar depois)" por "última edição conhecida em 2019, nenhuma nas páginas da RSSSF de 2021 a 2026 / antecessora da era colonial: a Coupe Vadier (linha própria), sem unificação" | https://www.rsssf.org/tablesg/guinea2025.html
13. MANTER e CORRIGE | sen-gui-nig.csv | Supercoupe de Guinée | Fica 2002-2018, intermitente. Na observação, trocar "última edição conhecida em 2018 (a confirmar depois)" por "última edição conhecida em 2018, nenhuma nas páginas da RSSSF de 2021 a 2026" | https://www.rsssf.org/tablesg/guineacuphist.html
14. MANTER e CORRIGE | sen-gui-nig.csv | Coupe de la Ligue (GUI) | Fica 2023-2023, extinto. Na observação, trocar "1ª e única edição conhecida em 2023 (a confirmar se continua)" por "1ª e única edição em 2023, nenhuma nas páginas da RSSSF de 2024 a 2026" | https://www.rsssf.org/tablesg/guinea2024.html

NÍGER
15. NOVA e CORRIGE | sen-gui-nig.csv | Coupe du Gouvernement du Niger | É a copa do território, "prior to independence" na RSSSF, como a Coupe du Soudan Français. `NIG;nacional;;Coupe du Gouvernement du Niger;;copa;1948;1948;extinto;copa do território do Níger (AOF) na era colonial, com o nome do governo da colônia / edição única conhecida, em 1948 (RSSSF, 'prior to independence') / organizador e alcance (a colônia ou só Niamey) a confirmar, como o Championnat du Niger / antecessora da Coupe du Niger, sem unificação;https://www.rsssf.org/tablesn/nigercuphist.html`. Na observação da Coupe du Niger, acrescentar no fim: " / antecessora da era colonial: a Coupe du Gouvernement du Niger (1948, linha própria), sem unificação" | https://www.rsssf.org/tablesn/nigercuphist.html
16. MANTER (fora) | sen-gui-nig.csv | Coupe Challenge Sonidep / Tournoi de la solidarité / copas dissidentes de Niamey (2001) | Ficam sem linha: a primeira é de patrocinador, a segunda é de solidariedade sem vaga, e as dissidentes são de federação paralela | https://www.rsssf.org/tablesn/niger2014.html
17. MANTER | sen-gui-nig.csv | Championnat du Niger | Fica nacional, 1952-1955, com "alcance a confirmar". A RSSSF não resolve o alcance, e o precedente dos campeonatos das colônias (Soudan, Côte d'Ivoire, Guinée) é nacional | https://www.rsssf.org/tablesn/nigerchamp.html
18. MANTER | sen-gui-nig.csv | Ligue Nationale | Fica com início vazio. A RSSSF só a mostra em 1991 e 2001, e a observação já diz isso | https://www.rsssf.org/tablesn/niger2026.html

# Frente: Quênia e Uganda (ken-uga.csv)

#### CAF, bloco 2: decisões das dúvidas da frente Quênia e Uganda (ken-uga.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\caf2-rev\kenuga\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção": Nairobi segue NBI e Kampala segue KLA. As dúvidas da conferência que são as mesmas da frente aparecem uma vez só: as Region Leagues, o 4º e o 5º nível de Uganda e a Serie B. Conferi os outros brutos do bloco 2, o caf.csv, os do bloco 1, o afc.csv e o conmebol-mundo.csv: nenhuma linha de ken-uga.csv se repete neles. ken-1 e uga-1 não mudam de nome. Nenhuma decisão vira PARTE.

Critério: sai o torneio de pré-temporada, o comemorativo, o de convite e o de patrocinador sem organizador conhecido. Sai a copa de região ou de cidade abaixo do topo, sem vaga nacional. Uma liga com outro nome numa segunda linha vira uma linha só.

##### Quênia

1. REPETIDA | ken-uga.csv | Kenyan Nationwide League e FKF Division One | Conferência. São a mesma liga com outro nome.
   - A RSSSF segue com "Nationwide League 2012" (Zone A e Zone B) e passa a "Division One 2014".
   - A en.wikipedia diz que a Division One "was formed after the Kenyan Nationwide League was divided into two 16-team zones".
   - Tem o mesmo nível (2º até 2014) e as mesmas zonas, sem corte.
   - Sai a Kenyan Nationwide League. Fica a FKF Division One: CORRIGE inicio para `1984`. A divisao segue `3`, o nível de hoje, com fim `atual` e situacao `ativo`. A fonte da linha passa a `https://www.rsssf.org/tablesk/kenya84.html`.
   - Observação nova, inteira: "National Division One (nome atual) / Division One / nomes do 2º nível em cada época: National League Division II (1985), Second Level super division (1997), Kenya Super League (1998, em zonas: a Eastern Zone era a Nairobi Super League), National Super League (2001), Nationwide Super League (2002 e 2002/03), Nationwide League ou Kenyan Nationwide League (2004/05 a 2012), Division One (RSSSF desde 2014) / KFF, depois FKF / em zonas (Western e Central em 1984, depois Zone A, leste: Nairobi, Central, Eastern, North Eastern e Coast, e Zone B, oeste: Rift Valley, Western e Nyanza), cada zona em 2 grupos desde 2013 / em 2009 dividida em Nationwide League Division One (2º nível) e Division Two (3º nível), juntadas de novo depois de 2011 / em 2011 houve duas, a FKL Nationwide League e a KFF Nationwide League / antes de 1984 o 2º nível eram as ligas provinciais (a Coast Provincial League de 1981 era o 2º nível) / 2º nível de 1984 a 2014, 3º desde 2015 com a criação da Kenyan National Super League / acesso à NSL / a mesma liga com outro nome: a RSSSF segue com 'Nationwide League 2012' e a en.wikipedia diz que a Division One saiu da Nationwide League".
   Fonte: https://www.rsssf.org/tablesk/kenya2012.html e https://en.wikipedia.org/wiki/FKF_Division_One

2. CORRIGE | ken-uga.csv | Kenyan National Super League | Consequência da decisão 1.
   - Na observação, trocar "sucessora no 2º nível da Kenyan Nationwide League e da FKF Division One (linhas próprias), sem unificação" por "sucessora no 2º nível da FKF Division One (linha própria, antes Kenyan Nationwide League), que desceu ao 3º nível em 2015, sem unificação".
   Fonte: https://en.wikipedia.org/wiki/Kenyan_National_Super_League

3. CORRIGE | ken-uga.csv | FKF Division Two | Frente (início) e decisão 1. Fica com início 2017.
   - A RSSSF não a mostra em 2015 nem em 2016. Em 2017 ela dá "4th level: Division Two (4 zones...)".
   - Na observação, trocar "início 2017 pela RSSSF (a confirmar)" por "início 2017, a 1ª temporada na RSSSF (a en.wikipedia diz que em abril de 2013 a FKF anunciou a Division Two para a temporada seguinte, a confirmar se foi jogada antes de 2017)".
   - Na observação, trocar "a Nationwide League Division Two de 2009 a 2011 (3º nível) é parte da Kenyan Nationwide League (linha própria)" por "a Nationwide League Division Two de 2009 a 2011 (3º nível) está na observação da FKF Division One (linha própria)".
   Fonte: https://www.rsssf.org/tablesk/kenya2017.html

4. MANTER e CORRIGE | ken-uga.csv | Dobbie Cup | Frente (Arab and African Sports Association). Fica, sem linha nova.
   - A Dobbie Cup era "the 'European' top level league in Nairobi", da federação oficial da colônia, ligada à FA inglesa. É o caso do Stanley Pool Championship do bloco 1, que entrou.
   - Da AASA (1923), a RSSSF diz só que ela "organised competitions for non-Europeans". Não dá liga, nome nem campeões.
   - Na observação, trocar "a 2ª divisão (May Cup, desde 1925, com times reservas) fica fora" por "a 2ª divisão (May Cup, desde 1925, com times reservas) fica fora / a Arab and African Sports Association (1923) organizava competições para não europeus, sem liga principal conhecida (RSSSF)".
   Fonte: https://www.rsssf.org/tablesk/kenyachamp.html e https://www.rsssf.org/tablesk/kenyacuphist.html

5. MANTER | ken-uga.csv | Kenyan Premier League | Frente (torneio de 8 clubes de 2003/04).
   - Fica só na observação. É a fase sem nome que deu o título de 2003/04.
   - O pacote ken-1 já a conta dentro da edição (decisão do Guilherme de 16/12). O slug ken-1 não muda.
   Fonte: https://www.rsssf.org/tablesk/kenya04.html

6. MANTER e CORRIGE | ken-uga.csv | as 8 ligas regionais (FKF Nairobi, Coast, Central, Eastern, North Eastern, Nyanza, Rift Valley e Western Regional League) | Frente. Ficam as 8, uma por antiga província.
   - A RSSSF de 2017 dá "5th level: Regional Leagues (8 provincial leagues)", e a en.wikipedia dá as mesmas 8.
   - As divisões de 2012 são zonas dentro da liga da região.
   - FKF Rift Valley Regional League: trocar "início, nomes antigos e divisão atual da região a confirmar" por "em zonas (Rift Valley Zone A e Zone B em 2012, North e South Rift em outras épocas), uma liga só da região na estrutura de 8 ligas (RSSSF 2017) / início e nomes antigos a confirmar".
   - FKF Nyanza Regional League: trocar o mesmo trecho por "em zonas (North, South e West Nyanza em 2012), uma liga só da região na estrutura de 8 ligas (RSSSF 2017) / início e nomes antigos a confirmar".
   - FKF Coast Regional League: trocar "Coast Regional League (2023/24, em pools)" por "Coast Regional League (2023/24, em pools) / North Coast e South Coast em 2012 (zonas)".
   Fonte: https://www.rsssf.org/tablesk/kenya2012.html e https://www.rsssf.org/tablesk/kenya2017.html

7. MANTER e CORRIGE | ken-uga.csv | FKF Nairobi Regional League | Frente. Fica uma linha só.
   - A RSSSF dá a "Nairobi County Branch League" de 2014 com a nota "fifth level league".
   - A Premier League (2015, 2017) e a Super League (2024) aparecem como a única liga de Nairobi do ano.
   - Na observação, trocar "Nairobi Premier League, Nairobi Super League (2024), Nairobi County Branch League (2014, 5º nível) e Nairobi Division One em outras épocas (a confirmar se são a mesma)" por "Nairobi County Branch League (2014, 'fifth level league' na RSSSF), Nairobi Premier League (2015 e 2017), Nairobi Super League (2024) e Nairobi Division One em outras épocas: a RSSSF dá uma liga de Nairobi por ano, sem nível acima dela na região, por isso uma linha só".
   Fonte: https://www.rsssf.org/tablesk/kenya2014.html

8. MANTER fora | (sem linha) | Jamhuri Cup, BAT Cup, Mayors Cup e Taifa Ngano Super Cup | Frente. Nenhuma entra.
   - Jamhuri Cup: copa de clubes do Dia Jamhuri, sem organizador nem formato. É comemorativa.
   - BAT Cup: nome da British American Tobacco, sem organizador nem participantes.
   - Mayors Cup: copa de cidade, conhecida só pelo site do AFC Leopards.
   - Taifa Ngano Super Cup: "for clubs from the Coast Province", com nome de patrocinador (Unga ni Taifa) e comitê próprio. É copa de região abaixo do topo, sem vaga nacional.
   Fonte: https://www.rsssf.org/tablesk/kenyacuphist.html e https://citizen.digital/article/fayaz-upset-holders-kadzandani-to-lift-unga-ni-taifa-super-cup-n395940

9. MANTER e CORRIGE | ken-uga.csv | Kenyatta Cup | Frente. Fica como linha própria.
   - Em 1967 teve 13 jogos entre distritos do país, com final em 20/10. É seleções de distrito, como a Remington Cup.
   - Não é a Jamhuri Cup, que é de clubes.
   - CORRIGE fim para `1967`.
   - Na observação, trocar "organizador, outras edições e fim a confirmar" por "final em 20/10/1967 (Dia de Kenyatta) / organizador e outras edições a confirmar / não é a Jamhuri Cup (copa de clubes de 1967 a 1979, fora)".
   Fonte: https://www.rsssf.org/tablesk/kenya67.html

##### Uganda

10. MANTER | ken-uga.csv | Kampala and District Football League | Frente.
    - Fica local, com uf KLA e divisao 1. É a liga de cidade colonial que está na lista de campeões da RSSSF, como a Lagos League e a Accra League.
    - O pacote uga-1 não a conta, e a observação já diz isso.
    Fonte: https://www.rsssf.org/tableso/oegchamp.html

11. CORRIGE | ken-uga.csv | Buganda Region League, Kampala Region League, Eastern Region League, Northern Region League e Western Region League | Frente e conferência (período repetido). As 5 passam a começar em 2009.
    - Até 2008/09 os Super Mini Leagues eram a fase regional e a final de acesso da Second Division. Em 2005 houve um "Super Mini League (final promotion tournament)" em Mbale.
    - Desde 2009/10, com a FUFA Big League, as fases regionais são o 3º nível.
    - CORRIGE inicio para `2009` nas 5.
    - Buganda Region League: trocar "Buganda Super Mini League (torneio regional de acesso à Super League, 2º nível, até 2008/09, e à Big League desde 2009/10)" por "torneio regional de acesso à FUFA Big League desde 2009/10 / até 2008/09, a Buganda Super Mini League era a fase regional da Second Division (linha própria), por isso a linha começa em 2009".
    - Kampala Region League: trocar "Kampala Super Mini League (Zone Nine, torneio de acesso à Super League até 2008/09 e à Big League desde 2009/10)" por "torneio regional de acesso à FUFA Big League desde 2009/10 / até 2008/09, a Kampala Zone Nine mini league era a fase regional da Second Division (linha própria), por isso a linha começa em 2009 / a RSSSF já a chama Kampala Region League em 2017/18".
    - Eastern Region League: trocar "Eastern Super Mini League (torneio de acesso à Super League até 2008/09 e à Big League desde 2009/10, com as zonas 1, 2 e 10)" por "torneio regional de acesso à FUFA Big League desde 2009/10, com as zonas 1, 2 e 10 / até 2008/09, a Eastern Super Mini League era a fase regional da Second Division (linha própria), por isso a linha começa em 2009".
    - Northern Region League: trocar "Northern Super Mini League (torneio de acesso à Super League até 2008/09 e à Big League desde 2009/10)" por "torneio regional de acesso à FUFA Big League desde 2009/10 / até 2008/09, a Northern Super Mini League era a fase regional da Second Division (linha própria), por isso a linha começa em 2009".
    - Western Region League: trocar "Western Super Mini League (torneio de acesso à Super League até 2008/09 e à Big League desde 2009/10)" por "torneio regional de acesso à FUFA Big League desde 2009/10 / até 2008/09, a Western Super Mini League era a fase regional da Second Division (linha própria), por isso a linha começa em 2009".
    Fonte: https://www.rsssf.org/tableso/oeg05.html, https://www.rsssf.org/tableso/oeg2018.html e https://en.wikipedia.org/wiki/FUFA_Big_League

12. CORRIGE | ken-uga.csv | Second Division | Consequência das decisões 11, 13 e 14.
    - Na observação, trocar "com os vencedores nos Super Mini Leagues regionais (Buganda, Kampala, Eastern, Northern, Western), que davam o acesso à Super League" por "com os vencedores nos Super Mini Leagues regionais (Buganda, Kampala, Eastern, Northern, Western) e, em alguns anos, num Super Mini League final (em 2005, em Mbale, 2 clubes de cada região), que davam o acesso à Super League / em 1998 foi o 3º nível, abaixo da Serie B (1998) (linha própria) / as fases regionais viraram as Region Leagues (linhas próprias) em 2009/10".
    - Na observação, trocar "as ligas de distrito seguem abaixo das ligas regionais da FUFA (4º nível, e a Division Two dos distritos no 5º, a confirmar), e abaixo do 5º fica de fora" por "as ligas de distrito seguem abaixo das ligas regionais da FUFA (District Division One Leagues, 4º nível, e District Division Two Leagues, 5º, linhas próprias)".
    Fonte: https://www.rsssf.org/tableso/oeg00.html e https://www.rsssf.org/tableso/oeg05.html

13. NOVA | ken-uga.csv | District Division One Leagues | Frente e conferência (falta o 4º nível).
    - Uma linha regional, como as Ligues Départementales e a Division Three League de Gana.
    - A RSSSF de 2013 diz que o campeão de Wakiso "will represent Wakiso in the Zonal Championships".
    - `UGA;regional;;District Division One Leagues;4;liga;2009;atual;ativo;Division One dos distritos / District First Division / as ligas de 1ª divisão dos distritos da FUFA (por exemplo a de Wakiso), cujos campeões vão aos campeonatos das zonas e daí às Region Leagues (3º nível, linhas próprias) / 4º nível desde 2009/10, com a criação da FUFA Big League / antes, eram a base da Second Division (linha própria) / rebaixamento às District Division Two Leagues (linha própria) / estrutura de hoje a confirmar;https://www.rsssf.org/tableso/oeg2013.html`
    Fonte: https://www.rsssf.org/tableso/oeg2013.html

14. NOVA | ken-uga.csv | District Division Two Leagues | Frente e conferência (falta o 5º nível).
    - Em 2013, três clubes de Wakiso foram "relegated to Division Two".
    - `UGA;regional;;District Division Two Leagues;5;liga;2009;atual;ativo;Division Two dos distritos / as ligas de 2ª divisão dos distritos da FUFA, com acesso às District Division One Leagues (linha própria) / em 2013, três clubes de Wakiso caíram para ela / 5º nível desde 2009/10 / último nível listado: abaixo do 5º fica de fora / estrutura de hoje a confirmar;https://www.rsssf.org/tableso/oeg2013.html`
    Fonte: https://www.rsssf.org/tableso/oeg2013.html

15. CORRIGE | ken-uga.csv | Nile Special League Serie B | Frente e conferência (patrocinador). Nile Special é uma cerveja.
    - nome: `Serie B (1998)`. Não tem slug nem parte.
    - Observação nova, inteira: "Nile Special League Serie B (nome original, com o patrocinador: 'Nile Special League Serie B (Second Level)' na RSSSF) / Second Level / o 2º nível nacional de 1998, em grupo único, abaixo da Nile Special League Serie A (a Uganda Premier League, linha própria) / todos os 17 clubes dos dois níveis de 1998 foram para a 1ª divisão de 1999 / só a edição de 1998 é conhecida".
    Fonte: https://www.rsssf.org/tableso/oeg98.html

16. MANTER | ken-uga.csv | Aspro Cup | Conferência (patrocinador).
    - Os três nomes (Aspro, Madhvani e F.A. General Insurance Company Cup) são de patrocinador, e não há nome neutro.
    - Segue o precedente da Nedbank Cup.
    Fonte: https://www.rsssf.org/tableso/oegcuphist.html

17. MANTER fora | (sem linha) | SDCA Cup | Frente. Não entra.
    - Teve uma edição só, em 2005, "organised due to delay in league start", da associação dos clubes.
    - Sai como os de pré-temporada.
    Fonte: https://www.rsssf.org/tableso/oeg05.html

18. SAI | ken-uga.csv | FUFA Super 8 | Frente.
    - A FUFA a chama "a precursor for StarTimes Uganda Premier League teams ahead of the new season": é de pré-temporada.
    - Pré-temporada sai mesmo com organizador oficial.
    Fonte: https://fufa.co.ug/fufa-super-8-tournament-returns-with-new-lease-of-life/

19. MANTER e CORRIGE | ken-uga.csv | Uganda Super Cup | Frente e decisão 18. Fica extinta, de 2005 a 2019.
    - Na observação, trocar "2009 cancelada e trocada pela FUFA Super 8 (linha própria)" por "2009 cancelada e trocada pela FUFA Super 8 (fora: torneio de pré-temporada)".
    - Na observação, trocar "sem edição conhecida depois de 2019 (RSSSF, a confirmar)" por "sem edição conhecida depois de 2019 (RSSSF)".
    Fonte: https://www.rsssf.org/tableso/oegcuphist.html

20. MANTER fora | (sem linha) | Buganda Masaza Cup, Busoga Masaza Cup, Bika by'Abaganda e Kyabazinga Cup | Frente. Nenhuma entra.
    - As Masaza são seleções de condados de um reino, a Bika é de clãs e a Kyabazinga é do reino de Busoga.
    - A seleção regional do país inteiro já está na FUFA Drum Championship.
    Fonte: https://www.rsssf.org/tableso/oegcuphist.html

Contagem: 20 decisões.
- 1 REPETIDA (sai a Kenyan Nationwide League).
- 1 SAI (FUFA Super 8).
- 2 NOVA (as ligas de distrito de Uganda, 4º e 5º níveis).
- 1 nome novo: Serie B (1998).
- O Quênia vai de 20 para 19 competições, e Uganda de 19 para 20.
- ABERTA: 0.
