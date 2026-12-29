# Inventário: decisões das dúvidas da AFC, bloco 2 (29/12/2026)

Revisão das 98 dúvidas do bloco 2 da etapa 5 (AFC), feita por um workflow: em cada frente, um revisor decidiu as
dúvidas com fonte e um aplicador pôs as decisões no bruto da frente. O resumo está em `duvidas.md`, "Revisão das dúvidas
do bloco 2 da AFC".

# Frente: Austrália (aus.csv)

#### AFC, bloco 2: decisões das dúvidas da frente Austrália (aus.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc2-rev\aus\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção": a National Soccer League segue PARTE da A-League Men, e a NSL Premiership segue com o pai à mão.

As dúvidas da conferência sobre a Austrália são as mesmas das da frente e aparecem uma vez só:
- Australian Championship e NPL Finals Series (decisões 1 a 3);
- A-League Pre-Season Challenge Cup (decisão 4);
- Canale Cup e Queensland Cup (decisões 5 e 6);
- Capital Football Divisions 1 a 3 e NorZone (decisões 8 a 12);
- ligas da Northern NSW (decisões 13 a 15).

Conferi os outros brutos do bloco (chn-hkg, uzb-tkm, irq-jor, vie-cam, sgp-idn, golfo), o afc.csv, os do bloco 1, o conmebol-mundo.csv, o ofc.csv e o nzl.csv. Nenhuma linha AUS se repete neles.

Nenhuma decisão muda o nome de uma linha com slug (a A-League Men, aus-1) nem de um pai de parte ou de turno. O único pacote do país é o aus-1.

##### O 2º nível nacional

1. MANTER | aus.csv | Australian Championship | Fica tipo liga, divisao 2. Não ganha nível próprio.
   - A tabela da pirâmide da en.wikipedia o põe como competição adicional do nível 2 ("16 clubs – 4 groups"), ao lado das NPL. Os clubes seguem nas NPL na temporada seguinte.
   - É a fase nacional do 2º nível, com título de campeão. Não é copa aberta.
   - Na observação, trocar "a en.wikipedia o chama de 2º nível, mas os clubes seguem nas NPL estaduais (2º nível na tabela da pirâmide) e não há acesso à A-League" por "fase nacional do 2º nível no fim da temporada das NPL: a tabela da pirâmide da en.wikipedia o põe como competição adicional do nível 2, sem nível próprio, e os clubes seguem nas NPL estaduais / sem acesso à A-League / os Premiers vêm de 8 federações (o NT não manda clube) / a Football Australia quer fazer dele uma liga própria / a fase final nacional anterior foi a NPL Finals Series (2013-2019, linha própria), sem unificação".
   Fonte: https://en.wikipedia.org/wiki/Australian_Championship

2. MANTER | aus.csv | NPL Finals Series | Fica tipo liga, divisao 2. Era a fase final nacional do 2º nível, com o título de NPL Champion (como o Australian Championship hoje).
   - Na observação, depois de "o campeão ia à FFA Cup de 2015 a 2021", acrescentar " / a fase nacional de hoje é o Australian Championship (2025-, linha própria), sem unificação".
   Fonte: https://en.wikipedia.org/wiki/National_Premier_Leagues

3. MANTER | aus.csv | (níveis das NPL e de tudo abaixo) | As NPL estaduais seguem com divisao 2, e nada abaixo desce um nível.
   - A tabela da en.wikipedia dá o nível 2 às NPL e põe o Australian Championship no mesmo nível.
   - Nas infoboxes, as ligas logo abaixo das NPL aparecem como 4 e 5 "notionally". Fica a tabela da pirâmide, a mesma para todos os estados (dúvida da frente sobre a FQPL e as State Leagues).
   Fonte: https://en.wikipedia.org/wiki/Australian_soccer_league_system

##### Copas

4. SAI | aus.csv | A-League Pre-Season Challenge Cup | Sai, por ser de pré-temporada (seção 1).
   - Precedentes: a Watney Cup e a Drybrough Cup (vagas por critério da liga) e a Euro Cup maltesa (da MFA, sem convite) saíram.
   - Ser da federação e ter todos os clubes da liga não basta.
   - A frente irq-jor decide a Jordan FA Shield. Pela mesma regra, ela também deveria sair.
   Fonte: https://en.wikipedia.org/wiki/A-League_Pre-Season_Challenge_Cup

5. CORRIGE | aus.csv | Canale Cup | Só o período em que foi a copa principal do estado (seção 3, item 3).
   - fim: 2001. situacao: extinto.
   - O nome fica Canale Cup. Se virasse "Queensland Cup", o juntar a tiraria como repetida da linha Queensland Cup.
   - Observação nova inteira: "Charity Cup 1894-1920 (Challenge Cup em 1901-1902), Tristram Shield 1921-1958, Ampol Cup 1959-1991, Queensland Cup 1992-2001 / a copa principal de Queensland de 1894 a 2001 / depois virou a copa da região de Brisbane (Football Brisbane, hoje Football Queensland Metro): South East Queensland Cup 2002-2003, Premier Cup 2004-2009, Canale Cup desde 2010 (Pig 'N' Whistle Canale Cup 2017-2020, patrocinador), preliminar da FFA Cup em 2014 e 2015 / a copa estadual de hoje é a Queensland Cup (2024-, linha própria), sem unificação".
   Fonte: https://en.wikipedia.org/wiki/Canale_Cup

6. CORRIGE | aus.csv | Queensland Cup | São competições diferentes. A Queensland Cup de hoje é a copa estadual da Football Queensland, sem ligação com a Canale Cup.
   - inicio: 2024. A página da preliminar de 2024 diz que os 4 vencedores da 7ª rodada foram às semifinais da Kappa Queensland Cup. A de 2023 não cita copa estadual.
   - Na observação, trocar "início a confirmar na footballqueensland.com.au (fora do ar)" por "1ª edição achada: 2024, a confirmar na footballqueensland.com.au / não achei copa estadual de 2002 a 2023: a Canale Cup (linha própria) foi a principal até 2001".
   - fonte: https://en.wikipedia.org/wiki/2024_Australia_Cup_preliminary_rounds
   Fonte: https://en.wikipedia.org/wiki/2024_Australia_Cup_preliminary_rounds

7. MANTER | aus.csv | Gardiner Challenge Cup | Fica como está (1888-1928). A State Cup Series (1928-1944) e a State League Cup (1943-1958) seguem só na observação. Nenhuma fonte diz qual era a principal em cada ano.
   Fonte: https://en.wikipedia.org/wiki/Waratah_Cup

##### ACT e Território do Norte (sem acesso)

8. SAI | aus.csv | Capital Football Division 1 | Amadora sem acesso nem rebaixamento com a NPL Capital Football (0 subidas e 0 descidas na tabela da en.wikipedia). Sai, como as ligas das associações de NSW e SA e as Malaysian State Leagues (bloco 1).
   Fonte: https://en.wikipedia.org/wiki/Australian_soccer_league_system

9. SAI | aus.csv | Capital Football Division 2 | Pelo mesmo motivo da decisão 8.
   Fonte: https://en.wikipedia.org/wiki/Australian_soccer_league_system

10. SAI | aus.csv | Capital Football Division 3 | Pelo mesmo motivo da decisão 8.
    Fonte: https://en.wikipedia.org/wiki/Australian_soccer_league_system

11. CORRIGE | aus.csv | National Premier Leagues Capital Football | Vem das decisões 8 a 10.
    - Na observação, trocar "sem rebaixamento hoje" por "sem acesso nem rebaixamento hoje: as divisões da Capital Football State League (Division 1 a 10, amadoras) ficam de fora / se uma fonte mostrar acesso à Division One antes de 2013, a 2ª divisão entra como nível histórico".
    Fonte: https://en.wikipedia.org/wiki/Australian_soccer_league_system

12. SAI | aus.csv | NorZone Premier League | Sai pela seção 3, item 3.
    - O NT não está nas NPL e não manda clube ao Australian Championship. A NorZone não classifica para nenhum campeonato nacional.
    - Os clubes são amadores, e a liga nunca foi o topo do país (os campeões do NT são de 1984 em diante).
    - A Southern Zone Premier League (Alice Springs) também fica sem linha.
    - Consequência (não estava entre as dúvidas): a NT Australia Cup Final também sai. É copa amadora que só dá vaga na fase aberta da copa nacional, e a seção 3, item 6, diz que isso não basta. Nas copas de outros estados há clubes semiprofissionais das NPL, por isso ficam.
    - Na junção, as duas linhas NT saem. Com isso, o código `AUS;NT` fica sem uso em `subdivisoes.csv` e sai, como os códigos sem uso do bloco 5. A nota "o NT não manda clube" fica na observação do Australian Championship (decisão 1).
    Fonte: https://en.wikipedia.org/wiki/Australian_Championship

##### Northern NSW

13. CORRIGE | aus.csv | Northern League One | É o 2º degrau da região desde 1959. Não falta uma Zone Premier League entre ela e as ligas da zona.
    - inicio: 1959.
    - Observação nova inteira: "Northern Second Division 1959-1997, Northern First Division 1998-2013, Northern League One (o nome de 2014 a 2023 está a confirmar: a en.wikipedia cita NNSW State League Division 1) / Northern NSW Football / o 2º degrau da região: 2º nível até 1976, 3º desde 1977 / acesso e rebaixamento com a NPL Northern NSW voltaram em 2024 (o Premier sobe, e o 11º da NPL joga um playoff com o 2º, o 3º e o 4º) / desde 2025 o último cai para a Zone Football League One".
    - fonte: https://en.wikipedia.org/wiki/Northern_League_One
    Fonte: https://en.wikipedia.org/wiki/Northern_League_One

14. CORRIGE | aus.csv | Zone Football League One | A "Zone Premier League" é o nome antigo desta mesma liga.
    - inicio: 2011 (desde quando tem o nome de Zone Football Premier League; a era anterior fica na observação).
    - Observação nova inteira: "NNSW Interdistrict Division One até 2010 (início a confirmar), NNSW Zone Football Premier League 2011-2023, Zone Football League One desde 2024 / Newcastle Football, Macquarie Football e Hunter Valley Football (sub-federações da Northern NSW Football) / o campeão sobe direto para a Northern League One desde 2024 / 4º nível / as ligas dos 7 distritos regionais e a Northern Social League no mesmo nível não dão acesso".
    - fonte: https://en.wikipedia.org/wiki/Newcastle_Zone_League_One
    Fonte: https://en.wikipedia.org/wiki/Newcastle_Zone_League_One

15. CORRIGE | aus.csv | Zone Football League Two | O início fica em branco.
    - Observação nova inteira: "Division One da Zone Football até 2023, Zone Football League Two desde 2024 / Newcastle Football, Macquarie Football e Hunter Valley Football / sobe para a Zone Football League One / 5º nível / a Zone Football League Three (antes Division Two) é o 6º, fora do corte / início a confirmar: a divisão já existia na era da Zone Football Premier League (2011-2023)".
    - fonte: https://en.wikipedia.org/wiki/Newcastle_Zone_League_One
    Fonte: https://en.wikipedia.org/wiki/Newcastle_Zone_League_One

##### NSW antes de 1957

16. MANTER | aus.csv | NSW State Premiership | Fica separada da National Premier Leagues NSW, sem parte_de.
    - A lista de títulos da NPL NSW começa em 1957 ("since the inaugural league of 1957"). Não cita campeões de antes.
    - A liga de 1957 é da federação nova dos clubes que saíram da associação antiga. A página não diz que a Football NSW conta as duas como o mesmo campeonato.
    - O projeto não tem pacote de NSW.
    Fonte: https://en.wikipedia.org/wiki/National_Premier_Leagues_NSW

##### Tasmânia

17. CORRIGE | aus.csv | Tasmanian State Championship | O playoff foi jogado em 1910-1977, 1982-1987 e 2001-2012.
    - inicio: 1910 (a página da Football Tasmania dá 1909).
    - Observação nova inteira: "campeonato da Tasmânia decidido por playoff entre os campeões do sul (Hobart) e do norte (Launceston): 1910-1977 (sem 1915-1918 e 1940-1945), 1982-1987 (State League suspensa) e 2001-2012 (sem 2000; de 2009 a 2012 em mata-mata de 8 clubes, os 4 primeiros de cada liga regional) / topo da Tasmânia e do país (com os outros estados) até 1976 / nos anos de liga estadual, o título foi da Tasmanian State League (1978-1981 e 1988-1999) e, desde 2013, da National Premier Leagues Tasmania (linhas próprias) / a en.wikipedia põe todos os campeões estaduais numa série só, sem unificação oficial da Football Tasmania / a página da Football Tasmania dá 1909 como início / as ligas do sul e do norte têm linha própria (Southern Championship e Northern Championship)".
    - fonte: https://en.wikipedia.org/wiki/Tasmanian_soccer_championship
    Fonte: https://en.wikipedia.org/wiki/Tasmanian_soccer_championship

18. CORRIGE | aus.csv | Southern Championship | O início e o nome de hoje.
    - inicio: 1900 (infobox da en.wikipedia).
    - Na observação, trocar "Southern Premier League /" por "Southern Premier League até 2014, Southern Championship desde 2015 /".
    - Na observação, trocar "a pirâmide abaixo a confirmar / a RSSSF dá campeões da Tasmânia desde 1911 e o 1º playoff estadual é de 1909" por "sem acesso nem rebaixamento com a NPL Tasmania (0 na tabela da en.wikipedia) / abaixo, a Southern League One (linha própria), com acesso / início 1900 pela infobox da en.wikipedia, a confirmar (a RSSSF dá campeões da Tasmânia desde 1911, e o 1º playoff estadual é de 1910)".
    - Fica com divisao 3, pela tabela da pirâmide (a infobox dá 4 "notionally"). Entra pela seção 3, item 3: foi o topo do sul e, com o playoff, do país até 1976.
    - fonte: https://en.wikipedia.org/wiki/Southern_Championship
    Fonte: https://en.wikipedia.org/wiki/Southern_Championship

