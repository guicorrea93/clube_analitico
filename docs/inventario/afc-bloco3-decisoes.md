# Inventário: decisões das dúvidas da AFC, bloco 3 (29/12/2026)

Revisão das 136 dúvidas do bloco 3 da etapa 5 (AFC), feita por um workflow: em cada frente, um revisor decidiu as
dúvidas com fonte e um aplicador pôs as decisões no bruto da frente. O resumo está em `duvidas.md`, "Revisão das dúvidas
do bloco 3 da AFC".

# Frente: Índia (ind.csv)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc3-rev\ind\decisoes.md

#### AFC, bloco 3: decisões das dúvidas da frente Índia (ind.csv) (29/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção": a National Football League segue PARTE da Indian Super League.

As dúvidas da conferência sobre a Índia são as mesmas das da frente e aparecem uma vez só:
- a Mumbai Premier League no 6º nível (decisão 9);
- a Indian Football League, liga ativa que o pacote conta só em parte (decisão 4).

Conferi os outros brutos do bloco (ban-pak, sul-asia, asia-central, oriente-medio, sudeste, leste), o afc.csv, os dos blocos 1 e 2, o conmebol-mundo.csv, o ofc.csv e o rus-urs.csv. Nenhuma linha IND se repete neles.

Nenhuma decisão muda o nome de uma linha com slug (a Indian Super League, ind-1), nem o de um pai de parte ou de turno. O único pacote do país é o ind-1.

##### O título da ISL e o Shield

1. CORRIGE | ind.csv | Indian Super League | Só a observação. O título segue a regra do pacote ind-1: a decisão do Guilherme de 23/12/2026, anotada na edição 2022/23 do pacote.
   - Trocar o trecho "título: o campeão (troféu da ISL) é o vencedor dos playoffs, e em 2025/26 (sem playoffs) o 1º da tabela, mas de 2022/23 a 2024/25 o vencedor do Shield contou como campeão nacional e foi à AFC (en.wikipedia, o projeto conta o playoff até 2022/23 e o Shield em 2023/24 e 2024/25)" por "título: o vencedor dos playoffs (troféu da ISL) até 2022/23, o do Shield (1º da fase de liga) em 2023/24 e 2024/25 e o 1º da tabela em 2025/26 (sem playoffs), como conta o projeto (ind-1) / a en.wikipedia dá o título ao Shield já em 2022/23, mas a AIFF anunciou que 2022/23 era a última temporada com o campeão pelo playoff / os playoffs voltaram em 2026/27".
   - Trocar o trecho "reconhecida em 2017, 1º nível pelo roteiro da AFC de 2019 junto com a I-League (2019/20 a 2021/22)" por "reconhecida pela AFC em 07/2017, 1º nível junto com a I-League de 2017/18 a 2021/22 (a AFC deu à ISL o status de 1º nível em 2019/20)". Assim esta linha bate com a da Indian Football League e com o pacote.
   Fonte: https://en.wikipedia.org/wiki/Indian_Super_League

2. CORRIGE | ind.csv | ISL League Winners' Shield | Fica como turno, parte da Indian Super League, como a A-League Men Premiership (aus.csv). Mudam o início e a situação.
   - inicio: 2019. A FSDL criou o troféu em 2019/20. Antes, o 1º da fase de liga não levava título. Precedente: a NSL Premiership só conta os anos em que o 1º não era o campeão.
   - situacao: intermitente. Em 2025/26 não houve Shield à parte (turno único, sem playoff), e o playoff voltou em 2026/27. O fim fica "atual".
   - Observação nova inteira: "League Winners' Shield / ISL Shield / o título da fase de liga (temporada regular) da Indian Super League, criado pela FSDL em 2019/20 (antes, o 1º da fase de liga não levava troféu) / dá vaga na AFC / o campeão da ISL é o vencedor do playoff até 2022/23 e o do Shield em 2023/24 e 2024/25, como conta o projeto (a en.wikipedia dá o título ao Shield já em 2022/23) / em 2025/26 não houve Shield à parte: a liga foi em turno único, sem playoff, e o 1º levou o troféu da ISL / o playoff voltou em 2026/27 / parte da Indian Super League (ind-1 do projeto, onde é a fase de liga e o 1º vai na observação)".
   Fonte: https://en.wikipedia.org/wiki/Indian_Super_League

3. MANTER | ind.csv | (playoff da ISL) | O playoff não ganha linha própria. Ele é a fase final da própria liga, como a Grand Final da A-League. Em 2023/24 e 2024/25 ele não deu o título, e isso já vai na observação da Indian Super League (decisão 1).
   Fonte: https://en.wikipedia.org/wiki/2026–27_Indian_Super_League

##### A I-League com o nome novo

4. MANTER | ind.csv | Indian Football League | Fica com o nome novo, divisao 2 e sem parte_de.
   - O nome vem do comitê executivo da AIFF (12/02/2026) e vale desde 2025/26. Star Cement é patrocinador e não entra no nome.
   - O nome não é chave de nada. O slug ind-1 está na Indian Super League, nenhuma parte aponta para esta linha, e o id do juntar já é ind-nac-indian-football-league.
   - Fica sem parte_de, como a Hong Kong First Division League e a Singapore Football League Division One, porque segue ativa em outro nível. O pacote conta só de 2007/08 a 2021/22, e isso já está na observação.
   - A en.wikipedia a chama de sucessora da NFL, sem unificar os títulos. Fica como está.
   Fonte: https://en.wikipedia.org/wiki/I-League

##### Federation Cup e Super Cup

5. CORRIGE | ind.csv | AIFF Super Cup | Fica uma linha só. A AIFF anunciou a Super Cup como "a reformed Federation Cup". A en.wikipedia trata as duas num artigo só e chama a edição de 2025/26 de "the sixth edition of the Super Cup and the 44th season of the national knockout football competition". É a mesma competição com outro nome (seção 4).
   - O nome fica AIFF Super Cup, o de hoje.
   - Na observação, trocar o trecho "a en.wikipedia trata Federation Cup e Super Cup como uma competição só" por "a en.wikipedia trata Federation Cup e Super Cup como uma competição só e conta a de 2025/26 como a 44ª edição da copa nacional / sem patrocinador em 2025/26 / o artigo da en.wikipedia hoje se chama Federation Cup (India), e a concorrência de direitos da AIFF de 02/03/2026 já cita a Federation Cup: se o nome voltar, a linha muda de nome".
   Fontes: https://en.wikipedia.org/wiki/Federation_Cup_(India) e https://en.wikipedia.org/wiki/2025–26_AIFF_Super_Cup

##### Durand Cup, IFA Shield e Rovers Cup

6. MANTER e CORRIGE | ind.csv | Durand Cup | Fica, com a história inteira numa linha só.
   - Desde 2022 a AIFF a coorganiza e obriga todos os clubes da ISL a jogar. A AFC a reconhece como uma das copas da Índia. Os clubes entram por critério (a divisão). Os convidados das Forças Armadas não fazem dela um torneio de promotor. Precedente do bloco 1: um convidado ao lado dos classificados não faz um torneio de convite.
   - Antes de 2022, a en.wikipedia a chama de "exhibition tournament with invitational participations". Ela fica pelo item 6 da seção 3 ("fica o que uma federação organizou ou reconheceu"), como a Copa Rio. Com a IFA Shield e a Rovers Cup, foi um dos títulos principais da Índia antes das competições nacionais da AIFF (1977 e 1996).
   - Na observação, depois de "sem vaga continental (a vaga é da AIFF Super Cup)", acrescentar " / fica pelo reconhecimento da AFC e da AIFF (como a Copa Rio), apesar dos convites de antes de 2022".
   Fonte: https://en.wikipedia.org/wiki/Durand_Cup

7. MANTER e CORRIGE | ind.csv | IFA Shield | Fica. É a copa principal da Indian Football Association, a associação de Bengala Ocidental na AIFF, que também organiza a Calcutta Football League (linha própria). Entra pela seção 3, item 3 (copas da subdivisão), como a Glasgow Cup da Escócia.
   - Os convidados de fora (clubes de outros estados e estrangeiros) não a tiram: ela é a copa da associação, não um torneio extra de promotor. Por isso fica. O DCM Trophy (de uma empresa), o Bordoloi Trophy (de uma associação de cidade) e o Sait Nagjee Trophy ficaram fora.
   - Na observação, trocar o trecho "aberta a clubes de todo o país e a estrangeiros convidados (Peñarol, Bayern de Munique II)" por "aberta a clubes de todo o país e a estrangeiros convidados (Peñarol, Bayern de Munique II, Pyongyang SC) / hoje com clubes da ISL e da Indian Football League escolhidos pela IFA (6 em 2025, a 125ª edição) / fica como a copa da associação estadual, apesar dos convites".
   Fontes: https://en.wikipedia.org/wiki/IFA_Shield e https://en.wikipedia.org/wiki/2025_IFA_Shield

8. MANTER | ind.csv | Rovers Cup | Fica, pelo mesmo motivo da IFA Shield: foi a copa principal da WIFA, a associação de Maharashtra, de 1891 a 2000/01. A RSSSF a põe entre os torneios principais da Índia ("the second oldest of the main tournaments in India") e confirma o fim: "has not been held since 2000-01 due to fixture congestion and a lack of sponsorship". A observação já diz isso.
   Fonte: https://rsssf.org/tablesi/indiaroverscuphist.html

##### Ligas estaduais e de cidade

9. MANTER e CORRIGE | ind.csv | Mumbai Premier League | Fica com divisao 6, pela regra dos níveis históricos, como as Prefectural Leagues do Japão e as ligas provinciais do Irã. Antes da NFL (1996), era a liga principal de Bombaim, num país sem liga nacional. Depois, foi a via de acesso dos clubes da cidade à 2ª divisão nacional. Também cabe na regra 4 (liga de cidade que classificava para um campeonato nacional). Só a 1ª divisão.
   - Na observação, trocar o trecho "entra pelo nível histórico" por "entra pelo nível histórico (foi o 5º nível ou mais alto até a I-League 3, de 2023) e pela regra das ligas de cidade (dava acesso à 2ª divisão nacional), só a 1ª divisão / a en.wikipedia não diz qual dos nomes, Mumbai Premier League ou Harwood Premier League, é o oficial hoje".
   Fonte: https://en.wikipedia.org/wiki/Mumbai_Football_League

10. MANTER | ind.csv | Indian State Leagues | Fica uma linha regional, como as ligas das viloyats do Uzbequistão no bloco 2. São 34 ligas, e uma linha para cada uma passaria do limite.
   - Critério para ganhar linha própria: a liga estadual que foi a principal do país (a Calcutta Football League) ou que deu os clubes da liga nacional antes de 1996 (Goa e Mumbai). Antes de 1996, a Índia não tinha liga nacional: os títulos nacionais eram as copas e o Santosh Trophy. As outras ligas (Délhi, Bangalore, Madras, Hyderabad, Shillong, Kerala) eram só o topo do próprio estado e ficam dentro da regional.
   - O inicio fica "?", porque a en.wikipedia não dá o ano de criação de cada liga. Isso resolve a dúvida dos anos.
   Fonte: https://en.wikipedia.org/wiki/Indian_football_league_system

11. MANTER | ind.csv | (copas de Goa e de Mumbai) | Nenhuma linha nova.
   - A Goa Police Cup é "organized by the Sports Cell of Goa Police" e tem convidados. A AWES Cup é da Army Welfare Education Society. A Bandodkar Gold Trophy é de convite. A GFA Charity Cup não tem fonte para o organizador nem para o critério de vaga. Nenhuma é a copa da GFA para os clubes da liga.
   - A Nadkarni Cup é da liga de Mumbai, que é de cidade, e de liga de cidade só entra a 1ª divisão (regra 4).
   Fontes: https://en.wikipedia.org/wiki/Goa_Police_Cup e https://en.wikipedia.org/wiki/Goa_Football_Association

##### Torneios de fora e a SAFF

12. MANTER | ind.csv | (DCM Trophy, Sait Nagjee Trophy, Bordoloi Trophy, Bandodkar Gold Trophy, Stafford Cup) | Seguem fora, sem linha. São torneios de convite de empresa, de associação de cidade ou de promotor, com estrangeiros convidados (seção 1 e item 6 da seção 3).
   Fontes: https://en.wikipedia.org/wiki/DCM_Trophy e https://en.wikipedia.org/wiki/Bordoloi_Trophy

13. MANTER | afc.csv | (SAFF Club Championship) | Segue fora, sem linha. A en.wikipedia não registra nenhuma edição masculina, e a de 2026 aparece só como "Next", sem data nem resultado. Precedente: a Gulf Club Super Cup saiu no bloco 1 por não ter edição jogada. Ela entra no afc.csv quando for jogada.
   Fonte: https://en.wikipedia.org/wiki/SAFF_Club_Championship

Total: 13 decisões. Nenhuma ABERTA. Nenhuma linha sai, nenhuma entra e nenhuma parte é nova.

# Frente: Bangladesh e Paquistão (ban-pak.csv)

#### AFC, bloco 3: decisões das dúvidas da frente Bangladesh e Paquistão (ban-pak.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc3-rev\banpak\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A Dhaka Premier Division League segue PARTE da liga nacional de Bangladesh. O National Football Championship segue PARTE da Pakistan Premier League. A National A-Division Football Championship segue fora (repetida).

As dúvidas da conferência sobre BAN são as mesmas das da frente e aparecem uma vez só:
- Dhaka First Division League, parte e início (decisões 2 e 3);
- District football leagues (decisão 7);
- National Football League, copa ou liga (decisão 8);
- DMFA Cup (decisão 9);
- nome da liga nacional (decisão 1).
A dúvida dos National Games do Paquistão está na decisão 15.

Conferi os outros brutos do bloco 3 (ind, sul-asia, asia-central, oriente-medio, sudeste, leste), o afc.csv, os brutos dos blocos 1 e 2, o conmebol-mundo.csv, o ofc.csv e o rus-urs.csv. Nenhum cita Bangladesh, Paquistão, Dhaka ou Dacca. Não há repetida fora do ban-pak.csv.

Achado novo da pesquisa: as ligas de Dhaka da 2ª e da 3ª divisão viraram ligas de idade (sub-18 e sub-17). Pela regra da base, as duas linhas param na última edição adulta (decisões 4 e 5).

