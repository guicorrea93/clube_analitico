# Inventário: decisões das dúvidas da AFC, bloco 1 (26/12/2026)

Revisão das 103 dúvidas do bloco 1 da etapa 5 (AFC), feita por um workflow: em cada frente, um revisor decidiu as
dúvidas com fonte e um aplicador pôs as decisões no bruto da frente. O resumo está em `duvidas.md`, "Revisão das dúvidas
do bloco 1 da AFC".

# Frente: AFC (afc.csv)

#### AFC, bloco 1: decisões das dúvidas da frente AFC (continentais e internacionais) (afc.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc1-rev\afc\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". As 3 árabes da UAFA continuam com pais MUNDO e escopo internacional.

Cada dúvida da conferência sobre o afc.csv é a mesma de uma frente e aparece uma vez só:
- President's Cup x Challenge League (decisões 1 e 2);
- Gulf Club Super Cup (decisões 5 e 6);
- Mekong (decisão 7);
- Arab Super Cup (decisão 17);
- o início da Challenge Shield e da Challenge Cup (decisões 13 e 14).

Conferi os outros brutos do bloco (ksa, jpn, kor, uae-qat, irn, tha-mas), o conmebol-mundo.csv e o ofc.csv. Nenhuma linha do afc.csv se repete neles. A Qatar-UAE Super Cup só está no afc.csv, porque a frente uae-qat a passou para cá. A Afro-Asian Club Championship está no conmebol-mundo.csv, como MUNDO intercontinental, e não colide.

Nenhuma decisão muda o nome de uma linha com slug nem de um pai de parte ou de turno. As continentais não têm pacote em `data/coleta`.

##### A pirâmide da AFC (Elite, Two, Challenge League)

1. PARTE | afc.csv | AFC President's Cup | Filho: AFC President's Cup. Pai: AFC Challenge League (os dois com pais AFC).
   - O comunicado da AFC de 24/05/2024 diz: "the data from the AFC President's Cup (discontinued after 2015) transferring to the ACGL".
   - Frase da relação: "os títulos de 2005 a 2014 contam como da AFC Challenge League: a AFC passou os dados da President's Cup a ela (Comitê de Competições, 24/05/2024)".
   - Na observação da President's Cup, trocar "a AFC Challenge League (linha própria) é apresentada como relançamento em 2024, sem unificação oficial confirmada" por "a AFC passou os dados dela à AFC Challenge League em 24/05/2024 (parte dela)".
   - O pacote do projeto não tem essas edições (não há pacote das continentais em data/coleta).
   Fonte: https://www.the-afc.com/en/about_afc/cfed/news/pivotal_reforms_approved_by_afc_competitions_committee.html

2. CORRIGE | afc.csv | AFC Challenge League | Vem da decisão 1.
   - Na observação, trocar "sucessora da AFC President's Cup (linha própria): a Wikipédia conta os títulos juntos, a contagem da AFC a confirmar" por "sucessora da AFC President's Cup (2005-2014, parte dela): a AFC passou os dados da President's Cup à Challenge League (Comitê de Competições, 24/05/2024)".
   - Início, fim e situação ficam como estão (2024, atual, ativo).
   Fonte: https://www.the-afc.com/en/about_afc/cfed/news/pivotal_reforms_approved_by_afc_competitions_committee.html

3. CORRIGE | afc.csv | AFC Champions League Two | Fica uma linha só, desde 2004. A AFC confirma.
   - O mesmo comunicado diz: "the AFC Cup transitioned to the ACL Two".
   - Na observação, trocar "a lista de campeões da ACL Two inclui os da AFC Cup (a confirmar no the-afc.com)" por "a AFC diz que a AFC Cup passou a ser a ACL Two e reconhece os recordes e as estatísticas dela (Comitê de Competições, 24/05/2024)".
   - Trocar também "renomeada pela AFC em 2024 (Comitê de Competições, 24/05/2024)" por "renomeada pela AFC em 2024 (reforma anunciada em 23/12/2022 e confirmada pelo Comitê de Competições em 24/05/2024)".
   - Trocar a fonte por: https://www.the-afc.com/en/about_afc/cfed/news/pivotal_reforms_approved_by_afc_competitions_committee.html
   Fonte: https://www.the-afc.com/en/about_afc/cfed/news/pivotal_reforms_approved_by_afc_competitions_committee.html

4. CORRIGE | afc.csv | AFC Champions League Elite | Fica uma linha só, desde 1967.
   - O comunicado da AFC diz: "the records and statistics of the preceding AFC Club Competitions will be recognised and integrated" e "The records and statistics of the AFC Champions League will be carried forward to the ACL Elite".
   - A página da Wikipédia soma os títulos da Asian Club Championship e da ACL (o Al-Hilal com 4, contando 1991 e 1999-2000).
   - A página do the-afc.com sobre a ACL Elite não traz a lista de campeões. Por isso, 1967-1971 segue pela Wikipédia.
   - Na observação, trocar "(lista de campeões desde 1967 e recordes da ACL levados à ACL Elite, a confirmar no the-afc.com)" por "(a AFC reconhece e integra os recordes das competições anteriores e leva os da ACL à ACL Elite, pelo Comitê de Competições, 24/05/2024; a lista desde 1967 segue a Wikipédia)".
   Fonte: https://www.the-afc.com/en/about_afc/cfed/news/pivotal_reforms_approved_by_afc_competitions_committee.html

##### Golfo

5. SAI | afc.csv | Gulf Club Super Cup | Frente e conferência. Sai, porque ainda não houve edição.
   - A 1ª edição (Duhok x Al-Rayyan, 13/08/2026, em Duhok) foi adiada pela GFF em 31/07/2026, "pelas circunstâncias da região".
   - Não há nova data. A Wikipédia dá o resultado de 2026 como "TBD".
   - Sem edição jogada, não há ano da 1ª edição (seção 5.2). A linha volta quando a 1ª for jogada.
   - A nota vai para a Gulf Club Champions League (decisão 6).
   Fonte: https://kuwaittimes.com/article/47403/sports/gulf-super-cup-2026-postponed-due-to-regional-circumstances/

6. CORRIGE | afc.csv | Gulf Club Champions League | Vem da decisão 5.
   - No fim da observação, acrescentar " / a GFF criou em 2026 a Gulf Club Super Cup, bienal, entre os campeões das duas últimas edições: a 1ª, marcada para 13/08/2026 em Duhok, foi adiada sem data e fica sem linha até ser jogada".
   Fonte: https://en.wikipedia.org/wiki/GFF_Gulf_Club_Super_Cup

##### Sudeste e leste da Ásia

7. CORRIGE | afc.csv | Mekong Club Championship | Frente e conferência. Fica.
   - A Toyota Motor Asia Pacific criou o torneio em 2014 (Toyota Mekong Football Project).
   - A imprensa de 2014 diz que as federações de Camboja, Laos, Mianmar e Vietnã o fizeram em conjunto com a Toyota. A Wikipédia dá a AFF como organizadora.
   - As vagas eram dos campeões das ligas nacionais. Por isso não é torneio de promotor sem critério de vaga: fica, como a A3 Champions Cup.
   - Na observação, trocar "ligada à AFF (se organizava ou só reconhecia, a confirmar)" por "criada pela Toyota Motor Asia Pacific (Toyota Mekong Football Project) com as federações de Camboja, Laos, Mianmar e Vietnã / a AFF consta como organizadora na Wikipédia / vagas pelo título da liga / a 4ª e última edição foi a de 2017-18 (RSSSF)".
   Fonte: https://en.wikipedia.org/wiki/Mekong_Club_Championship