19. NOVA | aus.csv | Southern League One | O degrau abaixo da Southern Championship tem acesso a ela. Entra como 4º nível.
    `AUS;estadual;TAS;Southern League One;4;liga;2010;atual;ativo;Southern League 1 / Football Tasmania / o degrau logo abaixo da Southern Championship (linha própria), com acesso a ela (o campeão de 2014 subiu para 2015) e o rebaixado dela / 4º nível / a lista da en.wikipedia vai de 2010 a 2014: início e anos depois a confirmar / a tabela da pirâmide da en.wikipedia põe no 4º nível do sul a Southern Social League, sem acesso: a conferir se é outra liga;https://en.wikipedia.org/wiki/Southern_League_One_(Tasmania)`
    Fonte: https://en.wikipedia.org/wiki/Southern_League_One_(Tasmania)

20. CORRIGE | aus.csv | Northern Championship | Só a observação (o início vai na decisão 21).
    - Na observação, trocar "a pirâmide abaixo a confirmar" por "sem acesso nem rebaixamento com a NPL Tasmania (0 na tabela da en.wikipedia) / a pirâmide abaixo a confirmar (a tabela põe no 4º nível a Northern Social League, sem acesso)".
    Fonte: https://en.wikipedia.org/wiki/Australian_soccer_league_system

21. ABERTA | aus.csv | Northern Championship | O ano de início.
    - Nenhuma fonte consultada dá o início da liga do norte nem o nome de antes de 2015. A en.wikipedia não tem página dela, e a RSSSF só tem a lista estadual (desde 1911).
    - O playoff estadual começou em 1910, então a liga do norte já existia nesse ano.
    - Se uma fonte (a RSSSF da Tasmânia ou a Football Tasmania) der o ano, ele entra no inicio. Se não, o inicio fica em branco e a observação ganha "existia em 1910 (1º playoff estadual)".
    Fonte: https://en.wikipedia.org/wiki/Tasmanian_soccer_championship

##### Outros inícios e acessos

22. CORRIGE | aus.csv | Football West Amateur League Premier Division | O acesso está confirmado, então fica (é amadora, mas alimenta a pirâmide).
    - Na observação, trocar "recebe o rebaixado da State League Division 2 (infobox da en.wikipedia) / 5º nível / início e acesso a confirmar" por "amadora com acesso: o campeão pode subir à State League Division 2, e o último dela cai (em 2025 subiu o campeão Wembley Downs) / 5º nível / abaixo, a Amateur League Division 1, fora do corte / início a confirmar".
    - fonte: https://en.wikipedia.org/wiki/Football_West_Amateur_League_Premier_Division
    Fonte: https://en.wikipedia.org/wiki/Football_West_Amateur_League_Premier_Division

23. CORRIGE | aus.csv | State League 1 South Australia | Fica inicio 2006. É a 1ª temporada com campeão na lista da página.
    - Na observação, trocar "a en.wikipedia dá 2006, 2012 e 2013 como início: a confirmar" por "a en.wikipedia dá 2006 (a lista de títulos, desde 2006), 2012 (o texto) e 2013 (a infobox): fica 2006".
    Fonte: https://en.wikipedia.org/wiki/State_League_1_South_Australia

24. CORRIGE | aus.csv | Football Queensland Premier League 3 | Fica inicio 2022.
    - Na observação, trocar "início a confirmar na footballqueensland.com.au (fora do ar)" por "início 2022: as conferências regionais aparecem na en.wikipedia a partir de 2022, depois do fim da Brisbane Premier League (2021) / a confirmar na footballqueensland.com.au".
    Fonte: https://en.wikipedia.org/wiki/Football_Queensland_Premier_League

25. MANTER | aus.csv | (campeonato interestadual, série de fim de temporada dos anos 1970, Ampol Cup nacional e Pan-Pacific Championship) | Seguem fora.
    - Nenhuma fonte dá um campeonato oficial entre seleções estaduais nem a série de Sydney e Melbourne.
    - A Ampol Cup nacional era de patrocinador, e a Pan-Pacific Championship, de convite.
    Fonte: https://en.wikipedia.org/wiki/National_Soccer_League_(Australia)

Resumo: 25 decisões. 1 ABERTA (o início da Northern Championship). 1 NOVA (Southern League One, Tasmânia). Saem 6 linhas: a A-League Pre-Season Challenge Cup (pré-temporada), as Capital Football Divisions 1 a 3 (sem acesso), a NorZone Premier League e a NT Australia Cup Final (o NT não tem clube semiprofissional nem vaga num campeonato nacional; o código NT sai de subdivisoes.csv). A Canale Cup passa a terminar em 2001, e a Queensland Cup começa em 2024. O Australian Championship e a NPL Finals Series ficam liga de divisão 2: são a fase nacional do 2º nível, e as NPL seguem no 2º nível. Nenhuma parte nova. A Austrália vai de 57 para 52 competições, com 3 partes.

# Frente: China e Hong Kong (chn-hkg.csv)

#### AFC, bloco 2: decisões das dúvidas da frente China e Hong Kong (chn-hkg.csv) (29/12/2026)

Arquivo: C:\Users\guilhermecorrea\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc2-rev\chnhkg\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A Chinese Jia-A League e a Chinese National Football League continuam como partes da Chinese Super League. A Hong Kong First Division Grand Final continua com o pai à mão (Hong Kong First Division League).

As dúvidas da conferência sobre CHN e HKG são as mesmas das frentes e aparecem uma vez só:
- Shanghai Football League (decisões 1 e 2);
- Viceroy Cup (decisão 9);
- Hong Kong Premier League Committee Cup (decisão 10).

Conferi os outros brutos do bloco (aus, uzb-tkm, irq-jor, vie-cam, sgp-idn, golfo), o afc.csv, os do bloco 1 da AFC, o conmebol-mundo.csv, o ofc.csv e o rus-urs.csv. Nenhuma linha do chn-hkg.csv se repete neles. A A3 Champions Cup (afc.csv) é internacional e não colide.

Nenhuma decisão muda o nome de uma linha com slug (Chinese Super League, chn-1; Hong Kong Premier League, hkg-1). Nenhuma muda o nome de um pai de parte ou de turno. Não há pacote de copa da China nem de Hong Kong em data/coleta.

##### China

1. SAI | chn-hkg.csv | Shanghai Football League | Frente e conferência. Sai pela regra 4: liga de cidade só entra se foi o campeonato de fato do país.
   - A RSSSF diz só que Xangai e Hong Kong eram as duas grandes cidades do futebol e que "the clubs were run by and for foreigners". Os clubes chineses só entraram em 1926/27.
   - A federação chinesa (a CNAAF) tinha uma liga própria em Xangai para os times chineses (1924/25 a 1936/37). Nenhuma fonte chama a liga da Shanghai FA de campeonato da China.
   - A Wikipédia en e a RSSSF (chinachamp) começam o campeonato nacional em 1951. O pacote chn-1 também.
   - Com a saída, a subdivisão CHN SH (Xangai) fica sem uso em subdivisoes.csv e sai também. Só esta linha a usava.
   Fonte: https://rsssf.org/tablesc/china-shanghaihist.html

2. CORRIGE | chn-hkg.csv | Chinese National Football League | Vem da decisão 1. O nome não muda (é parte da Chinese Super League).
   - Na observação, depois de "topo do país", acrescentar: " / antes de 1951 não houve campeonato nacional de clubes: a liga da Shanghai FA (1907-1948, de clubes de estrangeiros) fica fora pela regra das ligas de cidade".
   Fonte: https://rsssf.org/tablesc/china-shanghaihist.html

3. MANTER | chn-hkg.csv | Chinese Inter-Sectional Football Championship | Fica, com tipo selecoes. É um campeonato entre seleções regionais do país (seção 1 do guia). A seleção South China era de Hong Kong, então ligada ao futebol chinês. O pais fica CHN.
   - CORRIGE na observação: trocar "organizador a confirmar" por "troféu Lee Hysan Cup (RSSSF, 1927-28) / organizador não achado na RSSSF".
   Fonte: https://rsssf.org/tablesc/china-sh28.html

4. MANTER | chn-hkg.csv | Chinese FA Cup e Chinese FA Cup (1956-1992) | As duas linhas ficam separadas: antecessora sem unificação oficial.
   - A RSSSF diz que as 8 edições antigas não são da série atual.
   - A Wikipédia en diz que "the current format of the FA Cup began in the 1995 season". Ela soma as edições antigas na tabela por clube, em itálico, sem dizer que a CFA as reconhece.
   - Não há pacote de copa no projeto, então a exceção dos pacotes não vale.
   - O nome com os anos entre parênteses segue o precedente do inventário (1. divisjon (1948-1951), Eerste Klasse (1950-1956)).
   - CORRIGE na observação da Chinese FA Cup (1956-1992): no fim, acrescentar " / a Wikipédia en soma esses títulos aos da série atual, em itálico, sem unificação oficial da CFA".
   Fonte: https://en.wikipedia.org/wiki/Chinese_FA_Cup

5. MANTER | chn-hkg.csv | (sem linha) futebol dos National Games | Fica fora.
   - É torneio de um evento multiesportivo, entre times de região ou de província.
   - Segue o precedente do Kokutai japonês, do National Sports Festival coreano e dos jogos multiesportivos de Vanuatu e das Ilhas Cook (revisão da Oceania).
   - Desde 1997 é sub-23 (base).
   Fonte: https://www.rsssf.org/tablesc/chinachamp.html

6. MANTER | chn-hkg.csv | (sem linha) liga de reservas da China League One | Fica fora, sem linha.
   - A zh.wikipedia só diz que a CFA planejava ("按照中国足协的计划") uma liga de reservas do 中甲 em 2012, sem edições nem regra de idade.
   - Se uma fonte mostrar edições sem limite de idade, entra como reservas, nacional, desde o 1º ano com campeão.
   Fonte: https://zh.wikipedia.org/wiki/%E4%B8%AD%E5%9B%BD%E8%B6%B3%E7%90%83%E8%B6%85%E7%BA%A7%E8%81%94%E8%B5%9B%E9%A2%84%E5%A4%87%E9%98%9F%E8%81%94%E8%B5%9B

7. MANTER | chn-hkg.csv | Chinese Super League Reserve League | Fica de 2010 a 2019. A zh.wikipedia diz "2010年恢复并取消年龄限制". De 2002 a 2008 havia limite de idade, então esses anos são base e ficam fora.
   Fonte: https://zh.wikipedia.org/wiki/%E4%B8%AD%E5%9B%BD%E8%B6%B3%E7%90%83%E8%B6%85%E7%BA%A7%E8%81%94%E8%B5%9B%E9%A2%84%E5%A4%87%E9%98%9F%E8%81%94%E8%B5%9B

8. MANTER | chn-hkg.csv | China League Two e Chinese provincial amateur leagues | Sem linha nova.
   - Nenhuma fonte dá um 3º nível nacional (丙级) antes de 1989. A China League Two já diz que foi o 2º nível de 1956 a 1988.
   - As ligas provinciais ficam numa linha só, de nível 5, com o início vazio. Cada federação começou num ano, e o conjunto alimenta a Chinese Champions League (de 2002).
   Fonte: https://zh.wikipedia.org/wiki/%E4%B8%AD%E5%9B%BD%E8%B6%B3%E7%90%83%E4%B9%99%E7%BA%A7%E8%81%94%E8%B5%9B

##### Hong Kong

9. MANTER | chn-hkg.csv | Viceroy Cup | Frente e conferência. Fica.
   - Não é torneio de promotor: era dos clubes da First Division, sem convite.
   - Era uma das "Big Four" do futebol de Hong Kong, com a liga, a FA Cup e a Senior Shield. A RSSSF a põe nas páginas das temporadas, ao lado da FA Cup e da Senior Shield.
   - A British American Tobacco era a patrocinadora. A zh.wikipedia diz que o nome mudou "由英美煙草公司以總督香煙名義冠名贊助" (pelo patrocínio com a marca Viceroy). O nome original era 職業盃 (Professional Cup).
   - O nome do patrocinador fica, por ser o único conhecido em inglês (regra das revisões anteriores).
   - CORRIGE na observação: trocar "organizador a confirmar: a Wikipédia dá a British American Tobacco, não a HKFA" por "a Wikipédia en diz 'held by British American Tobacco', a patrocinadora, mas era copa dos clubes da First Division, uma das quatro grandes (Big Four), sem convite / nome do patrocinador, o único conhecido em inglês".
   Fonte: https://rsssf.org/tablesh/hkviceroyhist.html

10. SAI | chn-hkg.csv | Hong Kong Premier League Committee Cup | Frente e conferência. Sai: é torneio de exibição.
   - A zh.wikipedia diz que a comissão da Premier League a criou "為刺激球市及增加比賽可觀性". Ela encheu a pausa da seleção na Copa da Ásia de 2023.
   - Cada time podia levar até 6 "特邀球員" (jogadores convidados), sem limite de estrangeiros. A renda foi dividida entre os 11 clubes da liga.
   - Teve edição única, de 28/12/2023 a 01/01/2024.
   - Segue o precedente dos torneios com convidados e dos torneios de preparação (revisões da Oceania e do bloco 2 da CONCACAF).
   Fonte: https://zh.wikipedia.org/wiki/%E9%A6%99%E6%B8%AF%E8%B6%85%E7%B4%9A%E8%81%AF%E8%B3%BD%E6%9C%83%E7%9B%83

11. MANTER | chn-hkg.csv | Hong Kong Reserve League | Fica.
   - Era da HKFA ("under the organisation of the Hong Kong Football Association"), com os reservas dos clubes do topo.
   - A regra de pelo menos 6 sub-20 em campo é uma cota, não um limite de idade para todos, como na Hong Kong Sapling Cup.
   Fonte: https://en.wikipedia.org/wiki/Hong_Kong_Reserve_League