##### Bangladesh: a liga nacional e a liga de Dhaka

1. CORRIGE | ban-pak.csv | Bangladesh Premier League | Frente (o nome da chave). O nome passa a ser Bangladesh Football League.
   - É o nome oficial desde 2025-26, o título do artigo da en.wikipedia e o cabeçalho da lista da RSSSF ("B-League (now Bangladesh Football League)"). O nome mudou em 2025 para não confundir com a liga de críquete. A página da temporada 2025/26 da RSSSF ainda usa "Bangladesh Premier League".
   - nome: Bangladesh Premier League → `Bangladesh Football League`.
   - Na observação, trocar "Bangladesh Football League (BFL, বাংলাদেশ ফুটবল লিগ) desde 2025-26" por "Bangladesh Football League (BFL, বাংলাদেশ ফুটবল লিগ) desde 2025-26 (troca de nome de 2025, para não confundir com a Bangladesh Premier League do críquete)".
   - **Atenção:** é a linha com o slug ban-1 e o pai da parte Dhaka Premier Division League. O slug fica. O id muda de ban-nac-bangladesh-premier-league para ban-nac-bangladesh-football-league, e o parte_de da Dhaka Premier Division League precisa apontar para o id novo.
   - Na observação da Dhaka Premier Division League, trocar "(ver Bangladesh Premier League)" por "(ver Bangladesh Football League)".
   Fonte: https://en.wikipedia.org/wiki/Bangladesh_Premier_League_(football)

2. MANTER e CORRIGE | ban-pak.csv | Dhaka First Division League | Conferência (parte de confiança média). Fica sem parte_de.
   - O pacote ban-1 conta a liga de Dhaka "Dhaka First Division League até 1991/92" (competicao.json). Ou seja, só 1948-1992. De 1993 a 2006 ela foi o 2º nível, e esses anos não contam.
   - Segue o critério dos blocos anteriores para a liga que só conta em parte: a Liga Leumit de Israel (bloco 3 da Europa) e a Azadegan League do Irã (bloco 1 da AFC) ficaram sem parte_de, com os anos contados na observação. A mesma regra serve para a Brunei Premier League (outra frente).
   - Na observação, trocar "1º nível de fato do Paquistão Oriental e de Bangladesh de 1948 a 1992 (parte da contagem do pacote ban-1, que começa em 1948)" por "1º nível de fato do Paquistão Oriental e de Bangladesh de 1948 a 1992: essas temporadas já estão no pacote ban-1 (Campeonato Bangladês, slug da Bangladesh Football League), que começa em 1948 / sem parte_de porque a liga seguiu no 2º nível de 1993 a 2006, anos que o pacote não conta (como a Liga Leumit de Israel) / antes de 1947, liga de Dacca na Índia britânica, fora da contagem".
   Fonte: https://www.rsssf.org/tablesb/bangchamp.html

3. MANTER | ban-pak.csv | Dhaka First Division League | Frente (início 1915 ou 1948). Fica 1915.
   - A RSSSF diz: "The Dhaka Football League, with the First Division serving as its top level, had been organised since at least 1915". É a mesma competição antes e depois da partição.
   - O inventário lista a vida inteira da competição. A contagem desde 1948 já está na observação (decisão 2).
   - Segue a regra da era soviética: a liga entra no próprio país com os anos de antes da independência.
   Fonte: https://www.rsssf.org/tablesb/bangchamp.html

4. CORRIGE | ban-pak.csv | Dhaka Second Division League | Achado da revisão (limite de idade). A linha fica só até a última edição adulta.
   - A en.wikipedia mostra o logo da "Paragon Daily 2nd Division U18 Football League" (2025-26). A BSS anunciou em junho de 2026 que "the Second Division (U-18) Football League will begin from Friday (July 3)". É liga sub-18: base, fora pela regra das ligas com limite de idade, mesmo com acesso (precedentes: a R League coreana e a Saudi Federation Cup, cortadas no último ano adulto).
   - A última edição sem limite conhecido é a 2022-23 (2023-24 e 2024-25 sem edição).
   - divisao: 4 → `2` (extinta: o nível mais alto que teve, o 2º de 1948 a 1992).
   - fim: atual → `2022`.
   - situacao: ativo → `extinto`.
   - Na observação, trocar "/ patrocínios (Cool Second Division League e outros)" por "/ patrocínios (Cool Second Division League e outros) / a linha fica até 2022-23, a última edição adulta conhecida (sem edição em 2023-24 e 2024-25) / desde 2025-26 (jogada em 2026) é liga sub-18 (Second Division U-18 Football League): base, fora do inventário / a confirmar no site da BFF".
   Fonte: https://en.wikipedia.org/wiki/Dhaka_Second_Division_Football_League

5. CORRIGE | ban-pak.csv | Dhaka Third Division League | Achado da revisão (limite de idade). A linha fica só até a última edição adulta.
   - A en.wikipedia diz: "From the 2022–23 season, the league is being arranged as an under-17 league." A última edição adulta foi a 2019-20 (2020-21 e 2021-22 sem edição).
   - divisao: 5 → `3` (extinta: o nível mais alto que teve, o 3º de 1951 a 1992).
   - fim: atual → `2019`.
   - situacao: ativo → `extinto`.
   - Na observação, trocar "/ abaixo dela, no 6º nível, a Bangladesh Pioneer Football League (desde 1981, liga de idade, os quatro semifinalistas sobem), fora do corte" por "/ a linha fica até 2019-20, a última edição adulta (sem edição em 2020-21 e 2021-22) / desde 2022-23 é liga sub-17 (Third Division U-17 Football League): base, fora do inventário / abaixo dela, a Bangladesh Pioneer Football League (desde 1981, 4º nível até 1992, 5º de 1993 a 2011 e 6º desde 2012), liga de idade (sub-15 e sub-16 nas notícias), fora como base".
   Fonte: https://en.wikipedia.org/wiki/Dhaka_Third_Division_Football_League

6. CORRIGE | ban-pak.csv | Dhaka Senior Division League | Consequência das decisões 4 e 5 (até onde vai a pirâmide adulta).
   - A en.wikipedia não cita limite de idade nela. A última edição é a 2025-26.
   - No fim da observação, juntar: " / desde 2025-26 a divisão de baixo (Dhaka Second Division League) é sub-18: a pirâmide adulta para neste 3º nível".
   Fonte: https://en.wikipedia.org/wiki/Dhaka_Senior_Division_League

##### Bangladesh: o Campeonato Nacional e as ligas de distrito

7. SAI | ban-pak.csv | District football leagues | Frente e conferência.
   - São ligas amadoras de distrito, sem acesso à pirâmide (que é a de Dhaka e a nacional). Só mandavam campeões à National Football League de 2000 a 2005-06, um torneio em formato de copa, fora do sistema de ligas (decisão 8). Dar vaga numa copa não basta (regra 6 do corte).
   - A linha também não tem início nem divisão, e junta 64 ligas. Precedente: as Malaysian State Leagues saíram por não terem acesso (bloco 1 da AFC).
   - O que ela dizia já está na observação da National Football League ("os campeões de distrito pelas eliminatórias por divisão").
   Fonte: https://www.rsssf.org/tablesb/bangchamp.html

8. MANTER e CORRIGE | ban-pak.csv | National Football League | Frente e conferência (copa ou liga). Fica tipo copa, sem divisão.
   - A RSSSF a põe no título "National Championship" do 1º nível, mas diz: "The National Football League was not part of the country's football league system and had no relegation or promotion; it was held in a cup tournament format." O pacote ban-1 a deixa fora ("era copa").
   - A en.wikipedia a chama de liga semiprofissional, mas diz que corria ao lado da Dhaka Premier Division League, o topo. Entravam os três primeiros de Dhaka e os campeões de Chittagong, Rajshahi, Sylhet e Barisal (estes dois num playoff).
   - Na observação, trocar "/ dava a vaga na AFC desde 2004" por "/ dava a vaga na AFC Cup desde a edição de 2003 (en.wikipedia; antes, a vaga era do campeão de Dhaka) / a RSSSF a lista como 'National Championship' no 1º nível, mas fora do sistema de ligas, sem acesso nem rebaixamento e em formato de copa / as ligas de distrito que mandavam os campeões ficam fora (amadoras, sem acesso)".
   Fonte: https://www.rsssf.org/tablesb/bangchamp.html

9. SAI | ban-pak.csv | DMFA Cup | Frente.
   - É copa de uma liga de cidade. Pela regra 4 do corte, de liga de cidade só entra a 1ª divisão.
   - Não era a copa nacional: a Federation Cup da BFF existe desde 1980. A RSSSF não a lista na página de copas de Bangladesh. A única fonte é uma menção na en.wikipedia.
   Fonte: https://www.rsssf.org/tablesb/bangcuphist.html

10. MANTER (fora) | ban-pak.csv | (sem linha) Independence Day Football Tournament | Frente. Fica fora.
    - A RSSSF diz: "The invitational knockout tournament was alternately referred to as the Pakistan Day Football Tournament". É torneio de convite.
    - Também fica fora a Ronaldshay Shield (Dhaka, 1924-1967), que a RSSSF lista na mesma página: copa de cidade em homenagem ao Earl of Ronaldshay (regra 4 e torneio comemorativo).
    Fonte: https://www.rsssf.org/tablesb/bangcuphist.html

11. MANTER (fora) | ban-pak.csv | (sem linha) Bangladesh Pioneer Football League | Frente. Fica fora.
    - A en.wikipedia a chama de "an age-level league" da BFF. As notícias falam de sub-16 (Dhaka Tribune, 2017) e de jovens abaixo de 15 anos (Daily Star, 2025). Nenhuma fonte mostra que era adulta entre 1981 e 2011.
    - Liga de idade é base e sai mesmo com acesso. Se uma fonte mostrar que era adulta antes de 2012, entra como liga de Dhaka, divisao 4 (o nível mais alto, de 1981 a 1992).
    - A menção dela fica na observação da Dhaka Third Division League (decisão 5).
    Fonte: https://en.wikipedia.org/wiki/Bangladesh_Pioneer_Football_League

##### Bangladesh: copas

12. MANTER e CORRIGE | ban-pak.csv | Bangladesh Super Cup | Frente (edição 2025-26 e vaga). Fica, fim 2013, intermitente.
    - A vaga é por posição: na 4ª edição, a de 2025-26, entram os "Top four teams from the standings of the last season" da liga 2024-25 (en.wikipedia). Não é convite.
    - A edição foi marcada para 10 a 23/01/2026, mas a en.wikipedia não tem o resultado, e a página da temporada da RSSSF não a cita.
    - Na observação, trocar "/ BFF, clubes da liga principal / edições 2009, 2011 e 2013 / uma edição 2025-26 anunciada, a confirmar" por "/ BFF, clubes da liga principal (8 na ficha da en.wikipedia) / edições 2009, 2011 e 2013 / a 4ª edição, de 2025-26, foi marcada para 10 a 23/01/2026 com os 4 primeiros da liga 2024-25, sem resultado nas fontes: se foi jogada, o fim passa a 2025".
    Fonte: https://en.wikipedia.org/wiki/2025%E2%80%9326_Bangladesh_Super_Cup

13. MANTER e CORRIGE | ban-pak.csv | National Football Championship | Frente (edição de 2025). Fica fim 2021, intermitente.
    - A en.wikipedia (hoje "National Football Championship (Bangladesh)") põe a "2025 National Football Championship" na ficha, mas a página não existe e a tabela de resultados vai só até 2021-22.
    - Na observação, trocar "/ uma edição de 2025 a confirmar na Wikipédia" por "/ a en.wikipedia anuncia uma edição de 2025, sem resultado: se foi jogada, o fim passa a 2025 / a RSSSF lista a Sher-e-Bangla Cup só de 1973 a 2006".
    Fonte: https://en.wikipedia.org/wiki/Sher-e-Bangla_Cup

##### Paquistão

14. CORRIGE | ban-pak.csv | National B-Division Football Championship | Consequência da junção (a linha National A-Division Football Championship saiu como repetida).
    - Na observação, trocar "abaixo da National A-Division Football Championship" por "abaixo da National A-Division Football Championship (as edições de 1992-93 e 1993-94 do National Football Championship, em liga: ver essa linha)".
    Fonte: https://www.rsssf.org/tablesp/pakichamp.html

15. SAI | ban-pak.csv | National Games football tournament | Frente e conferência (seleções).
    - É o futebol de um evento multiesportivo (os Jogos Nacionais, pelo Quaid-i-Azam Shield), com seleções de província e times de departamento. Não dá vaga nem alimenta a pirâmide. Nunca foi o principal do país: o principal era o National Football Championship (já PARTE da Pakistan Premier League). Em 2012 teve só 3 times (RSSSF).
    - Segue o precedente do Kokutai japonês (bloco 1), dos National Games da China (bloco 2) e dos jogos multiesportivos da Oceania. A regra das seleções regionais (tipo selecoes) vale para o campeonato que foi o principal ou que dá vaga.
    Fonte: https://www.rsssf.org/tablesp/pakicuphist.html

16. MANTER (fora) | ban-pak.csv | (sem linha) Super Football League, NBP President's Cup, Lifebuoy Football Champions Cup, KPT-PFF Cup, PFF Soccer Cup, Mohammad Ali Bogra Memorial, Major Tufail Shaheed, Balochistan Cup, Peshawar Premier Football League | Frente. Ficam fora.
    - Super Football League (2007, 2010): liga de franquias de empresa privada (Geo TV), sem acesso. Sai pela regra da revisão do bloco 2.
    - Mohammad Ali Bogra Memorial (1963-1967) e Major Tufail Shaheed (2001-2003): torneios comemorativos. A RSSSF diz que o primeiro era "organised by Rawalpindi based East-West Pakistan Union Football Club committee", não pela federação.
    - NBP President's Cup (2017, de um banco), PFF Soccer Cup (2006), KPT-PFF Cup (2010) e Lifebuoy Football Champions Cup (1990-91, nome de patrocinador): edição única ou curta, sem critério de vaga nas fontes. A RSSSF só dá o campeão e o vice das duas primeiras.
    - Balochistan Cup (2016-2019) e Peshawar Premier Football League (2017-2025): provinciais, sem acesso nem vaga.
    Fonte: https://www.rsssf.org/tablesp/pakicuphist.html