8. CORRIGE | afc.csv | A3 Champions Cup | Frente (e o aviso das frentes jpn e kor). Fica, com uma palavra trocada.
   - A Wikipédia diz: "jointly organized by the China PR, Japan and Korea Republic football Association".
   - Três das 4 vagas eram pelo título das ligas. A 4ª era um clube convidado pela federação anfitriã.
   - Um convidado ao lado dos campeões não faz dela um torneio de convite (a regra é para clubes escolhidos sem classificação, como a OFC President's Cup). O patrocínio (Nissan) já está na observação.
   - A observação atual já diz o que importa. Só trocar "um 4º clube indicado pela federação anfitriã" por "um 4º clube convidado pela federação anfitriã".
   Fonte: https://en.wikipedia.org/wiki/A3_Champions_Cup

9. CORRIGE | afc.csv | ASEAN Club Championship | Frente (o convidado de 2003). Fica, e a edição de 2003 conta.
   - A página da edição de 2003 diz que o East Bengal foi "an invited club": o único convidado, o campeão da National Football League da Índia de 2002-03. Os outros 11 entraram como campeões das ligas da ASEAN, e a Indonésia, anfitriã, também com o vice.
   - É a regra da decisão 8: um convidado ao lado dos campeões não muda o torneio.
   - Na observação, trocar "em 2003 houve clube convidado de fora da ASEAN (East Bengal, a confirmar)" por "em 2003 a AFF convidou um clube de fora da ASEAN, o East Bengal (campeão da Índia de 2002-03), que ganhou o título / os outros entraram pelo título das ligas da ASEAN".
   Fonte: https://en.wikipedia.org/wiki/2003_ASEAN_Club_Championship

10. CORRIGE | afc.csv | ASEAN Club Championship | Frente (a ASEAN Champions' Cup de 1985). Ela não ganha linha.
   - Foi jogada de 20 a 29/12/1984, em Jacarta e Bandung, entre 5 campeões de ligas da ASEAN.
   - A Wikipédia diz que ela "served as the qualifier for the 1985–86 Asian Club Championship": os dois finalistas foram à fase seguinte.
   - É a fase eliminatória da zona ASEAN de outra competição, não um torneio à parte. A página da ASEAN Club Championship a cita como precursora.
   - No fim da observação, acrescentar " / a ASEAN Champions' Cup (dezembro de 1984, em Jacarta e Bandung, com 5 campeões da ASEAN), citada como precursora, foi a eliminatória da zona para a Asian Club Championship 1985-86 e fica sem linha".
   Fonte: https://en.wikipedia.org/wiki/ASEAN_Champions%27_Cup

##### Malásia e Singapura

11. CORRIGE | afc.csv | FAM-FAS League Champions Cup | Frente. Fica, com uma edição só.
   - A página da RSSSF (atualizada em 01/02/2006) só traz a de janeiro de 2005, entre os campeões de 2004. Não cita outras edições.
   - Na observação, trocar "só a edição de 2005 achada (outras a confirmar)" por "edição única conhecida, a de 2005 (a RSSSF, atualizada em 2006, não cita outras)".
   Fonte: https://www.rsssf.org/tablesf/famfas05.html

12. CORRIGE | afc.csv | FAM-FAS Cup Champions Cup | Frente. Fica, com uma edição só.
   - Na observação, trocar "só a edição de 2005 achada (outras a confirmar)" por "edição única conhecida, a de 2005 (a RSSSF, atualizada em 2006, não cita outras)".
   Fonte: https://www.rsssf.org/tablesf/famfas05.html

##### Catar e Emirados (Qatar-UAE Super Cup)

Ficam as 4 linhas. Cada jogo dá um troféu próprio, com vaga própria:
- Super Shield: os campeões das ligas;
- Super Cup: os das copas principais;
- Challenge Shield: os vices das ligas;
- Challenge Cup: os das copas da liga.

A 1ª edição (abril de 2024) teve a Super Shield e a Super Cup. A 2ª (16 a 19/01/2025) já teve os 4 troféus. Houve outra em janeiro de 2026, e a de dezembro de 2026 é chamada de 4ª. O organizador é o comitê organizador da Qatar-UAE Super Cup, das duas ligas.

13. CORRIGE | afc.csv | Qatar-UAE Challenge Shield | Conferência e frente (início vazio).
   - inicio: 2025 (vazio hoje).
   - Na observação, trocar "jogada na 4ª edição, em dezembro de 2026 (a 1ª, de 2024, não a teve) / ano de início a confirmar" por "criada na 2ª edição do evento, em 16/01/2025 em Doha (a 1ª, de abril de 2024, não a teve) / organizada pelo comitê organizador da Qatar-UAE Super Cup".
   - Trocar a fonte por: https://thepeninsulaqatar.com/article/28/11/2024/second-edition-of-qatar-uae-super-cup-expands-to-four-games
   Fonte: https://thepeninsulaqatar.com/article/28/11/2024/second-edition-of-qatar-uae-super-cup-expands-to-four-games

14. CORRIGE | afc.csv | Qatar-UAE Challenge Cup | Conferência e frente (início vazio).
   - inicio: 2025 (vazio hoje).
   - Na observação, trocar "jogada na 4ª edição, em dezembro de 2026 (a 1ª, de 2024, não a teve) / ano de início a confirmar" por "criada na 2ª edição do evento, em 19/01/2025 em Abu Dhabi (a 1ª, de abril de 2024, não a teve) / organizada pelo comitê organizador da Qatar-UAE Super Cup".
   - Na observação, trocar também "campeão da ADIB Cup" por "campeão da UAE League Cup (ADIB Cup, patrocínio)".
   - Trocar a fonte por: https://thepeninsulaqatar.com/article/28/11/2024/second-edition-of-qatar-uae-super-cup-expands-to-four-games
   Fonte: https://thepeninsulaqatar.com/article/28/11/2024/second-edition-of-qatar-uae-super-cup-expands-to-four-games

15. CORRIGE | afc.csv | Qatar-UAE Super Shield | Frente (o organizador).
   - Na observação, trocar "organizador a confirmar (QSL e UAE Pro League)" por "organizada pelo comitê organizador da Qatar-UAE Super Cup, divulgado pela QSL e pela UAE Pro League / desde 2025 com 4 troféus por edição".
   Fonte: https://uaeproleague.ae/en/news-and-gallery/uae-qatar-super-cup

16. CORRIGE | afc.csv | Qatar-UAE Super Cup | Frente (a vaga e o organizador).
   - Em 2025 a vaga foi dos vices das duas copas (Al Nasr e Qatar SC), porque os campeões das copas já estavam na Super Shield.
   - Na observação, trocar "campeão da Copa do Emir do Catar x campeão da Copa do Presidente dos Emirados" por "campeão da Copa do Emir do Catar x campeão da Copa do Presidente dos Emirados (o finalista vencido quando o campeão já tem vaga, como em 2025)".
   - No fim da observação, acrescentar " / organizada pelo comitê organizador do evento".
   Fonte: https://thepeninsulaqatar.com/article/28/11/2024/second-edition-of-qatar-uae-super-cup-expands-to-four-games

##### Árabes da UAFA (pais MUNDO)

17. CORRIGE | afc.csv | Arab Super Cup | Conferência e frente (a edição de 1992).
   - A RSSSF diz: "it appears the 1992 edition is (now?) considered unofficial". A Wikipédia não cita 1992: a competição "started in 1995 in Riyadh" e tem 7 edições, de 1995 a 2001.
   - inicio: 1995 (hoje 1992).
   - Na observação, trocar "a edição de 1992 parece não ser contada como oficial (RSSSF) e a Wikipédia começa em 1995 / sem edição em 1993 e 1994" por "7 edições, de 1995 a 2001 / a de 1992 (Casablanca) é tida como não oficial (RSSSF) e fica fora da contagem".
   Fonte: https://en.wikipedia.org/wiki/Arab_Super_Cup

18. CORRIGE | afc.csv | Arab Club Champions Cup | Frente (edições de convite). Fica, e nenhuma edição é de convite.
   - Na de 2023 (King Salman Club Cup), as vagas foram divididas entre as federações pelo ranking da FIFA (22/12/2022).
   - Os clubes entraram pela posição na liga: os campeões, o campeão e o vice da edição anterior, e o anfitrião pela melhor posição livre na liga saudita. Os outros vieram das eliminatórias.
   - Na observação, trocar "nenhuma edição de convite achada nas fontes lidas" por "não é torneio de convite: em 2023, por exemplo, as vagas foram pelo título, pela edição anterior, pela melhor posição livre do anfitrião e pelas eliminatórias".
   Fonte: https://en.wikipedia.org/wiki/2023_Arab_Club_Champions_Cup

Resumo: 18 decisões. 1 PARTE (a President's Cup na Challenge League), 1 SAI (a Gulf Club Super Cup, sem edição jogada) e 16 CORRIGE. Nenhuma ABERTA.

# Frente: Arábia Saudita (ksa.csv)

#### AFC, bloco 1: decisões das dúvidas da frente Arábia Saudita (ksa.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc1-rev\ksa\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A His Majesty's League e a Saudi Categorization League continuam PARTES da Saudi Pro League (slug ksa-1). Por isso a dúvida da frente "Saudi Pro League com início em 1957" já está resolvida: a linha fica com 1975, e as partes cobrem 1957/58 a 1974/75.

Três dúvidas da conferência são as mesmas da frente e aparecem uma vez só:
- a Saudi Federation Cup (decisão 2);
- o King's Cup e os anos com liga e copa (decisão 1);
- os códigos WES e CEN (decisão 5).

Conferi os outros brutos do bloco (afc, jpn, kor, uae-qat, irn, tha-mas), o conmebol-mundo.csv e o ofc.csv. Nenhuma linha KSA se repete neles. A única linha saudita fora do ksa.csv é a Arab Club Champions Cup (MUNDO), e ela não colide com nenhuma.

Nenhuma decisão muda o nome de uma linha com slug (Saudi Pro League = ksa-1) nem o de um pai de parte.

Achado da pesquisa, útil para todas as decisões: a RSSSF (saucuphist) dá as temporadas do King's Cup antigo um ano antes das da SAFF. A final "1956/57 Al-Wahda 4-0 Al-Ittihad" da RSSSF é a edição 1957/58 do His Majesty's League na lista oficial. A final "1965/66 Al-Wahda 2-0 Al-Ittifaq" da RSSSF é a 1ª edição do King's Cup da SAFF, a de 1966/67.

##### As copas

1. CORRIGE | ksa.csv | King's Cup | Frente e conferência (início em 1956 ou 1965; os anos com liga e copa).
   - A Wikipédia ar diz que a SAFF reclassificou o King's Cup "com 38 edições, das quais 37 títulos concluídos, a partir de 1966". A tabela dela começa em 1966-67 (Al-Wehda x Al-Ettifaq, 2-0, em Riad). A Wikipédia en dá a fundação em 1966.
   - Pela regra da casa (temporada que cruza o ano usa o ano em que começou), o início é 1966, não 1965.
   - A 1ª edição da SAFF (1966/67) é a final que a RSSSF chama de 1965/66. A RSSSF segue começando em 1956/57, mas para a SAFF essas edições antigas são títulos do His Majesty's League (parte da Saudi Pro League).
   - Anos com liga e copa: de 1966/67 a 1969/70, a copa correu ao lado da liga. A liga de 1966/67 não terminou, a de 1967/68 não houve e a de 1969/70 foi cancelada (lista oficial, Wikipédia en da Saudi Pro League). Só em 1968/69 há os dois campeões. Não é repetida.
   - Depois de 1969/70, a Wikipédia ar só volta em 1974/75 (não terminou) e em 1975/76. As finais de 1970/71 a 1973/74 da RSSSF são, na SAFF, do His Majesty's League.
   - inicio: `1965` → `1966`.
   - Na observação, trocar "a federação (revisão de 2025) dá a fundação em 1965/66" por "a federação (revisão de 2025) dá a fundação em 1966, com a 1ª edição em 1966/67 (Wikipédia ar)".
   - Na observação, trocar "/ a RSSSF lista o Kings Cup desde 1956/57 /" por "/ a RSSSF lista o Kings Cup desde 1956/57, com as temporadas um ano antes das da SAFF (a final de 1965/66 da RSSSF é a 1ª edição da SAFF, 1966/67) / de 1966/67 a 1969/70 a copa correu ao lado da liga, e só em 1968/69 há campeão das duas (a liga de 1966/67 não terminou, a de 1967/68 não houve e a de 1969/70 foi cancelada) /".
   - Na observação, trocar "não houve 1970/71-1974/75 e 1990/91-2006/07" por "não houve 1970/71-1973/74 (as finais desses anos são títulos do His Majesty's League) e 1990/91-2006/07, e a de 1974/75 não terminou".
   - A fonte da linha não muda.
   Fonte: https://ar.wikipedia.org/wiki/%D9%83%D8%A3%D8%B3_%D8%AE%D8%A7%D8%AF%D9%85_%D8%A7%D9%84%D8%AD%D8%B1%D9%85%D9%8A%D9%86_%D8%A7%D9%84%D8%B4%D8%B1%D9%8A%D9%81%D9%8A%D9%86

2. CORRIGE | ksa.csv | Saudi Federation Cup | Frente e conferência (fim em 2001 ou 2009).
   - A RSSSF dá a "Federation Cup" de 1976/77 a 2001/02 e a "Prince Faysal bin Fahad U-23 Cup" desde 2002/03.
   - A Wikipédia ar diz que a copa passou a sub-23, "permitindo cinco jogadores do time principal", e só virou "totalmente olímpica em 2011". A tabela dela marca 2009/10 como "do time principal". A Wikipédia en diz que 2009/10 foi "o último torneio de times principais".
   - Ou seja, de 2002/03 a 2009/10 não era base pura: tinha jogadores do time principal, e os títulos contam como da copa. A linha vai até 2009. Desde 2010/11 é liga sub-21 (Olympic League): base, fora.
   - As duas Wikipédias põem a 1ª edição em 1975/76 e não têm edição de 1976/77 a 1984/85. A lacuna da observação estava um ano curta.
   - fim: `2001` → `2009`.
   - Na observação, trocar "não houve 1977/78-1984/85 e 1991/92 / desde 2002/03 a Prince Faisal bin Fahd Cup é sub-23 e desde 2010/11 liga sub-21 (Olympic League), base, fora / a Wikipédia dá 2009/10 como a última edição de time principal (a RSSSF dá sub-23 desde 2002/03)" por "não houve 1976/77-1984/85 e 1991/92 / nos anos 2000 passou a sub-23 com até 5 jogadores do time principal (a RSSSF a chama de Prince Faysal bin Fahad U-23 Cup desde 2002/03), e as Wikipédias en e ar contam até 2009/10 como do time principal / desde 2010/11 liga sub-21 (Olympic League), base, fora / a RSSSF começa a lista em 1976/77".
   - fonte: trocar por https://en.wikipedia.org/wiki/Saudi_Federation_Cup
   Fonte: https://ar.wikipedia.org/wiki/%D9%83%D8%A3%D8%B3_%D8%A7%D9%84%D8%A3%D9%85%D9%8A%D8%B1_%D9%81%D9%8A%D8%B5%D9%84_%D8%A8%D9%86_%D9%81%D9%87%D8%AF

3. MANTER e CORRIGE | ksa.csv | Saudi Founder's Cup | Frente (King Abdul-Aziz Cup x Founder's Cup). É a mesma competição.
   - A RSSSF (sau00) tem a "King Abdul-Aziz Cup" com oitavas de 28/09 a 22/10, quartas, semifinais e "Final [Feb 16]" entre Al-Ahli e Al-Hilal. Na mesma página, a "Saudi Founders Cup 1999/00" tem a final de 16/02 no King Fahd Stadium, entre os mesmos clubes.
   - A Wikipédia en dá a final do Founder's Cup em 16/02/2000, e o nome árabe é كأس المؤسس الملك عبدالعزيز (Copa do Fundador Rei Abdulaziz). A "King Abdul-Aziz Cup" da RSSSF são as fases finais (16 clubes) dessa mesma copa.
   - Na observação, trocar "/ a RSSSF (sau00) a mostra também como King Abdul-Aziz Cup" por "/ a RSSSF (sau00) mostra as fases finais (oitavas de setembro de 1999 à final de 16/02/2000, a mesma final) também como King Abdul-Aziz Cup".
   Fonte: https://www.rsssf.org/tabless/sau00.html

4. MANTER | ksa.csv | Crown Prince Cup | Frente (edições entre seleções regionais).
   - A RSSSF (saucuphist) põe as finais de 1960/61, 1961/62 e 1966/67 a 1968/69 entre "West Team", "Central Team" e "East Team" na mesma lista da copa. A Wikipédia en faz o mesmo. São edições da mesma competição, não um campeonato de seleções à parte.
   - Uma linha de tipo selecoes repetiria a copa (seção 4). A nota da observação basta.
   Fonte: https://www.rsssf.org/tabless/saucuphist.html

##### As ligas da era amadora e da Second Division

5. CORRIGE | ksa.csv | Western Region League, Central Region League e Eastern Region League | Frente (anos, nomes e a 2ª divisão delas) e conferência (códigos WES e CEN).
   Anos:
   - O Al-Jazirah de 09/08/2026, com os achados da comissão de documentação da SAFF, diz que o campeonato de 1957 foi só na Região Ocidental, por pontos, durante 4 temporadas. Os clubes da Região Central entraram em 1961 e os da Oriental em 1962, quando começou a fase nacional.
   - Logo, as 4 primeiras edições do His Majesty's League (1957/58 a 1960/61) foram a própria liga da Região Ocidental. Depois disso, as três ligas só davam vaga na fase final. Não é repetida: a liga ocidental seguiu como fase regional até 1973/74.
   - O início de cada uma é o 1º ano em que o campeão dela foi à fase nacional. A liga pode ser mais antiga, mas não há fonte.
   Nomes:
   - A Wikipédia en da Saudi Categorization League chama as três de "Western League", "Central League" e "Eastern League" e diz que os 16 clubes jogavam "na divisão de cima" delas. Os nomes das linhas ficam, porque descrevem a região; os da Wikipédia vão na observação.
   2ª divisão:
   - A SAFF uniu em 2025 as competições de 2º nível da época na Saudi First Division League (lista de campeões desde 1957/58, Wikipédia en). Essa 2ª divisão já tem linha, então não entra linha nova.
   Códigos:
   - WES fica: a Região Ocidental junta duas províncias ISO (02, Meca, e 03, Medina).
   - 04 fica: a Província Oriental é a ISO 04.
   - CEN vira 01: os 4 clubes da Central em 1974/75 eram todos de Riad (Al-Hilal, Al-Yamamah, Al-Nassr e Al-Shabab), e nos anos 1980 a RSSSF (sau81) põe Qassim e Hail como regiões separadas da Central. A Região Central do futebol é a província de Riad (ISO SA-01).
   Mudanças:
   - Western Region League: inicio vazio → `1957`. Na observação, trocar "Hejaz League" por "Hejaz League / Western League (Wikipédia en)" e trocar "/ tinha mais de uma divisão (só a 1ª listada)" por "/ de 1957/58 a 1960/61 foi a própria fase nacional, por pontos (as 4 primeiras edições do His Majesty's League, segundo a comissão de documentação da SAFF) / tinha mais de uma divisão (só a 1ª listada: as de 2º nível da época a SAFF uniu em 2025 na Saudi First Division League, linha própria)".
   - Central Region League: inicio vazio → `1961`; uf `CEN` → `01`. O id passa de ksa-cen-central-region-league para ksa-01-central-region-league; a linha não tem slug nem parte. Na observação, trocar "Najd League / liga da Região Central (Riad)" por "Najd League / Central League (Wikipédia en) / liga da Região Central (Riad), cujo campeão foi à fase nacional desde 1961/62" e trocar "/ tinha mais de uma divisão (só a 1ª listada)" por "/ tinha mais de uma divisão (só a 1ª listada: as de 2º nível da época a SAFF uniu em 2025 na Saudi First Division League, linha própria)".
   - Eastern Region League: inicio vazio → `1962`. Na observação, trocar "Eastern Province League" por "Eastern Province League / Eastern League (Wikipédia en)", acrescentar depois de "(Dammam, Khobar, Qatif, Al-Ahsa)" o trecho ", cujo campeão foi à fase nacional desde 1962/63" e trocar "/ tinha mais de uma divisão (só a 1ª listada)" pelo mesmo texto da Central.
   - Nas três, trocar "/ início a confirmar na RSSSF e no arquivo da SAFF" por "/ início: 1º ano na fase nacional (comissão de documentação da SAFF, no Al-Jazirah de 09/08/2026), a liga pode ser mais antiga".
   - Nas três, fonte: trocar por https://www.al-jazirah.com/2026/20260809/sp1.htm
   - subdivisoes.csv: sai `KSA;CEN;Região Central (Najd: Riad);região`; entra `KSA;01;Província de Riad (Região Central do futebol, Najd);província`.
   Fonte: https://www.al-jazirah.com/2026/20260809/sp1.htm

6. MANTER | ksa.csv | Saudi Second Division League | Frente (ligas regionais dos anos 1980).
   - A RSSSF (sau81) chama a fase final de "Second Division - Promotion Playoff", "disputada pelos campeões das ligas regionais", com todos os jogos em Riad. Os campeões aparecem como "Central Region Champions", "Qassim Region Champions" etc.
   - As ligas regionais eram a 1ª fase da própria Second Division, no mesmo nível (3º). Não são outro nível. O mesmo vale para as fases regionais da Third Division (1996-2021) e da Fourth Division, que estão na observação, sem linha.
   - Uma linha por região repetiria o mesmo nível e o mesmo título. A observação atual basta.
   Fonte: https://www.rsssf.org/tabless/sau81.html

##### O que ficou fora

7. MANTER (sem linha) | ksa.csv | Saudi-Egyptian Super Cup | Frente (internacional de dois países).
   - A Wikipédia en diz que é "uma competição ocasional das federações saudita e egípcia" (2001, 2003, 2018 e 2022, esta como Lusail Super Cup). Diz também que é amistosa e que "normalmente não é levada em conta" nos títulos oficiais.
   - Amistoso não entra (seção 1). Não vai para a frente da AFC nem para a da CAF.
   - O "King Fahd Cup 2000" (entre os campeões de 1999 da Arábia Saudita e do Egito, sau00) "parece ter sido cancelado": também fica fora.
   Fonte: https://en.wikipedia.org/wiki/Saudi-Egyptian_Super_Cup

8. MANTER (sem linha) | ksa.csv | Saudi Super Cup | Frente (jogo de 1979 entre Al-Hilal e Al-Ahli).
   - É um confronto isolado, que a própria página da Saudi Super Cup só cita como precursor, sem contar. Fica a nota que já está na observação, sem linha.
   Fonte: https://en.wikipedia.org/wiki/Saudi_Super_Cup

ABERTA: 0.

# Frente: Japão (jpn.csv)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc1-rev\jpn\decisoes.md

#### AFC, bloco 1: decisões das dúvidas da frente Japão (jpn.csv) (26/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção": a Japan Soccer League segue PARTE da J1 League, e a Hokkaido Soccer League segue com a uf 01. Quatro dúvidas da conferência são as mesmas da frente e aparecem uma vez só: a Regional Leagues Division 2 (decisão 1), a Japanese Regional Football Champions League (decisão 5), a All Japan Senior Football Championship (decisão 6) e as duas Japanese Super Cup (decisão 7).

Conferi afc.csv, ksa.csv, kor.csv, uae-qat.csv, irn.csv, tha-mas.csv, conmebol-mundo.csv (linhas MUNDO) e ofc.csv. Nenhuma linha JPN se repete neles. A A3 Champions Cup já está no afc.csv, e a Copa Suruga Bank, no conmebol-mundo.csv.

Nenhuma decisão muda o nome da J1 League (slug jpn-1, pai da Japan Soccer League e da J.League Championship). Nenhuma muda o nome de um pai de parte. A única linha nova (Prefectural Leagues) não tem slug.

##### A pirâmide abaixo da JFL

1. CORRIGE | jpn.csv | Regional Leagues Division 2 | Frente e conferência (6º nível hoje). Fica, com a divisao de hoje.
   - A conferência propôs a saída. Mas a regra dos níveis históricos (Guilherme, 23/12/2026) manda ficar a liga que já esteve no corte. Precedentes: a IV liiga estoniana (hoje 6º, entrou por ter sido o 5º, com divisao 6) e a Promozione (6) e a Prima Categoria (7) italianas.
   - A Division 2 de Tohoku existe desde 1997 ("1997年以降、1部リーグと2部リーグの2部制が導入されている"). Em 1997-1998 as regionais eram o 3º nível, então ela foi o 4º. De 1999 a 2013, o 5º. Desde 2014, o 6º.
   - A de Tokai é de 2002 ("2002年より2部制を採用"). A de Hokushinetsu é de 2004 ("2004年より...2部制となった"). Kanto (2003) e Kansai (2005) seguem a frente.
   - divisao: `5` → `6`.
   - inicio: `2003` → `1997`.
   - observacao, texto novo inteiro: `2ªs divisões das ligas regionais: Tohoku (Division 2 Norte e Sul, desde 1997), Tokai (desde 2002), Kanto (desde 2003), Hokushinetsu (desde 2004) e Kansai (desde 2005) / Hokkaido, Chugoku, Shikoku e Kyushu têm divisão única / abaixo da Division 1 de cada região: 4º nível do país em 1997-1998 (só Tohoku), 5º de 1999 a 2013 e 6º desde 2014 / entra pela regra dos níveis históricos (foi o 4º e o 5º nível), com a divisao de hoje, como a IV liiga estoniana / abaixo, as ligas de prefeitura (7º nível hoje, linha regional Prefectural Leagues)`
   - A fonte da linha não muda.
   Fontes: https://ja.wikipedia.org/wiki/東北社会人サッカーリーグ, https://ja.wikipedia.org/wiki/東海社会人サッカーリーグ e https://ja.wikipedia.org/wiki/北信越フットボールリーグ

2. NOVA | jpn.csv | Prefectural Leagues | Frente (ligas de prefeitura pela regra dos níveis históricos). Entra, uma linha regional, como a Regional Preferente espanhola.
   - A 1ª divisão de cada prefeitura foi o 4º nível de 1972 a 1991 e de 1994 a 1998 e o 5º em 1992-1993 e de 1999 a 2013. Ficou no corte quase toda a história. Hoje é o 6º nível nas regiões de divisão única e o 7º nas outras (a en.wikipedia dá "7+" na tabela geral).
   - Pela regra de 23/12/2026, entra com a divisao de hoje (6, o nível mais alto que ela tem hoje).
   - Só a 1ª divisão de cada prefeitura. As de baixo (2ª em diante) podem ter estado no 5º nível antes de 1992, mas faltam anos por prefeitura. Ficam na observação.
   - O início varia por prefeitura e não foi achado: `?`.
   Linha: `JPN;regional;;Prefectural Leagues;6;liga;?;atual;ativo;都道府県リーグ / ligas das 46 associações de prefeitura da JFA, e em Hokkaido as ligas de bloco (Sapporo-Doo, Doto-Dohoku, Donan) / amadoras, quase todas com várias divisões, com acesso às ligas regionais (地域リーグ) / a linha cobre só a 1ª divisão de cada prefeitura / nível do país: 4º de 1972 a 1991, 5º em 1992-1993, 4º de 1994 a 1998, 5º de 1999 a 2013 e 6º desde 2014, um nível abaixo nas regiões com Division 2 regional (Tohoku desde 1997, Tokai 2002, Kanto 2003, Hokushinetsu 2004, Kansai 2005) / entra pela regra dos níveis históricos (foi o 4º e o 5º nível), com a divisao de hoje / as divisões de baixo de cada prefeitura ficam fora: podem ter sido o 5º nível antes de 1992, mas faltam os anos / 1º ano diferente em cada prefeitura, não achado;https://en.wikipedia.org/wiki/Japanese_football_league_system`
   Fonte: https://en.wikipedia.org/wiki/Japanese_football_league_system

3. CORRIGE | jpn.csv | Hokkaido Soccer League, Tohoku Soccer League, Kanto Soccer League, Hokushinetsu Football League, Tokai Soccer League, Kansai Soccer League, Chugoku Soccer League, Shikoku Soccer League e Kyushu Soccer League | Vem da decisão 2. O trecho "abaixo, as ligas de prefeitura (7º nível para baixo hoje), fora do corte" está nas 9 linhas.
   - Na Hokkaido Soccer League, trocar por `as ligas de bloco fazem o papel das de prefeitura (6º nível hoje, na linha regional Prefectural Leagues)`.
   - Na Chugoku, na Shikoku e na Kyushu (divisão única), trocar por `abaixo, as ligas de prefeitura (6º nível hoje, linha regional Prefectural Leagues)`.
   - Na Tohoku, na Kanto, na Hokushinetsu, na Tokai e na Kansai (com Division 2), trocar por `abaixo da Division 2, as ligas de prefeitura (7º nível hoje, linha regional Prefectural Leagues)`.
   Fonte: https://en.wikipedia.org/wiki/Japanese_football_league_system

4. CORRIGE | jpn.csv | Hokkaido Soccer League, Tohoku Soccer League, Hokushinetsu Football League, Chugoku Soccer League, Shikoku Soccer League e Kyushu Soccer League | Achado da revisão. Essas 6 ligas nasceram entre 1973 e 1978 (o próprio campo inicio), mas a observação lhes dá o 2º nível "até 1971".
   - Nas 6, trocar "nível do país: 2º na JSL de divisão única (até 1971), 3º de 1972 a 1991," por `nível do país: 3º até 1991,`.
   - Na Kanto, na Tokai e na Kansai (de 1966 e 1967), o trecho fica.
   - Datas das Division 2, pela decisão 1:
     - Tohoku: trocar "tem a Division 2 em dois grupos, Norte e Sul" por `tem a Division 2 desde 1997, em dois grupos, Norte e Sul`.
     - Hokushinetsu: trocar "tem Division 2 (na linha regional das 2ªs divisões)" por `tem Division 2 desde 2004 (na linha regional das 2ªs divisões)`.
     - Tokai: trocar "tem Division 2 (na linha regional das 2ªs divisões)" por `tem Division 2 desde 2002 (na linha regional das 2ªs divisões)`.
   Fonte: https://ja.wikipedia.org/wiki/地域リーグ_(サッカー) (anos de fundação: Hokkaido 1978, Tohoku 1977, Hokushinetsu 1975, Chugoku 1973, Shikoku 1977, Kyushu 1973)

##### Acesso à JFL

5. CORRIGE | jpn.csv | Japanese Regional Football Champions League | Frente e conferência (copa ou liga de acesso). Vira liga de divisao 5.
   - É a fase nacional entre os campeões das 9 ligas regionais. É jogada em sede única: 3 grupos de 4 e uma fase final de 4 em pontos corridos.
   - Não pode ser parte de uma regional só, porque reúne as 9. Precedente: a Deutsche Fußballmeisterschaft (Endrunde), fase nacional dos campeões regionais, que está como liga, com a divisao das ligas que a alimentam.
   - O nome fica: é o da en.wikipedia e o oficial em inglês.
   - tipo: `copa` → `liga`.
   - divisao: vazio → `5`.
   - observacao, texto novo inteiro: `全国地域サッカーチャンピオンズリーグ, 地域CL / JFA / Regional League Promotion Series, Japan Regional Football League Competition (全国地域サッカーリーグ決勝大会) até 2015 / fase nacional dos campeões das 9 ligas regionais, em sede única: 1ª fase em 3 grupos de 4 e fase final de 4 em pontos corridos / vagas: até 2009, 16 (os 9 campeões, 4 vices, um clube indicado pela federação universitária, um indicado pela JFA, o campeão da All Japan Senior Football Championship e outros) / desde 2024, 12 (os 9 campeões e 3 semifinalistas da All Japan Senior Football Championship) / dá o acesso à JSL Second Division (1977-1991), à antiga JFL (1992-1998) e à JFL (desde 1999), em 2026 para o campeão e o vice / liga com a divisao das ligas regionais, como a fase final alemã de antes de 1963: 3º nível de 1977 a 1991, 4º em 1992-1993, 3º de 1994 a 1998, 4º de 1999 a 2013 e 5º desde 2014 / não é parte de nenhuma liga regional`
   Fonte: https://en.wikipedia.org/wiki/Japanese_Regional_Football_Champions_League

6. MANTER e CORRIGE | jpn.csv | All Japan Senior Football Championship | Frente e conferência (amador que dá vaga no torneio de acesso). Fica.
   - Pelo critério de 23/12/2026, o amador que alimenta a pirâmide entra. Ele alimenta direto:
     - de 1965 a 1976, o campeão e o vice jogavam a repescagem com os 2 últimos da JSL ("the winner and runner-up played off in a promotion and relegation series against the bottom two clubs of the JSL");
     - desde 1977, o campeão vai à Japanese Regional Football Champions League, o torneio de acesso à JFL;
     - desde 2024, são 3 vagas para os semifinalistas que não vieram pelo título regional.
   - Não é o caso da copa nacional aberta, que o critério exclui: a vaga é numa fase de acesso.
   - observacao, texto novo inteiro: `All Japan Adults Football Tournament, Shakaijin Cup, Zensha, 全国社会人サッカー選手権大会 / JFA / clubes amadores adultos, quase sempre das ligas regionais (em 1999, também da JFL) / alimenta a pirâmide: de 1965 a 1976 o campeão e o vice jogavam a repescagem com os 2 últimos da JSL / desde 1977 o campeão vai à Japanese Regional Football Champions League, que dá o acesso à JFL, e o vice e o 3º conforme as vagas / desde 2024, 3 vagas para os semifinalistas que não vieram pelo título regional / entra pelo critério de 23/12/2026 (amador que alimenta a pirâmide)`
   Fonte: https://en.wikipedia.org/wiki/All_Japan_Senior_Football_Championship

##### Supercopa

7. MANTER e CORRIGE | jpn.csv | Japanese Super Cup e Japanese Super Cup (1977-1984) | Frente e conferência (a antiga x a atual). Ficam separadas, citando uma à outra.
   - A en.wikipedia diz que a antiga "was never established as an independent competition" e que a de 1978 "was already served as a mere opening league match of the JSL".
   - A ficha dá 1977 como "original" e 1994 como "reestablishment". A contagem de títulos dos clubes na ficha é só a de 1994 em diante. Só a tabela geral junta as edições.
   - Não há unificação da JFA nem da J.League conhecida. Critério da seção 4: antecessora sem unificação oficial fica separada.
   - Na Japanese Super Cup (1977-1984), trocar "antecessora da Japanese Super Cup (1994), sem unificação oficial" por `em 1978 foi só o jogo de abertura da JSL / antecessora da Japanese Super Cup (1994), sem unificação oficial: a ficha da Wikipédia trata 1994 como relançamento e conta os títulos só desde então`.
   - Na Japanese Super Cup, trocar "a Wikipédia junta na tabela geral as 8 edições da era da JSL (1977-1984, linha própria)" por `a Wikipédia junta na tabela geral as 8 edições da era da JSL (1977-1984, linha própria), mas conta os títulos só desde 1994 / sem unificação oficial conhecida da JFA ou da J.League`.
   Fonte: https://en.wikipedia.org/wiki/Japanese_Super_Cup

##### O que fica fora (sem linha nova)

8. MANTER | jpn.csv | (sem linha) All Japan Works Football Championship | Frente. Fica fora. Era o campeonato dos clubes de empresa antes da JSL, amador e ao lado do título nacional, que era a Emperor's Cup. A regra das ligas de empresa só põe dentro a que foi o topo de fato (a JSL). Fonte: https://en.wikipedia.org/wiki/Japan_Soccer_League

9. MANTER | jpn.csv | (sem linha) Kanto University League e All Japan University Football Championship | Frente. Ficam fora. São de universidades, fora da pirâmide, e nunca deram o título nacional (a Emperor's Cup dava). A vaga de um clube universitário na Regional Champions League (até 2009) era por indicação da federação universitária, não pelo título. Fonte: https://en.wikipedia.org/wiki/Emperor%27s_Cup

10. MANTER | jpn.csv | (sem linha) All Japan Club Teams Football Tournament | Frente. Fica fora. Criado em 1994 pela JFA e pela federação de futebol adulto, para clubes das ligas de prefeitura. A ja.wikipedia não cita vaga na Regional Champions League nem acesso, e a en.wikipedia da Regional Champions League não o cita entre as vagas. É amador sem acesso. Fonte: https://ja.wikipedia.org/wiki/全国クラブチームサッカー選手権大会

11. MANTER | jpn.csv | (sem linha) futebol adulto do Kokutai (国民体育大会) | Frente. Fica fora. É amador, de evento multiesportivo, não alimenta a pirâmide e nunca foi o principal do país. A regra das seleções estaduais (tipo selecoes) vale para o campeonato que foi o principal ou que dá vaga, como no Brasil, não para este. Fonte: https://ja.wikipedia.org/wiki/国民体育大会サッカー競技

12. MANTER | jpn.csv | (sem linha) J.League Satellite League | Frente. Fica fora: é base. De 1992 a 2009, "原則として23歳以下の選手で構成される" (sub-23, com exceção para goleiros e alguns acima da idade). Em 2016-2017, a volta foi para "18歳から23歳の若手". Regra das ligas com limite de idade (sub-23 para baixo saem). Fonte: https://ja.wikipedia.org/wiki/Jサテライトリーグ

13. MANTER | jpn.csv | J1 League, J2 League, J3 League e JSL Second Division | Frente (repescagens e playoffs de acesso). Ficam na observação das divisões, sem linha própria. São fases de acesso de uma liga, sem título à parte. Fonte: https://en.wikipedia.org/wiki/J2_League

14. MANTER | afc.csv | A3 Champions Cup | Frente (a A3 no afc.csv). Já está no afc.csv, de 2003 a 2007. Não há linha JPN repetida. Fonte: https://en.wikipedia.org/wiki/A3_Champions_Cup

Resumo: 14 decisões. Entra 1 linha (Prefectural Leagues, regional, divisao 6). Nenhuma sai. A Regional Leagues Division 2 fica, com divisao 6 e início em 1997. A Japanese Regional Football Champions League vira liga de divisao 5. A All Japan Senior Football Championship fica, porque alimenta a pirâmide. As duas Japanese Super Cup seguem separadas. ABERTA: 0.

# Frente: Coreia do Sul (kor.csv)

#### AFC, bloco 1: decisões das dúvidas da frente Coreia do Sul (kor.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc1-rev\kor\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção":
- os turnos de primavera e de outono da liga semiprofissional;
- o pai do playoff da Korea National League e do K5 League Championship;
- as 5 linhas que passaram a extinto.

Duas dúvidas da conferência são as mesmas da frente e aparecem uma vez só:
- a R League (decisão 1);
- a All Joseon Football Championship (decisões 4 a 6).

Conferi os outros brutos do bloco, o conmebol-mundo.csv e o ofc.csv. Só a A3 Champions Cup toca a Coreia, e ela já está no afc.csv (decisão 14). Nenhuma decisão muda o nome da K League 1 (slug kor-1) nem o de um pai de parte ou de turno.

##### Reservas

1. CORRIGE | kor.csv | R League | Frente e conferência (limite de idade). A linha fica só nos anos sem limite conhecido.
   - A ko.wikipedia diz que em 2012 só jogavam sub-23, mais 3 jogadores do clube sem limite: "구단 소속 3명을 제외하고는 만 23세 이하 선수만 출전할 수 있도록".
   - Na volta de 2016, o regulamento era: sub-23 sem limite e "23세 이상은 외국인 포함 최대 5명" (OSEN, 2016). O namu.wiki diz o mesmo e que vale até o fim da liga ("참가 선수는 23세 이하로 제한된다").
   - Para 1990 e 2000-2011, nenhuma fonte cita limite de idade.
   - Pela regra da base (sub-23 para baixo sai), 2012 e 2016-2022 saem. Precedente: a J.League Satellite League ficou fora pelo mesmo motivo.
   - fim: `2022` → `2011`. A situacao continua extinto.
   - observacao, texto novo inteiro: `R리그 / 2군리그 (reserve league, 1990 e 2000-2008), R League em 2009-2011 / da K League Federation, com os times reservas dos clubes da K League / sem edição em 1991-1999 e 2003 / a linha fica só até 2011, anos em que as fontes não citam limite de idade / em 2012 só jogavam sub-23 e mais 3 acima da idade, e de 2016 a 2019 e em 2022 sub-23 sem limite e no máximo 5 acima da idade: base, fora do inventário (a ko.wikipedia a chama de liga sub-23) / se uma fonte mostrar limite de idade antes de 2012, a linha sai / desde 2021 times B na K3 e K4`
   - fonte: `https://ko.wikipedia.org/wiki/R%EB%A6%AC%EA%B7%B8`
   Fontes: https://ko.wikipedia.org/wiki/R%EB%A6%AC%EA%B7%B8, https://osen.co.kr/article/G1110356503, https://namu.moe/w/R%EB%A6%AC%EA%B7%B8

##### Copa da liga

2. REPETIDA | kor.csv | Korean League Cup supplementary cup (sai) e Korean League Cup (fica) | Conferência (parte ou copa à parte).
   - Não é competição à parte: é a mesma copa da liga, jogada duas vezes no mesmo ano.
   - A ko.wikipedia diz "한 해에 두 개의 리그컵이 개최되었지만". Ela põe 1997 a 2000 em duas linhas por ano (1차 e 2차) na lista de campeões e soma esses títulos nos totais dos clubes.
   - A en.wikipedia numera as edições em sequência única (8, 10, 11 e 13, com "+") e também as soma nos títulos.
   - Os nomes diferentes são só de patrocinador. Pela seção 4, a mesma competição com outro nome é uma linha só.
   - O projeto não tem pacote da copa da liga. Nenhuma das duas é pai de parte nem tem slug.
   - Nota para a que fica (Korean League Cup), na observação: trocar "em 1997-2000 houve também uma copa suplementar no mesmo ano (linha própria), que a lista conta como edição" por "em 1997-2000 duas edições por ano: a 2ª foi a Pro-Specs Cup (1997), a Philip Morris Korea Cup (1998) e a Daehan Fire Insurance Cup (1999, 2000), que as Wikipédias en e ko contam como edições da copa da liga e nos títulos dos clubes".
   Fontes: https://ko.wikipedia.org/wiki/K%EB%A6%AC%EA%B7%B8_%EB%A6%AC%EA%B7%B8%EC%BB%B5, https://en.wikipedia.org/wiki/Korean_League_Cup

3. MANTER | kor.csv | Korean League Cup | O resto da linha confere: 1986 e 1992-2011, sem edição em 1987-1991 e 2003, só para clubes da K League. Só a nota da decisão 2 muda.
   Fonte: https://en.wikipedia.org/wiki/Korean_League_Cup

##### Os campeonatos antigos

4. CORRIGE | kor.csv | All Joseon Football Championship | Frente e conferência (anos e organizador, com a RSSSF caída na busca).
   - A ko.wikipedia confirma 1935 a 1940, 6 edições, sem falha. Organizadora: a Joseon Football Association ("조선축구협회 주최로 대회를 창설하였다"), hoje a KFA.
   - Só havia a categoria adulta ("일반부 경기만 치러졌다"), com clubes, times de empresa e escolas superiores. Servia de classificação para o campeonato japonês.
   - Não teve edição depois de 1940, até a libertação.
   - Em 2026, a KFA reformulou a Korea Cup, disse que ela continua este torneio e pôs "1935" no troféu. Nenhuma fonte diz que os títulos de 1935-1940 contam como da Korea Cup. A en.wikipedia ainda trata as duas como separadas e começa a Korea Cup em 1996. Por isso fica separada (antecessora sem unificação dos títulos).
   - inicio e fim continuam 1935 e 1940.
   - observacao, texto novo inteiro: `전조선축구선수권대회 / da Joseon Football Association (조선축구협회, hoje a KFA), na Coreia sob domínio japonês, antes da divisão / só categoria adulta (일반부), com clubes, times de empresa e escolas superiores / 6 edições, de 1935 a 1940, a última antes da libertação / classificava para o campeonato japonês / em 2026 a KFA deu a Korea Cup (linha própria) como continuação dela e pôs 1935 no troféu, sem contar os títulos antigos como da Korea Cup / não é o All Joseon Football Tournament (linha própria, de outro organizador, 1921-1940)`
   - fonte: `https://ko.wikipedia.org/wiki/%EC%A0%84%EC%A1%B0%EC%84%A0%EC%B6%95%EA%B5%AC%EC%84%A0%EC%88%98%EA%B6%8C%EB%8C%80%ED%9A%8C`
   Fonte: https://ko.wikipedia.org/wiki/%EC%A0%84%EC%A1%B0%EC%84%A0%EC%B6%95%EA%B5%AC%EC%84%A0%EC%88%98%EA%B6%8C%EB%8C%80%ED%9A%8C

5. NOVA | kor.csv | All Joseon Football Tournament | Frente (se o torneio de 1921 é a mesma competição). Não é: é outra, e entra em linha própria.
   - A ko.wikipedia trata as duas em artigos separados. O 전조선축구대회 era do Joseon Sports Council (조선체육회) da 1ª à 18ª edição (1921-1937) e da Joseon Football Association da 19ª à 21ª (1938-1940).
   - Correu ao mesmo tempo que a All Joseon Football Championship (1935-1940), que tinha outro organizador.
   - Tinha categorias de escola e uma adulta ("소학부, 중등부, 전문부, 청년부(혹은 일반부)"). Só a adulta está no corte.
   - Foi o principal torneio nacional da Coreia na era amadora, antes do de 1935: entra pela seção 1 (campeonato principal da era amadora).
   - A RSSSF (korjoscup.html, que abriu nesta revisão) põe 1921 a 1940 numa lista só, com 21 edições, sob o nome All Joseon Football Championship. Isso vai na observação.
   - Linha: `KOR;nacional;;All Joseon Football Tournament;;copa;1921;1940;extinto;전조선축구대회 / do Joseon Sports Council (조선체육회) de 1921 a 1937 e da Joseon Football Association (조선축구협회) de 1938 a 1940, na Coreia sob domínio japonês / categorias de escola e uma adulta (청년부, depois 일반부): só a adulta está no corte / 21 edições, duas em 1922, a de 1921 abandonada / a de 1938 chamou-se 전조선종합축구선수권대회 / principal torneio nacional antes da All Joseon Football Championship (linha própria, 1935-1940, de outro organizador) / a RSSSF junta as duas numa lista só, de 1921 a 1940;https://ko.wikipedia.org/wiki/%EC%A0%84%EC%A1%B0%EC%84%A0%EC%B6%95%EA%B5%AC%EB%8C%80%ED%9A%8C`
   Fontes: https://ko.wikipedia.org/wiki/%EC%A0%84%EC%A1%B0%EC%84%A0%EC%B6%95%EA%B5%AC%EB%8C%80%ED%9A%8C, https://www.rsssf.org/tablesk/korjoscup.html

6. CORRIGE | kor.csv | Korea Cup | Vem da decisão 4. O nome não muda.
   - Na observação, trocar "a Wikipédia lista como antecessoras, sem unificação, a All Joseon Football Championship, a Korean National Football Championship e a President's Cup National Football Tournament (linhas próprias)" por "a Wikipédia lista como antecessoras, sem unificação, a All Joseon Football Championship, a Korean National Football Championship e a President's Cup National Football Tournament (linhas próprias) / em 2026 a KFA a deu como continuação da All Joseon Football Championship e pôs 1935 no troféu, sem contar os títulos antigos como dela (a confirmar no site da KFA)".
   Fontes: https://ko.wikipedia.org/wiki/%EC%A0%84%EC%A1%B0%EC%84%A0%EC%B6%95%EA%B5%AC%EC%84%A0%EC%88%98%EA%B6%8C%EB%8C%80%ED%9A%8C, https://en.wikipedia.org/wiki/Korea_Cup_(domestic)

7. CORRIGE | kor.csv | Korean National Football Championship | Frente (se continua até hoje). Não continua: acabou em 2000.
   - A ko.wikipedia dá "폐지 2000년" e diz que em 2001 a copa foi integrada à FA Cup ("FA컵으로 통합되었다"), quando os times de empresa iam formar a K2 League.
   - Era um campeonato amador de adultos ("아마추어 성인 축구대회"), com times de empresa, de universidade e militares, jogado todo ano no outono.
   - Não há um torneio amador com esse nome depois de 2000 nas fontes. O fim continua 2000 e a situacao, extinto.
   - Na observação, trocar "em 2001 virou fase preliminar da Korean FA Cup (Korea Cup, linha própria)" por "em 2001 integrada à Korean FA Cup (Korea Cup, linha própria), da qual virou fase preliminar, sem unificação dos títulos".
   Fonte: https://ko.wikipedia.org/wiki/%EC%A0%84%EA%B5%AD%EC%B6%95%EA%B5%AC%EC%84%A0%EC%88%98%EA%B6%8C%EB%8C%80%ED%9A%8C

8. MANTER (fora) | kor.csv | futebol do National Sports Festival (sem linha) | Frente (se entra como selecoes). Fica fora, sem linha.
   - É a parte de futebol de um evento multiesportivo. Os times representam as províncias, mas são clubes de empresa ou de universidade escolhidos por elas.
   - Não alimenta a pirâmide nem dá vaga em disputa de título nacional. A lista de campeões da Coreia na Wikipédia não o conta.
   - Pelo item 6 da seção 3, fica fora, como o Kokutai do Japão. A seção 3 pede não listar nem para marcar como fora.
   Fonte: https://en.wikipedia.org/wiki/List_of_South_Korean_football_champions

##### Turnos e decisões de título

9. CORRIGE | kor.csv | Korea National League championship playoff | Frente (anos de 2013 a 2018). O pai já foi decidido na junção e não muda.
   - A RSSSF (skor2champ.html) dá campeão e vice da decisão em todos os anos de 2003 a 2019. Mostra placares de 2003 a 2012 e só os nomes de 2013 a 2019.
   - A ko.wikipedia descreve o formato de 2019: o vencedor do playoff entre 2º e 3º contra o 1º da liga, em ida e volta.
   - Na observação, trocar "anos sem a decisão a confirmar na RSSSF e na ko.wikipedia" por "a RSSSF dá a decisão em todos os anos de 2003 a 2019 (placar só até 2012; o formato de 2013 a 2018 a confirmar)".
   Fontes: https://www.rsssf.org/tabless/skor2champ.html, https://ko.wikipedia.org/wiki/%EB%82%B4%EC%85%94%EB%84%90%EB%A6%AC%EA%B7%B8_(%EB%8C%80%ED%95%9C%EB%AF%BC%EA%B5%AD)

10. NOVA | kor.csv | K3 League championship playoff | Frente (o playoff da K3 amadora). Agora os anos estão confirmados, e o título vinha do playoff, como na Korea National League e na K League. Ganha linha de turno.
    - A en.wikipedia descreve o formato de cada época: 2007-2008 com os campeões dos turnos e os dois melhores da tabela; em 2009 "the championship playoffs were not held"; 2010-2012 com os dois primeiros de cada grupo; 2013-2015 com o 1º e o 2º direto na final; 2016-2019 com o 1º da temporada direto na final.
    - Pai: K3 League (2007-2019). O pai padrão do juntar seria a K3 League (2020-) ou a K3 League Basic. Precisa ir no `PAI_DO_TURNO`, como o playoff da Korea National League.
    - O nome é diferente do "K3 League Championship" (o playoff de 2020-2021 da K3 League nova) e do "K3-K4 League Championship" (a copa de 2026), para não cair na mesma chave.
    - Linha: `KOR;nacional;;K3 League championship playoff;3;turno;2007;2019;extinto;K3리그 챔피언십 / playoff que dava o título da K3 League amadora (linha K3 League (2007-2019)) / parte da K3 League (2007-2019) / 2007 na temporada de exibição / sem playoff em 2009 (campeão pela tabela) / formato: campeões dos turnos e os 2 melhores da tabela (2007-2008), os 2 primeiros de cada grupo (2010-2012), mata-mata com o 1º e o 2º direto na final (2013-2015) e com o 1º da temporada direto na final (2016-2019, só na K3 League Advanced) / não confundir com o K3 League Championship (linha própria, 2020-2021) nem com o K3-K4 League Championship (copa de 2026);https://en.wikipedia.org/wiki/K3_League_(2007%E2%80%932019)`
    Fonte: https://en.wikipedia.org/wiki/K3_League_(2007%E2%80%932019)

11. CORRIGE | kor.csv | K3 League (2007-2019) | Vem da decisão 10. O nome não muda. Esta linha vira o pai do turno novo.
    - Na observação, trocar "título decidido por playoff em vários anos (a confirmar)" por "título decidido pelo playoff (linha K3 League championship playoff) em 2007, 2008 e 2010-2019, pela tabela em 2009".
    Fonte: https://en.wikipedia.org/wiki/K3_League_(2007%E2%80%932019)

12. MANTER | kor.csv | K League 1 | Frente (os turnos 전기 e 후기 da K League como partes). Ficam sem linha própria, só na observação.
    - Eles só classificavam para o K League Championship (já é linha de turno e parte). Quem dava o título era o Championship, não os turnos.
    - O critério de partes só dá linha ao turno que dá título (como a Taça Guanabara). O pacote kor-1 já os trata como fases da edição.
    - A observação da K League 1 já diz isso. O nome e o slug kor-1 não mudam.
    Fonte: https://www.rsssf.org/tabless/skorchamp.html

13. MANTER | kor.csv | Korea National League | Frente (nível). A divisao 2 fica.
    - A ficha da en.wikipedia dá "2 (2003–2012)" e "3 (2013–2019)". Pela seção 5.2, numa extinta vale o nível mais alto que teve: 2.
    - A observação já registra a outra versão (a página do sistema de ligas, 3º e 4º). Nada muda.
    Fonte: https://en.wikipedia.org/wiki/Korea_National_League

14. MANTER | afc.csv | A3 Champions Cup | Frente (aviso para não se perder). A linha já existe no afc.csv, com pais AFC e escopo internacional. Nada a fazer na Coreia.
    Fonte: https://www.rsssf.org/tablesa/a3eastasia.html

Ficaram ABERTA: 0.

# Frente: Emirados e Catar (uae-qat.csv)

#### AFC, bloco 1: decisões das dúvidas da frente Emirados e Catar (uae-qat.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc1-rev\uaeqat\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nenhuma das "Decididas na junção". Nenhuma delas toca o uae-qat.csv.

Três dúvidas da conferência são as mesmas da frente e aparecem uma vez só:
- a UAE Super Cup x UAE Super League (decisões 1 e 2);
- a Qatar Stars League 3 (decisão 11);
- o fim da Qatari Second Division Cup (decisão 12).

A Qatar-UAE Super Cup, que era dúvida da frente, já foi passada à frente da AFC na junção. São as 4 linhas de afc.csv. Não decido nada sobre ela aqui.

Conferi os outros brutos do bloco (afc, ksa, jpn, kor, irn, tha-mas), o conmebol-mundo.csv e o ofc.csv. Nenhuma linha UAE ou QAT se repete neles.

Slugs: a UAE Pro League (uae-1) e a Qatar Stars League (qat-1) mudam só na observação, e o nome fica. As duas linhas renomeadas (decisões 10 e 14) não têm slug e não são pai de parte nem de turno.

##### Emirados: as supercopas

1. REPETIDA | uae-qat.csv | UAE Super League (sai) e UAE Super Cup (fica) | Frente e conferência (separadas ou parte). É a mesma copa, com interrupções. Não é uma antecessora.
   - O Al Ittihad (2011) conta todas as edições como uma copa só, "بغض النظر عن مسمى البطولة" (seja qual for o nome). Ele chama a edição de 2011 de 11ª e começa pela Charity Champions Cup.
   - Pelo mesmo jornal, a Pro League "retomou" a copa em 2008/09.
   - A Wikipédia en junta tudo numa tabela só, desde 1990.
   - Só a RSSSF separa as duas, mas não diz que são competições diferentes.
   - Pela seção 4, fica uma linha. A nota vai para a UAE Super Cup (decisão 2).
   Fonte: https://www.aletihad.ae/articleamp/83340/2011/«السوبر-الإماراتي»-أقدم-كأس-في-الخليج-والثاني-في-غرب-آسيا

2. CORRIGE | uae-qat.csv | UAE Super Cup | Vem da decisão 1. O nome não muda.
   - inicio: `2008` → `1989`. A situacao fica `ativo`.
   - Observação nova inteira: "كأس السوبر الإماراتي / Charity Champions Cup (كأس الأبطال الخيرية) na 1ª edição, de 1989/90 / campeão da liga x campeão da copa em 1989/90, 1992/93, 1993/94 e desde 2008/09 (jogo único) / torneio dos 6 primeiros da liga em 1994/95 e 1995/96 e dos 4 primeiros em 2001/02 e 2002/03 / sem edição de 1996/97 a 2000/01 e de 2003/04 a 2007/08 / retomada pela Pro League em 2008/09 / a Wikipédia en e o Al Ittihad (2011) contam todas as edições como a mesma copa / a RSSSF separa a Super League/Cup (1986-2003, com uma edição de 1986 que as outras fontes não citam) da Super Cup (desde 2008) / patrocínio: Etisalat Super Cup e Arabian Gulf Super Cup (2008-2021)".
   - Fonte da linha: trocar por https://en.wikipedia.org/wiki/UAE_Super_Cup
   Fonte: https://en.wikipedia.org/wiki/UAE_Super_Cup

##### Emirados: as copas

3. MANTER e CORRIGE | uae-qat.csv | UAE Federation Cup | Frente (uma linha ou três). Fica uma linha só.
   - A Wikipédia en põe a Federation Cup, a Vice President's Cup e a UAE FA Cup numa página só. A navbox a lista como "Federation Cup (refound)".
   - A RSSSF põe a Vice President's Cup dentro da seção "FA Cup".
   - Nenhuma fonte as trata como competições diferentes.
   - A edição de 2025/26 foi da federação, só com clubes da First, da Second e da Third Division (Sharjah24).
   - Na observação, trocar "/ volta em 2025/26 como UAE FA Cup em formato novo" por "/ volta em 2025/26 como UAE FA Cup, organizada pela federação só com os clubes da First, da Second e da Third Division (sem a Pro League) / a Wikipédia en e a RSSSF tratam os três nomes como a mesma copa".
   Fonte: https://sharjah24.ae/en/Articles/2026/04/25/a17

4. CORRIGE | uae-qat.csv | UAE League Cup | Frente (nomes de patrocínio). O nome não muda.
   - A Wikipédia en dá "Etisalat Cup in 2008–2013" e Arabian Gulf Cup em 2013-2021.
   - A QNA (2026) chama a copa de ADIB Cup, no anúncio da Qatar-UAE Super Cup.
   - Não achei fonte para "ADNOC Cup", que sai.
   - Na observação, trocar "/ patrocínio: Etisalat Emirates Cup (até 2013), Arabian Gulf Cup (2013-2021), ADIB Cup e ADNOC Cup depois (a confirmar)" por "/ patrocínio: Etisalat Cup ou Etisalat Emirates Cup (2008-2013), Arabian Gulf Cup (2013-2021), ADIB Cup depois (nome usado pela QNA em 2026, ano de início a confirmar)".
   Fonte: https://en.wikipedia.org/wiki/UAE_League_Cup

##### Emirados: o que fica fora

5. CORRIGE | uae-qat.csv | UAE Pro League | Frente (torneios de antes de 1973). Eles continuam sem linha.
   - As fontes citam torneios de Abu Dhabi (1966) e de Sharjah (1969 a cerca de 1972), mas sem nome oficial, sem anos certos e sem organizador.
   - A RSSSF não tem nada antes de 1973, e o uae-1 também os deixa fora.
   - O nome não muda (slug uae-1).
   - Na observação, trocar "/ os torneios dos emirados de antes de 1973 ficam fora (ver dúvidas)" por "/ os torneios dos emirados de antes de 1973 (Abu Dhabi em 1966, Sharjah de 1969 a cerca de 1972) ficam fora: as fontes não dão nome oficial, anos nem organizador, e o uae-1 não os conta".
   Fonte: https://www.rsssf.org/tablesu/uaechamp.html

6. MANTER | uae-qat.csv | Joint League (não listada) | Frente. Fica sem linha.
   - A navbox da Wikipédia en a lista como "(defunct)", sem link e sem página.
   - A busca em árabe ("الدوري المشترك") não achou nada.
   - Se uma fonte mostrar que é a Qatar-UAE Super Cup, ela já está na afc.csv.
   Fonte: https://en.wikipedia.org/wiki/Template:Football_in_the_United_Arab_Emirates

7. CORRIGE | uae-qat.csv | UAE Third Division League | Frente (Dubai Amateur Football League). A Dubai Amateur Football League fica fora.
   - Nenhuma fonte mostra acesso dela à pirâmide da federação.
   - Pela seção 3.6, a amadora sem acesso sai.
   - No fim da observação, acrescentar: "/ a Dubai Amateur Football League (Divisions 1 a 4, na RSSSF) é amadora e nenhuma fonte mostra acesso à pirâmide da federação: fica fora".
   Fonte: https://www.rsssf.org/tablesu/uaechamp.html

8. ABERTA | uae-qat.csv | UAE Reserve League antes de 2012 (não listada) | Frente. As fontes não resolvem.
   - Desde 2012/13 a liga de reservas é sub-21 (Wikipédia en): é base e fica fora.
   - Antes disso, só há uma tabela de 2010/11 no futbol24. A Wikipédia en não a cita, nem a RSSSF de 2010/11.
   - Falta saber os anos e se havia limite de idade.
   - Se uma fonte mostrar uma liga nacional de reservas sem limite, entra com tipo reservas e os anos da fonte.
   - Se havia limite, ou se nada aparecer, fica fora. Recomendo deixar fora até haver fonte.
   Fonte: https://en.wikipedia.org/wiki/UAE_Youth_League

##### Catar: a pirâmide

9. MANTER e CORRIGE | uae-qat.csv | Qatar Stars League | Frente (copas de antes da federação). Elas continuam sem linha.
   - Pela RSSSF, o Izzadeen Tournament (1951) foi "organised by the Qatar Oil Company in the city of Dukhan". Em 1957, "the Qatar Oil Company replaced the Izzadeen Cup by the Pukett Cup".
   - Eram torneios de empresa, sem federação, e pela seção 3.6 ficam fora. A Japan Soccer League é outro caso, porque era a liga da JFA.
   - O nome não muda (slug qat-1).
   - Na observação, trocar "/ patrocínio: QNB Stars League, Ooredoo Stars League, Expo Stars League, Doha Bank Stars League (a confirmar as épocas)" por "/ patrocínio: Doha Bank Stars League hoje (Wikipédia en) / antes QNB Stars League, Ooredoo Stars League e Expo Stars League (épocas a confirmar)".
   - No fim da observação, acrescentar: "/ antes da federação (1960), as disputas eram de empresa: o Izzadeen Tournament (1951, da Qatar Oil Company, em Dukhan), que virou Pukett Cup em 1957, e a Hazel Dayne Cup ficam fora, por não serem de federação".
   Fonte: https://www.rsssf.org/tablesq/qatcuphist.html

10. CORRIGE | uae-qat.csv | Qatari Second Division | Frente (início e nome oficial). O início fica em 1979, e o nome passa a ser o de hoje.
    - A QSL "scrapped the former Qatar Second Division and Olympic League" e criou a QSL 2 para 2026/27 (Inside World Football, 22/07/2026).
    - É o mesmo 2º nível, com os mesmos clubes, e a Wikipédia en mantém uma página só. Fica uma linha, com o nome de hoje (seções 4 e 5.2).
    - A Wikipédia en diz que "the league's first season was played in 1979". Não achei fonte para os anos 1960.
    - Ela também diz que a liga "resumed operations in the 1996–97 season".
    - nome: `Qatari Second Division` → `Qatar Stars League 2`. A linha não tem slug e não é pai de nada.
    - Observação nova inteira: "دوري الدرجة الثانية القطري / Qatari Second Division até 2025/26 / Qatar Stars League 2 (QSL 2), da QSL, desde 2026/27: a liga extinguiu a Second Division e a Olympic League e criou a QSL 2 no mesmo 2º nível, com os clubes da 2ª divisão, times B e a seleção sub-23 do Catar / patrocínio: Qatargas League (desde 2013) / a ficha da Wikipédia en dá 1979 como a 1ª temporada, e uma nota antiga fala de 2ª divisão sem acesso desde os anos 1960 (sem fonte) / acesso e rebaixamento desde 1981 / parada de 1990 a 1995 (clubes dissolvidos pela federação), volta em 1996/97 / teve times reservas dos clubes do topo (2013/14) / a Qatar Amateur League (2013, reconhecida pela federação) não dá acesso e fica fora".
    - A fonte da linha não muda.
    Fonte: https://www.insideworldfootball.com/2026/07/22/qatar-star-league-revamps-its-second-tier-structure-to-focus-on-developing-players/

11. MANTER e CORRIGE | uae-qat.csv | Qatar Stars League 3 | Frente e conferência (limite de idade, times B, seleção sub-20). Fica.
    - A página da federação diz que a liga "تمثل دوري الدرجة الثالثة" (é a 3ª divisão). Ela não dá limite de idade.
    - O Qatar Tribune (29/07/2026) diz: "QSL 3 as the country's new third division league". Também não dá limite.
    - O endereço "olympic-league" vem da antiga Olympic League sub-21, extinta em 2026 (decisão 10).
    - Se o regulamento mostrar limite de sub-23 ou menos, ela sai como base, e a nota de último nível vai para a Qatar Stars League 2.
    - Na observação, trocar "/ a confirmar se tem limite de idade (o site da federação a chama de olympic league)" por "/ a seleção sub-20 do Catar joga a liga como um dos 12 times (a sub-23 joga a QSL 2) / nem a federação nem a imprensa dão limite de idade: o endereço olympic-league do site é herança da antiga Olympic League (sub-21), extinta em 2026 / se o regulamento mostrar limite de sub-23 ou menos, sai como base".
    Fonte: https://www.qatar-tribune.com/article/246402/sports/qfa-executive-committee-approves-key-decisions-ahead-of-new-season

##### Catar: as copas

12. CORRIGE | uae-qat.csv | Qatari Second Division Cup | Frente e conferência (fim). O fim passa a ser 2023.
    - A Wikipédia en lista as edições até 2023/24. Não há edição depois disso nem notícia da copa na QSL 2. Por isso, "atual" não tem fonte.
    - fim: `?` → `2023`. A situacao fica `intermitente`.
    - Observação nova inteira: "كأس الدرجة الثانية القطري / copa só dos clubes da 2ª divisão (hoje Qatar Stars League 2) / edições conhecidas: 1997/98, 1998/99, 2004/05, 2017/18, 2019/20 e 2023/24 (esta sem resultado na Wikipédia en) / sem edição conhecida depois de 2023/24 / a 2ª divisão virou QSL 2 em 2026/27, e não há notícia da copa na liga nova".
    Fonte: https://en.wikipedia.org/wiki/Qatari_Second_Division_Cup

13. MANTER e CORRIGE | uae-qat.csv | Sheikh Jassim Cup | Frente (edições depois de 2019). Fica com fim em 2019 e intermitente.
    - A RSSSF, atualizada em 10/07/2026, termina em 2019.
    - A Wikipédia en também termina em 2019. O link para 2025 aponta para uma página que não existe.
    - Nenhuma fonte diz que a copa acabou.
    - Na observação, trocar "/ sem edição conhecida depois de 2019, a Wikipédia ainda a lista entre as copas (a confirmar)" por "/ sem edição depois de 2019 na RSSSF (atualizada em 10/07/2026) nem na Wikipédia en, que só tem um link vazio para 2025 / sem notícia de extinção".
    Fonte: https://www.rsssf.org/tablesq/qatcuphist.html

14. CORRIGE | uae-qat.csv | Qatar Combined Tournament | Frente (nome em inglês). O nome passa a ser o da fonte.
    - O único nome em inglês nas fontes é o título da seção da RSSSF. Não achei o nome em árabe.
    - nome: `Qatar Combined Tournament` → `Combined Tournament First and Second Level`. A linha não tem slug e não é pai de nada.
    - Observação nova inteira: "torneio da federação entre os clubes da 1ª e da 2ª divisão / 2002/03 e 2003/04 / o nome é o da RSSSF, o único achado em inglês (o original em árabe não aparece nas fontes)".
    Fonte: https://www.rsssf.org/tablesq/qatcuphist.html

# Frente: Irã (irn.csv)

#### AFC, bloco 1: decisões das dúvidas da frente Irã (irn.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc1-rev\irn\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A Local League, a Takht Jamshid Cup e a Qods League continuam PARTES da Persian Gulf Pro League.

Duas dúvidas da conferência são as mesmas de dúvidas da frente. Cada uma aparece uma vez só:
- as ligas provinciais (decisão 1);
- a Iran Championship Cup (decisão 4).

Conferi os outros brutos do bloco (afc, ksa, jpn, kor, uae-qat, tha-mas), o conmebol-mundo.csv e o ofc.csv. Nenhuma linha IRN se repete neles. Nenhum deles tem competição de clubes do Irã com um vizinho.

Nenhuma decisão muda o nome de uma linha. A Persian Gulf Pro League (slug irn-1 e pai das 3 partes) fica como está.

##### A pirâmide

1. MANTER e CORRIGE | irn.csv | Provincial leagues | Frente e conferência (6º nível, abaixo do corte?). Fica, com divisao 6.
   - Foram o 5º nível de 2001-02 a 2023-24 (tabela "League system changes" da en.wikipedia). Pela regra do bloco 1 da Europa, uma liga ativa no 6º nível fica quando esteve até o 5º em outra época. Precedentes: a IV liiga da Estônia e a SFL da Lituânia.
   - Também entram pelo item 3 da seção 3: de 1957 a 1969, os campeões provinciais iam à Iran Championship Cup, que era campeonato nacional (decisão 4).
   - Uma linha para as 30 províncias está certo. Segue a regra dos níveis históricos (uma linha por nível) e o modelo das ligas de província da Turquia (Süper Amatör Lig e 1. Amatör Küme).
   - Na observação, trocar "entram por nível histórico, uma linha para as 30 províncias além de Teerã (linha própria)" por "entram pela regra dos níveis históricos (5º nível de 2001-02 a 2023-24, dentro do corte) e porque os campeões provinciais iam à Iran Championship Cup de 1957-1969 (linha própria) / uma linha para as 30 províncias além de Teerã (linha própria)".
   - Na observação, trocar "início e níveis anteriores a 2001 a confirmar" por "já existiam em 1957 (fa.wikipedia da Iran Championship Cup) / ano de criação de cada uma e níveis anteriores a 2001 a confirmar / as segundas divisões provinciais (6º nível de 2001 a 2024, 7º hoje) e as copas provinciais ficam de fora".
   - O inicio fica vazio, porque nenhuma fonte dá o ano.
   Fonte: https://en.wikipedia.org/wiki/Iranian_football_league_system

2. MANTER | irn.csv | Provincial leagues e Tehran Province League | Frente (divisao 6 ou 5 hoje?). Fica divisao 6 nas duas.
   - A tabela atual da en.wikipedia já põe a League 4 no 5º nível (grupos 1 a 6) e as ligas provinciais no 6º. A tabela histórica marca a troca em 2024.
   - A página da RSSSF sobre Teerã vai só até 2022-23, antes da League 4. Por isso ainda diz 5º nível.
   Fonte: https://en.wikipedia.org/wiki/Iranian_football_league_system

3. CORRIGE | irn.csv | Azadegan League | Conferência (as temporadas de 1991-2001 contam no irn-1). Fica sem parte_de, como a Liga Leumit de Israel (decisão 1 do bloco 3 da Europa). É a mesma liga de 1991 até hoje. Marcá-la inteira como parte tiraria uma 2ª divisão ativa da lista.
   - Na observação, trocar "nível 1 de 1991-92 a 2000-01 (parte do campeonato iraniano contado pelo pacote irn-1, ver Persian Gulf Pro League)" por "nível 1 de 1991-92 a 2000-01: essas temporadas já estão no pacote irn-1 (Campeonato Iraniano, slug da Persian Gulf Pro League) / sem parte_de porque a liga segue ativa no 2º nível".
   Fonte: https://en.wikipedia.org/wiki/Azadegan_League

4. CORRIGE | irn.csv | Iran Championship Cup | Frente e conferência (liga ou copa, de que nível, o irn-1 conta?). Fica como liga, divisao 1, 1957-1969, numa linha separada e sem parte_de.
   - A fa.wikipedia diz que foi "a primeira série nacional de liga do futebol do Irã", oficial e sob a supervisão da federação. Os campeões das províncias (ou os vencedores de copa) iam a uma fase final numa cidade-sede, com grupo ou final. O vencedor era tido como campeão do Irã. Por isso não é copa.
   - Não há unificação oficial. A RSSSF diz que a primeira liga nacional de clubes de verdade começou em 1970, e o pacote irn-1 começa em 1970-71. Pelo critério de partes, fica separada.
   - O fim fica 1969. A lista da en.wikipedia e a da fa.wikipedia (ano 1348) têm a edição de 1969, embora o quadro de resumo da en.wikipedia diga 1968.
   - Observação nova: "Jam-e Ghahremani-ye Football-e Iran / campeonato nacional de clubes oficial, sob a supervisão da federação iraniana / os campeões (ou os vencedores de copa) das províncias e de Teerã iam a uma fase final numa cidade-sede (Isfahan em 1957, grupo de quatro em Tabriz em 1959, seis clubes em Sari em 1960), com grupo ou final / 11 edições de 1957 a 1969, não disputado em 1958 (terremoto) e 1966 / a fa.wikipedia trata o vencedor como campeão do Irã e a en.wikipedia o põe no nível 1 / a RSSSF diz que a primeira liga nacional de clubes de verdade começou em 1970 e dá a Tehran Province League como o principal campeonato de antes / sem unificação oficial: não contado pelo pacote irn-1".
   - Fonte: trocar por https://fa.wikipedia.org/wiki/%D8%AC%D8%A7%D9%85_%D9%82%D9%87%D8%B1%D9%85%D8%A7%D9%86%DB%8C_%D9%81%D9%88%D8%AA%D8%A8%D8%A7%D9%84_%D8%A7%DB%8C%D8%B1%D8%A7%D9%86
   Fonte: https://fa.wikipedia.org/wiki/%D8%AC%D8%A7%D9%85_%D9%82%D9%87%D8%B1%D9%85%D8%A7%D9%86%DB%8C_%D9%81%D9%88%D8%AA%D8%A8%D8%A7%D9%84_%D8%A7%DB%8C%D8%B1%D8%A7%D9%86

5. CORRIGE | irn.csv | League 3 | Frente (a 3rd Division de 1991-2001 é a mesma liga?). É a mesma liga e fica numa linha só.
   - A fa.wikipedia diz que "até 1380 esta liga era a 3ª liga do Irã" e que, depois da reforma, "virou a 4ª". A en.wikipedia põe a 3rd Division no 3º nível de 1991 a 2001. É o mesmo caso da League 2, que já está numa linha só desde 1972.
   - Inicio: 2001 passa a 1991.
   - Na observação, trocar "formato atual desde 2001-02 (1380-81), nível 4 desde então / a Wikipédia en mostra uma 3rd Division no nível 3 de 1991 a 2001 (a confirmar)" por "3rd Division no nível 3 de 1991-92 a 2000-01 (en.wikipedia) e nível 4 desde 2001-02 (1380-81), com o formato atual / a fa.wikipedia diz que até 1380 esta era a 3ª liga do Irã e virou a 4ª na reforma: mesma liga, uma linha só / ano da 1ª edição a confirmar".
   - Fonte: trocar por https://fa.wikipedia.org/wiki/%D9%84%DB%8C%DA%AF_%D8%AF%D8%B3%D8%AA%D9%87_%D8%B3%D9%88%D9%85_%D9%81%D9%88%D8%AA%D8%A8%D8%A7%D9%84_%D8%A7%DB%8C%D8%B1%D8%A7%D9%86
   Fonte: https://fa.wikipedia.org/wiki/%D9%84%DB%8C%DA%AF_%D8%AF%D8%B3%D8%AA%D9%87_%D8%B3%D9%88%D9%85_%D9%81%D9%88%D8%AA%D8%A8%D8%A7%D9%84_%D8%A7%DB%8C%D8%B1%D8%A7%D9%86

##### Teerã

6. CORRIGE | irn.csv | Tehran Hazfi Cup | Frente (faltam os anos e o organizador). Achei a lista da RSSSF.
   - A RSSSF lista as edições de 1945-46 a 1986-87. Não houve as de 1953-54 e 1963-64, a de 1954-55 não terminou e várias não têm resultado conhecido. A página da RSSSF de 1988 ainda cita a copa.
   - Inicio: vazio passa a 1945. O fim "?" e a situacao "intermitente" ficam, porque não se sabe se a copa acabou.
   - Na observação, trocar "copa dos clubes de Teerã, disputada desde a Segunda Guerra (RSSSF), antes da copa nacional" por "copa dos clubes de Teerã, antes da copa nacional / a RSSSF lista as edições de 1945-46 a 1986-87, sem edição em 1953-54 e 1963-64, a de 1954-55 sem fim e várias sem resultado conhecido".
   - Na observação, trocar "a FIFA lista a Shahid Espandi Cup de 1979 como Tehran Knockout Cup / anos e organizador a confirmar" por "a FIFA lista a Shahid Espandi Cup de 1979 como Tehran Knockout Cup, mas ela foi torneio de promotor e não entra (ver Hazfi Cup) / organizador e edições depois de 1988 a confirmar".
   - Fonte: trocar por https://www.rsssf.org/tablesi/irantehrancuphist.html
   Fonte: https://www.rsssf.org/tablesi/irantehrancuphist.html

7. ABERTA | irn.csv | divisões de acesso da Tehran Province League (sem linha) | Frente.
   - O que falta: o nome e o período de uma 2ª divisão de Teerã nas épocas em que a liga de Teerã era o topo de fato (até 1972-73 e de 1979-80 a 1991-92). A RSSSF de Teerã não cita divisão de baixo, acesso nem rebaixamento. A en.wikipedia não dá os níveis de antes de 1970.
   - Hipótese A (uma fonte dá o nome e os anos, como o site do comitê de Teerã ou a fa.wikipedia): entra uma linha só, `IRN;estadual;23;<nome>;7;liga;<início>;atual;ativo;2ª divisão da liga de Teerã / 2º nível de fato quando a Tehran Province League era o topo (até 1972-73 e 1979-80 a 1991-92) / 7º nível hoje, abaixo da Tehran Province League;<fonte>`.
   - Hipótese B (sem fonte; é a que recomendo agora): nada entra. Na observação da Tehran Province League, acrescentar no fim " / as divisões de baixo da liga de Teerã não estão listadas (sem fonte para nome e anos)".
   Fonte: https://www.rsssf.org/tablesi/irantehranchamp.html

##### Copas

8. CORRIGE | irn.csv | Hazfi Cup | Frente (a Shahid Espandi Cup de 1979 é edição de uma copa?). Não é edição da copa nacional e fica sem linha.
   - A fa.wikipedia diz que o grupo Mobarez e o clube Tehran Javan a montaram, com inscrição aberta pelo jornal Ayandegan, e não cita a federação. Os clubes eram de Teerã. É torneio de promotor (item 6 da seção 3).
   - A RSSSF dá a copa nacional como não disputada de 1978 a 1985.
   - Na observação, trocar "a Wikipédia en põe a Shahid Espandi Cup de 1979 na lista de temporadas (torneio de Teerã, ver Tehran Hazfi Cup)" por "a Wikipédia en põe a Shahid Espandi Cup de 1979 na lista de temporadas, mas ela foi torneio de promotor só de Teerã (grupo Mobarez e clube Tehran Javan, inscrição aberta), sem a federação, e fica fora".
   Fonte: https://fa.wikipedia.org/wiki/%D8%AC%D8%A7%D9%85_%D8%B4%D9%87%DB%8C%D8%AF_%D8%A7%D8%B3%D9%BE%D9%86%D8%AF%DB%8C

9. MANTER (não entra) | irn.csv | Jaam Velayat (sem linha) | Frente (copa nacional, ou base ou convite?). Não entra.
   - A RSSSF a chama de "Iran AFC Cup (Jaam Velayat)". Era da Associação Iraniana de Clubes de Futebol, não da federação, e jogavam os "youth (U-23) teams of professional clubs".
   - Times sub-23 são base (seção 1), e o organizador não é a federação. Só houve as edições de 2000 e 2002.
   Fonte: https://www.rsssf.org/tablesi/irancuphist.html

10. MANTER | irn.csv | competições internacionais do Irã com vizinhos (sem linha) | Frente. Nada a acrescentar. A RCD Cup era de seleções. Os brutos afc.csv, conmebol-mundo.csv e ofc.csv não têm outra competição de clubes com o Irã.
    Fonte: https://en.wikipedia.org/wiki/Iranian_football_league_system

Total: 10 decisões, 1 ABERTA (as divisões de acesso de Teerã). Todas as linhas do irn.csv ficam. Mudam 6 linhas: Provincial leagues, Azadegan League, Iran Championship Cup, League 3, Tehran Hazfi Cup e Hazfi Cup. Não há NOVA, SAI nem parte nova.

# Frente: Tailândia e Malásia (tha-mas.csv)

#### AFC, bloco 1: decisões das dúvidas da frente Tailândia e Malásia (tha-mas.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc1-rev\thamas\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". Os nomes "Khǒr Royal Cup (B)" e "Khor Royal Cup (C)" ficam como estão.

Cinco dúvidas da conferência são as mesmas da frente e aparecem uma vez só:
- o tipo do Kor Royal Cup (decisão 1);
- o Kor Royal Cup (super cup) como parte ou linha à parte (decisão 4);
- a Thailand Provincial League fora da FAT (decisão 7);
- a Thailand Amateur League fora da pirâmide (decisão 8);
- a Liga Perdana 2 e a Malaysia Premier League (decisão 22).

Conferi os outros brutos do bloco (afc, ksa, jpn, kor, uae-qat, irn), o conmebol-mundo.csv e o ofc.csv. Nenhuma linha THA ou MAS se repete neles. As linhas internacionais da região (Mekong Club Championship, FAM-FAS League Champions Cup e FAM-FAS Cup Champions Cup) estão no afc.csv e não colidem com nada daqui.

Nenhuma decisão muda o nome de uma linha com slug (Thai League 1 = tha-1; Malaysia Super League = mas-1). Nenhuma muda o nome de um pai de parte ou de turno. A decisão 1 dá à Tailândia uma 2ª linha de liga nacional de divisão 1 (extinta). Quando duas linhas pedem o mesmo slug, o juntar o dá à ativa. Então a Thai League 1 fica com o tha-1.

##### Tailândia: a série das taças reais (ก ข ค ง)

1. CORRIGE | tha-mas.csv | Kor Royal Cup | Frente e conferência (copa ou liga). Vira liga de divisão 1.
   - A Wikipédia en diz que o Kor Royal Cup foi "the top level of club football competition" de 1916 a 1995.
   - A do Khǒr diz: "Khǒr Royal Cup was the second-highest level of the Thai football league system from 1916 to 1995". Os clubes trocavam de série: os finalistas do Khǒr subiam, e os semifinalistas do Khor subiam ao Khǒr.
   - Ou seja, as quatro taças eram uma pirâmide com acesso e descenso. O formato era de grupos e mata-mata, com final (a RSSSF dá a final de cada ano). Isso não muda o tipo: o que conta é a série fixa, por acesso.
   - As séries B, C e Ngor já estão como liga de divisão 2, 3 e 4. Com o Kor como copa, a pirâmide fica sem topo.
   - A decisão tha-1 de 16/12/2026 é de escopo da coleta: o pacote conta só a liga, de 1996/97 em diante, e o Kor fica para a fase 2. Ela não muda. O inventário só descreve o nível.
   - Não vira PARTE da Thai League 1: é antecessora sem unificação oficial (a FAT conta a liga desde 1996).
   - tipo: `copa` → `liga`.
   - divisao: vazio → `1`.
   - Na observação, trocar "/ o pacote tha-1 não conta (é copa, a FAT conta a liga desde 1996) /" por "/ topo da série de taças reais ก ข ค ง, com acesso e descenso entre elas (a Wikipédia en do Khǒr Royal Cup a chama de 'Thai football league system'): por isso liga de divisão 1, embora o formato fosse de grupos e mata-mata, com final / antecessora da Thai League 1 sem unificação oficial (linha própria) / o pacote tha-1 não conta (decisão de 16/12/2026: a coleta a trata como copa, para a fase 2, e a FAT conta a liga desde 1996) /".
   Fonte: https://en.wikipedia.org/wiki/Khǒr_Royal_Cup

2. CORRIGE | tha-mas.csv | Khor Royal Cup (C) | Frente (níveis depois de 1996 e o 1º ano).
   - A Wikipédia en dá "Founded 1963", junto com o Ngor. Os níveis são: 3º até 1995, 4º de 1996 a 2005 (quando a Thai Division 1 League tomou o lugar do Khǒr) e 5º de 2006 a 2015.
   - A Wikipédia th diz que as taças ค e ง foram pedidas ao rei em 2505 (1962). O pedido é de 1962; a 1ª edição, de 1963.
   - inicio: `1962` → `1963`.
   - Na observação, trocar "3º nível 1962-1995, abaixo do Khǒr Royal Cup, depois mais baixo" por "3º nível 1963-1995, abaixo do Khǒr Royal Cup, 4º nível 1996-2005 e 5º nível 2006-2015 / as taças ค e ง foram pedidas ao rei em 2505 (1962), pela Wikipédia th".
   - Na observação, tirar "/ níveis depois de 1996 a confirmar na Wikipédia tailandesa".
   - Fonte da linha: trocar por https://en.wikipedia.org/wiki/Khor_Royal_Cup
   Fonte: https://en.wikipedia.org/wiki/Khor_Royal_Cup

3. CORRIGE | tha-mas.csv | Ngor Royal Cup | Frente (níveis depois de 1996 e o 1º ano). Vem da decisão 2.
   - Ficava logo abaixo do Khor (C): os 8 melhores dele subiam ao Khor, e quem desistia do Khor descia a ele (Wikipédia en do Khor Royal Cup).
   - Pelos níveis do Khor, o Ngor foi o 4º nível de 1963 a 1995, o 5º de 1996 a 2005 e o 6º de 2006 a 2015. Do 6º nível para baixo fica de fora. Por isso a linha fica só até 2005, como nos cortes de período do Canadá (Challenge Trophy até 1962).
   - inicio: `1962` → `1963`.
   - fim: `2015` → `2005`.
   - Na observação, trocar "4º nível 1962-1995, abaixo do Khor Royal Cup, depois mais baixo (fora do corte)" por "4º nível 1963-1995 e 5º nível 1996-2005, abaixo do Khor Royal Cup / a linha cobre só até 2005: de 2006 a 2015 foi o 6º nível, fora do corte".
   - Na observação, tirar "/ níveis depois de 1996 a confirmar na Wikipédia tailandesa".
   Fonte: https://en.wikipedia.org/wiki/Khor_Royal_Cup

##### Tailândia: as supercopas

4. MANTER | tha-mas.csv | Kor Royal Cup (super cup) | Frente e conferência (parte do Kor Royal Cup ou do Thailand Champions Cup). Fica linha própria, sem parte.
   - É o mesmo troféu, mas outra competição. De 1996 a 2016 era um jogo só, entre o campeão e o vice da liga (ou o campeão da copa). O vencedor não era campeão do país, como no Kor de 1916-1995. Por isso não pode ser parte de uma liga de divisão 1 (decisão 1).
   - Também não se junta ao Thailand Champions Cup. A Wikipédia en o chama de continuação, mas a lista de vencedores dele começa em 2017, e as edições de antes ficam no artigo do Kor. Sem unificação oficial, ficam separadas, citando uma à outra (as duas observações já fazem isso).
   Fonte: https://en.wikipedia.org/wiki/Thailand_Champions_Cup

5. CORRIGE | tha-mas.csv | Thailand Champions Cup | Vem da decisão 4 (o "a confirmar" da observação).
   - A Wikipédia en dá vencedores de 2017 a 2023 e marca 2024 como "Not held". O quadro de navegação põe a "Thai League Charity Match era, 2025–present" como nova era, fora da lista de vencedores.
   - Na observação, trocar "/ desde 2025 chamada de Thai League Charity Match (a confirmar na Wikipédia)" por "/ desde 2025 chamada de Thai League Charity Match (a Wikipédia en a põe como nova era da mesma supercopa, fora da lista de vencedores de 2017-2023)".
   Fonte: https://en.wikipedia.org/wiki/Thailand_Champions_Cup

6. MANTER | tha-mas.csv | Thai Super Cup | Frente (convite ou não). Fica.
   - Organizada pela FAT, com "the top four teams of the 2009 Thai Premier League". A vaga era pela posição na liga, sem clubes escolhidos por promotor.
   Fonte: https://en.wikipedia.org/wiki/Thai_Super_Cup

##### Tailândia: a pirâmide de hoje

7. CORRIGE | tha-mas.csv | Thailand Provincial League | Frente e conferência (fora da FAT de 1999 a 2006). A linha fica só com 2007-2008.
   - A Wikipédia en diz que ela era "organized by Sports Authority of Thailand (SAT) and Ministry of Tourism and Sports" e que "1999–2004, Provincial League was competed parallel with Thai Premier League". A FAT só a juntou de vez à pirâmide dela em 2009.
   - De 1999 a 2006 era uma liga paralela, de um órgão do governo, fora da federação. Liga rival sem reconhecimento sai (como a TTPSL de Trinidad).
   - Em 2007, a Pro League 1 entrou na Thai Premier League e na Division 1. A Provincial League passou a mandar os 2 primeiros à Division 2 (3º nível). Por isso foi o 4º nível da pirâmide da FAT em 2007-2008.
   - inicio: `1999` → `2007`.
   - Na observação, trocar "/ 1999-2006 paralela à Thai Premier League, fora da pirâmide da FAT /" por "/ a linha cobre só 2007-2008, quando alimentava a pirâmide da FAT: de 1999 a 2006 era liga paralela da SAT, fora da federação (fora do inventário, como as ligas rivais sem reconhecimento) /".
   Fonte: https://en.wikipedia.org/wiki/Thailand_Provincial_League

8. CORRIGE | tha-mas.csv | Thailand Amateur League | Frente e conferência (fora da pirâmide desde 2023). A linha fica só com o período na pirâmide.
   - A Wikipédia en dá o nível de cada época: 4º em 2016 (Football Division 3), 5º em 2017-2019 e 4º em 2022. Desde 2023 é "non-league competition": "the Thailand Amateur League has been relegated to a non-league competition".
   - A frente achou ainda uma vaga em 2023, na zona Southern, que a Semi-pro League não teve naquele ano. Depois disso, nenhuma fonte dá acesso.
   - Amadora sem acesso sai (seção 3, item 6). Como no Canadá (Challenge Trophy até 1962), a linha fica só com os anos em que alimentou a pirâmide.
   - divisao: `5` → `4` (numa extinta, o nível mais alto que teve, em 2016 e 2022).
   - fim: `atual` → `2023`.
   - situacao: `ativo` → `extinto`.
   - Na observação, trocar "/ a pirâmide termina aqui (abaixo, ligas de província soltas)" por "/ a linha cobre só 2016-2023: desde 2024 é não-liga, amadora e sem acesso, e fica fora (seção 3, item 6) / abaixo dela, ligas de província soltas".
   Fonte: https://en.wikipedia.org/wiki/Thailand_Amateur_League

9. CORRIGE | tha-mas.csv | Thailand Semi-pro League | Vem da decisão 8: ela passa a ser o último nível no inventário.
   - Na observação, trocar "/ sem rebaixamento" por "/ sem rebaixamento / último nível da pirâmide da FAT desde 2024 (abaixo, a Thailand Amateur League, não-liga e fora do inventário desde então)".
   Fonte: https://en.wikipedia.org/wiki/Thailand_Amateur_League

10. MANTER (fora) | tha-mas.csv | Queen's Cup, King's Cup e Toyota Premier Cup (não listados) | Frente. Ficam fora.
    - O Queen's Cup tinha convidados, clubes estrangeiros e seleções, e a RSSSF o lista como torneio de convite. O King's Cup é de seleções. O Toyota Premier Cup era jogo de convite de patrocinador.
    - Torneio de convite sai mesmo com organizador oficial (seção 3, item 6). Nada a anotar nas linhas.
    Fonte: https://rsssf.org/tablest/thai-queen.html

##### Malásia: a liga e a copa

11. MANTER | tha-mas.csv | Malaysia Super League | Frente (uma linha só para as eras). Fica uma linha, de 1982 em diante.
    - O pacote mas-1 e a RSSSF contam como um só campeonato a Liga Malaysia, a Liga Semi-Pro Divisyen 1, a Liga Perdana, a Liga Perdana 1 e a Super League. É a exceção aceita do critério de partes: o pacote já conta tudo junto. Os outros nomes estão na observação.
    Fonte: https://www.rsssf.org/tablesm/malaychamp.html

12. MANTER e CORRIGE | tha-mas.csv | Malaysia Cup | Frente (copa ou seleções em 1921-1978). Fica copa.
    - Até 2000, os times de cima do país eram as seleções das associações estaduais. O pacote mas-1 conta esses mesmos times como clubes na liga até 2001. Pôr a copa como seleções e a liga como clubes daria dois tipos aos mesmos times.
    - Na observação, depois de "as seleções estaduais são as mesmas que o pacote mas-1 conta como clubes", acrescentar " (por isso tipo copa e não selecoes: eram os times de clube de fato do país)".
    Fonte: https://en.wikipedia.org/wiki/Malaysia_Cup

##### Malásia: as ligas estaduais e amadoras

13. SAI | tha-mas.csv | Malaysian State Leagues | Frente (uma linha por estado?). Sai a linha regional, e não entra linha por estado.
    - A tabela da Wikipédia en põe as 14 ligas estaduais no 2º, no 3º ou no 4º nível, conforme a época. Mas o texto diz só que os clubes delas "may, if they feel meet the appropriate standard of play and have suitable facilities, can apply to join a league which does form part of the system". Não havia acesso pela posição.
    - O artigo da Malaysia FAM League também não dá vaga por liga estadual. O acesso dela à liga profissional só começa em 1997, e o artigo não diz de onde vinham os clubes.
    - Em 1982-1988 e 1994-1997, o "2º nível" está só na tabela: a liga de cima era de seleções estaduais, e clube não subia a ela.
    - Num país de liga profissional, as amadoras soltas da pirâmide ficam de fora (seção 7, bloco 1 da AFC). Amadora sem acesso sai (seção 3, item 6).
    - As fontes também não dão os anos de cada liga estadual. Não cabe uma linha por estado.
    - A nota vai para a Malaysia A3 Community League (decisão 14).
    Fonte: https://en.wikipedia.org/wiki/Malaysian_football_league_system

14. CORRIGE | tha-mas.csv | Malaysia A3 Community League | Vem das decisões 13 e 15 e responde à dúvida da frente sobre o início (2018 ou 2013).
    - A Wikipédia en diz que a liga "was created in 2018 as a part of the Malaysian Football League's plan to reform the domestic football structure". Diz também que as ligas seguem "a unified guideline for promotion eligibility" para a A2. O acesso por regra comum começa aí, e o inicio 2018 fica.
    - A M5 League de 2013-2017 eram as ligas estaduais e sociais, sem regra comum de acesso. Fica fora, como as ligas estaduais.
    - Na observação, trocar "/ antes Malaysia M5 League (as ligas estaduais e sociais, desde 2013 pela tabela da Wikipédia) /" por "/ antes Malaysia M5 League (as ligas estaduais e sociais, 4º nível desde 2013 pela tabela da Wikipédia) / a linha começa em 2018, na reforma da MFL que deu regra comum de acesso à A2: as ligas estaduais de antes (1982-2017, com a M5) só davam vaga por pedido do clube e ficam fora /".
    - Na observação, trocar "/ a pirâmide vai até o 9º nível pelas divisões de baixo dessas ligas (o 5º nível não tem mapa claro e não foi listado)" por "/ a pirâmide vai até o 9º nível pelas divisões de baixo dessas ligas, paralelas e sem mapa claro: ficam fora, porque de liga de estado ou de cidade só entra a de cima, que é a própria A3".
    Fonte: https://en.wikipedia.org/wiki/Malaysia_A3_Community_League

15. MANTER (fora) | tha-mas.csv | o 5º nível (não listado) | Frente. Fica fora.
    - A Wikipédia en dá à A3 e às ligas comunitárias os níveis "4–9", como "Parallel leagues, various clubs". O 5º nível são as divisões de baixo de cada liga estadual (por exemplo, a FAP League Division 3).
    - De liga de cidade ou de estado só entra a 1ª divisão, e ela já está dentro da linha da A3. A nota está na decisão 14.
    Fonte: https://en.wikipedia.org/wiki/Malaysia_A3_Community_League

16. MANTER (fora) | tha-mas.csv | Selangor Amateur Football League (não listada) | Frente. Fica fora.
    - A Wikipédia en diz só que "the competition was confined only to clubs in Kuala Lumpur". Não havia campeonato nacional de clubes antes da Malaya Cup (1921), que era de seleções estaduais.
    - Liga de cidade só entra se foi o campeonato de fato do país (seção 3, item 4). Uma liga de clubes de Kuala Lumpur, ao lado das de Singapura, de Penang e de outros estados, não era. Também não há fonte para o período.
    Fonte: https://en.wikipedia.org/wiki/Malaysian_football_league_system

17. MANTER (fora) e CORRIGE | tha-mas.csv | Liga Bolasepak Rakyat (não listada) | Frente. Fica fora, com nota na A2.
    - A Wikipédia en diz: criada em 2015 por iniciativa do presidente da FAM e gerida por uma empresa (LBR-LLP). Era o 4º nível, "open to players under 28 years old", com 5 jogadores sub-21 por time e 108 clubes de distrito em 8 zonas. Acabou depois de 2016-17 e foi sucedida pela M4 League.
    - O limite sub-28 não é base (base é sub-23 para baixo). Mas nenhuma fonte dá acesso dela à FAM League, e amadora sem acesso sai.
    - Na linha Malaysia A2 Amateur League, na observação, depois de "/ criada na reforma de 2018 da MFL", acrescentar " / sucedeu a Liga Bolasepak Rakyat (2015-2017, 4º nível pela Wikipédia en, liga de distritos com limite de 28 anos e sem acesso conhecido, fora do inventário)".
    Fonte: https://en.wikipedia.org/wiki/Liga_Bolasepak_Rakyat

18. MANTER (fora) | tha-mas.csv | Liga Nasional de 1992 (não listada) | Frente. Fica fora.
    - A Wikipédia en diz só: "In 1992, the FAM created another amateur league for local clubs in Malaysia to compete, which was called the Liga Nasional", e que "the league only ran for a couple of seasons before it folded". Não tem nível, anos nem acesso, e amadora sem acesso sai.
    Fonte: https://en.wikipedia.org/wiki/Malaysian_football_league_system

19. MANTER (fora) | tha-mas.csv | Piala Emas Raja-Raja, MFL Cup e Piala Presiden (não listadas) | Frente. Ficam fora.
    - A Piala Emas Raja-Raja é amadora, de seleções estaduais e de órgãos públicos, e é organizada por outra entidade, não pela FAM. A MFL Cup (2023-2025) é sub-23 e a Piala Presiden é sub-21. As duas são base e ficam fora mesmo com organizador oficial.
    Fonte: https://en.wikipedia.org/wiki/Piala_Emas_Raja-Raja

20. MANTER (fora) | tha-mas.csv | Borneo Cup e Sultan of Selangor Cup (não listadas) | Frente. Ficam fora.
    - As duas são de seleções estaduais de países diferentes (Sabah, Sarawak e Brunei; Selangor e Singapura). O Sultan of Selangor Cup é um jogo anual de exibição. Não são campeonato de clubes nem dão vaga, e caem no corte dos amistosos e convites (seção 1).
    - Recado para o bloco 2 (Singapura e Brunei): não listar as duas.
    Fonte: https://en.wikipedia.org/wiki/Malaysian_football_league_system

21. MANTER | tha-mas.csv | Malaysia A2 Amateur League | Só a nota da decisão 17. Nível e período ficam.
    Fonte: https://en.wikipedia.org/wiki/Malaysia_A2_Amateur_League

22. MANTER | tha-mas.csv | Liga Perdana 2 e Malaysia Premier League | Conferência (não é repetida). Ficam separadas.
    - A Wikipédia en trata a Premier League como liga nova, que substituiu a Perdana 2 em 2004, e a lista de campeões dela começa em 2004. O pacote mas-1 não conta a 2ª divisão.
    - Antecessora e sucessora sem unificação oficial ficam em linhas separadas, citando uma à outra. As duas observações já fazem isso.
    Fonte: https://en.wikipedia.org/wiki/Malaysia_Premier_League

Abertas: 0.