12. MANTER | chn-hkg.csv | HKFA Chairman's Cup | Fica, com tipo reservas.
   - É copa nacional de reservas da HKFA ("established by HKFA in 1975"), como a KNVB Reservebeker holandesa, que já está no inventário.
   - Os times de base de 1986-87 e 1987-88 já estão na observação.
   - CORRIGE na observação: trocar "os participantes de 1975-76 a 1979-80 a confirmar" por "os reservas só entraram em 1980-81 (Wikipédia en), os participantes de 1975-76 a 1979-80 a confirmar".
   Fonte: https://en.wikipedia.org/wiki/HKFA_Chairman%27s_Cup

13. MANTER | chn-hkg.csv | (sem linha) Guangdong–Hong Kong Cup, Hong Kong–Macau Interport, Lunar New Year Cup e Hong Kong–Shanghai Inter Club Championship | Ficam fora.
   - As duas interport são jogos entre seleções de associações (HKFA, Guangdong, Macau). Não são campeonato de clubes nem de seleções regionais de um país, porque Hong Kong e Macau são federações à parte.
   - A Lunar New Year Cup é torneio de convite.
   - A Hong Kong–Shanghai Inter Club Championship é um par de clubes sem critério de vaga conhecido, como os torneios de promotor.
   Fonte: https://en.wikipedia.org/wiki/Hong_Kong%E2%80%93Shanghai_Inter_Club_Championship

Ficaram 0 ABERTA.

# Frente: Uzbequistão e Turcomenistão (uzb-tkm.csv)

#### AFC, bloco 2: decisões das dúvidas da frente Uzbequistão e Turcomenistão (uzb-tkm.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc2-rev\uzbtkm\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A dúvida da conferência sobre a PFL Cup e a League Cup (com os clubes cazaques convidados) é a mesma das notas da frente e aparece uma vez só (decisões 1 e 2). A pergunta da pré-temporada vale para a PFL Cup (decisão 1) e para a TFF Cup (decisão 13).

Conferi os outros brutos do bloco (aus, chn-hkg, irq-jor, vie-cam, sgp-idn, golfo), afc.csv, os do bloco 1 da AFC, conmebol-mundo.csv, ofc.csv, rus-urs.csv e fin-kaz.csv. Nenhuma linha de UZB ou TKM se repete neles. Nenhum deles cita uma competição uzbeque ou turcomena.

Nenhuma decisão muda o nome da Uzbekistan Super League (slug uzb-1) nem o da Ýokary Liga (slug tkm-1). Nenhuma linha da frente é pai de parte ou de turno. Os pacotes uzb-1 e tkm-1 só têm a liga desde 1992, sem os campeonatos das RSS e sem as copas.

Critérios usados (os mesmos da Europa e do bloco 1 da AFC):
- o torneio de pré-temporada sai, mesmo com organizador oficial (a Euro Cup maltesa, a Ziemas kauss letã, a Watney Cup);
- no campeonato da RSS, o nível é o da pirâmide soviética (divisao 3, o mais alto que teve), como na Ucrânia e no Cazaquistão;
- o campeonato da RSS entre equipes de cidades ganha linha `selecoes` à parte quando a fonte o separa (Ucrânia e Belarus). Ele fica na mesma linha quando a fonte não separa (Geórgia);
- regionais sem nome e sem ano numa linha só, como as ligas provinciais do Irã, as de prefeitura do Japão e as de oblast da Ucrânia.

##### Uzbequistão: copas

1. SAI | uzb-tkm.csv | Uzbekistan PFL Cup | Frente e conferência (PFL Cup x League Cup, clubes cazaques convidados, pré-temporada).
   - A ru.wikipedia diz que ela "традиционно проводился зимой (в январе или феврале)", "давая возможность многим желающим клубам провести предсезонную подготовку". A en.wikipedia diz o mesmo: "opportunity to conduct pre-season training".
   - A copa era aberta a qualquer clube, até os de campeonatos de distrito e de cidade. Teve clubes cazaques convidados em 2011 e 2012.
   - É torneio de pré-temporada. Sai pela seção 1, mesmo sendo da UzPFL e da federação, como a Euro Cup maltesa.
   - Os convites cazaques deixam de ser dúvida.
   - A nota vai para a Uzbekistan League Cup (decisão 2).
   Fonte: https://ru.wikipedia.org/wiki/Кубок_ПФЛ_Узбекистана_по_футболу

2. MANTER e CORRIGE | uzb-tkm.csv | Uzbekistan League Cup | Frente e conferência. Fica: é outra copa, jogada ao longo da temporada.
   - A RSSSF (oez2019) a dá como "first ever edition". Os 16 clubes jogaram em 4 grupos, as quartas foram em 14/08, as semifinais em 22/10 e a final em 04/12/2019.
   - A RSSSF de 2020 (oez2020) não traz League Cup. A edição de 2020 não houve.
   - Observação nova inteira: "O'zbekiston Liga kubogi / Кубок лиги / federação e UzPFL / anunciada em 26/02/2019 com 14 clubes da Super Liga e 2 da Pro Liga / fase de grupos e mata-mata ao longo da temporada (quartas em agosto, final em 04/12/2019, RSSSF), que a RSSSF dá como 1ª edição / sem edição em 2020: a RSSSF de 2020 não traz a copa, e a en.wikipedia só cita convites aceitos por quatro clubes do Quirguistão e quatro do Tajiquistão, sem resultado / a en.wikipedia a põe na mesma página da Uzbekistan PFL Cup (2010-2015 e 2019), torneio de inverno da UzPFL e da federação para a pré-temporada, aberto a qualquer clube e com clubes cazaques convidados em 2011 e 2012, que fica fora (seção 1)"
   - Os outros campos ficam (2019, 2019, extinto).
   Fonte: https://www.rsssf.org/tableso/oez2019.html

##### Uzbequistão: First League e Pro Liga B

3. MANTER | uzb-tkm.csv | Uzbekistan First League | Frente (Pro Liga B à parte?). Fica uma linha só, desde 2018.
   - A en.wikipedia diz "From 2018 to 2019 it was called Uzbekistan Pro-B League". Ela diz também "In 2020, Uzbekistan First League was reorganized into the third-ranking football championship". O "founded 2020" da infobox é a data do nome novo.
   - A RSSSF mostra a Pro Liga B abaixo da Pro Liga A em 2019 e a "Birinci Liga" no mesmo lugar desde 2020. É o mesmo 3º nível, só renomeado: a Pro Liga B não ganha linha à parte.
   - A observação já diz isso. Nada muda.
   Fonte: https://en.wikipedia.org/wiki/Uzbekistan_First_League

##### Uzbequistão: campeonatos e copas das viloyats

4. SAI | uzb-tkm.csv | Andijon viloyati chempionati, Buxoro viloyati chempionati, Farg'ona viloyati chempionati, Jizzax viloyati chempionati, Namangan viloyati chempionati, Navoiy viloyati chempionati, Qashqadaryo viloyati chempionati, Qoraqalpog'iston Respublikasi chempionati, Samarqand viloyati chempionati, Sirdaryo viloyati chempionati, Surxondaryo viloyati chempionati, Toshkent shahri chempionati, Toshkent viloyati chempionati e Xorazm viloyati chempionati | Frente. As 14 linhas saem e viram uma linha regional (decisão 5).
   - A ru.wikipedia (estrutura de 2021) só põe "Областные чемпионаты" no 5º nível, com o nome das regiões. Ela não dá nome oficial, ano nem regra de acesso.
   - Os 14 nomes em uzbeque foram montados pela frente. Pelo critério das ligas provinciais do Irã, das de prefeitura do Japão e das de oblast da Ucrânia, fica uma linha só.
   - Os 14 códigos de viloyat entraram no `subdivisoes.csv` na junção. Sem estas linhas, nenhuma linha do inventário os usa. O aplicador decide se ficam (não fazem mal) ou se saem.
   Fonte: https://ru.wikipedia.org/wiki/Система_футбольных_лиг_Узбекистана

5. NOVA | uzb-tkm.csv | Viloyat chempionatlari | Frente (decisão 4). Entra pela regra dos níveis históricos. Em 2001, a RSSSF diz que "the first stage is the regional championships": os campeões regionais iam à fase final da Second League (então o 3º nível), com acesso à First League.
   Linha: `UZB;regional;;Viloyat chempionatlari;5;liga;?;atual;ativo;Областные чемпионаты / campeonatos das 12 viloyats, da República do Caracalpaquistão e da cidade de Tashkent (14), uma linha para o conjunto / 5º nível hoje, abaixo da Uzbekistan Second League (ru.wikipedia, estrutura de 2021), sem regra de acesso nas fontes / em 2001 eram a 1ª fase da Second League (3º nível): os campeões regionais iam à fase final, a National Champions League, com acesso à First League (RSSSF oez01) / entra pela regra dos níveis históricos / nomes oficiais e anos de cada um a confirmar / abaixo, os campeonatos de distrito e de cidade (fora do corte) / as copas das viloyats ficam fora (sem fonte), e os campeões delas jogam a Uzbekistan Cup desde 2002-03 (RSSSF);https://ru.wikipedia.org/wiki/Система_футбольных_лиг_Узбекистана`
   Fonte: https://ru.wikipedia.org/wiki/Система_футбольных_лиг_Узбекистана

6. CORRIGE | uzb-tkm.csv | Uzbekistan Second League | Vem das decisões 4 e 5.
   - Na observação, trocar "abaixo dela os campeonatos dos viloyats (5º nível, linhas próprias)" por "abaixo dela os campeonatos das viloyats (5º nível, linha regional Viloyat chempionatlari)".
   Fonte: https://ru.wikipedia.org/wiki/Система_футбольных_лиг_Узбекистана

7. MANTER (fora) | uzb-tkm.csv | copas das viloyats (não listadas) | Frente. Continuam sem linha. Nenhuma fonte dá nome nem anos de alguma delas. Elas só dão vaga na Uzbekistan Cup, o que não basta: é o caso das copas de cantão da FBiH e das copas regionais montenegrinas, que saíram. A nota já está na linha nova (decisão 5) e na Uzbekistan Cup.
   Fonte: https://www.rsssf.org/tableso/oez03.html

##### Uzbequistão: campeonato e copa da RSS

8. CORRIGE | uzb-tkm.csv | Chempionat Uzbekskoi SSR | Frente (campeonato da RSS). A linha passa a começar em 1937. O campeonato de cidades de 1926-1936 ganha linha própria (decisão 9).
   - A ru.wikipedia separa os dois em tabelas à parte: o "Чемпионат городов Узбекской ССР" de 1926 a 1936 e o "Чемпионат Узбекской ССР" desde 1937. É o caso da Ucrânia (Chempionat URSR sered komand mist) e da Belarus (Chempionat BSSR sredi gorodov). Não é o da Geórgia, onde a fonte não separa.
   - Campo inicio: de `1926` para `1937`.
   - Na observação, trocar "1926-1936 entre seleções de cidades (Sbornaya Tashkenta) e desde 1937 entre clubes, na mesma lista de campeões da RSSSF / sem edição em 1931-1932, 1940-1947 e 1980" por "entre clubes desde 1937 (de 1926 a 1936, o campeonato de cidades, linha Chempionat gorodov Uzbekskoi SSR, que a RSSSF põe na mesma lista e a ru.wikipedia em tabela à parte) / sem edição de 1940 a 1947 e em 1980".
   - O nome não muda. A linha não tem slug.
   Fonte: https://ru.wikipedia.org/wiki/Чемпионат_Узбекской_ССР_по_футболу

9. NOVA | uzb-tkm.csv | Chempionat gorodov Uzbekskoi SSR | Vem da decisão 8.
   Linha: `UZB;nacional;;Chempionat gorodov Uzbekskoi SSR;;selecoes;1926;1936;intermitente;Чемпионат городов Узбекской ССР / Championship of cities of the Uzbek SSR / campeonato da RSS do Uzbequistão entre equipes de cidades (Команда города Ташкента e outras) / sem edição em 1931 e 1932 / a ru.wikipedia o lista em tabela à parte do campeonato de clubes, que começou em 1937 (linha Chempionat Uzbekskoi SSR), e a RSSSF põe os dois na mesma lista / como o Chempionat URSR sered komand mist e o Chempionat BSSR sredi gorodov;https://ru.wikipedia.org/wiki/Чемпионат_Узбекской_ССР_по_футболу`
   Fonte: https://ru.wikipedia.org/wiki/Чемпионат_Узбекской_ССР_по_футболу

10. MANTER | uzb-tkm.csv | Chempionat Uzbekskoi SSR e Chempionat Turkmenskoi SSR | Frente (o nível na pirâmide soviética). Fica divisao 3 nas duas.
    - A ru.wikipedia dá "4-й (в масштабах СССР)" nas duas. É o nível das últimas décadas.
    - Pelo campo `divisao`, numa extinta vale o mais alto que teve. Em 1948-1962, com só as classes A e B acima, era o 3º. É a mesma decisão do Chempionat URSR (bloco 3 da Europa), do Chempionat Kazakhskoi SSR e do Azərbaycan SSR futbol çempionatı.
    - As observações já dão o nível de cada época e o "4º nível" da ru.wikipedia. Nada muda.
    Fonte: https://ru.wikipedia.org/wiki/Чемпионат_Туркменской_ССР_по_футболу

11. MANTER | uzb-tkm.csv | Kubok Uzbekskoi SSR | Frente (copas das RSS). Fica com 1939-1991.
    - A ru.wikipedia confirma 1939-1991, sem edição em 1941, 1981 e 1982. Era copa de КФК: os clubes das ligas soviéticas jogavam a Copa da URSS.
    - É o caso da Kubok Kazakhskoi SSR e da Sakartvelos SSR tasi, que ficaram com o período inteiro como copa principal da república. A Kubok URSR ucraniana terminou em 1955 porque a Ucrânia tinha ao lado uma copa da RSS para os times de mestres. Não há copa assim no Uzbequistão.
    - A observação já diz isso. Nada muda.
    Fonte: https://ru.wikipedia.org/wiki/Кубок_Узбекской_ССР_по_футболу

##### Turcomenistão: campeonato e copa da RSS