17. MANTER (fora) | ban-pak.csv | (sem linha) campeonatos de cidade de Karachi e de Lahore | Frente. Ficam fora.
    - Pela regra 4, a liga de cidade só entra se foi o campeonato de fato do país ou se classificava para o nacional. O campeonato do país era o National Football Championship, com seleções. Nenhuma fonte mostra que esses campeonatos davam vaga na fase de clubes da PFF League.
    Fonte: https://www.rsssf.org/tablesp/pakichamp.html

18. MANTER | ban-pak.csv | Pakistan Premier League | Frente (liga de 2018-19 e anúncios de 2026). Fica como está.
    - A liga de 2018-19 fica só na observação, como já está: o pacote pak-1 conta o título do KRL.
    - O District Football Championship e o novo National Club Championship de 2026 ficam na observação da National Club Championship, como já estão. Nenhum começou.
    - É a linha com o slug pak-1 e o pai da parte National Football Championship. O nome não muda.
    Fonte: https://en.wikipedia.org/wiki/Pakistan_Premier_League

Total: 18 decisões, nenhuma ABERTA.
- Saem 3 linhas do bruto: District football leagues, DMFA Cup e National Games football tournament. As outras "fora" (decisões 10, 11, 16 e 17) já não estavam no bruto.
- Mudam 10 linhas: Bangladesh Premier League (o nome passa a Bangladesh Football League), Dhaka Premier Division League (observação e id do pai), Dhaka First Division League, Dhaka Second Division League, Dhaka Third Division League, Dhaka Senior Division League, National Football League, Bangladesh Super Cup, National Football Championship (BAN) e National B-Division Football Championship.
- Não há NOVA, REPETIDA nem parte nova.

# Frente: Butão, Maldivas, Nepal e Sri Lanka (sul-asia.csv)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc3-rev\sulasia\decisoes.md

#### AFC, bloco 3: decisões das dúvidas da frente Butão, Maldivas, Nepal e Sri Lanka (sul-asia.csv) (29/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". Para estes 4 países, a junção só criou as subdivisões Thimphu (15), Malé (MLE) e Colombo (11).

As dúvidas da conferência sobre BHU, NEP e SRI são as mesmas da frente. Cada uma aparece uma vez só:
- as três ligas de divisao 1 do Nepal: decisões 1 a 3;
- Thimphu League: decisão 8;
- BFF President's Cup: decisão 9;
- Thimphu Knock-out Championship: decisão 10;
- Colombo City League: decisão 20;
- ligas ativas que o pacote conta só em parte: decisões 8 e 21.

Conferi os outros brutos do bloco, o afc.csv, os brutos dos blocos 1 e 2 da AFC, o conmebol-mundo, o ofc e o rus-urs. Nenhuma linha de BHU, MDV, NEP ou SRI aparece neles, então não há repetida.

Nenhuma decisão muda o nome de uma linha com slug (bhu-1, mdv-1, nep-1, sri-1). Nenhuma linha destes países é pai de parte.

##### Nepal: as três ligas de divisao 1

1. SAI | sul-asia.csv | Nepal Super League | Frente e conferência. Sai como torneio de promotor.
   - É liga de franquias da empresa privada NSEM, com apoio técnico da ANFA.
   - A RSSSF diz que é "contested by city selections". Não tem acesso nem rebaixamento e fica fora da pirâmide.
   - Segue a regra da revisão: liga de franquias de empresa privada, sem acesso, sai. A Super Football League do Paquistão (franquias da Geo TV) também ficou fora.
   - O pacote nep-1 não a conta.
   Fonte: https://en.wikipedia.org/wiki/Nepal_Super_League

2. MANTER e CORRIGE | sul-asia.csv | Martyr's Memorial A-Division League | Fica com divisao 1. É a liga do nep-1, e a Wikipédia en diz que ela "is still the highest level league in Nepal".
   - No fim da observação, acrescentar: " / a Nepal Super League (2021-, franquias da empresa NSEM com apoio técnico da ANFA, sem acesso) fica fora, como torneio de promotor".
   Fonte: https://en.wikipedia.org/wiki/Nepal_National_League

3. MANTER e CORRIGE | sul-asia.csv | ANFA National League | Fica como liga, divisao 1, intermitente, sem nível próprio.
   - É a fase nacional do 1º nível, com os primeiros da A-Division e, em 2026, os 4 primeiros da President League.
   - Não tem acesso nem rebaixamento. O campeão vai à AFC.
   - Segue o precedente do Australian Championship.
   - Na observação, trocar "3 edições: 2011/12, 2015 e 2026 (suspensa em 20/03/2026)" por "3 edições: 2011/12, 2015 e 2026 (suspensa em 20/03/2026, dada como abandonada pela crise entre a ANFA e o NSC na Wikipédia en)".
   - Trocar também "a Wikipédia en diz que a A-Division segue como a liga mais alta" por "fase nacional do 1º nível, sem nível próprio: os clubes seguem na A-Division (a liga mais alta, pela Wikipédia en, e a do pacote nep-1) e não há acesso nem rebaixamento".
   Fonte: https://en.wikipedia.org/wiki/Nepal_National_League

##### Nepal: o resto

4. MANTER | sul-asia.csv | ANFA President League | Fica com divisao 2 e início em 2025.
   - Os 4 primeiros vão à National League.
   - A nota "edições antes de 2025 a confirmar" fica.
   - Os torneios das províncias seguem sem linha.
   Fonte: https://www.rsssf.org/tablesn/nepal2025.html

5. MANTER | sul-asia.csv | Martyr's Memorial B-Division League e Martyr's Memorial C-Division League | O início fica em 1981, pela RSSSF (1981/82, divisões A, B e C). A data de 2003 da Wikipédia en já está na observação.
   Fonte: https://www.rsssf.org/tablesn/nepal82.html

6. MANTER (fora) | sul-asia.csv | (sem linha) Tribhuvan Challenge Shield, Birthday Cup, Nepal Cup, Birendra Memorial Cup, ANFA Cup, Mahendra Gold Cup, Aaha Rara Gold Cup, Budha Subba Gold Cup, Subarna Shamsher Knock Out e Eastern ANFA Championship | Ficam fora.
   - As oito primeiras tiveram clubes ou seleções de fora do país, então são de convite. A Tribhuvan Challenge Shield teve Indian Army, Bangalore XI e Thimpu XI entre os finalistas.
   - As duas últimas não têm organizador nem critério de vaga.
   Fonte: https://en.wikipedia.org/wiki/Tribhuvan_Challenge_Shield

7. SAI | sul-asia.csv | Nar Trophy | Sai.
   - É entre seleções de distrito ou de zona, não dá vaga em nada e nunca foi o principal do país.
   - Segue a regra do Kokutai: o tipo selecoes só vale para o campeonato que foi o principal ou que dá vaga.
   - Não está na lista de campeões da RSSSF.
   Fonte: https://www.rsssf.org/tablesn/nepalchamp.html

##### Butão

8. CORRIGE | sul-asia.csv | Thimphu League | Conferência e frente. A liga segue em outro nível: fica com o nível de hoje e sem parte_de.
   - A RSSSF diz, de 2019 em diante: "not anymore contested by the best local clubs" e "has effectively become a third tier competition".
   - divisao 1 → 3. O fim ? e a situação intermitente ficam.
   - Na observação, trocar "parte do Campeonato Butanês do pacote bhu-1 nesses anos" por "temporadas que o pacote bhu-1 conta como o Campeonato Butanês, sem parte_de porque a liga segue no 3º nível".
   - Trocar também "desde 2019 uma das ligas de distrito" por "desde 2019 uma das ligas de distrito, o 3º nível (a RSSSF: 'effectively become a third tier competition')".
   - Na observação da Bhutan Premier League, trocar "(linha Thimphu League, parte dele nesses anos)" por "(linha Thimphu League, sem parte_de porque ela segue no 3º nível)".
   Fonte: https://www.rsssf.org/tablesb/bhutanchamp.html

9. SAI | sul-asia.csv | BFF President's Cup | Sai como torneio de entressafra.
   - A BFF diz: "created to keep the top BPL clubs engaged during the offseason".
   - Joga com os 5 primeiros da BPL e 2 times do leste, sem critério de vaga.
   - Segue a regra da revisão: pré-temporada e convidados saem mesmo com organizador oficial.
   Fonte: https://bhutanfootball.org/competition-department/domestic-competitions/

10. SAI | sul-asia.csv | Thimphu Knock-out Championship | Sai.
    - São três torneios com nomes diferentes (2004, 2008 e 2009), sem organizador e sem ligação conhecida entre eles.
    - Em 2009 jogou o Choden, a seleção sub-19.
    - É copa de liga de cidade, e a regra 4 só aceita a 1ª divisão.
    - A Federation Cup segue sem linha.
    Fonte: https://www.rsssf.org/tablesb/bhutan09.html

11. MANTER | sul-asia.csv | Bhutan Super League | Fica separada da Thimphu League. A RSSSF lista a A-Division de 2019 à parte, e as duas foram jogadas no mesmo ano.
    Fonte: https://www.rsssf.org/tablesb/bhutanchamp.html

12. MANTER | sul-asia.csv | Bhutan Premier League Qualifiers e Dzongkhag Leagues | As duas ficam.
    - A Qualifiers é uma liga própria, com acesso, e recebe os últimos da BPL. Não é como a Cambodian Regional League.
    - As ligas de distrito alimentam a Qualifiers e ficam numa linha regional, com divisao 3, como as das viloyats.
    Fonte: https://bhutanfootball.org/competition-department/domestic-competitions/

##### Maldivas

13. CORRIGE | sul-asia.csv | Malé League | O início passa de vazio a 1983. A RSSSF diz: "a national league only started in 1983".
    - Na observação, trocar "/ ano de início a confirmar" por "/ início em 1983, o 1º ano que a RSSSF dá (antes, só se sabe que os campeões das ligas regionais iam ao playoff nacional)".
    Fonte: https://www.rsssf.org/tablesm/maledchamp.html

14. MANTER | sul-asia.csv | President's Cup | Fica numa linha só, como copa. A RSSSF dá uma lista só, de 1946 a 2026, e o mdv-1 não a conta.
    Fonte: https://www.rsssf.org/tablesm/maledchamp.html

15. MANTER (fora) | sul-asia.csv | (sem linha) Gan League | Fica fora. A RSSSF dá só 5 campeões, quase todos unidades da RAF. A vaga no playoff nacional é só presumida, o que não basta pela regra 4.
    Fonte: https://www.rsssf.org/tablesm/maledchamp.html

16. MANTER | sul-asia.csv | Atoll Championship | Fica numa linha nacional, com os atóis como 1ª fase. Na RSSSF de 2006 é o "National Tournament", com as "Zones 1-8 (Atolls)" e os finalistas indo à Dhivehi League.
    Fonte: https://www.rsssf.org/tablesm/maled06.html

17. MANTER e CORRIGE | sul-asia.csv | Maldives Super Cup | Fica em linha própria, sem unificação com a Charity Shield. Foram dois jogos entre campeões, com vaga pelo título.
    - Na observação, trocar "/ da FAM (a confirmar) /" por "/ organizador não informado pela RSSSF (provavelmente a FAM) /".
    Fonte: https://www.rsssf.org/tablesm/maled99.html

##### Sri Lanka

18. MANTER | sul-asia.csv | FFSL League-One, Sri Lanka Football Division II e Sri Lanka Football Division III | Uma linha por nível, como estão.
    - As Division 2 e 3 de 1988 e de 1996 seguem só na observação.
    - O fim ? fica na II e na III.
    Fonte: https://en.wikipedia.org/wiki/Kit_Premier_League_Division_I

19. MANTER | sul-asia.csv | Premier League Segment B | Fica como liga de divisao 2. Tem tabela própria, acesso ao Segment A ("York SC: Segment A 2006/07") e rebaixamento.
    Fonte: https://www.rsssf.org/tabless/srilanka06.html

20. CORRIGE | sul-asia.csv | Colombo City League | A linha cobre só de 1911 a 1988, os anos da lista da RSSSF, como as ligas de distrito de Belize.
    - fim ? → 1988. situacao intermitente → extinto. A divisao 1 fica.
    - Na observação, trocar "/ entra pela regra das ligas de cidade (campeonato de fato, a confirmar) / edições depois de 1988 a confirmar (a RSSSF ainda tem a Colombo Football League em 2001/02 e 2005/06)" por "/ entra pela regra das ligas de cidade (campeonato de fato antes de 1985) / a linha cobre só 1911-1988, os anos da lista de campeões da RSSSF: a Colombo Football League segue como uma das ligas regionais da FFSL (edições em 2001/02 e 2005/06 na RSSSF), do 6º nível para baixo, fora do corte".
    Fonte: https://www.rsssf.org/tabless/srilankachamp.html

21. MANTER | sul-asia.csv | Sri Lanka Champions League | Fica sem parte_de, com divisao 2 e os anos do sri-1 na observação. A liga segue ativa em outro nível, como a Hong Kong First Division League e a Singapore FL Division One.
    Fonte: https://www.rsssf.org/tabless/srilankachamp.html

22. SAI | sul-asia.csv | Ceylon Provincial League | Sai. É entre seleções de província, teve uma edição (2022), não dá vaga e não foi o principal do país. Mesma regra do Nar Trophy.
    Fonte: https://www.rsssf.org/tabless/srilanka2022.html

23. MANTER | sul-asia.csv | Champions of Champions Trophy | Fica como copa. É um mata-mata dos 3 primeiros do Segment A com o campeão do Segment B. A vaga é pela tabela, sem promotor.
    Fonte: https://www.rsssf.org/tabless/srilanka06.html

24. MANTER (fora) | sul-asia.csv | (sem linha) Gold Cup e Silver Cup, Mayor's Cup, Inter-League e Inter District Tournament, Mercantile League, Kandy City League e as outras regionais | Ficam fora.
    - Gold Cup e Silver Cup: sem organizador.
    - Mayor's Cup: copa de cidade.
    - Inter-League e Inter District: seleções sem vaga.
    - Mercantile League: liga de empresas, amadora e paralela à pirâmide.
    - Kandy City League: liga regional, nunca foi o topo.
    - As outras regionais estão do 6º nível para baixo.
    Fonte: https://www.rsssf.org/tabless/srilankachamp.html

Resumo: saem 5 linhas e 7 são corrigidas. Nenhuma ficou ABERTA.