12. MANTER | uzb-tkm.csv | Chempionat Turkmenskoi SSR | Frente (campeonatos das RSS). Fica uma linha só, sem linha de cidades à parte.
    - A ru.wikipedia dá o campeonato desde 1937, de КФК, e não cita edições entre equipes de cidades nem uma tabela à parte. As poucas equipes de cidade e de região estão na mesma lista de campeões da RSSSF.
    - É o caso da Geórgia (decisão 10 do bloco 5 da Europa). A observação já diz isso. Nada muda.
    Fonte: https://ru.wikipedia.org/wiki/Чемпионат_Туркменской_ССР_по_футболу

##### Turcomenistão: copas

13. SAI | uzb-tkm.csv | Turkmenistan Football Federation Cup | Frente (pré-temporada).
    - A en.wikipedia diz que ela é "generally held as a pre-season competition". Só jogam os 8 clubes da Ýokary Liga.
    - Pela RSSSF, cada edição é um torneio curto e concentrado: 17 a 27/06/2021, 27/06 a 07/07/2022 e 03 a 12/03/2026. A liga de 2026 começou em 04/04.
    - É o caso da Ziemas kauss letã (torneio de inverno dos clubes da Virslīga) e da Euro Cup maltesa (da MFA), que saíram como pré-temporada. Não é o da Kubok Pervoy ligi SSSR, que ficou porque as fases finais eram jogadas durante a temporada.
    - A nota vai para a Turkmenistan Cup (decisão 14).
    Fonte: https://en.wikipedia.org/wiki/Turkmenistan_Football_Federation_Cup

14. CORRIGE | uzb-tkm.csv | Turkmenistan Cup | Frente (início em 1992) e decisão 13. Fica com início em 1992.
    - A RSSSF põe a edição de 1992 na lista de antes da independência, mas diz que ela foi a 1ª edição oficial.
    - Na observação, trocar "a en.wikipedia e a RSSSF começam a era independente em 1993 e põem a edição de 1992 na lista da era soviética, mas a edição de 2016 foi dada como a 25ª, o que conta desde 1992 (RSSSF)" por "a RSSSF põe a edição de 1992 na lista de antes da independência, mas diz que ela foi a 1ª edição oficial, e a de 2016 teria sido a 25ª (a confirmar), o que conta desde 1992".
    - No fim, acrescentar: " / a Turkmenistan Football Federation Cup (TFF-niň Kubogy, desde 2021), torneio curto dos 8 clubes da Ýokary Liga, em geral antes da temporada, fica fora (pré-temporada, seção 1)".
    Fonte: https://www.rsssf.org/tablest/turkmcuphist.html

15. CORRIGE | uzb-tkm.csv | Kubok Turkmenskoi SSR | Frente (o limite com a copa de 1992). Os campos ficam (1936-1991). A RSSSF confirma as edições de 1936 a 1991, sem edição em 1941-1943, 1948, 1950, 1981-1986 e 1990.
    - Na observação, trocar "a RSSSF e a en.wikipedia põem a edição de 1992 na mesma lista, mas a TFF a conta como a 1ª da Turkmenistan Cup (linha própria)" por "a RSSSF põe a edição de 1992 na mesma lista, mas diz que ela foi a 1ª edição oficial da Turkmenistan Cup (linha própria)".
    Fonte: https://www.rsssf.org/tablest/turkmcuphist.html

16. CORRIGE | uzb-tkm.csv | Turkmenistan Super Cup | Frente (as edições não fecham). As duas fontes têm as mesmas 20 finais desde 2005. Elas só contam o ano de outro jeito.
    - A RSSSF rotula cada final pela temporada (só falta a de 2022). A en.wikipedia rotula pelo ano do jogo (faltam 2010 e 2023). Desde 2010, a final de cada temporada costuma ser jogada no ano seguinte.
    - Os campos ficam (2005, atual, intermitente).
    - Na observação, trocar "sem edição em 2010 e 2023 pela en.wikipedia e só em 2022 pela RSSSF (a de 2023 foi jogada em 04/12/2024)" por "a RSSSF rotula pela temporada e só não tem a de 2022, e a en.wikipedia rotula pelo ano do jogo (sem 2010 e 2023), porque desde 2010 a final de cada temporada costuma ser jogada no ano seguinte (a de 2023 em 04/12/2024)".
    Fonte: https://www.rsssf.org/tablest/turkmcuphist.html

##### Turcomenistão: divisões de baixo

17. MANTER | uzb-tkm.csv | Birinji Liga | Frente (período incerto). Ficam o início em 1993, o fim `atual` e a situação `intermitente`. A observação já dá o que as fontes têm: Second Division em 1993-1994, ano sem acesso em 2005, zonas em 2015 e temporadas sem notícia. Nenhuma fonte aberta tem a lista de temporadas. As ligas de welaýat abaixo dela não têm fonte e continuam sem linha. Nada muda.
    Fonte: https://en.wikipedia.org/wiki/Turkmenistan_First_League

18. MANTER | uzb-tkm.csv | Türkmenistan 3. Toparlar | Frente (3º nível só em 2007). Fica como está, com fim `?`.
    - A RSSSF de 2007 dá o "3. Toparlar (Third Level)" com 13 participantes, abaixo da "2. Toparlar (Second Level)". As fontes que ela cita são "Turkmenistan: Golden Age" e TMolympiad.org.
    - Está dentro do corte (3º nível). Nenhuma outra temporada local da RSSSF cita o nível.
    Fonte: https://www.rsssf.org/tablest/turkm07.html

Resumo: 18 decisões.
- Saem 16 linhas: a Uzbekistan PFL Cup e a Turkmenistan Football Federation Cup (pré-temporada) e as 14 linhas das viloyats.
- Entram 2: Viloyat chempionatlari (regional, divisao 5) e Chempionat gorodov Uzbekskoi SSR (selecoes, 1926-1936).
- Mudam 6 linhas: a Uzbekistan League Cup, a Uzbekistan Second League, o Chempionat Uzbekskoi SSR (início em 1937), a Turkmenistan Cup, a Kubok Turkmenskoi SSR e a Turkmenistan Super Cup.
- A frente vai de 32 para 18 linhas: Uzbequistão de 24 para 11, Turcomenistão de 8 para 7.
- Nenhuma parte nova. ABERTA: 0.

# Frente: Iraque e Jordânia (irq-jor.csv)

#### AFC, bloco 2: decisões das dúvidas da frente Iraque e Jordânia (irq-jor.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc2-rev\irqjor\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A Iraq Central FA Premier League continua com fim 1972.

As dúvidas da conferência sobre o irq-jor.csv aparecem uma vez só:
- o fim das ligas de Basra, Kirkuk e Mossul e da Second Division (decisões 1 a 4);
- a Jordan FA Shield (decisão 13).

Conferi os outros brutos do bloco (aus, chn-hkg, uzb-tkm, vie-cam, sgp-idn, golfo), o afc.csv, os do bloco 1 da AFC (ksa, jpn, kor, uae-qat, irn, tha-mas), o conmebol-mundo.csv, o ofc.csv e o rus-urs.csv. Nenhum deles tem linha do Iraque ou da Jordânia. Não há repetida.

Nenhuma decisão muda o nome de uma linha com slug (Iraq Stars League = irq-1, Jordanian Pro League = jor-1) nem o de um pai de parte ou de turno. A frente não tem partes.

##### Iraque: as ligas regionais (1948-1973)

1. CORRIGE | irq-jor.csv | Iraq FA Basra Premier League | Conferência. O fim passa de 1973 para 1972.
   - As ligas regionais "folded in 1973", e a liga nacional começou em 1973-74. A última temporada possível é 1972-73. Pela regra da temporada que cruza o ano, o fim é 1972, como na Iraq Central FA Premier League.
   - Na observação, trocar "rebaixamento para uma Basra Second Division (a confirmar, ver dúvidas)" por "rebaixamento para a Iraq FA Basra Second Division League (só no quadro da Wikipédia, sem anos: fica na observação da Iraq Central FA Second Division League, a linha do 2º nível) / a última temporada foi 1972-73".
   Fonte: https://en.wikipedia.org/wiki/Iraq_FA_Basra_Premier_League

2. CORRIGE | irq-jor.csv | Iraq FA Kirkuk Premier League | Conferência. O fim passa de 1973 para 1972, pelo mesmo motivo.
   - Na observação, trocar "rebaixamento para uma Kirkuk Second Division (a confirmar, ver dúvidas)" por "rebaixamento para a Iraq FA Kirkuk Second Division League (só no quadro da Wikipédia, sem anos: fica na observação da Iraq Central FA Second Division League, a linha do 2º nível) / a última temporada foi 1972-73".
   Fonte: https://en.wikipedia.org/wiki/Iraq_FA_Kirkuk_Premier_League

3. CORRIGE | irq-jor.csv | Iraq FA Mosul League | Conferência e frente (nome e fim). O fim passa de 1973 para 1972. O nome fica.
   - A Wikipédia só diz "the Mosul League was founded in 1950" e que as ligas eram regionais "up until 1973". A RSSSF não tem página dela.
   - O nome segue o das outras duas (Iraq FA Basra League e Iraq FA Kirkuk League, os nomes curtos dos artigos).
   - Na observação, trocar "sem artigo próprio: nome e fim a confirmar na RSSSF" por "sem artigo próprio nem página na RSSSF: o nome segue o das ligas de Basra e de Kirkuk / a última temporada foi 1972-73".
   Fonte: https://en.wikipedia.org/wiki/Iraq_Stars_League

4. CORRIGE | irq-jor.csv | Iraq Central FA Second Division League | Conferência e frente (2ªs divisões de Basra e de Kirkuk). O fim 1973 fica.
   - O artigo da Iraq FA Baghdad Cup (março e abril de 1974) cita "a second-tier league game" na temporada 1973-74. A 2ª divisão ainda era jogada em 1973-74, quando o topo já era a liga nacional dos institutos. O fim 1973 está certo.
   - As 2ªs divisões de Basra e de Kirkuk ficam sem linha. Só aparecem no quadro de rebaixamento da Wikipédia, sem anos. Pela regra dos níveis históricos (uma linha por nível), ficam na observação desta linha.
   - Na observação, trocar "/ extinta com as ligas regionais / fim a confirmar na RSSSF" por "/ ainda jogada em 1973-74, quando o topo já era a liga nacional dos institutos (um jogo da 2ª divisão é citado no artigo da Iraq FA Baghdad Cup) / a RSSSF não traz a 2ª divisão / as 2ªs divisões de Basra e de Kirkuk (Iraq FA Basra Second Division League e Iraq FA Kirkuk Second Division League) aparecem só no quadro de rebaixamento da Wikipédia, sem anos, e ficam nesta linha do 2º nível".
   Fonte: https://en.wikipedia.org/wiki/Iraq_FA_Baghdad_Cup

5. CORRIGE | irq-jor.csv | Iraq Central FA Premier League | Frente (Independent Baghdad Tournament). O fim (1972, decidido na junção) não muda. O torneio fica sem linha.
   - Foi da Iraq FA, de 5/03 a 14/06/1973, com 8 clubes do topo, numa edição só. Serviu para os clubes seguirem jogando depois que a liga de 1972-73 parou. Os jogadores da seleção e do time militar não jogaram. Não dava título da liga nem vaga. É torneio de ocasião.
   - Na observação, trocar "1972-73 terminada antes" por "1972-73 terminada antes (o Independent Baghdad Tournament de 1973, da Iraq FA, edição única com 8 clubes do topo e sem os jogadores da seleção, fica sem linha)".
   Fonte: https://en.wikipedia.org/wiki/Independent_Baghdad_Tournament

##### Iraque: as copas

6. CORRIGE | irq-jor.csv | Iraq FA Cup | Frente (uma linha desde 1948 ou linha própria para 1948-49). Fica uma linha só, com início 1948.
   - A Wikipédia diz "First held in the 1948–49 season for clubs and institutions, it returned in the 1975–76 season as a clubs-only competition" e põe 1948-49 na lista de finais. É a mesma copa nacional da Iraq FA.
   - A RSSSF lista essa edição à parte (Kas Al-Ittihad, "one-off event"). Isso fica na observação.
   - Na observação, trocar "torneio nacional entre os melhores de Bagdá, Kirkuk e Basra, que a RSSSF lista à parte" por "torneio nacional de clubes e instituições de Bagdá, Basra, Kirkuk e Mossul, que a Wikipédia conta como 1ª edição e a RSSSF lista à parte".
   Fonte: https://en.wikipedia.org/wiki/Iraq_FA_Cup

7. NOVA | irq-jor.csv | Casuals Cup | Frente (copas antigas: a Casuals Cup "pode ter sido o principal torneio da época"). Entra.
   - Foi o 1º campeonato do Iraque, jogado em Bagdá de 1923-24 a 1935-36. A associação de futebol de Bagdá o organizava com as autoridades britânicas e o chamava de "Baghdad Football Association Championship". Jogavam times de ministérios, escolas, quartéis e clubes, e alguns times ingleses.
   - Não havia campeonato nacional antes da Iraq FA (1948). Entra como o campeonato de fato do país na era amadora (seção 1 e regra 4).
   - Linha: `IRQ;estadual;CEN;Casuals Cup;;copa;1923;1935;extinto;Baghdad Football Association Championship / o 1º campeonato do Iraque, da associação de futebol de Bagdá com as autoridades britânicas / times de ministérios, escolas, quartéis e clubes, e alguns ingleses / de 1923-24 a 1935-36 / entra como o campeonato de fato do país antes da Iraq FA (1948) / a Prince Ghazi Cup (1931-1935), jogada ao lado dela, fica sem linha;https://www.rsssf.org/tablesi/iraqcascuphist.html`
   - O outro nome e quem organizava estão em https://assafirarabi.com/?p=52823 ("1923-1924 marked the first season of the Casuals' Cup", "The Baghdad Football Association dubbed the tournament the Baghdad Football Association Championship").
   Fonte: https://www.rsssf.org/tablesi/iraqcascuphist.html

8. MANTER | irq-jor.csv | (sem linha) as outras copas avulsas da RSSSF | Frente. Ficam fora.
   - Prince Ghazi Cup (1931-1935): o príncipe herdeiro a criou, e ela era jogada ao lado da Casuals Cup. O organizador não é conhecido. Vai só na observação da Casuals Cup.
   - Ficam fora também: Taha Al-Hashimi Cup (1938-39), Al-Quwa Al-Jawiya Cup (1939-42), Al-Wasi Cup (1940), Amanat Al-Asima Cup (1941), Palestine Cup (1942), Republics Cup (1968-69), Chief of Police Cup (1972), President's Gold Cup (1983), Al-Rasheed Tournament (1985-86), Al-Meelad Cup (1985), Farewell League Cup (1986), Al-Nasr Al-Adheem Cup (1987 e 1996), Baghdad Challenge Cup (2001 e 2005) e Baghdad Cup (2013 e 2015).
   - A RSSSF as põe em "Various Other Cup Tournaments", sem nota. Cada uma teve de uma a quatro edições, com nome de patrono, de clube, de data ou de comemoração. São torneios de ocasião ou comemorativos, e saem.
   - A Baghdad Cup de 1973-74 já tem linha (Iraq FA Baghdad Cup). A de 2013 e 2015 fica só na observação dela.
   Fonte: https://www.rsssf.org/tablesi/iraqcuphist.html

9. MANTER | irq-jor.csv | (sem linha) Kurdistan Premier League, copa, supercopa e divisões da Kurdistan FA | Frente. Ficam fora. É uma federação paralela: a FIFA e a AFC não a reconhecem, e ela não dá acesso às ligas da Iraq FA. A regra das revisões tira a federação rival sem reconhecimento.
   Fonte: https://en.wikipedia.org/wiki/Kurdistan_Premier_League

##### Jordânia

10. CORRIGE | irq-jor.csv | Jordanian First Division League | Frente (início). O início fica vazio, mas a observação ganha o ano mais antigo conhecido.
   - A página da RSSSF de 1970 já tem um rebaixado no topo ("Olympic Club ... Relegated") e um promovido ("Promoted: Al-Arabi"). O 2º nível já existia em 1970. A en.wikipedia só lista campeões desde 1995-96. Nenhuma fonte dá o ano de criação.
   - A RSSSF chama o topo de First Division, por isso chama este nível de Second Division (1999, 2001).
   - Na observação, trocar "início a confirmar (já havia rebaixamento na liga de 1988, RSSSF)" por "início a confirmar: já havia acesso e rebaixamento com o topo em 1970 (RSSSF, Jordan 1970) / a lista de campeões da Wikipédia começa em 1995-96 / Second Division na RSSSF (1999, 2001)".
   Fonte: https://www.rsssf.org/tablesj/jord70.html

11. MANTER | irq-jor.csv | Jordanian Second Division League e Jordanian Third Division League | Frente (início). O início fica vazio, e "início a confirmar" fica na observação. A RSSSF só traz o 2º nível, e a ar.wikipedia não abriu (404).
   Fonte: https://en.wikipedia.org/wiki/Jordanian_Second_Division_League

12. CORRIGE | irq-jor.csv | Jordanian Pro League | Frente (o nome Jordan Premier League). O nome da linha (jor-1) não muda.
   - Nenhuma fonte dá o nome Jordan Premier League, e a en.wikipedia não o cita. Nos títulos das temporadas, ela usa "Jordan League" até 2016-17 e "Jordanian Pro League" desde 2017-18. O pacote jor-1 dá Pro League desde 2020. A en.wikipedia cita também o nome de patrocínio "دوري «المناصير» للمحترفين" (Al-Manaseer Professional League).
   - Na observação, trocar "Jordan League desde 1944, Jordan Premier League, Jordanian Pro League desde 2020" por "Jordan League desde 1944 e depois Jordanian Pro League (desde 2017-18 nos títulos de temporada da en.wikipedia, desde 2020 no pacote jor-1: o ano fica a confirmar) / patrocínio: Al-Manaseer Professional League (دوري المناصير للمحترفين) / o nome Jordan Premier League não aparece nas fontes".
   Fonte: https://en.wikipedia.org/wiki/Jordanian_Pro_League

13. CORRIGE | irq-jor.csv | Jordan FA Shield | Conferência e frente (pré-temporada ou copa oficial?). Fica, como copa oficial. Só a observação muda.
   - A Wikipédia diz que ela é jogada "generally ... before the start of the domestic league season, featuring all the clubs from that season". A RSSSF de 2001 a chama de "Istiqlal (Independence) Championship (also known as League Shield Championship - an introduction tournament for the domestic competitions)".
   - Não é torneio de preparação como a Watney Cup, a Drybrough Cup ou a Euro Cup de Malta, que saíram. É da Jordan FA, e jogam todos os clubes do topo, sem convite. Em 2023 e 2025 foi em formato de liga.
   - Desde 2026, o campeão vai à Jordan Super Cup, que tem 4 clubes: "contested by the winners of Jordanian Pro League, the Jordan FA Cup, the Jordan Shield Cup, and the best remaining Jordanian team". Por isso fica: dá vaga numa disputa de título, como o Baghdad Championship iraquiano (vaga por posição).
   - Na observação, trocar "copa de pré-temporada da Jordan FA com os clubes do topo (League Shield em 2001 na RSSSF)" por "copa oficial da Jordan FA, jogada em geral antes da liga, com todos os clubes do topo (Istiqlal Championship ou League Shield Championship em 2001 na RSSSF, 'torneio de abertura' das competições) / não é torneio de preparação: é competição da federação, sem convite".
   - Trocar também o fim da observação, "/ em formato de liga em 2023 e 2025 / o campeão vai à Jordan Super Cup", por "/ em formato de liga em 2023 e 2025 / o campeão vai à Jordan Super Cup desde 2026 (4 clubes) / em 1999, sem Shield, houve a Late King Hussein Cup, edição única em homenagem ao rei, sem linha".
   Fonte: https://en.wikipedia.org/wiki/Jordan_Super_Cup

14. MANTER | irq-jor.csv | (sem linha) Late King Hussein Cup (1999) | Frente. Fica fora.
   - O nome na RSSSF é "Late King Hussein Cup 1999". Teve 12 clubes em 3 grupos, da 1ª e da 2ª divisão (o Fahis estava na Second Division de 1999).
   - Foi uma edição só, em homenagem ao rei, no ano em que não houve Shield nem Super Cup. Pela regra das revisões, torneio comemorativo sai. A nota vai na observação da Jordan FA Shield (decisão 13).
   Fonte: https://www.rsssf.org/tablesj/jord99.html

##### Sites

15. Sem ação | A página da ar.wikipedia da 1ª divisão jordaniana deu 404 de novo (o título está errado). Não insisti, e as outras fontes bastaram.

ABERTA: 0.

# Frente: Vietnã e Camboja (vie-cam.csv)

#### AFC, bloco 2: decisões das dúvidas da frente Vietnã e Camboja (vie-cam.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc2-rev\viecam\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". Os códigos NAMKY e BACKY ficam como estão.

A dúvida da conferência sobre a Cambodian Regional League é a mesma da frente. Ela aparece uma vez só, na decisão 1.

Conferi os outros brutos do bloco (aus, chn-hkg, uzb-tkm, irq-jor, sgp-idn, golfo), o afc.csv, os do bloco 1 da AFC, o conmebol-mundo.csv, o ofc.csv e o rus-urs.csv. Nenhuma linha VIE ou CAM se repete neles. A única competição com clubes dos dois países fora do vie-cam.csv é a Mekong Club Championship, no afc.csv (pais AFC). Ela não colide.

Nenhuma decisão muda o nome de uma linha com slug (V.League 1 é vie-1, Cambodian Premier League é cam-1) nem o de um pai de parte ou de turno. Nenhuma linha da frente é pai de uma parte da junção.

##### Camboja

1. SAI | vie-cam.csv | Cambodian Regional League | Frente e conferência (parte da League 2 ou 3º nível com acesso). Sai, sem virar parte.
   - Não é uma liga à parte. É a qualificação regional para entrar na League 2, sem título próprio.
   - Em 2016, a Wikipédia diz só que os times de cada uma das seis regiões "compete for entry" e que "the top team from each region plays in the Cambodian Second League upon qualification". Ela não chama isso de 3º nível.
   - Em 2020, a mesma entrada foi pela fase regional da Hun Sen Cup: "The winners from each of the six regions ... from Hun Sen Cup are qualified to play in Cambodian Second League".
   - Não há fonte de temporadas, de tabela ou de rebaixamento da League 2 para ela. A página Football in Cambodia só lista duas ligas.
   - Não vira PARTE, porque não dá título que conte como da League 2. É fase de acesso, como as ligas regionais da Saudi Second Division (decisão 6 da frente ksa no bloco 1) e os playoffs de acesso do Japão (decisão 13 da frente jpn). Vai para a observação da League 2 (decisão 2).
   Fonte: https://en.wikipedia.org/wiki/2020_Cambodian_Second_League

2. CORRIGE | vie-cam.csv | Cambodian League 2 | Vem da decisão 1.
   - Na observação, trocar "abaixo dela a Cambodian Regional League (linha própria)" por "fim da pirâmide: a entrada é por qualificação regional nas seis regiões (Norte, Sul, Leste, Oeste, Centro e Phnom Penh), própria em 2016 e pela fase regional da Hun Sen Cup em 2020, sem 3º nível de liga (sem linha)".
   - O resto fica (2016, atual, intermitente).
   Fonte: https://en.wikipedia.org/wiki/2016_Cambodian_Second_League

3. MANTER e CORRIGE | vie-cam.csv | Cambodian League Cup | Frente (edição depois de 2023). Fica, mas não como extinta.
   - A Wikipédia lista só 2022 e 2023 (a de 2021 foi cancelada). Ela não diz que a copa acabou, e o navbox a põe entre as copas da liga "Current".
   - Situação: trocar "extinto" por "intermitente". O fim fica 2023 (a última edição).
   - Na observação, trocar "edições em 2022 e 2023, sem edição conhecida depois (a confirmar)" por "edições em 2022 e 2023, sem edição conhecida depois e sem anúncio de fim (a Wikipédia ainda a lista entre as copas atuais, a confirmar)".
   Fonte: https://en.wikipedia.org/wiki/Cambodian_League_Cup

4. MANTER | vie-cam.csv | (sem linha) FFC Cup e FFC Challenge Cup | Frente. Ficam fora.
   - Só aparecem no navbox da Wikipédia e na página Football in Cambodia, sem artigo, sem anos e sem organizador.
   - Entram quando houver uma fonte com o período.
   Fonte: https://en.wikipedia.org/wiki/Football_in_Cambodia

5. MANTER | vie-cam.csv | Cambodian National Championship (1965) | Frente (outras edições antes de 1975). Fica como está.
   - A RSSSF só conhece a de 1965 e deixa 1966 a 1981 em branco. O fim "?" já diz isso.
   - Fica separada da Cambodian Premier League, que o pacote cam-1 conta só desde 1982. É antecessora sem ligação oficial (seção 4).
   Fonte: https://www.rsssf.org/tablesc/cambod65.html

##### Vietnã: pirâmide nacional

6. CORRIGE | vie-cam.csv | V.League 2 | Frente (os anos de 1997 a 1999/00 da Second Division). Esses anos vão para a V.League 2.
   - A Wikipédia vi da V.League 1 diz que a nova hạng Nhất de 2000 foi "chuyển đổi từ giải hạng Nhì Quốc gia" (convertida da Hạng Nhì). É a mesma competição com outro nome, e não uma antecessora.
   - A Wikipédia en da V.League 2 põe a "National Second Division" de 1997-2000 na própria lista de resultados e na infobox.
   - É o mesmo critério da V.League 1, que já fica com os anos de 1997 a 1999/00 com o nome hạng Nhất.
   - Início: trocar 2000 por 1997.
   - Na observação, trocar "criada em 2000/01 com a profissionalização, pela conversão da Second Division (2º nível 1997-2000, linha própria, Wikipédia vi da V.League 1)" por "Giải bóng đá hạng Nhì Quốc gia (National Second Division, 1997-2000, o 2º nível), que a VFF converteu na nova First Division em 2000/01, com a profissionalização (Wikipédia vi da V.League 1, a Wikipédia en a põe na lista de resultados)".
   - Na observação, trocar "a Wikipédia en põe a A2 (1980-1989), a A1 (1990-1996) e a Second Division (1997-2000) como antecessoras (linhas próprias, sem unificação oficial)" por "a Wikipédia en põe a A2 (1980-1989) e a A1 (1990-1996) como antecessoras (linhas próprias, sem unificação oficial)".
   Fonte: https://vi.wikipedia.org/wiki/Gi%E1%BA%A3i_b%C3%B3ng_%C4%91%C3%A1_V%C3%B4_%C4%91%E1%BB%8Bch_Qu%E1%BB%91c_gia_Vi%E1%BB%87t_Nam

7. CORRIGE | vie-cam.csv | Vietnamese Second Division | Vem da decisão 6. Fica só com o 3º nível.
   - Início: trocar 1997 por 2001. A temporada de 2000 da Hạng Nhì (final em 26/07/2000) ainda escolheu os times da nova First Division. A de 2001 é a primeira só do 3º nível (a confirmar).
   - Na observação, trocar "2º nível de 1997 a 1999/00 e 3º desde 2000/01" por "3º nível desde 2001".
   - Na observação, trocar "a VFF converteu a de 1997-2000 na nova First Division (V.League 2) em 2000, mas a Wikipédia vi segue a lista de temporadas desde 1997" por "a Hạng Nhì de 1997 a 2000 (2º nível) foi convertida pela VFF na nova First Division e conta na V.League 2 (linha própria), embora a Wikipédia vi liste as temporadas da Hạng Nhì desde 1997 / a infobox da Wikipédia vi dá fundação em 1999".
   Fonte: https://vi.wikipedia.org/wiki/Gi%E1%BA%A3i_b%C3%B3ng_%C4%91%C3%A1_h%E1%BA%A1ng_Nh%C3%AC_Qu%E1%BB%91c_gia_Vi%E1%BB%87t_Nam