# Frente: Quirguistão, Tajiquistão e Afeganistão (asia-central.csv)

#### AFC, bloco 3: decisões das dúvidas da frente Quirguistão, Tajiquistão e Afeganistão (asia-central.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc3-rev\asiacentral\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A Afghan Premier League segue PARTE da Afghanistan Champions League.

As dúvidas da conferência sobre o Afeganistão são as mesmas das da frente e aparecem uma vez só:
- Kabul B Division Football League, anos e nível de hoje (decisão 1);
- Kabul Premier League e Kabul A Division Football League, ligas ativas que o afg-1 conta só em parte (decisões 2 e 3).

Conferi os outros brutos do bloco (ind, ban-pak, sul-asia, oriente-medio, sudeste, leste), o afc.csv, os brutos dos blocos 1 e 2 da AFC, o conmebol-mundo.csv, o ofc.csv e o rus-urs.csv. Nenhuma linha KGZ, TJK ou AFG se repete neles.

Nenhuma decisão muda o nome da Kyrgyz Premier League (kgz-1), da Tajikistan Higher League (tjk-1) ou da Afghanistan Champions League (afg-1). Nenhuma muda o nome de um pai de parte. Os pacotes kgz-1 e tjk-1 só têm a liga desde 1992. O afg-1 tem:
- 18 temporadas da liga de Cabul de 1946 a 2006 (Kabul City League);
- 4 da Kabul Premier League (2007, 2009, 2010 e 2011);
- as 9 da Afghan Premier League;
- as 6 da Champions League.

O Chempionat Kirgizskoi SSR segue numa linha só. A ru.wikipedia tem uma lista única ("Чемпионы"), com as equipes de cidade e de região dentro dela. É o caso da Geórgia e do Turcomenistão.

##### Afeganistão: as ligas de Cabul

1. SAI | asia-central.csv | Kabul B Division Football League | Conferência e frente (anos e nível de hoje). Sai pela seção 3, item 4: de uma liga de cidade só entra a 1ª divisão, mesmo quando ela era o título nacional.
   - A RSSSF (afgh-maiwand) só tem o "Kabul City League Group B (second level)" de 1978/79, com o Maiwand CSC "promoted to Group A". Não há outro ano.
   - A en.wikipedia só diz que, nos anos 1970, havia as divisões B e C abaixo da A. Nenhuma fonte dá o período nem liga a B Division à 2ª divisão de Cabul de hoje.
   - Precedentes: saíram a 2e e a 3e catégorie de Port-au-Prince (decisão 20 do bloco 1 da CONCACAF) e a Port of Spain Second League (bloco 2 da CONCACAF).
   - A nota vai para a Kabul A Division Football League (decisão 2). A linha não tem slug nem parte.
   Fonte: https://www.rsssf.org/tablesa/afgh-maiwand.html

2. MANTER e CORRIGE | asia-central.csv | Kabul A Division Football League | Conferência (liga ativa que o pacote conta só em parte) e decisão 1. Fica sem parte_de, como a Hong Kong First Division League: segue ativa, hoje como 2ª divisão de Cabul. Os anos contados vão na observação. Os campos ficam (local, KAB, divisao 4, 1946, atual, intermitente).
   - A en.wikipedia diz que ela "serves as the second tier provincial football league of Kabul, beneath the Kabul Premier League", com campeão em 2025 e 2026. A RSSSF de 2016 rebaixa um clube da Kabul Premier League "to Kabul First Division".
   - A infobox da en.wikipedia dá "3 (overall)". A linha fica com 4: desde 2021 as ligas regionais são o 2º nível (RSSSF), e a Kabul Premier League, liga provincial, é o 3º.
   - Na observação, trocar "(parte do campeonato afegão contado pelo pacote afg-1, só nos anos com campeão conhecido, ver Afghanistan Champions League)" por "(as 18 temporadas com campeão conhecido, de 1946 a 2006, já estão no pacote afg-1, Campeonato Afegão, slug da Afghanistan Champions League, sem parte_de porque a liga segue ativa num nível de baixo)".
   - Na observação, trocar "hoje a 1ª divisão abaixo dela (4º nível nacional)" por "hoje a 2ª divisão de Cabul, abaixo dela (Kabul First Division na RSSSF de 2016, First Division na en.wikipedia dos anos 2020), o 4º nível nacional (a infobox da en.wikipedia dá 3, sem as ligas regionais de 2021)".
   - Na observação, trocar "nos anos 1970, organizada pelo Comitê Olímpico, com as divisões B e C abaixo, com acesso" por "nos anos 1970, organizada pelo Comitê Olímpico, com as divisões B e C abaixo, com acesso e rebaixamento (en.wikipedia), e a RSSSF tem o Group B como 2º nível em 1978/79, com o campeão promovido / a B e a C ficam fora: de uma liga de cidade só entra a 1ª divisão".
   Fonte: https://en.wikipedia.org/wiki/Kabul_A_Division_Football_League

3. MANTER e CORRIGE | asia-central.csv | Kabul Premier League | Conferência (liga ativa que o pacote conta só em parte). Fica sem parte_de pelo mesmo motivo: segue ativa como a 1ª divisão da província de Cabul (3º nível). Os campos ficam (estadual, KAB, divisao 3, 2007, atual, intermitente).
   - O pacote afg-1 tem a "Kabul Premier League" em 2007, 2009, 2010 e 2011 (edicoes.csv).
   - Na observação, trocar "(parte do campeonato afegão contado pelo pacote afg-1, ver Afghanistan Champions League, e a RSSSF a põe na mesma lista da Kabul City League de 1946)" por "(as 4 temporadas com campeão, 2007 e 2009 a 2011, já estão no pacote afg-1, Campeonato Afegão, slug da Afghanistan Champions League, sem parte_de porque a liga segue ativa no 3º nível / a RSSSF a põe na mesma lista da Kabul City League de 1946)".
   - No fim da observação, acrescentar: " / em 2007 a RSSSF tem também um torneio de 32 times de 32 províncias, em 7 zonas, sem nome, organizador nem regra (fica fora)".
   Fonte: https://www.rsssf.org/tablesa/afgh07.html

4. MANTER | asia-central.csv | Kabul Premier League e Kabul A Division Football League | Frente (os nomes dos níveis de Cabul se confundem). As duas linhas estão bem separadas.
   - A RSSSF de 2010 tem o 'Kabul "A" League' e o 'Kabul "B" League' ("both finalists promoted to 'A' League"). O A é a Kabul Premier League. O B é a Kabul A Division da en.wikipedia.
   - As duas observações já dizem isso. Nada muda além das decisões 2 e 3.
   Fonte: https://www.rsssf.org/tablesa/afgh2010.html

##### Afeganistão: o 2º nível

5. CORRIGE | asia-central.csv | Afghanistan Regional Leagues | Frente (formato de 2021 a 2023 e nome). O nome fica: a RSSSF usa "Regional Leagues". Os campos ficam (nacional, divisao 2, 2021, atual, ativo).
   - Em 2021, o campeão da Herat Premier League "qualified for promotion playoff to Afghanistan Champions League" (RSSSF 2021). Em 2022, a RSSSF tem a "North-East Zone 2022", jogada em Kunduz.
   - Em 2024 são seis zonas, não quatro: Central, Eastern and Southern, Northern, North-Eastern, South-Western e Western. O playoff é "contested by the winners of the regional leagues", em Herat.
   - Observação nova inteira: "Regional Leagues (RSSSF) / ligas regionais (zonas) entre os campeões das províncias (algumas mandam o vice ou outro clube), com playoff de acesso à Afghanistan Champions League entre os vencedores das zonas / 2º nível / RSSSF: em 2021 o campeão da Herat Premier League foi ao playoff de acesso, em 2022 houve a North-East Zone (em Kunduz), em 2024 seis zonas (Central, Eastern and Southern, Northern, North-Eastern, South-Western e Western), com playoff em Herat, e em 2024/25 playoff em Kunduz / a en.wikipedia (infobox da Champions League) chama o nível de baixo de Province League / o organizador não aparece nas páginas da RSSSF (a Champions League é da federação, AFF)".
   Fonte: https://www.rsssf.org/tablesa/afgh2024.html

##### Afeganistão: torneios não listados

6. MANTER (fora) | asia-central.csv | Inter-zone Soccer Trophy, Afghanistan Club's Cup, torneio de 2007 com 32 províncias e Afghanistan National Unity Cup (não listados) | Frente. Continuam sem linha. Nenhuma fonte dá organizador, regra ou reconhecimento.
   - Inter-zone Soccer Trophy: a RSSSF de 2010 (Kandahar, janeiro) e a de 2011 só dão jogos entre nomes de província (Helmand 9-0 Kabul). Elas não dizem quem organiza nem se são clubes ou seleções.
   - Afghanistan Club's Cup: a RSSSF de 2016 só diz que "the first 3 of the championship qualify" (na liga de Panjshir). Não há edição, organizador nem outro registro.
   - Torneio de 2007: a RSSSF dá 32 times de 32 províncias em 7 zonas, sem nome, organizador nem vaga.
   - Afghanistan National Unity Cup: a RSSSF de 2008 só diz "played in Herat; dates unknown". Ela mistura clubes (Kabul Bank, Abumoslem Herat) e seleções de cidade (Nimruz XI, Jalalabad XI). Tem cara de torneio de convite.
   - A nota vai para a Afghanistan Champions League (decisão 7). A do torneio de 2007 vai para a Kabul Premier League (decisão 3).
   Fonte: https://www.rsssf.org/tablesa/afgh08.html

7. CORRIGE | asia-central.csv | Afghanistan Champions League | Vem da decisão 6. Os campos ficam. A linha tem o slug afg-1, e o nome não muda.
   - Na observação, trocar "/ sem copa nacional conhecida" por "/ sem copa nacional conhecida: ficam fora, sem organizador nem regra nas fontes, a Afghanistan National Unity Cup (Herat, 2008, clubes e seleções de cidade), o Inter-zone Soccer Trophy (Kandahar, RSSSF de 2010 e 2011) e a Afghanistan Club's Cup citada na RSSSF de 2016".
   Fonte: https://www.rsssf.org/tablesa/afgh2016.html

##### Quirguistão

8. MANTER e CORRIGE | asia-central.csv | Kyrgyz Regional League | Frente (início e acesso das oblasts). O início fica "?". Os outros campos ficam.
   - A ru.wikipedia diz "Точная дата основания турнира не выяснена". Ela só diz que "к 2005 году был проведён 14-й по счёту розыгрыш первенства среди клубов Чуйской области и города Бишкек". Se houve anos sem edição, 14 edições não dão o ano de início.
   - A ru.wikipedia não fala de acesso dos campeonatos das oblasts. Eles seguem sem linha, como a observação já diz.
   - Na observação, trocar "(o que daria início perto de 1992, a confirmar)" por "(a ru.wikipedia diz que a data de fundação não foi esclarecida: 14 edições até 2005 dariam 1992 só sem ano vago)".
   Fonte: https://ru.wikipedia.org/wiki/Региональная_лига_Кыргызстана_по_футболу

9. CORRIGE | asia-central.csv | Kyrgyz First League | Frente (1993 ou 1992). Fica 1993.
   - A infobox da en.wikipedia dá "Founded 1992", mas a lista de campeões dela começa em 1993 (zonas Norte e Sul).
   - A RSSSF de 1992 só tem a liga de cima, sem 2ª divisão nem zona.
   - Na observação, trocar "a ru.wikipedia dá fundação em 1993 e a en.wikipedia em 1992" por "a ru.wikipedia dá fundação em 1993, e a en.wikipedia dá 1992 na infobox, mas a lista de campeões dela começa em 1993 e a RSSSF de 1992 só tem a liga de cima".
   Fonte: https://www.rsssf.org/tablesk/kyrg92.html

##### Tajiquistão

10. SAI | asia-central.csv | Tajikistan Regional Leagues | Frente (4º nível sem nomes, anos nem acesso). Sai: amadoras sem fonte de acesso saem.
    - A en.wikipedia só as cita no "Relegation to" da infobox da Second League e no quadro de navegação, ao lado dos "Tajikistan city and districts Championships". Não há página, nome, ano nem regra.
    - A própria Second League "is held in the form of regional tournaments", nas mesmas regiões (Badakhshan, Centro e Rasht, Dushanbe, Sughd e Khatlon). A fonte não separa as duas coisas.
    - Precedentes: os campeonatos das oblasts quirguizes ficaram sem linha, sem fonte sobre o acesso. As Malaysian State Leagues saíram. A Viloyat chempionatlari uzbeque ficou porque a RSSSF de 2001 mostra o acesso.
    - A nota vai para a Tajikistan Second League (decisão 11). A linha não tem slug nem parte.
    Fonte: https://en.wikipedia.org/wiki/Tajikistan_Second_League

11. CORRIGE | asia-central.csv | Tajikistan Second League | Vem da decisão 10. Os campos ficam.
    - Na observação, trocar "rebaixamento às Tajikistan Regional Leagues" por "abaixo dela, as Tajikistan Regional Leagues e os campeonatos de cidade e de distrito, que a en.wikipedia só cita na infobox e no quadro de navegação, sem nomes, anos nem regra de acesso: ficam fora".
    Fonte: https://en.wikipedia.org/wiki/Tajikistan_Second_League

12. MANTER (fora) | asia-central.csv | Tajik League Cup (não listada) | Frente. Continua sem linha, como torneio de pré-temporada e de convite (seção 1).
    - A RSSSF de 2019 dá a "Tajik League Cup" de 16 a 24 de março, em três grupos de 3, com jogos de colocação. Jogaram o Alga de Bishkek ("[Kyrgyzstan]") e a "Tajikistan U-17".
    - Um clube estrangeiro e uma seleção de base não cabem numa copa da liga oficial. A nota já está na Tajikistan Cup. Nada muda.
    Fonte: https://www.rsssf.org/tablest/taji2019.html

13. MANTER (fora) | asia-central.csv | TFF Cup (não listada) | Frente. Continua sem linha, como pré-temporada (seção 1), pela regra da Turkmenistan Football Federation Cup (decisão 13 do bloco 2).
    - A en.wikipedia diz que ela é "traditionally held from mid-January to mid-February, before the beginning of the new season". Existe desde 2012 e sucede o Memorial Rustam Doltabaev. O "league_cup" da infobox da Higher League não a torna uma copa da temporada.
    - A nota já está na Tajikistan Cup. Nada muda.
    Fonte: https://en.wikipedia.org/wiki/TFF_Cup