8. CORRIGE | vie-cam.csv | National A1 League (1990-1996) | Vem da decisão 6. Só a observação muda.
   - Trocar "substituída pela Second Division em 1997" por "substituída em 1997 pela Hạng Nhì (o 2º nível de 1997 a 2000, que conta na V.League 2)".
   Fonte: https://en.wikipedia.org/wiki/V.League_2

9. MANTER | vie-cam.csv | Vietnamese Third Division | Frente (início). Fica 2002.
   - A Wikipédia vi lista a 1ª temporada em 2002 (Hà Tĩnh, Khách sạn Khải Hoàn e Bến Tre sobem), embora a infobox diga fundada em 2005.
   - O quadro da Wikipédia en põe uma "National Third Division" no 3º nível em 1997-2000. Mas os links do quadro são inconsistentes, e não há temporada antes de 2002. A nota "a confirmar" da observação fica.
   Fonte: https://vi.wikipedia.org/wiki/Gi%E1%BA%A3i_b%C3%B3ng_%C4%91%C3%A1_h%E1%BA%A1ng_Ba_Qu%E1%BB%91c_gia_Vi%E1%BB%87t_Nam

10. MANTER | vie-cam.csv | National A1 League (1990-1996), National A2 League e National B League | Frente (edições a confirmar na RSSSF). Ficam como estão.
   - A existência e o nível estão nos quadros de 1980-1989 (A1, A2, B) e de 1990-1996 (Elite, A1, A2, B) da Wikipédia en. Estão também na lista de resultados da V.League 2 (A2 1980-1989, A1 1990-1995). As edições são trabalho da coleta.
   Fonte: https://en.wikipedia.org/wiki/Vietnamese_football_league_system

11. MANTER | vie-cam.csv | (sem linha) Dunhill Cup | Frente. Fica fora.
   - A RSSSF dá só 1998 e 1999: mata-mata de quatro clubes, sem organizador e sem dizer como os quatro foram escolhidos.
   - O nome é o de uma marca de cigarros. A série Dunhill no Vietnã era de torneios amistosos: a de seleções de 1999 é "a friendly international football tournament ... the last edition of the Dunhill friendly tournaments".
   - Sem a VFF como organizadora, é torneio de promotor e sai (regra dos torneios com convidados ou de promotor).
   Fonte: https://rsssf.org/tablesv/viet98.html

12. MANTER | vie-cam.csv | V.League 1 e Cambodian Premier League | Frente (playoffs e fases finais sem linha de turno). Ficam na observação, sem linha.
   - Não tinham nome nem vida à parte da liga. São fases de uma liga, sem título à parte, como os playoffs da J.League (decisão 13 da frente jpn no bloco 1).
   Fonte: https://www.rsssf.org/tablesc/cambodchamp.html

##### Vietnã: o Norte e o Sul (1950-1979)

13. MANTER | vie-cam.csv | North Vietnam National Class A League e South Vietnam Division of Honour | Conferência (competições do Norte e do Sul). Ficam com pais VIE, escopo regional e divisao 1.
   - O Norte era a República Democrática do Vietnã, o mesmo Estado de hoje. Não é um país extinto à parte, como a GDR.
   - O Sul era outro Estado. Mas a RSSSF põe o campeonato dele entre as páginas do Vietnã (tablesv), e a Wikipédia vi o chama de antecessor da liga nacional. Um código à parte só para 4 linhas não ajuda o Guilherme a achá-las.
   - A divisao 1 é a do topo de cada um. O pacote vie-1 não as conta, e a observação já diz isso.
   Fonte: https://www.rsssf.org/tablesv/vietzchamp.html

14. MANTER | vie-cam.csv | North Vietnam National Class A League | Frente (a Hồng Hà League como outro nome). Fica uma linha só, de 1955 a 1979.
   - A Wikipédia vi diz que a liga continuou com o nome Giải bóng đá Hồng Hà por quatro anos, de 1976 a 1979 (campeões Quân đội e Quân khu Thủ đô).
   Fonte: https://vi.wikipedia.org/wiki/Gi%E1%BA%A3i_b%C3%B3ng_%C4%91%C3%A1_H%E1%BA%A1ng_A_mi%E1%BB%81n_B%E1%BA%AFc

15. MANTER | vie-cam.csv | Cửu Long League e Trường Sơn League | Frente. Ficam em linhas próprias.
   - A Wikipédia vi da V.League 1 diz que, depois da reunificação, havia "miền Bắc với giải Hồng Hà, miền Trung với giải Trường Sơn và miền Nam với giải Cửu Long". Os três foram fundidos na A1 nacional de 1980.
   - A liga A1 da Cidade de Ho Chi Minh (1977-1979) fica sem linha. É liga de cidade, e a RSSSF dá os campeões do Sul de 1976 a 1979 como da Cửu Long. A nota da observação da Cửu Long fica.
   Fonte: https://www.rsssf.org/tablesv/vietchamp.html

16. CORRIGE | vie-cam.csv | North Vietnam National Class B League | Frente (início e acesso). Fica, com o início vazio.
   - A Wikipédia vi da Hạng A diz que o rebaixamento ia para a "Giải bóng đá Hạng B miền Bắc". Isso confirma o 2º nível. Nenhuma fonte dá o ano de início: o quadro da Wikipédia en só põe "since 1955" na Class A.
   - Início: trocar 1955 por vazio.
   - Na observação, trocar "2º nível do Vietnã do Norte, abaixo da Class A, desde 1955" por "2º nível do Vietnã do Norte, abaixo da Class A, que rebaixava para ela (Wikipédia vi da Hạng A miền Bắc) / início não conhecido".
   Fonte: https://vi.wikipedia.org/wiki/Gi%E1%BA%A3i_b%C3%B3ng_%C4%91%C3%A1_H%E1%BA%A1ng_A_mi%E1%BB%81n_B%E1%BA%AFc

17. MANTER | vie-cam.csv | North Vietnam National Class C League, South Vietnam First Division e South Vietnam Second Division | Frente (início e acesso no Sul). Ficam como estão, uma linha por nível.
   - A Wikipédia vi da Division of Honour diz que os rebaixados iam para a "Giải bóng đá Hạng Nhất miền Nam". Isso confirma o acesso no Sul. Ela não dá anos para a First nem para a Second Division.
   - A Class C e a Second Division do Sul só estão no quadro da Wikipédia en. Ficam com o "a confirmar" da observação, pela regra dos níveis históricos (uma linha por nível, até o 5º).
   Fonte: https://vi.wikipedia.org/wiki/Gi%E1%BA%A3i_b%C3%B3ng_%C4%91%C3%A1_V%C3%B4_%C4%91%E1%BB%8Bch_Danh_d%E1%BB%B1_mi%E1%BB%81n_Nam

18. MANTER | vie-cam.csv | South Vietnam Cup | Frente (nome e período). Fica como está.
   - A RSSSF diz: "Customs won the 1962 cup by defeating E.M.G. 2-0 in a final replay" e "E.M.G. had won the cup in 1961 for the fifth time in succession (so presumably in every year from 1957 to 1961)". O início presumido de 1957 e o nome descritivo ficam, com a nota.
   - Nem a página do Sul na RSSSF nem a Wikipédia vi da Division of Honour citam a copa pelo nome.
   Fonte: https://www.rsssf.org/tablesv/vietcuphist.html

##### Vietnã: a era colonial

19. MANTER | vie-cam.csv | Championnat de Cochinchine | Frente (fim). Fica com fim "?".
   - A RSSSF só tem campeões até 1936. A Wikipédia vi diz que a Division of Honour o substituiu quando o Estado do Vietnã entrou na União Francesa, com a 1ª temporada em 1950/51. Não há fonte de edições entre 1937 e 1949.
   Fonte: https://vi.wikipedia.org/wiki/Gi%E1%BA%A3i_b%C3%B3ng_%C4%91%C3%A1_V%C3%B4_%C4%91%E1%BB%8Bch_Danh_d%E1%BB%B1_mi%E1%BB%81n_Nam

20. MANTER | vie-cam.csv | Championnat du Tonkin e Coupe du Tonkin | Frente (período). Ficam como estão.
   - A RSSSF tem campeões do Tonkin de 1939/40 a 1942/43 e só a copa de 1939/40. Os dois entram pela regra das subdivisões que foram o topo do país (não havia campeonato da Indochina).
   Fonte: https://www.rsssf.org/tablesv/vietchamp.html

21. MANTER | vie-cam.csv | (sem linha) outras copas coloniais da RSSSF | Frente (achado na revisão). Ficam fora.
   - A Coupe des Leaders e a Coupe de l'Ouest (anos 1920-1930) só têm o nome, sem anos nem organizador.
   - A Coupe Maréchal Pétain (1943, um dia só, em Saigon) é comemorativa. A Coupe Veuve Clicquot (anos 1950) leva o nome de uma marca. A Coupe du Président Trần Hữu (1952) foi entre as seleções do Vietnã do Sul e do Camboja.
   Fonte: https://www.rsssf.org/tablesv/vietcuphist.html

ABERTA: nenhuma.

# Frente: Singapura e Indonésia (sgp-idn.csv)

#### AFC, bloco 2: decisões das dúvidas da frente Singapura e Indonésia (sgp-idn.csv) (29/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc2-rev\sgpidn\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". A FAS Premier League segue PARTE da Singapore Premier League. A Liga Indonesia Premier Division e a Galatama seguem PARTES da Super League.

Três dúvidas da conferência são as mesmas das frentes e aparecem uma vez só:
- Perserikatan x Galatama (decisão 13);
- Indonesian Premier League (decisão 14);
- período do Dutch East Indies Championship (decisão 11).

Conferi os outros brutos do bloco (aus, chn-hkg, uzb-tkm, irq-jor, vie-cam, golfo), o afc.csv, os do bloco 1 (ksa, jpn, kor, uae-qat, irn, tha-mas), o conmebol-mundo.csv, o ofc.csv e o rus-urs.csv. Nenhuma linha do sgp-idn.csv se repete neles. A Malaysia Cup (tha-mas.csv), com Singapura até 1994 e em 2012-2015, é da Malásia e não colide. As duas FAM-FAS de 2005 estão no afc.csv.

Nenhuma decisão muda o nome de uma linha com slug (Singapore Premier League = sgp-1, Super League = idn-1) nem o de um pai de parte.

Fontes de base: as páginas da RSSSF já baixadas pelo projeto em data/coleta/sgp-1/rsssf e data/coleta/idn-1/rsssf (singchamp, singhist, indochamp, indoamchamp e as temporadas indo79 a indo94) e a Wikipédia en guardada em data/coleta/sgp-1/wikipedia/en_snfl.txt e data/coleta/idn-1/wikipedia/en_lpi.txt.

##### Singapura: a copa da federação

1. NOVA | sgp-idn.csv | Singapore Amateur Football Association Challenge Cup | A copa antiga ganha linha própria.
   - A RSSSF lista a SAFA Challenge Cup (1892-1964), a FAS President's Cup (1968/69-1992) e a Singapore FA Cup (desde 1994) uma depois da outra, sem dizer que uma é a outra renomeada.
   - A Wikipédia en diz "first played in 1892", mas cita a RSSSF, que não liga as copas. A FAS não unificou nada.
   - Pela regra da seção 4, antecessora sem unificação oficial fica separada.
   - Linha: `SGP;nacional;;Singapore Amateur Football Association Challenge Cup;;copa;1892;1964;extinto;SAFA Challenge Cup / da Singapore Football Association e, desde 1929, da Singapore Amateur Football Association / a copa principal dos clubes de Singapura na era colonial / sem edição em 1915-1916, 1918-1919 e 1942-1946 / 1965-1967 sem edição conhecida (a RSSSF diz que provavelmente não houve) / antecessora da FAS President's Cup, sem unificação: a Wikipédia en a trata como o começo da Singapore FA Cup, a RSSSF a lista à parte;https://www.rsssf.org/tabless/singcuphist.html`
   Fonte: https://www.rsssf.org/tabless/singcuphist.html

2. NOVA | sgp-idn.csv | FAS President's Cup | A copa de 1968-1992 ganha linha própria.
   - A RSSSF diz que a edição de 1968/69 (final em 11/01/1969) foi a primeira. Em 1993 não houve.
   - A Wikipédia en dá o nome President's Cup de 1968 a 1998. A RSSSF já chama a copa de 1994-1998 de Singapore FA Cup. Fica a RSSSF.
   - Linha: `SGP;nacional;;FAS President's Cup;;copa;1968;1992;extinto;Football Association of Singapore President's Cup / FAS / a copa principal do país depois da SAFA Challenge Cup (linha própria) / 1ª edição 1968/69, com a final em 11/01/1969 / sem edição em 1993 / sucedida pela Singapore FA Cup em 1994 (linha própria), sem unificação oficial: a Wikipédia en trata as três como a mesma copa e dá o nome President's Cup até 1998, a RSSSF as lista à parte;https://www.rsssf.org/tabless/singcuphist.html`
   Fonte: https://www.rsssf.org/tabless/singcuphist.html

3. CORRIGE | sgp-idn.csv | Singapore FA Cup | Vem das decisões 1 e 2.
   - inicio: 1994 (era 1892). fim e situação ficam (atual, intermitente).
   - observacao, texto novo inteiro: `FAS / Singapore FA Cup desde 1994 / 1996-1998 só clubes da S.League, desde 1999 dos clubes da SFL e da IWL (2º a 4º níveis), com os times da Prime League em 2006-2017 / a RSSSF lista a FA Cup de 2001 em diante como continuação da Singapore FA Cup de 1994-1998 (1999 e 2000 não estão na lista dela) / sem edição em 2020-2022 e 2024 / antecessoras sem unificação oficial: a Singapore Amateur Football Association Challenge Cup (1892-1964) e a FAS President's Cup (1968-1992), linhas próprias (a Wikipédia en trata as três como a mesma copa, a RSSSF não) / patrocínio: Singapore Pools (1996-2017)`
   - fonte: trocar por https://www.rsssf.org/tabless/singcuphist.html
   Fonte: https://www.rsssf.org/tabless/singcuphist.html

##### Singapura: a liga da era amadora e as divisões de baixo