Resumo: 13 decisões.
- Saem 2 linhas: a Kabul B Division Football League (2ª divisão de uma liga de cidade) e as Tajikistan Regional Leagues (sem fonte de acesso).
- Mudam 7 linhas, só na observação: a Kabul A Division Football League, a Kabul Premier League, a Afghanistan Regional Leagues, a Afghanistan Champions League, a Kyrgyz Regional League, a Kyrgyz First League e a Tajikistan Second League.
- Nenhuma linha nova e nenhuma parte nova.
- A frente vai de 22 para 20 linhas: Quirguistão fica com 7, Tajiquistão vai de 8 para 7 e Afeganistão de 7 para 6 (5 competições e a parte da junção, a Afghan Premier League).
- ABERTA: 0.

# Frente: Líbano, Síria, Palestina e Iêmen (oriente-medio.csv)

#### AFC, bloco 3: decisões das dúvidas da frente Líbano, Síria, Palestina e Iêmen (oriente-medio.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc3-rev\oriente\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A junção não fez repetida nem parte nesta frente. Ela só deixou a dúvida do slug ple-1, que está na decisão 1.

A dúvida da conferência sobre a Palestina (oriente-medio.csv linha 21 e a pergunta "PLE: a West Bank Premier League passa a escopo nacional?") é a mesma da 1ª dúvida da frente. Ela aparece uma vez só, nas decisões 1 a 3.

Conferi os outros brutos do bloco (ind, ban-pak, sul-asia, asia-central, sudeste, leste), o afc.csv, os brutos dos blocos 1 e 2 da AFC, o conmebol-mundo.csv, o ofc.csv e o rus-urs.csv. Nenhuma linha do Líbano, da Síria, da Palestina ou do Iêmen se repete neles. A liga do Mandato (Ligat Eretz Yisrael, EIFA) e a copa do Mandato (Gvia HaMedina) estão em cyp-isr.csv, com pais ISR, e ficam lá.

Linhas com slug: a decisão 1 dá o slug ple-1 à West Bank Premier League, e a 2 tira esse slug do Palestine Championship. O nome das duas não muda. Os nomes das outras linhas com slug (lib-1, syr-1, yem-1) também não mudam. Nenhuma linha da frente é pai de parte ou de turno.

##### Palestina: a liga do país e o slug ple-1

1. CORRIGE | oriente-medio.csv | West Bank Premier League | Conferência e frente. Passa a escopo nacional, sem uf. Ela fica com o slug ple-1.
   - O guia do bloco manda: "A liga que o pacote conta como o campeonato do país é a linha de divisao 1, escopo nacional, tipo liga (uma só por país)". O pacote ple-1 conta só esta liga (1976/77 a 2023/24).
   - É ela que manda o campeão da Palestina à AFC. Na AFC Cup de 2019, o único clube palestino foi o Hilal Al-Quds, como "2017–18 West Bank Premier League champions". A liga de Gaza não aparece.
   - O nível fica 1. A Gaza Strip Premier League segue como a outra liga de topo da PFA (decisão 3).
   - escopo: `estadual` → `nacional`. uf: `WBK` → vazio. O nome fica igual, e o id passa a ser ple-nac-west-bank-premier-league.
   - O slug vem sozinho. O juntar dá ple-1 à liga nacional de divisão 1. Quando duas linhas pedem o mesmo slug, ele fica com a ativa (esta, fim atual), e não com o Palestine Championship (extinto em 2002). Não precisa de entrada em SLUGS.
   - As divisões de baixo da Cisjordânia (West Bank First, Second e Third League) e as copas e a supercopa da Cisjordânia continuam estaduais (WBK).
   - Observação nova inteira: "Al-Dawri Al-Filastini Al-Mumtaz lil-Daffa Al-Gharbiya (الدوري الفلسطيني الممتاز للضفة الغربية) / liga da Cisjordânia, uma das duas ligas de topo da Palestinian Football Association (PFA) / fica com escopo nacional, embora só tenha clubes da Cisjordânia: é a que manda o campeão à AFC (o Hilal Al-Quds na AFC Cup de 2019, como campeão de 2017-18) e é o campeonato que o pacote ple-1 conta (1976-77 a 2023-24) / a outra liga de topo é a Gaza Strip Premier League (linha própria, GZA) / o campeonato entre os clubes das duas foi o Palestine Championship (1996-2002, linha própria) / a en.wikipedia dá 1944 como fundação só no infobox, e a RSSSF começa em 1976-77 / 1986-87, 2005-06 e 2023-24 sem campeão, registros falhos de 1987 a 1997".
   Fonte: https://en.wikipedia.org/wiki/2019_AFC_Cup

2. CORRIGE | oriente-medio.csv | Palestine Championship | Vem da decisão 1. Fica nacional, divisao 1 e extinto, mas perde o slug ple-1 (o juntar o tira sozinho). O nome não muda.
   - A RSSSF o põe nos "All-Palestine Tournaments", de 1996 a 2002, e diz "no overall championship was held since 2002". O pacote ple-1 não o conta.
   - Na observação, trocar "/ fora do pacote ple-1" por "/ fora do pacote ple-1, que conta a West Bank Premier League (linha nacional de hoje, com o slug ple-1) / 'All-Palestine' na RSSSF".
   Fonte: https://www.rsssf.org/tablesp/paleschamp.html

3. CORRIGE | oriente-medio.csv | Gaza Strip Premier League | Conferência (o lugar da liga de Gaza). Fica estadual (GZA), divisao 1, sem slug.
   - As Wikipédias dizem que ela é "one of the two top divisions organized by the Palestinian Football Association". Ela é o topo de Gaza, por isso a divisao 1 fica.
   - Não é parte da West Bank Premier League: são ligas paralelas, com campeões próprios, e o pacote não a conta.
   - Na observação, trocar "/ fora do pacote ple-1" por "/ joga ao lado da West Bank Premier League (linha nacional, ple-1), sem fase final entre as duas desde o Palestine Championship (1996-2002) / fora do pacote ple-1".
   Fonte: https://en.wikipedia.org/wiki/Gaza_Strip_Premier_League

4. MANTER | oriente-medio.csv | West Bank Premier League e Gaza Strip Premier League | Frente (início). Ficam 1976 e 1984, os anos da RSSSF.
   - A RSSSF começa a liga da Cisjordânia em 1976/77 e a de Gaza em 1984/85. O pacote ple-1 também começa em 1976/77.
   - O 1944 e o 1976 da en.wikipedia só aparecem no infobox. Nenhuma das duas páginas tem edição desses anos: a da Cisjordânia começa a história em 1977. A en.wikipedia de Gaza diz no próprio texto "It has been disputed since 1984".
   Fonte: https://www.rsssf.org/tablesp/paleschamp.html

5. MANTER | oriente-medio.csv | West Bank Third League | Frente (existência). Fica, com o "a confirmar" da observação.
   - A en.wikipedia "Football in the State of Palestine" a lista no infobox, entre as ligas do país. Não há página dela, nem quadro da pirâmide.
   - É o 4º nível, dentro do corte.
   Fonte: https://en.wikipedia.org/wiki/Football_in_the_State_of_Palestine

6. CORRIGE | oriente-medio.csv | Palestine Cup | Frente (a FA Cup de 1997). Fica uma linha só, com a FA Cup de 1997 dentro. O fim muda.
   - A RSSSF lista nos "All-Palestine Tournaments" a FA Cup (só 1997) e a Palestine Cup (2014/15 a 2018/19, "between the cup winners of the Gaza Strip and the West Bank"; 2019/20 "not held").
   - A en.wikipedia dá 1997 como fundação da Palestine Cup e põe em 1997 os vencedores das copas de Gaza e da Cisjordânia. É a mesma fórmula de 2015 em diante. Por isso, a FA Cup de 1997 fica como a 1ª edição, sem linha própria.
   - fim: `atual` → `2018` (a temporada 2018-19). A situacao fica `intermitente`: não há edição desde 2019-20, mas também não há notícia de fim (como a Sheikh Jassim Cup no bloco 1).
   - Observação nova inteira: "Kas Filastin (كأس فلسطين) / copa nacional da PFA / FA Cup em 1997, edição única na RSSSF, que a en.wikipedia conta como a fundação da Palestine Cup / desde 2014-15, final em ida e volta entre os vencedores da West Bank Cup e da Gaza Strip Cup, até 2018-19 / sem edição desde 2019-20 ('not held' na RSSSF) e sem notícia de extinção / a en.wikipedia mistura nela a West Bank Cup (em 2010-11, só com os 12 clubes da West Bank Premier League)".
   Fonte: https://www.rsssf.org/tablesp/paleschamp.html

7. MANTER | oriente-medio.csv | Yasser Arafat Cup | Frente (nome de pessoa: comemorativa?). Fica.
   - A en.wikipedia diz "an association football cup competition held for football clubs in the West Bank" e "overseen by the Palestinian Football Association".
   - Não é torneio de uma vez só. A RSSSF dá edições de 2010 a 2023, sem 2019-20 e 2020-21. O infobox das duas ligas de topo a põe entre as copas do país.
   - O início fica 2010, o da RSSSF. O 2011 da en.wikipedia já está na observação.
   Fonte: https://en.wikipedia.org/wiki/Yasser_Arafat_Cup

8. MANTER | oriente-medio.csv | (sem linha) Winter Jericho Championship, APSF Championship, Ghazi Shield e ligas e copas de Jerusalém do Mandato | Frente. Ficam fora.
   - O Winter Jericho Championship (1993-94 a 2014) é torneio de inverno. A RSSSF diz que ele "occasionally also involved clubs from Jordan" (1999, 2000 e 2008): tem convidados de fora.
   - O APSF Championship (1938 e 1944-45 a 1946-47) e o Ghazi Shield (1937 e 1938) eram da Arab Palestine Sports Federation, a federação árabe paralela à EIFA, que era a da FIFA. A RSSSF diz que a APSF "was shut down by the British authorities in 1938". A regra das revisões tira as federações étnicas e paralelas sem reconhecimento.
   - As ligas de Jerusalém de 1921-1925 e as copas de Jerusalém são ligas de cidade, sem prova de que eram o campeonato do território. O campeonato do Mandato já está em cyp-isr.csv (Ligat Eretz Yisrael, ISR).
   Fonte: https://www.rsssf.org/tablesp/paleschamp.html

##### Síria

9. CORRIGE | oriente-medio.csv | Damascus Championship | Frente (início e fim). Os anos ficam (1941 e 1965). Só a observação muda.
   - A RSSSF diz "Prior to the first national league championship held in 1966/67 ... leagues were contested in the major cities". Ela só tem os campeões de Damasco de 1941 e de 1942. Nenhuma fonte dá o 1º ano nem o último.
   - Na observação, trocar "/ início e fim a confirmar na RSSSF" por "/ a RSSSF só tem os campeões de 1941 e 1942 e diz que, antes da liga nacional, 'leagues were contested in the major cities' / início e fim exatos não achados (1965 é a temporada antes da liga nacional)".
   Fonte: https://www.rsssf.org/tabless/syrchamp.html

10. CORRIGE | oriente-medio.csv | Aleppo Championship | Frente (início e fim). Os anos ficam (1942 e 1965). Só a observação muda.
   - Na observação, trocar "/ início (pelo menos 1942) e fim a confirmar na RSSSF" por "/ a RSSSF só tem a edição de 1942 (Syria 1942) e diz que, antes da liga nacional, 'leagues were contested in the major cities' / início e fim exatos não achados (1965 é a temporada antes da liga nacional)".
   - As ligas de Homs e de outras cidades ficam sem linha: nenhuma fonte as cita.
   Fonte: https://www.rsssf.org/tabless/syr42.html

11. MANTER | oriente-medio.csv | Syrian Second Division e Syrian Third Division | Frente (níveis). Ficam com divisao 3 e 4.
   - Os nomes árabes explicam a diferença. O topo é a الدوري الممتاز (Premier League). A الدرجة الأولى (First Division) é o 2º nível, e a الدرجة الثانية (Second Division) é o 3º.
   - A ar.wikipedia a chama de 2º nível porque conta as divisões abaixo do topo, mas o acesso dela é para a First Division. A observação já diz isso.
   Fonte: https://en.wikipedia.org/wiki/Syrian_League_1st_Division

12. MANTER | oriente-medio.csv | Syrian Super Cup | Frente (retomada?). Fica extinto, com fim 2020.
   - A tabela da en.wikipedia vai até 2020, e a final de 2021 aparece como "canceled". Não há edição de 2024 a 2026. O quadro de navegação a põe entre as supercopas extintas ("Defunct").
   Fonte: https://en.wikipedia.org/wiki/Syrian_Super_Cup

13. MANTER | oriente-medio.csv | Syrian FA Shield | Frente (pré-temporada?). Fica.
   - A en.wikipedia diz "generally played before the start of the domestic league season, featuring all the clubs from that season", com organizador "Syrian Football Federation" e 12 clubes. É a mesma frase da Jordan FA Shield, que ficou no bloco 2 (decisão 13 da frente irq-jor).
   - A página não a chama de pré-temporada nem de torneio de preparação. É da federação, com todos os clubes do topo e sem convite. Teve uma edição, de 23/09 a 11/10/2024, em mata-mata.
   - Diferença para as copas do Líbano (decisões 15 a 17): lá a fonte diz "pre-season preparatory tournament".
   Fonte: https://en.wikipedia.org/wiki/Syrian_FA_Shield

14. MANTER | oriente-medio.csv | (sem linha) Kuneitra Cup (1974) | Frente. Fica fora: foi um torneio de seleções nacionais.
   Fonte: https://en.wikipedia.org/wiki/1974_Kuneitra_Cup

##### Líbano: as copas de começo de temporada

15. SAI | oriente-medio.csv | Lebanese Elite Cup | Frente (regra da pré-temporada). Sai.
   - A en.wikipedia da Federation Cup diz que, em 2023, ela "replaced the Lebanese Elite Cup and Lebanese Challenge Cup as the pre-season preparatory tournament". A Elite Cup era, então, o torneio de pré-temporada da LFA, com os 6 primeiros da liga anterior.
   - Pela regra das revisões, a pré-temporada sai mesmo com organizador oficial e vaga por critério da liga: a Watney Cup, a Drybrough Cup, a Euro Cup maltesa, a Uzbekistan PFL Cup e a Turkmenistan Football Federation Cup saíram.
   - Ela não é o caso da Lite Champions Cup de Omã (fim de temporada) nem da Umm al-Ma'arik do Iraque.
   - A nota vai para a Lebanese FA Cup (decisão 18).
   Fonte: https://en.wikipedia.org/wiki/Lebanese_Federation_Cup