4. CORRIGE | sgp-idn.csv | FAS League | O nome fica. É o que a Wikipédia en usa ("The FAS League remained amateur until the 1970s"). A RSSSF a chama só de "Football League", e a liga levava o nome de cada entidade. Não há nome oficial melhor.
   - Na observação, trocar "liga sênior da era amadora, o topo do país antes da NFL" por "Football League na RSSSF, FAS League na Wikipédia en (nome sem uso oficial: a liga levava o nome de cada entidade) / liga sênior da era amadora, o topo do país antes da NFL / com Second Division desde 1921 e Third Division desde 1932 (linhas próprias), com acesso e rebaixamento".
   - Trocar também "em 1974 tinha três divisões e 118 times, reduzidos a 30 na NFL de 1975" por "em 1975 a FAS refez a estrutura de 118 times numa NFL de três divisões com 30 times".
   Fonte: https://www.rsssf.org/tabless/singhist.html

5. NOVA | sgp-idn.csv | FAS League Second Division | O 2º nível da era amadora entra com uma linha (regra dos níveis históricos).
   - A RSSSF tem tabelas de First Division e Second Division desde 1921 (a de 1913 ainda é tabela única) e notas de acesso e rebaixamento (1959, 1963, 1964).
   - Linha: `SGP;nacional;;FAS League Second Division;2;liga;1921;1974;extinto;Second Division, Division 2 / 2ª divisão da liga sênior da era amadora (ver FAS League) / da Singapore Football Association, da Singapore Amateur Football Association e da FAS / 2º nível de 1921 a 1974, às vezes em dois grupos (A e B), com acesso e rebaixamento / 1921 é o 1º ano com a divisão na RSSSF, que tem tabelas até 1964 / o fim é o da liga antiga, refeita na NFL em 1975 (ver Singapore Football League Division Two);https://www.rsssf.org/tabless/singhist.html`
   Fonte: https://www.rsssf.org/tabless/singhist.html

6. NOVA | sgp-idn.csv | FAS League Third Division | O 3º nível da era amadora entra com uma linha.
   - A RSSSF tem a Third Division desde 1932 (às vezes em grupos A, B e C), e a última tabela dela é a de 1958. Em 1961 e 1964 só há Division One e Division 2. Por isso o fim fica "?".
   - Linha: `SGP;nacional;;FAS League Third Division;3;liga;1932;?;extinto;Third Division, Division 3 / 3ª divisão da liga sênior da era amadora (ver FAS League) / da Singapore Amateur Football Association e da FAS / 3º nível, às vezes em grupos (A, B e C) com final, com acesso à Second Division / a RSSSF a tem de 1932 a 1958, e em 1961 e 1964 só lista duas divisões: fim a confirmar;https://www.rsssf.org/tabless/singhist.html`
   Fonte: https://www.rsssf.org/tabless/singhist.html

7. CORRIGE | sgp-idn.csv | National Football League Division Three | O período fica (1975-2013). A observação é refeita.
   - A Wikipédia en diz: "Division Three continued until 1987. When the FAS Premier League was formed in 1988, NFL Division Three ceased to exist". E também: "Between 1999 and 2013, NFL Division 3 was re-created in certain years as the fourth tier".
   - observacao, texto novo inteiro: `NFL Division Three / FAS / 3º nível de 1975 a 1987, extinta com a criação da FAS Premier League em 1988 / recriada em alguns anos de 1999 a 2013 como 4º nível, acima da Island Wide League (sem registro em 2002-2003) / não disputada desde 2013`
   Fonte: https://en.wikipedia.org/wiki/Singapore_Football_League

8. CORRIGE | sgp-idn.csv | Island Wide League | Fica, com divisão 4. Foi o 5º nível nos anos em que houve a NFL Division Three (1999-2013), e por isso fica pela regra.
   - Na observação, trocar "4º nível hoje (5º enquanto houve a NFL Division Three, até 2013)" por "formalizada em 1987 / 4º nível hoje e de 1987 a 1998 (5º nos anos de 1999 a 2013 em que houve a NFL Division Three)".
   Fonte: https://en.wikipedia.org/wiki/Singapore_Football_League

##### Singapura: reservas

9. CORRIGE | sgp-idn.csv | Prime League | Fica como reservas. Nenhuma fonte dá limite de idade geral (como a Qatar Stars League 3 e a R League no bloco 1).
   - A Wikipédia en diz: "the reserve and youth team football league of Singapore's S.League". O único limite é o do estrangeiro, de 18 a 21 anos.
   - Na observação, trocar "sem limite de idade geral na Wikipédia en (só o estrangeiro de 18 a 21 anos), a confirmar / extinta em 2018" por "nenhuma fonte dá limite de idade geral (a Wikipédia en só limita o estrangeiro, de 18 a 21 anos): fica como reservas, e sai se uma fonte mostrar limite sub-23 ou menor / abolida em 2018".
   Fonte: https://en.wikipedia.org/wiki/Prime_League

10. MANTER | sgp-idn.csv | Singapore Premier League 2 | Fica como reservas. Ela não tem teto de idade: só exige 4 sub-23 entre os 6 locais em campo. Base, no projeto, é a liga com limite de idade, e esta não tem.
    Fonte: https://en.wikipedia.org/wiki/Singapore_Premier_League_2

##### Indonésia: era colonial e Perserikatan

11. CORRIGE | sgp-idn.csv | Dutch East Indies Championship | Frente e conferência. O período 1914-1950 fica, e o tipo selecoes também.
    - Pela RSSSF, os N.I.V.B./N.I.V.U. Stedenwedstrijden vão de 1914 a 1950. Não houve edição em 1942 (abandonada), 1943-1945 e 1946. Em 1949-1950 foram da V.U.V.S.I./I.S.N.I.S. A RSSSF a chama de "the main competition on Java during the colonial era".
    - Cada associação de cidade (bond) mandava uma seleção dos seus clubes, e esses bonds não viraram os clubes de hoje. Na Perserikatan, as associações viraram os clubes (Persija, Persib...), que contam esses títulos. Por isso a Perserikatan segue como liga (decisão 13).
    - Na observação, trocar "/ a Wikipédia en dá 1914-1950 na tabela e 1914-1930 no texto: período a confirmar na RSSSF" por "/ de 1914 a 1950 pela RSSSF, sem edição em 1942 (abandonada), 1943-1945 e 1946 / em 1949 e 1950 pela V.U.V.S.I./I.S.N.I.S., dissolvida em 1951 com a volta da PSSI / tipo selecoes: cada bond mandava uma seleção dos seus clubes, e os bonds não viraram os clubes de hoje / a RSSSF dá a Perserikatan como a sucessora direta (linha própria, sem unificação)".
    - fonte: trocar por https://www.rsssf.org/tablesi/indiechamp.html
    Fonte: https://www.rsssf.org/tablesi/indiechamp.html

12. CORRIGE | sgp-idn.csv | Perserikatan | Vem da decisão 13 e da regra da temporada que cruza o ano.
    - fim: 1993 (era 1994). A última edição foi a de 1993/94, como na Galatama (fim 1993).
    - Na observação, trocar "Kejurnas PSSI (1951-1979), Divisi Utama PSSI (1980-1994)" por "Kejurnas PSSI (1951 a 1975-78), Kejurnas Utama PSSI (1978/79), Divisi Utama PSSI (1980 a 1993/94)".
    - Trocar "1930 não oficial" por "1930 e 1950 não oficiais para a PSSI".
    - No fim da observação, juntar: "/ a RSSSF soma os títulos dela aos da Galatama, da liga profissional e da LPI na contagem desde a independência: de 1979 a 1994 houve dois campeonatos nacionais em paralelo / fica sem parte_de, porque o pacote idn-1 conta só a Galatama".
    Fonte: https://www.rsssf.org/tablesi/indoamchamp.html

13. MANTER | sgp-idn.csv | Galatama | Conferência. O paralelismo de 1979 a 1994 é de propósito. A RSSSF o confirma: "For the periods 1979-1994 and 2011-2013, this means two championships existed in parallel".
    - A Galatama segue PARTE da Super League (decidida na junção).
    - A Perserikatan segue separada, com divisão 1 e tipo liga. Ela era o campeonato principal da PSSI desde 1951 (o único até 1979) e tinha acesso e descenso desde 1978/79. Os clubes dela entraram no topo da Liga Indonesia em 1994.
    - Não abro linha para a Kejurnas Antarklub Amatir Perserikatan (1980-1995). É um campeonato amador de clubes, ao lado do topo, e fica fora (seção 1).
    Fonte: https://www.rsssf.org/tablesi/indochamp.html

##### Indonésia: LPI

14. CORRIGE | sgp-idn.csv | Indonesian Premier League | Frente e conferência. Fica como liga de divisão 1, sem parte_de.
    - A PSSI a reconheceu como a liga oficial em 2011/12 e 2013 (RSSSF: "officially sanctioned by the PSSI for the 2011/12 and 2013 seasons"). A Wikipédia en diz que ela "replaced Indonesia Super League (ISL) as the highest-level football league".
    - O pacote idn-1 conta a ISL. A RSSSF trata a LPI como liga rebelde e a ISL como o topo contínuo, mas soma o título da LPI na contagem desde a independência. Não houve unificação, e ela fica separada, como a Perserikatan.
    - Em 2011 o nome era outro: a Liga Primer Indonesia, rebelde, era de outra empresa (PT Liga Primer Indonesia). A RSSSF põe as duas numa lista só, e fica uma linha.
    - Na observação, trocar "Liga Prima Indonesia (LPI) / PT Liga Prima Indonesia Sportindo (LPIS) / em 2011 liga rebelde, sem a PSSI, abandonada" por "Liga Primer Indonesia em 2011 (liga rebelde, sem a PSSI, da PT Liga Primer Indonesia, abandonada), Liga Prima Indonesia (IPL) em 2011/12 e 2013, da PT Liga Prima Indonesia Sportindo (LPIS) / a RSSSF lista as duas como uma liga só (LPI, 2011-2013)".
    - No fim da observação, juntar: "/ fica sem parte_de: sem unificação, e a RSSSF a trata como liga rebelde, embora some o título dela na contagem desde a independência".
    Fonte: https://www.rsssf.org/tablesi/indochamp.html

##### Indonésia: divisões de baixo da era Galatama e Perserikatan

15. CORRIGE | sgp-idn.csv | Perserikatan First Division | Anos conferidos na RSSSF.
    - A temporada 1978/79 foi "the first season in which the championship was divided into two divisions" (RSSSF, indo79). A última Divisi Satu foi a de 1993, na temporada 1993/94 (RSSSF, indo94).
    - inicio fica 1978. fim: 1993 (era 1994).
    - Na observação, trocar "anos a confirmar na RSSSF" por "1978/79 foi a 1ª temporada em duas divisões, e a última Divisi I foi a de 1993 (RSSSF) / a RSSSF diz que ela foi renomeada Divisi I Liga Indonesia na temporada de 1994/95: fica separada, como o topo na fusão".
    - fonte: trocar por https://www.rsssf.org/tablesi/indo94.html
    Fonte: https://www.rsssf.org/tablesi/indo79.html e https://www.rsssf.org/tablesi/indo94.html

16. CORRIGE | sgp-idn.csv | Perserikatan Second Division | Anos conferidos na RSSSF. A 1ª Divisi Dua é a de 1987 (indo87) e a última, a de 1994 (indo94). inicio 1987 e fim 1994 ficam.
    - Na observação, trocar "anos a confirmar na RSSSF" por "de 1987 a 1994 pela RSSSF (Divisi Dua 1987 a Divisi Dua 1994)".
    - fonte: trocar por https://www.rsssf.org/tablesi/indo94.html
    Fonte: https://www.rsssf.org/tablesi/indo87.html e https://www.rsssf.org/tablesi/indo94.html

17. CORRIGE | sgp-idn.csv | Galatama First Division | A RSSSF tem a Divisi Satu da Galatama em 1980 (indo80), 1983 (indo83) e 1990 (indo90).
    - inicio: 1980 (era 1983). fim e situação ficam (1990, intermitente).
    - Na observação, trocar "só em 1983 e 1990 pela RSSSF (a Wikipédia en também cita 1980)" por "só em 1980, 1983 e 1990 pela RSSSF".
    Fonte: https://www.rsssf.org/tablesi/indo80.html

##### Indonésia: copas e o resto

18. SAI | sgp-idn.csv | Piala Utama | Sai.
    - A RSSSF a põe entre as "Invitational Cup Tournaments", ao lado da Invitasi Nasional Galatama-Perserikatan de 1985, e não dá organizador.
    - Os 4 primeiros das duas ligas entravam. Mas não há organizador oficial conhecido, e a única fonte a chama de torneio de convite. Por isso ela fica fora (regra dos torneios de convite e de promotor).
    - Se uma fonte da PSSI mostrar que foi competição oficial, ela volta como copa (não supercopa), de 1990 a 1992.
    Fonte: https://www.rsssf.org/tablesi/indocuphist.html

19. MANTER | sgp-idn.csv | Super League | O Torabika Soccer Championship de 2016 (ISC A), a ISC B e a ISC Liga Nusantara de 2016 ficam só na observação, sem linha. Eram de promotor, com a PSSI suspensa, e a RSSSF diz que o TSC "was not considered official". A Championship Series de 2023-24 é a fase final da própria temporada da liga, não uma competição à parte, e fica na observação. O nome também fica: Super League é o nome oficial de hoje, sem o patrocinador (BRI Super League). O nome Championship também fica como está.
    Fonte: https://www.rsssf.org/tablesi/indochamp.html

20. MANTER | sgp-idn.csv | Liga 4 | As fases provinciais da Liga 3 (até 2023-24) e da Liga 4, e as fases de regência e cidade da Liga 4, ficam só na observação da liga nacional. São a 1ª fase da própria liga, no mesmo nível, e não outro nível. É o mesmo critério do bloco 1 para a Second Division e a Fourth Division sauditas.
    Fonte: https://en.wikipedia.org/wiki/Liga_4_(Indonesia)