16. SAI | oriente-medio.csv | Lebanese Challenge Cup | Frente. Sai, pela mesma razão da decisão 15. Era o torneio de pré-temporada do 7º ao 10º da liga e dos 2 que subiram, e a Federation Cup o substituiu "as the pre-season preparatory tournament".
   Fonte: https://en.wikipedia.org/wiki/Lebanese_Federation_Cup

17. SAI | oriente-medio.csv | Lebanese Federation Cup | Frente (a en.wikipedia a chama de "pre-season preparatory tournament"). Sai.
   - A en.wikipedia diz que ela é "the pre-season preparatory tournament" e que é jogada "before each Lebanese Premier League season", com os 12 clubes do topo (4 grupos de 3, semifinais e final). É o caso da Turkmenistan Football Federation Cup ("generally held as a pre-season competition", com os 8 clubes do topo), que saiu no bloco 2.
   - As edições antigas (1969, 1972, 1999, 2000 e 2004) não têm fonte sobre o formato nem a época do ano. Saem com a linha, e ficam na nota da Lebanese FA Cup.
   Fonte: https://en.wikipedia.org/wiki/Lebanese_Federation_Cup

18. CORRIGE | oriente-medio.csv | Lebanese FA Cup | Vem das decisões 15 a 17. A observação ganha a nota das copas que saíram.
   - Na observação, depois de "/ fase de grupos desde 2026-27", acrescentar " / ficam fora, como torneios de pré-temporada da LFA (seção 1): a Lebanese Elite Cup (Kas Al-Nukhba, 1996-2022, os 6 primeiros da liga anterior), a Lebanese Challenge Cup (2013-2022, do 7º ao 10º e os 2 que subiram) e a Lebanese Federation Cup (Kas Al-Ittihad Al-Lubnani, edições em 1969, 1972, 1999, 2000, 2004 e desde 2023, com os 12 clubes do topo), que substituiu as duas em 2023 'as the pre-season preparatory tournament' (en.wikipedia)".
   Fonte: https://en.wikipedia.org/wiki/Lebanese_Federation_Cup

19. MANTER | oriente-medio.csv | Lebanese Fourth Division e Lebanese Fifth Division | Frente (uma linha por nível ou uma por região?). Fica uma linha nacional por nível. É a regra das revisões: os níveis abaixo do topo regional entram com uma linha por nível. O início segue vazio, com o "a confirmar" da observação.
   Fonte: https://en.wikipedia.org/wiki/Lebanese_Fourth_Division

##### Iêmen: as copas

20. CORRIGE | oriente-medio.csv | Yemeni Unity Cup | Conferência e frente (data comemorativa, organizador). Fica. A observação muda.
   - A en.wikipedia diz que ela é "run by the Yemen Football Association". A RSSSF dá 9 edições, de 1997/98 a 2017, e 2011 abandonada.
   - Não é torneio de uma vez só pela data. Em 2008 houve Round 1, Round 2, quartas, semifinais de ida e volta e final (RSSSF). É uma copa recorrente, em mata-mata, como a Jordan FA Shield (Istiqlal Championship), que ficou no bloco 2.
   - A RSSSF não dá organizador nem o critério de entrada.
   - Observação nova inteira: "Kas Al-Wahda / May 22 Cup (data da unificação) / da YFA (en.wikipedia: 'run by the Yemen Football Association') / 9 edições, de 1997-98 a 2017 (RSSSF), 2011 abandonada / em mata-mata de várias fases (em 2008: duas rodadas, quartas, semifinais de ida e volta e final) / fica: o nome é de data comemorativa, mas é copa recorrente da federação, e não um torneio de uma vez só / a RSSSF não dá organizador nem critério de entrada / clubes de Sanaa, Áden, Taiz e outros".
   Fonte: https://www.rsssf.org/tablesy/yemen08.html

21. SAI | oriente-medio.csv | Naseem Cup | Conferência e frente (organizador, quem joga, o "5th edition"). Sai.
   - A RSSSF não dá organizador, critério nem número de clubes. Em 2000 ela só tem semifinais e final, e em 2002/03 só a final, em Áden, com o título "Naseem Cup (5th edition)". Só duas das cinco edições são conhecidas.
   - O "run by the Yemen Football Association" da en.wikipedia não basta. Os mesmos esboços da en.wikipedia dizem isso da Esteghlal Cup, que a RSSSF mostra que era de um jornal (decisão 23).
   - Sem organizador e sem critério de vaga, sai, como saiu a Prime Cup de Omã no bloco 2. A nota vai para a Yemeni President Cup (decisão 26).
   Fonte: https://www.rsssf.org/tablesy/yemen03.html

22. SAI | oriente-medio.csv | September 26 Cup | Conferência e frente (organizador e quem joga). Sai.
   - A RSSSF de 2002 diz "only 8 teams from Premier Division enter", sem dizer como os 8 eram escolhidos. A final foi no dia 26 de setembro, a data da revolução de 1962. Houve só duas edições (2002 e 2003), e o organizador não é conhecido.
   - É torneio comemorativo e sai, como as copas avulsas com nome de data do Iraque e a Sultan Qaboos Regional Cup de Omã no bloco 2.
   Fonte: https://www.rsssf.org/tablesy/yemen02.html

23. SAI | oriente-medio.csv | Esteghlal Cup | Conferência e frente. Sai.
   - A RSSSF de 2006 diz "NB: organised by Al-Ayyam newspaper since 2005 to commemorate ... independence day" e "most clubs fielded B teams as it coincided with the President Cup".
   - É de um jornal (promotor), comemorativa e com times B. Sai pela regra dos torneios de promotor e dos comemorativos.
   - A observação da linha diz "da YFA" só pela en.wikipedia, e a RSSSF desmente.
   Fonte: https://www.rsssf.org/tablesy/yemen06.html

24. MANTER | oriente-medio.csv | (sem linha) Amana Cup, Ali Muhsin al-Murisi Cup e Hadhramaut Cup | Frente. Ficam fora.
   - A Amana Cup (2003) teve uma edição só, com clubes de Sanaa.
   - A al-Murisi Cup é "organized by Aden branch of the Yemen Football Association", entre clubes de Áden e do sul (RSSSF).
   - A Hadhramaut Cup (2017-2024) também é regional.
   - Nenhuma das três é a copa de uma subdivisão que foi o topo do país, que classifica para um campeonato nacional ou que tem hoje clubes profissionais (seção 3, item 3).
   Fonte: https://www.rsssf.org/tablesy/yemencuphist.html

25. MANTER | oriente-medio.csv | (sem linha) o futebol da colônia de Áden (Rozario Cup, copa de Áden de 1961) | Frente. Fica fora.
   - A RSSSF só diz "Football championships were played in the British colony of Aden since at least 1934" e cita a Rozario Cup. Não há nome do campeonato, organizador nem período. A copa de Áden só tem a edição de 1961.
   - Sem nome e sem organizador, não há o que listar. É o critério da liga não oficial do Kuwait no bloco 2. A linha volta se aparecer uma fonte.
   Fonte: https://www.rsssf.org/tablesy/yemenchamp.html

26. CORRIGE | oriente-medio.csv | Yemeni President Cup | Frente (retomada?) e decisões 21 a 23. Fica extinto, com fim 2017. A observação ganha a nota das copas que saíram.
   - A RSSSF a chama de "the official Yemeni FA Cup" e numera 16 edições, de 1995/96 a 2017. Não há edição depois, e a en.wikipedia a dá como abolida.
   - Na observação, depois de "/ a en.wikipedia a dá como abolida em 2017", acrescentar " / ficam fora as outras copas da RSSSF: a Naseem Cup (2000 e 2002-03, sem organizador nem critério), a September 26 Cup (2002 e 2003, 8 clubes da 1ª divisão, final no dia da revolução), a Esteghlal Cup (2006-2008, do jornal Al-Ayyam pelo dia da independência, com times B), a Amana Cup (2003, Sanaa) e as regionais Ali Muhsin al-Murisi Cup (ramo de Áden da YFA) e Hadhramaut Cup".
   Fonte: https://www.rsssf.org/tablesy/yemencuphist.html

##### Iêmen: o Norte e o Sul

27. CORRIGE | oriente-medio.csv | North Yemeni League, South Yemeni League, North Yemen Cup of the Republic e South Yemen Cup | Tarefa (as ligas do Norte e do Sul). Ficam com pais YEM, mas o escopo passa de `nacional` a `regional`.
   - É o que o bloco 2 decidiu para o Vietnã (decisão 13 da frente vie-cam): o Norte e o Sul ficam com o país de hoje, escopo regional e divisao 1. Um código à parte só para 4 linhas não ajuda o Guilherme a achá-las.
   - A RSSSF põe o Norte (1978/79 a 1989/90) e o Sul (1970/71 a 1989/90) na mesma página do Iêmen. O pacote yem-1 só os cita na observação, por isso não são parte da Yemeni League.
   - escopo: `nacional` → `regional` nas 4 linhas. A uf fica vazia. A divisao 1 das duas ligas fica: é o topo de cada uma.
   - Isso também evita que as duas ligas peçam o slug yem-1.
   Fonte: https://www.rsssf.org/tablesy/yemenchamp.html

Resumo: 27 decisões, nenhuma ABERTA.
- Saem 6 linhas: as três copas de pré-temporada do Líbano (Elite Cup, Challenge Cup e Federation Cup) e três copas do Iêmen (a Naseem Cup, sem organizador; a September 26 Cup, comemorativa; e a Esteghlal Cup, de um jornal).
- Na Palestina, a West Bank Premier League passa a nacional e fica com o slug ple-1. O Palestine Championship perde o slug, e a liga de Gaza segue estadual (GZA) e divisao 1.
- No Iêmen, as 4 linhas do Norte e do Sul passam a regionais.
- Não há linha nova.

# Frente: Filipinas, Mianmar, Brunei, Laos e Timor-Leste (sudeste.csv)

#### AFC, bloco 3: decisões das dúvidas da frente Filipinas, Mianmar, Brunei, Laos e Timor-Leste (sudeste.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc3-rev\sudeste\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção": a Myanmar Premier League segue PARTE da liga de Mianmar, e o Brunei National Championship segue PARTE da Brunei Super League.

As dúvidas da conferência sobre estes países são as mesmas das da frente e aparecem uma vez só:
- Brunei Premier League (as duas da conferência e a da frente; também as "partes com período parcial"): decisões 1 a 3;
- United Football League, início 2009 ou 2010: decisão 6;
- Philippines Football League Finals Series: decisão 9;
- Aung San Shield, MFF FA Cup e General Aung San Shield: decisões 15 a 17.

Conferi os outros brutos do bloco (ind, ban-pak, sul-asia, asia-central, oriente-medio, leste), o afc.csv, os dos blocos 1 e 2 da AFC, o conmebol-mundo.csv, o ofc.csv e o rus-urs.csv. Nenhuma linha PHI, MYA, BRU, LAO ou TLS aparece neles. Não há repetida.

Mudam de nome quatro linhas de Mianmar (decisões 12 a 14 e 16). Uma delas tem slug e é pai de parte: a Myanmar National League (mya-1), pai da Myanmar Premier League. As linhas de slug phi-1, bru-1, lao-1 e tls-1 não mudam de nome.

##### Brunei: a Premier League

1. CORRIGE | sudeste.csv | Brunei Premier League | A linha fica só com o 1º nível de 2002 a 2011. O 2º nível de 2014 a 2018/19 vai para a Brunei Premier League 2 (decisão 2), como na lista da RSSSF.
   - fim: 2011. situacao: extinto. divisao segue 1. O nome não muda.
   - Observação nova inteira: "Liga Perdana Brunei / B-League (Proton B-League, patrocínio, 2002-2005/06), Brunei Premier League (2007/08-2011), Premier 1 (DST Group Brunei Premier League, 2009/10) / da BAFA (2002-2007/08) e da FFBD (2009/10 e 2011) / o 1º nível do país de 2002 a 2011, sem edição em 2006/07 e 2008/09, 2011 abandonada / a RSSSF a chama de B-League (2002-2011/12) / parte do Campeonato Bruneano pelo pacote bru-1 / substituída pela Brunei Super League em 2012 / o 2º nível de 2014 a 2018/19 também se chamou Brunei Premier League (Liga Perdana) e está na linha Brunei Premier League 2, como na lista da RSSSF".
   - Fonte segue https://en.wikipedia.org/wiki/Brunei_Premier_League (1º nível até 2012, 2º nível de 2014 a 2019).
   Fonte: https://www.rsssf.org/tablesb/bruneichamp.html

2. CORRIGE | sudeste.csv | Brunei Premier League 2 | Passa a ser o 2º nível inteiro, de 2004 a 2018/19. A RSSSF põe tudo numa lista só ("Premier League, NB: second level").
   - inicio segue 2004. fim: 2018. situacao: extinto. divisao segue 2. O nome não muda: "Brunei Premier League" já é a linha do 1º nível.
   - Observação nova inteira: "2º nível do Brunei / Premier League na RSSSF ('second level', uma lista só de 2004 a 2018/19) / Premier 2 (DST Group Brunei Premier League - Premier 2, 2009/10), abaixo da B-League e da Premier 1 (linha Brunei Premier League) / de 2014 a 2018/19 Brunei Premier League (Liga Perdana Brunei, DST Brunei Premier League), da NFABD, abaixo da Brunei Super League / a Wikipédia en trata a de 2014-2019 como continuação da Premier League de 2002-2011 / edições em 2004, 2005, 2007/08, 2009/10, 2014, 2015, 2016, 2017 e 2018/19, sem edição de 2010 a 2013 / a Wikipédia en dá o fim em 2019 e uma volta anunciada para 2026, sem edição confirmada nas fontes (se voltar, a linha passa a ativo) / hoje o 2º nível são as ligas distritais (linhas próprias)".
   Fonte: https://www.rsssf.org/tablesb/bruneichamp.html

3. PARTE | sudeste.csv | Brunei Premier League | Pai: Brunei Super League (BRU, slug bru-1). Frase: "o 1º nível do Brunei de 2002 a 2011 (B-League e Premier League), que o pacote bru-1 conta como edições do Campeonato Bruneano".
   - O pacote já tem essas edições: 2002, 2003, 2004 e 2005/06 (B-League), 2007/08, 2009/10 e 2011 (Premier League, abandonada).
   - Com a decisão 1, o período da linha é o mesmo que o pacote conta. Não sobra parte com período parcial.
   - A Brunei Premier League 2 (decisão 2) fica sem parte_de: o pacote não conta o 2º nível.
   Fonte: data/coleta/bru-1/pacote/edicoes.csv e competicao.json (observação: "a B-League e a Premier League (2002 a 2011)")

##### Brunei: ligas distritais e seletiva

4. MANTER | sudeste.csv | Brunei-Muara District League, Belait District League, Tutong District League e Temburong District League | Ficam as 4, com divisao 2.
   - A temporada de 2023 da Super League rebaixou o Setia Perdana "to 2024 Brunei District League". Os representantes distritais sobem para a Super League (em 2023, depois da desistência dos de Belait e Tutong, outros dois subiram; em 2025/26 o campeão de Belait, Hawa, foi chamado à 1ª divisão).
   - A Temburong fica como está (intermitente, fim ?). A página de clubes da Wikipédia en não a cita mais, mas ela mandou campeões ao playoff nacional de 1984-1993.
   Fonte: https://en.wikipedia.org/wiki/2023_Brunei_Super_League

5. MANTER | sudeste.csv | Brunei Super League | A seletiva de 2011/12 (DST National Football League) fica só na observação, sem linha. Foi só a qualificação para a nova liga (RSSSF: "only qualifying competition after formation new FA"), e o pacote bru-1 a deixa fora.
   Fonte: https://www.rsssf.org/tablesb/bruneichamp.html

##### Filipinas

6. CORRIGE | sudeste.csv | United Football League | inicio segue 2010. A liga foi fundada em 2009, mas em 2009 só se jogou a UFL Cup, que distribuiu os clubes; a 1ª temporada da liga foi a de 2010. A UFL Cup de 2009 já está na linha United Football League Cup.
   - Na observação, trocar "o topo de fato do país de 2009 a 2016 (Wikipédia en) e, desde 2015, o campeão ia à AFC Cup / temporadas de jan a jul (a RSSSF chama a 1ª de 2009/10)" por "o topo de fato do país de 2010 a 2016 (Wikipédia en: 'the Philippines' primary football league', fundada em 2009, quando só houve a UFL Cup, e 1ª temporada em 2010) e, desde 2015, o campeão ia à AFC Cup / a Wikipédia en (List of Filipino football champions) não conta os campeões da UFL como campeões nacionais / temporadas de jan a jul (a RSSSF chama a 1ª de 2009/10, com a página phil2010)".
   - A linha fica (regra 4: liga de cidade que foi o topo de fato). A UFL Division 2, o UFL FA Charity Cup e a Pre-season Cup seguem fora (de liga de cidade só entra a 1ª divisão; pré-temporada sai).
   Fonte: https://en.wikipedia.org/wiki/United_Football_League_(Philippines)

7. MANTER | sudeste.csv | Manila Football League | Fica. De 1936 a 1966 foi a única competição organizada no país (RSSSF: "1936-50 not held (only a Manila Football League was organised)"; Wikipédia en: "The Philippine Football Federation did not hold a national tournament from 1936 to 1966. Only the Manila Football League was organized"). Entra pela regra 4, como liga de cidade que foi o campeonato de fato. A nota de que os campeões não são contados como nacionais já está na observação.
   Fonte: https://en.wikipedia.org/wiki/List_of_Filipino_football_champions

8. MANTER | sudeste.csv | Philippine National Football Championship | Fica uma linha só, de 1911 a 1995. A RSSSF dá uma lista anual só, sem nome de competição em 1911-1935 nem em 1967-1995 (o 1995 só com ano e local), e a Wikipédia en também junta tudo na tabela "National champions". A Philippine Football League de 1995 segue na observação, sem linha própria. Uma linha "Philippine Football League" ficaria quase com o mesmo nome da Philippines Football League de hoje.
   Fonte: https://www.rsssf.org/tablesp/philchamp.html

9. CORRIGE | sudeste.csv | Philippines Football League Finals Series | Fica como copa, sem parte_de, com 2017 na observação.
   - Em 2017, "the winning team in the Finals Series playoffs is the league champion", e o pacote phi-1 conta esse mata-mata dentro da edição de 2017. Em 2024/25 foi "a distinct competition of its own", com vaga no ASEAN Club Championship. Não há edição de 2025/26.
   - Na observação, trocar "em 2017 decidiu o campeão da PFL (parte da Philippines Football League)" por "em 2017 decidiu o campeão da PFL (o pacote phi-1 conta esse mata-mata dentro da edição de 2017)" e, no fim, acrescentar " / sem edição em 2025/26".
   - fonte: https://en.wikipedia.org/wiki/Philippines_Football_League_Finals_Series (o endereço PFL_Finals_Series dá erro 404).
   Fonte: https://en.wikipedia.org/wiki/Philippines_Football_League

10. MANTER | sudeste.csv | P-League e PFF National Men's Open Championship | Ficam como tipo selecoes. Eram campeonatos das associações regionais e provinciais da PFF, e os campeões foram seleções (NCR South, NCR-B). Os clubes e universidades que entravam não mudam o caráter do torneio.
    Fonte: https://www.rsssf.org/tablesp/philchamp.html

##### Mianmar: nomes da liga e da pirâmide

11. MANTER | sudeste.csv | Rangoon League | Fica com escopo local (06, Yangon), divisao 1, extinto, inicio vazio e fim 1994. A RSSSF só dá "Known Winners" de 1947 a 1987/88, sem início nem fim. O 1947 e o relançamento como Myanmar Premier League (1995/96) já estão na observação.
    Fonte: https://www.rsssf.org/tablesm/myanchamp.html

12. CORRIGE | sudeste.csv | Myanmar National League | nome: `Myanmar National League` → `M League`. Em ago/2026, "the MFF and MNL committees ... announce the rebranding of the Myanmar National League as the M-League"; o artigo da Wikipédia en já se chama M League. Segue o precedente da Qatar Stars League 2 e da Indian Football League (nome de hoje).
    - **Atenção:** a linha tem o slug mya-1 e é pai da Myanmar Premier League (parte decidida na junção). O parte_de da Myanmar Premier League tem de passar ao id novo.
    - Na observação, trocar "MNL / M League desde 2026-27 (မြန်မာ လိဂ်, renomeada pela MFF em ago/2026)" por "မြန်မာ လိဂ် / M League desde 2026-27 (renomeada pela MFF em ago/2026) / Myanmar National League (MNL) de 2009/10 a 2025/26", e "rebaixa para a MNL-2" por "rebaixa para a M League 2".
    - Na observação da Myanmar Premier League, trocar "substituída pela Myanmar National League em 2009" por "substituída pela Myanmar National League (hoje M League) em 2009".
    Fonte: https://en.wikipedia.org/wiki/Myanmar_National_League

13. CORRIGE | sudeste.csv | MNL-2 | nome: `MNL-2` → `M League 2`, pela mesma decisão da MFF (2026). A linha não tem slug e não é pai de nada.
    - Observação nova inteira: "MNL-2 (2013-2025/26), M League 2 desde 2026 / MNL II / MNL-2 New Holland League (patrocínio, 2013) / 2º nível, da MFF / os dois finalistas sobem para a M League / 2021 não disputada / rebaixa para o torneio amador de acesso (linha MNL-2 Promotion Amateur Club Tournament)".
    Fonte: https://en.wikipedia.org/wiki/M_League_2

14. CORRIGE | sudeste.csv | MFF Amateur League | nome: `MFF Amateur League` → `MNL-2 Promotion Amateur Club Tournament`. É o nome que o quadro da pirâmide da Wikipédia en dá ao 3º nível ("two promoted") e o que a M League 2 usa para os que subiram em 2025. "MFF Amateur League" não aparece nas fontes. A linha não tem slug e não é pai de nada.
    - Fica com divisao 3: o quadro da pirâmide dá o acesso (os dois primeiros sobem).
    - Observação nova inteira: "3º nível, torneio dos clubes amadores da MFF com acesso à M League 2 (os dois primeiros sobem) / Amateur League (o Myawady subiu dela, Wikipédia en) / a infobox da M League 2 dá 'M League Amateur' como o nível de baixo desde 2026 (a confirmar) / anos a confirmar / abaixo, as ligas de cidade e de estado (linha State and Region Leagues)".
    - fonte: https://en.wikipedia.org/wiki/M_League_2
    - A State and Region Leagues fica como está (4º nível no quadro da pirâmide, "City State Leagues"). Na observação dela, nada muda.
    Fonte: https://en.wikipedia.org/wiki/Football_in_Myanmar

##### Mianmar: as copas

15. MANTER | sudeste.csv | Aung San Shield | Fica em linha própria, separada da copa de hoje. A RSSSF conta as duas à parte (10 títulos na antiga; 13 na de hoje, "since Grand Royal Cup 2009"). A Wikipédia en (General Aung San Shield e M League Cup) não cita a copa de 1948-1984. Não há unificação.
    - Na observação, trocar "a General Aung San Shield (linha própria) retomou o nome em 2015, sem ligação oficial conhecida" por "a M League Cup (linha própria) usou o nome General Aung San Shield de 2015 a 2019, sem ligação oficial conhecida: a RSSSF conta as duas à parte".
    Fonte: https://www.rsssf.org/tablesm/myancuphist.html

16. CORRIGE | sudeste.csv | General Aung San Shield | nome: `General Aung San Shield` → `M League Cup` (nome de hoje, da MFF, desde 2026-27; o artigo da Wikipédia en se chama M League Cup). A linha não tem slug e não é pai de nada.
    - Observação nova inteira: "M League Cup desde 2026-27 (AYA Challenge Cup, patrocínio) / Grand Royal Cup (2009), MFF Cup (2010-2014, com nomes de patrocinador: Max Cement Cup, Digicel Cup, Ooredoo Cup), General Aung San Shield (GASS, 2015-2019), MNL League Cup (2024-2025) / copa nacional da MFF, com clubes da M League e da M League 2 / 2020 cancelada, sem edição de 2021 a 2023 / o campeão vai à AFC Challenge League e ao ASEAN Club Championship (antes à AFC Cup e à Mekong) / a Wikipédia en e a RSSSF põem tudo na mesma lista (13 títulos desde a Grand Royal Cup de 2009) / sem ligação oficial conhecida com a Aung San Shield antiga (1948-1984, linha própria) nem com a MFF FA Cup de 2008 (linha própria)".
    - A fonte segue a RSSSF.
    Fonte: https://en.wikipedia.org/wiki/Myanmar_National_League_Cup

17. MANTER | sudeste.csv | MFF FA Cup | Fica em linha própria, edição única de 2008. A RSSSF a separa ("FA Cup: 2008") da Grand Royal Cup de 2009.
    - A National League Cup de 2009 fica sem linha. Foi jogada em abril de 2009 pelos 8 clubes fundadores da MNL, em duas zonas, antes da 1ª temporada da liga. É o torneio de estreia da liga nova, e a RSSSF não dá o organizador (regra da pré-temporada).
    - Na observação, trocar "a RSSSF lista também uma National League Cup em 2009, da Premier League (sem linha, a confirmar)" por "a RSSSF lista também a National League Cup de abril de 2009, com os 8 clubes fundadores da MNL antes da 1ª temporada (sem linha: torneio de estreia da liga, sem organizador dado)".
    Fonte: https://www.rsssf.org/tablesm/myan09.html

##### Laos

18. MANTER | sudeste.csv | National Games Football Tournament | Fica como tipo selecoes, com inicio vazio e fim ?. A edição de 2000 conta como campeonato do país na RSSSF e no pacote lao-1. A RSSSF só dá os números das edições (5ª em 1997, 10ª em 2012), sem o ano da 1ª.
    Fonte: https://www.rsssf.org/tablesl/laoscuphist.html

19. MANTER | sudeste.csv | (campeonatos do Reino do Laos) | Sem linha nova. Nenhuma fonte dá nome nem período de campeonato antes de 1990: a RSSSF começa em 1990.
    Fonte: https://www.rsssf.org/tablesl/laoschamp.html

##### Timor-Leste

20. MANTER | sudeste.csv | Super Liga Timorense e Liga Pre | Ficam as duas, só com 2005 (a temporada 2005/06). A RSSSF só dá a "Superliga 2006" (campeão "not known") e não tem outras temporadas. A Wikipédia en dá a Liga Pre de 2005 a 2010, sem temporada nenhuma listada, e cita só a RSSSF de 2005/06. Quem foi campeão (Fima Sporting ou não) é edição, fora desta revisão.
    Fonte: https://www.rsssf.org/tableso/oosttimchamp.html

21. MANTER | sudeste.csv | (2ª divisão colonial, campeonatos distritais e Taça Timor de 2003 a 2015) | Sem linha nova. A Wikipédia en cita essas competições sem fonte. A RSSSF só tem, da colônia, o Provincial Championship (1973, 1974) e a Taça Timor (1973; duas edições entre 1966 e 1968), já nas linhas. O Campeonato Militar de Futebol de 1973 é torneio militar e fica fora.
    Fonte: https://www.rsssf.org/tableso/oosttimcuphist.html

22. MANTER | sudeste.csv | (Taça Vos Esperança, Polisi Cup, Copa ZEESM, Copa Falintil e Primeiru Ministru Cup) | Seguem fora, sem linha. A RSSSF lista a Taça Vos Esperança (2001), a Polisi Cup (2003) e a Copa ZEESM (2014, Oecusse) sem organizador nem vaga, e não lista a Copa Falintil nem o Primeiru Ministru Cup. Sem organizador conhecido, não há como dizer que são da federação.
    Fonte: https://www.rsssf.org/tableso/oosttimcuphist.html

Total: 22 decisões (8 CORRIGE, 13 MANTER, 1 PARTE; nenhuma SAI, NOVA, REPETIDA ou ABERTA).

# Frente: Leste e Pacífico (leste.csv)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc3-rev\leste\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