21. MANTER | sgp-idn.csv | Liga Nusantara | Mesmo critério da decisão 20, para as fases provinciais de até 2023-24.
    Fonte: https://en.wikipedia.org/wiki/Liga_Nusantara

ABERTA: nenhuma.

Os endereços fora do ar que a frente anotou (rsssf.org/tablesi/indo-amchamp.html e as páginas Prime_League_(Singapore) e Island_Wide_League da Wikipédia en) não pedem decisão. As páginas certas são indoamchamp.html e Prime_League.

# Frente: Omã, Kuwait e Bahrein (golfo.csv)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\afc2-rev\golfo\decisoes.md

#### AFC, bloco 2: decisões das dúvidas da frente Omã, Kuwait e Bahrein (golfo.csv) (29/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". Quando a conferência e a frente levantaram a mesma dúvida, ela aparece uma vez só:
- Kuwait Joint League e Federation Cup (decisões 1 e 2);
- Al-Khurafi Cup (decisão 3);
- Prime Cup e Lite Champions Cup (decisões 6 e 7);
- Sultan Qaboos Regional Cup (decisão 8);
- Kuwaiti League (unofficial) (decisões 4 e 5).

Conferi os outros brutos do bloco (aus, chn-hkg, uzb-tkm, irq-jor, vie-cam, sgp-idn), o afc.csv, os brutos do bloco 1 da AFC, o conmebol-mundo.csv, o ofc.csv e o rus-urs.csv. Nenhuma linha de Omã, do Kuwait ou do Bahrein aparece neles. Não há repetida.

Só uma decisão mexe numa linha com slug: a 5 troca um trecho da observação da Kuwaiti Premier League (kuw-1). O nome dela não muda. Nenhuma linha da frente é pai de parte ou de turno.

##### Kuwait: as copas da federação

1. MANTER e CORRIGE | golfo.csv | Kuwait Joint League | Frente e conferência (sai? é a Federation Cup?). Fica, em linha própria.
   - A Wikipédia ar a chama de "بطولة تنشيطية" (torneio de ativação) da Kuwait Football Association. Era jogada quando a seleção ou o time militar tinha jogos importantes. Não era oficial e não dava vaga.
   - Mas não é amistoso nem convite. Era da federação e tinha todos os clubes do país (14, pela caixa da Wikipédia). Não era de pré-temporada nem comemorativa. Fica, como ficaram no bloco 1 o Combined Tournament do Catar e a Sheikh Jassim Cup de antes de 2014.
   - Não é a Federation Cup. A Wikipédia ar tem as duas em artigos separados, com anos diferentes. Joint League: 1969/70 a 1973/74, 1976/77, 1984/85, 1987/88 e 1988/89. Federation Cup: 1969/70, 1973/74, 1974/75, 1977/78, 1978/79, e de 1991/92 em diante. Só dois anos coincidem.
   - Observação nova inteira: "الدوري المشترك الكويتي / torneio de ativação (بطولة تنشيطية) da Kuwait Football Association, em pontos corridos, com os 14 clubes do país, jogado nas paradas para jogos da seleção e do time militar / 9 edições: 1969/70 a 1973/74, 1976/77, 1984/85, 1987/88 e 1988/89 (Wikipédia ar) / fora dos títulos oficiais e sem vaga, mas da federação e com todos os clubes, por isso fica (como o Combined Tournament do Catar) / não é a Kuwait Federation Cup (linha própria): as Wikipédias en e ar a tratam como outra competição, com outros anos".
   - Início, fim, tipo e situação ficam como estão (1969, 1988, copa, extinto).
   Fonte: https://ar.wikipedia.org/wiki/الدوري_المشترك_الكويتي

2. CORRIGE | golfo.csv | Kuwait Federation Cup | Frente (início em 1969 ou 2007) e conferência. Passa a começar em 1969.
   - As Wikipédias en e ar dão a 1ª edição em 1969/70, com edições até 2002/03 e de novo desde 2007/08. A ar diz que a KFA "refez" a copa em 2007/08. A RSSSF só a lista desde 2007/08.
   - A Wikipédia ar diz ainda que ela se chamou Shoot Cup em 2000/01 e 2002/03. A "Kuwait Shoot Cup 2002/03" que a frente deixou de fora é, então, uma edição desta copa. Não precisa de linha própria.
   - A Wikipédia ar também a põe entre os torneios de ativação. Fica pela mesma razão da decisão 1: é da federação, com os clubes da 1ª divisão.
   - inicio: `2007` → `1969`.
   - A situação fica `extinto`: a RSSSF diz "tournament discontinued", e não há edição depois de 2022/23.
   - Observação nova inteira: "كأس الاتحاد الكويتي / copa da Kuwait Football Association para os clubes da 1ª divisão, em grupos nas datas FIFA (Burgan, da 2ª divisão, em 2015/16) / edições em 1969/70, 1973/74, 1974/75, 1977/78, 1978/79, 1991/92, 1995/96, 1996/97, 1998/99 a 2000/01 e 2002/03 (Wikipédias en e ar) e de 2007/08 a 2022/23, quando a KFA a refez (2016/17 e 2020/21 não disputadas, 2019/20 abandonada) / Shoot Cup em 2000/01 e 2002/03, Zain Cup em 2022/23 (patrocínio) / a Wikipédia ar a põe entre os torneios de ativação, fora dos títulos oficiais / a RSSSF só lista de 2007/08 a 2022/23 e diz que foi descontinuada / não é a Kuwait Joint League (linha própria)".
   - fonte: `https://www.rsssf.org/tablesk/kuwcuphist.html` → `https://en.wikipedia.org/wiki/Kuwait_Federation_Cup`.
   Fonte: https://en.wikipedia.org/wiki/Kuwait_Federation_Cup e https://ar.wikipedia.org/wiki/كأس_الاتحاد_الكويتي

3. MANTER e CORRIGE | golfo.csv | Al-Khurafi Cup | Conferência (nome de empresa: é da KFA ou de promotor?). Fica, com o nome que tem.
   - Nenhuma fonte dá o organizador. A RSSSF não diz, e a Wikipédia en só diz que o nome é o da empresa M. A. Kharafi & Sons.
   - Mas ninguém escolheu os clubes. Na RSSSF de 2004/05 jogaram os 14 clubes da liga, em dois grupos de 7, com semifinais, 3º lugar e final, dentro da temporada. A RSSSF a lista ao lado da Emir Cup e da Crown Prince Cup.
   - Torneio de convite é o que tem clubes escolhidos por um promotor (seção 3, item 6). Aqui entrava a liga inteira, por isso fica.
   - O nome é da empresa, mas é o único conhecido. Fica pela regra do patrocinador único.
   - Observação nova inteira: "كأس الخرافي / Kharafi Cup na RSSSF, Al Kurafi Cup / nome da empresa M. A. Kharafi & Sons, o único conhecido / 9 edições, de 1998/99 a 2006/07, com os 14 clubes da liga, dentro da temporada (em 2004/05, dois grupos de 7, semifinais, 3º lugar e final) / a RSSSF a lista ao lado das copas da federação / organizador não achado (a RSSSF e a Wikipédia en não dizem), e a Wikipédia en a põe na categoria de troféus amistosos / fica porque não teve clubes escolhidos: jogaram todos os da liga / não é a Kuwait Federation Cup, que tem edições nos mesmos anos".
   Fonte: https://www.rsssf.org/tablesk/kuw05.html

##### Kuwait: a liga de antes de 1961

4. SAI | golfo.csv | Kuwaiti League (unofficial) | Frente e conferência (nome, anos, organizador). Sai.
   - A Wikipédia en só diz que a liga "officially began in the 1961–62 season, after playing unofficially for eight years", com clubes patrocinados por empresas e ministérios. A Wikipédia ar fala de jogos "بصفة غير رسمية" de 1951 a 1959, e também de torneios locais com times de empresas e de ministérios.
   - Nenhuma fonte dá nome, organizador nem lista de edições. As duas Wikipédias nem concordam nos anos (1953-1960 ou 1951-1959). A RSSSF começa em 1961/62, sem nota sobre o período anterior.
   - Sem nome e sem organizador, não há competição para listar. A linha volta se aparecer uma fonte com o nome e com quem organizava.
   - A diferença para a Joint League (decisão 1): lá há nome, organizador (a KFA) e edições.
   Fonte: https://en.wikipedia.org/wiki/Kuwait_Premier_League

5. CORRIGE | golfo.csv | Kuwaiti Premier League | Vem da decisão 4. A linha tem o slug kuw-1, e o nome não muda.
   - Na observação, trocar "que não conta a liga não oficial de antes de 1961" por "que começa em 1961/62: antes, as Wikipédias falam de oito anos de jogos sem caráter oficial entre clubes patrocinados por empresas e ministérios (1953-1960 pela en, 1951-1959 pela ar), sem nome, organizador nem lista de edições, e por isso fora do inventário".
   Fonte: https://ar.wikipedia.org/wiki/الدوري_الكويتي_الممتاز

##### Omã: as copas da RSSSF

6. SAI | golfo.csv | Prime Cup | Frente e conferência (organizador e natureza). Sai.
   - A RSSSF, a única fonte, não dá organizador, nota nem critério de entrada.
   - Os clubes não seguiram a tabela da liga. Em 2000 jogaram Oruba, Seeb, Nasr e Zofar, que foram 1º, 3º, 2º e 6º da liga de 1999/2000 (Suwaiq, 4º, e Rowi, 5º, ficaram fora). Em 2003 jogaram Rowi, Dhofar, Al-Nasr, Saham, Al-Urooba e Oman, mas não o Khaboora, 6º da liga de 2002/03.
   - Sem organizador e sem critério de vaga, é torneio de promotor ou de patrocinador. Sai, como saíram as copas de patrocinador sem critério de vaga da CONCACAF (Barbados, Granada).
   Fonte: https://www.rsssf.org/tableso/oman00.html e https://www.rsssf.org/tableso/oman03.html

7. MANTER e CORRIGE | golfo.csv | Lite Champions Cup | Frente e conferência (organizador e patrocinador). Fica.
   - A RSSSF diz "between top-4 of league". A vaga era pela posição na liga, sem clubes escolhidos. Fica, como o Thai Super Cup no bloco 1.
   - Nenhuma fonte dá o organizador nem diz se "Lite" é patrocinador. O nome da RSSSF é o único achado e fica.
   - Observação nova inteira: "nome da RSSSF, o único achado (Lite talvez seja patrocinador) / uma edição, no fim da temporada 2004/05 (maio de 2005), entre os 4 primeiros da liga ('between top-4 of league', RSSSF), com semifinais de ida e volta, 3º lugar e final / organizador não achado / fica porque a vaga era pela posição na liga / não é a Prime Cup de 2000 e 2003 (fora: os clubes não seguiam a tabela)".
   Fonte: https://www.rsssf.org/tableso/oman05.html

8. SAI | golfo.csv | Sultan Qaboos Regional Cup | Frente e conferência (comemorativo ou campeonato de seleções). Sai.
   - A RSSSF a chama de "Sultan Qaboos Regional Cup [to celebrate 15th National Day of Oman]". Teve uma edição só, entre 7 times regionais (South, Capital, Batinah, Sharqiya, Dhahirah, Dhakilia e Musandam).
   - Foi feita para celebrar uma data e nunca se repetiu. Torneio comemorativo sai, como decidiram as revisões da Europa e da CONCACAF.
   Fonte: https://www.rsssf.org/tableso/oman86.html

9. MANTER (fora) | golfo.csv | Omani Crown Prince Cup (não listada) | Frente. Fica fora.
   - Só aparece no quadro de navegação da Wikipédia en, sem artigo e sem edição. A RSSSF não a tem na lista de copas de Omã.
   - Nada a anotar nas linhas.
   Fonte: https://www.rsssf.org/tableso/omancuphist.html

##### Omã e Bahrein: as divisões de acesso e as datas

10. MANTER e CORRIGE | golfo.csv | Oman Second Division League | Frente (início, se segue ativa, 4º nível). Os campos ficam como estão.
    - Nenhuma Wikipédia tem artigo dela. O artigo da First Division ainda dá o rebaixamento para ela, com os clubes de 2023/24.
    - A RSSSF de 2024/25 só traz a liga e a First Division. Não dá o 3º nível nem promovidos dele.
    - Nenhuma fonte dá um 4º nível.
    - Na observação, trocar "/ início real e edições depois de 2018/19 a confirmar (a Wikipédia en da First Division cita o rebaixamento para ela)" por "/ início real e edições depois de 2018/19 a confirmar: a RSSSF de 2024/25 não traz o 3º nível, e a Wikipédia en da First Division ainda dá o rebaixamento para ela (sem artigo próprio)".
    Fonte: https://www.rsssf.org/tableso/oman2025.html

11. MANTER | golfo.csv | Bahraini Second Division | Frente (início em 1997 ou 2002). Fica com 1997.
    - A RSSSF já mostra clubes promovidos à First Division em 1997/98 e 1998/99, então o 2º nível já existia. A Wikipédia en só começa a lista em 2002/03.
    - A observação já diz isso, com o "início a confirmar".
    Fonte: https://en.wikipedia.org/wiki/Bahraini_Second_Division

12. MANTER | golfo.csv | Bahraini Super Cup | Frente (1995 ou 2006). Fica com 1995.
    - A Wikipédia en dá a 1ª edição em 1995. A RSSSF só lista desde 2006, sem dizer que não houve edição antes. Fica o ano mais antigo, e a observação já cita as duas fontes.
    Fonte: https://en.wikipedia.org/wiki/Bahraini_Super_Cup

13. MANTER | golfo.csv | Bahraini FA Cup | Frente (fim e situação). Fica com fim 2023 e intermitente.
    - A última edição é a de 2024 (temporada 2023/24). A RSSSF diz que a copa "parece" descontinuada, mas ela já ficou 4 anos sem edição antes (2010-2013).
    - Sem notícia de extinção, fica intermitente, como a Sheikh Jassim Cup do Catar no bloco 1.
    Fonte: https://www.rsssf.org/tablesb/bahcuphist.html

Nenhuma ficou ABERTA.