As decisões da junção não foram reabertas. A Enterprise e a Intercity seguem PARTE da TFPL. O Mongolian National Championship segue PARTE da Premier League. A Highest Class e o Technical Innovation Contest seguem PARTE da DPR Korea Premier Football League.

As dúvidas da conferência sobre estes países aparecem uma vez só:
- Spartakiad: decisão 7.
- Borgio Cup e MFF Cup: decisões 8 e 9.
- Copas norte-coreanas: decisões 15 a 18.
- Lagu e Amateur League: decisão 27.

Nenhuma linha TPE, MNG, PRK, MAC, GUM ou NMI se repete nos outros brutos. Nenhuma decisão muda o nome de uma linha com slug nem de um pai de parte.

**Taipé Chinesa**

1. MANTER e CORRIGE | leste.csv | National Football League Second Division | O nome fica, como tradução a confirmar. O fim fica "?". No fim da observação, acrescentar: " / a en.wikipedia (Enterprise Football League) dá acesso e rebaixamento em 1983 e de 1986 a 1995, sem nomear a divisão de baixo, e a zh.wikipedia não a cita: nome e fim seguem a confirmar". | https://en.wikipedia.org/wiki/Enterprise_Football_League

2. MANTER (sem linha) | leste.csv | título de 1967/68 (Wah Kiu Yat Po) | Fica fora: nenhuma competição foi identificada, e o pacote tpe-1 também o deixou fora. | https://www.rsssf.org/tablest/taiwan68.html

3. MANTER e CORRIGE | leste.csv | CTFA Cup | O fim fica "?". Trocar "/ última edição a confirmar" por "/ última edição conhecida: 2001 (RSSSF), fim a confirmar / a imprensa de 2025 trata a Taiwan President FA Cup (linha própria) como a volta das antigas copas adultas, sem unificação". | https://n.yam.com/Article/20250305736061

4. MANTER e CORRIGE | leste.csv | Chung Cheng Cup | O fim fica "?". Trocar "/ última edição a confirmar" por "/ última edição a confirmar (a fonte cita edições até 1986)". | https://n.yam.com/Article/20250305736061

5. MANTER (sem linha) e CORRIGE | leste.csv | Taiwan Second Division Football League | A Taiwan Men's Football Development League fica fora. Na observação, trocar "(uma Taiwan Men's Football Development League aparece na navegação da Wikipédia, a confirmar)" por "(uma Taiwan Men's Football Development League aparece só na navegação da en.wikipedia, sem página nem edição achada: fica fora)". | https://en.wikipedia.org/wiki/Taiwan_Second_Division_Football_League

6. CORRIGE | leste.csv | Intercity Football League Division B | Trocar "/ parte da Intercity Football League" por "/ divisão de baixo da Intercity Football League em 2009 (2º nível, não é parte dela)". | https://www.rsssf.org/tablest/taiwan09.html

**Mongólia**

7. CORRIGE | leste.csv | Spartakiad Football Tournament | Fim 1954, situação extinto.
   - Motivo: a RSSSF diz "it appears this was the main competition until the mid-fifties". Era entre clubes e times de instituições, e não havia outro campeonato: vale a regra da era amadora.
   - Os jogos multiesportivos que saíram antes corriam ao lado de um campeonato.
   - O corte segue a seção 3, item 3.
   - Observação nova inteira: "torneio de futebol do festival Spartakiad, criado no 25º aniversário da Revolução Popular (julho de 1946, 6 times) e jogado todo ano entre clubes e times de instituições (Hilchin, Tsereg do exército, Soyol) / a RSSSF diz que 'it appears this was the main competition until the mid-fifties', antes do 1º campeonato nacional (1955, linha Mongolian National Championship) / a linha cobre só 1946-1954, quando foi o topo de fato da era amadora / seguiu ao lado do campeonato até pelo menos 1961 (1953 e 1957-1960 não conhecidos, sem dados depois) / fica, ao contrário dos jogos multiesportivos que corriam ao lado de um campeonato (Kokutai, National Sports Festival coreano), porque não havia outro campeonato / organizador não citado". | https://www.rsssf.org/tablesm/mongchamp.html

8. MANTER e CORRIGE | leste.csv | Borgio Cup | Fica com o nome do patrocinador, o único conhecido.
   - Não é a MFF Cup com outro nome: em 2011 e 2012 as duas foram jogadas, com campeões diferentes em 2012. A RSSSF e a en.wikipedia separam as duas.
   - Se uma fonte mostrar que era torneio da cervejaria, sem a MFF, ela sai.
   - Observação nova inteira: "Borgio Tsom / copa com os clubes da liga (final de 2008 Khasiin Khulguud x Khangarid), com o nome do patrocinador, o único conhecido / a RSSSF ('the 2007 edition reportedly was the first, apparently not held since 2014') e a en.wikipedia (Mongolia Cup) a separam da MFF Cup, com títulos à parte / não é a MFF Cup com outro nome: em 2011 e 2012 as duas foram jogadas, com campeões diferentes em 2012 / organizador não citado (a confirmar se é da MFF)". | https://www.rsssf.org/tablesm/mongcuphist.html

9. CORRIGE | leste.csv | MFF Cup | Trocar "sem edição em 2013, 2014 (ver Borgio Cup), 2020 e 2021" por "sem edição em 2013 e 2014 (a RSSSF diz 'apparently not held', ver Borgio Cup, e o campeão de 2014 da en.wikipedia, Darkhan-Uul, é o da Mongolian National Cup, de seleções de província), 2020 e 2021". | https://en.wikipedia.org/wiki/Mongolia_Cup

10. CORRIGE | leste.csv | Mongolia 2nd League | Fim 2023: a última temporada é a 2023/24. Trocar "/ a RSSSF não a mostra em 2025 e 2026 e a Wikipédia dá o rebaixamento da 1st League para ela como antigo (fim a confirmar)" por "/ última temporada na RSSSF: 2023/24 / não aparece em 2024/25 nem em 2025/26, e a en.wikipedia dá o rebaixamento da 1st League para ela como 'formerly'". | https://www.rsssf.org/tablesm/mong2024.html

11. CORRIGE | leste.csv | Mongolia 1st League | Trocar "enquanto ela existiu (2019-2024)" por "enquanto ela existiu (2019 a 2023/24)". | https://www.rsssf.org/tablesm/mong2025.html

12. MANTER e CORRIGE | leste.csv | Mongolian National Amateur Cup | Fica liga de divisão 4, de 2019 a 2023, extinta. Trocar "/ edições de 2019 a 2023 na RSSSF (fim a confirmar)" por "/ edições de 2019 a 2023 na RSSSF ('serves as promotion tournament to third level', 2023) / sem edição em 2023/24 nem depois, com o fim da Mongolia 2nd League". | https://www.rsssf.org/tablesm/mong2023.html

13. MANTER e CORRIGE | leste.csv | Mongolia Super Cup | Fica ativa. Trocar "/ edições anuais de 2011 a 2024 / sem edição conhecida em 2025 e 2026 (transição do calendário, a confirmar)" por "/ edições anuais de 2011 a 2024, a última conhecida (en.wikipedia) / sem edição conhecida em 2025 e 2026, na troca do calendário da liga: fica ativa até haver notícia do fim". | https://en.wikipedia.org/wiki/Mongolia_Super_Cup

14. MANTER (sem linha) | leste.csv | Ulaanbaatar City Championship e Tiger League de 2008 | Ficam fora.
   - A liga da cidade (1955-1958) corria ao lado do campeonato nacional, sem vaga nacional.
   - A Tiger League era amadora e fora da pirâmide. | https://www.rsssf.org/tablesm/mongchamp.html

**Coreia do Norte**

15. MANTER (sem linha) | leste.csv | Mangyongdae, Paektusan, Pochonbo Torch e Osandok Prize | Ficam fora: são torneios comemorativos, "held together with the National Championship each year". | https://en.wikipedia.org/wiki/DPR_Korea_Premier_Football_League

16. MANTER e CORRIGE | leste.csv | Republic Championship | Fica como copa. No fim da observação, acrescentar: " / a RSSSF o dá como um dos dois campeonatos do ano, entre os primeiros (6) do Technical Innovation Contest ('also considered domestic cup tournament') / é o campeonato de futebol dentro dos campeonatos nacionais de todos os esportes, entre clubes, e não um festival de seleções / em 2024 a RSSSF o dá ('DPRK Championships', 'exact status of tournament unclear') ao lado da DPRK FA Cup (linha própria)". | https://www.rsssf.org/tablesn/nkorchamp.html

17. MANTER e CORRIGE | leste.csv | DPRK FA Cup | Fica em linha própria, sem parte_de. Trocar "/ a Wikipédia diz que substituiu o Republic Championship, a RSSSF dá os dois em 2024 (a confirmar)" por "/ a en.wikipedia (Football in North Korea) diz que a DPR Korean Cup 'replaced the Republican Championship', mas a RSSSF dá os dois em 2024, com campeões à parte: linhas separadas, sem unificação". | https://www.rsssf.org/tablesn/nkor2024.html

18. MANTER | leste.csv | Hwaebul Cup | Fica como copa nacional, como a tratam a AFC e a en.wikipedia. | https://en.wikipedia.org/wiki/Hwaebul_Cup

19. MANTER e CORRIGE | leste.csv | DPR Korea Football League 2 | Trocar "/ nome em inglês é tradução, ano de início a confirmar" por "/ nome em inglês é tradução (a en.wikipedia o marca 'uncertain') / ano de início a confirmar: a imprensa sul-coreana de 1990 e 1991 já falava em três divisões, e a AFC anunciou em 2016 um sistema de três divisões para 2017 (en.wikipedia, DPR Korea Football League)". | https://en.wikipedia.org/wiki/DPR_Korea_Football_League

20. MANTER e CORRIGE | leste.csv | DPR Korea Football League 3 | Fica com divisão 3. Trocar "/ nome em inglês é tradução, ano de início a confirmar" por "/ nome em inglês é tradução (a en.wikipedia o marca 'uncertain') / 3º nível do sistema de três divisões que a AFC anunciou em 2016 para 2017 (en.wikipedia, DPR Korea Football League), ano de início a confirmar". | https://en.wikipedia.org/wiki/DPR_Korea_Football_League

21. CORRIGE | leste.csv | First Class League | Fica uma linha só, com início 1946. Observação nova inteira: "campeonatos nacionais da era antiga, sem nome fixo: National Tournament (1946-1947), Championship (1948), General Category (1949-1950), Kukki (Nation) League Championship (1955), First Class League (1956-1958, a de 1957 no National Sports Festival), First Class League Cup (1959) e First Class Championship (1960) / com clubes e times de escola, de ministério e do exército / sem campeonato de 1951 a 1954 (guerra, só torneios do exército e de festival, fora do corte) / a RSSSF não diz qual era o campeonato nacional, por isso uma linha só / fora do pacote prk-1 / antecessor do Technical Innovation Contest, sem unificação conhecida". | https://www.rsssf.org/tablesn/nkor4560.html

**Macau**

22. MANTER | leste.csv | Liga de Elite | Início 1948: é o 1º campeão na RSSSF e na tabela da en.wikipedia. O nome e o slug mac-1 não mudam. | https://www.rsssf.org/tablesm/macaochamp.html

23. MANTER | leste.csv | 2ª Divisão de Macau | O início fica vazio: a RSSSF a tem desde 1999/00, e a tentativa de liga de 1926 já tinha duas divisões. | https://www.rsssf.org/tablesm/macaochamp.html

24. CORRIGE | leste.csv | 3ª Divisão de Macau | Trocar "/ na RSSSF pelo menos desde 2010 (início a confirmar)" por "/ na RSSSF pelo menos desde 2005, em séries A a J com fase final (início a confirmar)". | https://www.rsssf.org/tablesm/macao05.html

25. MANTER (sem linha) | leste.csv | Supertaça de Macau | Não existe na RSSSF nem na en.wikipedia. | https://en.wikipedia.org/wiki/Liga_de_Elite

**Guam**

26. MANTER | leste.csv | Guam Soccer League Division Three e Guam FA Cup | A Division Three só tem a edição de 2011. A GFA Cup vai de 2008 a 2019 e fica extinta. A Fall Classic e a pré-temporada seguem fora. | https://www.rsssf.org/tablesg/guamcuphist.html

27. MANTER (duas linhas) e CORRIGE | leste.csv | Guam Amateur Soccer League e G-League Lagu Division | Não são a mesma competição. Os clubes da Amateur League entraram na G-League única de 2024, e a Lagu só nasceu em 2025.
   - Na Amateur League, trocar "/ juntou-se à G-League em 2024 (Wikipédia)" por "/ em 2024 os seus clubes, menos os times reservas, entraram na G-League única (RSSSF: 'all clubs (apart from reserve sides and possibly Mosa's) admitted to new G-League for 2024 season') / sem ligação oficial com a G-League Lagu Division (2025-, linha própria)".
   - Observação nova inteira da Lagu: "Lagu Division / da GFA, 2º nível da G-League abaixo da Håya Division (linha Guam Soccer League) desde 2025, com clubes e times reservas (NAPA Rovers FC II, Guam Shipyard II) / acesso e rebaixamento com a Håya não citados na RSSSF / a G-League de 2024 teve divisão única, com os clubes da Guam Amateur Soccer League (linha própria): competição nova, sem ligação oficial com ela". | https://www.rsssf.org/tablesg/guam2023.html

**Marianas do Norte**

28. MANTER (sem linha) | leste.csv | President's Cup 2009, Yearend Football Tournament 2009 e Marcos Alonso Cup 2006/07 | Ficam fora: não há organizador nem vagas conhecidos. Se a NMIFA aparecer como organizadora, com vagas pela liga, entram como copa. | https://www.rsssf.org/tablesn/nmarianas09.html

29. MANTER e CORRIGE | leste.csv | Marianas Soccer League 2 | Fica com divisão 2. Trocar "/ em 2013/14 houve jogos entre as divisões" por "/ em 2013/14 houve jogos entre as divisões / mistura clubes e times reservas (Kanoa FC 2 e MP United FC 2 em 2025), e clubes passam de um nível ao outro (o Matansa jogou a MSL1 na Spring e a MSL2 na Fall de 2025) / fica como o 2º nível da liga da NMIFA". | https://www.rsssf.org/tablesn/nmi2025.html
