# Inventário: decisões das dúvidas da CONCACAF, bloco 2 (26/12/2026)

Revisão das 141 dúvidas do bloco 2 da etapa 4 (CONCACAF), feita por um workflow: em cada frente, um revisor decidiu as
dúvidas com fonte e um aplicador pôs as decisões no bruto da frente. O resumo está em `duvidas.md`, "Revisão das dúvidas
do bloco 2 da CONCACAF".

# Frente: Guatemala e El Salvador (gua-slv.csv)

#### CONCACAF, bloco 2: decisões das dúvidas da frente Guatemala e El Salvador (gua-slv.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf2-rev\guaslv\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". As três zonas de El Salvador de 1926-1946 continuam PARTES da Primera División. O Apertura e o Clausura da Segunda División continuam com o pai dado à mão. A dúvida da frente sobre o nome e o organizador das zonas já está coberta pela junção.

Três dúvidas da conferência são as mesmas da frente e aparecem uma vez só:
- a Tercera División de Guatemala (decisão 1);
- o torneio de reservas de El Salvador (decisão 9);
- as copas da Guatemala de 1904 a 1917 (decisões 4 a 6).

Conferi os outros brutos do bloco 2, o concacaf.csv, o cuw-hai.csv e o conmebol-mundo.csv. Nenhuma linha GUA ou SLV se repete neles. A "Copa Centroamericana" da GUA (1904-1905) não colide com a "Copa Centroamericana de Concacaf", porque os países são outros.

Nenhuma decisão muda o nome de uma linha com slug (Liga Nacional de Fútbol de Guatemala = gua-1; Primera División de Fútbol Profesional de El Salvador = slv-1). Nenhuma muda o nome de um pai de parte ou de turno.

##### Guatemala: a pirâmide

1. SAI | gua-slv.csv | Tercera División de Guatemala | Frente e conferência (limite de idade). Sai, porque é base.
   - A Wikipédia es diz: "Desde su fundación hasta el año 2022 fue una categoría sub-23".
   - Hoje a "Categoría Mayor" é de "jugadores de entre 18 y 20 años", e a "Categoría Especial" é de 16 e 17 anos. Cada clube pode ter só 3 reforços sub-22.
   - Pela seção 1, a base (sub-23 para baixo) fica fora, mesmo com acesso. Precedentes: a Gibraltar Intermediate League e a Nachwuchsoberliga da RDA.
   - A nota vai para a Segunda División (decisão 2).
   Fonte: https://es.wikipedia.org/wiki/Tercera_División_de_Guatemala

2. CORRIGE | gua-slv.csv | Segunda División de Guatemala | Vem da decisão 1: ela passa a ser o último nível no inventário.
   - Na observação, trocar "sobem à Primera División e os 4 últimos descem à Tercera División" por "sobem à Primera División e os 4 últimos descem à Tercera División (4º nível, sub-23 até 2022 e sub-20 desde então, com 3 reforços sub-22: base, fora do inventário) / último nível adulto da pirâmide da Fedefut no inventário / abaixo da Tercera, as ligas aficionadas departamentais, fora do corte".
   Fonte: https://es.wikipedia.org/wiki/Tercera_División_de_Guatemala

3. CORRIGE | gua-slv.csv | Liga Nacional de Fútbol de Guatemala e Primera División de Guatemala | Frente ("Liga Mayor A" e o início da Primera em 1942).
   - A Wikipédia es da Primera División diz: "su primer Torneo lo organizó en el año 1942".
   - Quem organizava era a Liga de No Aficionados, "la entidad que organizaba el Torneo de fútbol profesional en Guatemala". Ou seja, o torneio de 1942 é o da Liga Nacional.
   - Em 1977 vieram duas categorias: "la categoría 'A' llamada Liga Mayor A, hoy conocida como Liga Nacional de Fútbol" e "la categoría 'B' llamada Liga Mayor B, hoy Liga de Fútbol Primera División de No Aficionados". As duas entidades se separaram "a mediados de 1990".
   - A tabela de campeões, acessos e rebaixamentos da Primera começa em 1950-51. O ano de 1942 é o da entidade, não o de uma 2ª divisão.
   - O "Liga Mayor A" deixa de ser dedução: tem fonte, mas só desde 1977.
   Na Liga Nacional de Fútbol de Guatemala (slug gua-1; o nome não muda):
   - Na observação, trocar `Liga Mayor "A" nos anos 1960 e 1970 (a confirmar)` por `Liga Mayor "A" de 1977 a meados dos anos 1990 (Wikipédia es, Primera División de Guatemala)`.
   Na Primera División de Guatemala (o nome não muda; continua pai dos dois turnos):
   - inicio: `1942` → `1950`.
   - Na observação, trocar "a Liga de No Aficionados jogou o 1º torneio em 1942, dividiu-se em categorias A e B em 1977 e a 2ª divisão atual separou-se nos anos 1990 / tabela histórica desde 1950/51" por "a Liga de No Aficionados, fundada em 1942, organizava o torneio de cima (hoje a Liga Nacional) / em 1977 dividiu-se nas categorias A (Liga Mayor A, hoje Liga Nacional) e B (Liga Mayor B, hoje esta divisão), e as duas entidades se separaram em meados dos anos 1990 / a linha começa em 1950/51, a 1ª temporada da tabela de campeões e acessos da Wikipédia es (a ficha dá 1942, o ano da entidade)".
   Fonte: https://es.wikipedia.org/wiki/Primera_División_de_Guatemala

##### Guatemala: as copas

4. MANTER e CORRIGE | gua-slv.csv | Copa Centroamericana | Frente e conferência (convite ou não). Fica.
   - Não é convite de promotor: jogaram todos os clubes que havia no país. Em 1904 eram só dois (Olympic e Guatemala FC), em 10 jogos. Em 1905/06 eram três, em pontos corridos (RSSSF).
   - A Wikipédia es diz que o futebol começou na capital e que a 1ª disputa, de 1904, foi "exclusivamente entre estos dos equipos".
   - Nenhuma fonte dá o organizador. Vale o critério do bloco 1 da CONCACAF: fica a competição aberta ou com vagas por título, mesmo sem organizador conhecido; sai a de clubes escolhidos.
   - Fica separada da Copa de Guatemala, como antecessora sem unificação oficial. As Wikipédias en e es a dão como a 1ª edição da Copa de Guatemala, mas a RSSSF a lista à parte, e o projeto não tem pacote dela.
   - Na observação, trocar "/ organizador e caráter oficial a confirmar" por "/ organizador não citado nas fontes / disputada entre todos os clubes do país, que eram 2 em 1904 (10 jogos) e 3 em 1905/06 (pontos corridos), sem convite de promotor: fica no corte, como a Ezüstlabda húngara / antecessora sem unificação oficial da Copa de Guatemala (linha própria), que as Wikipédias en e es começam em 1904".
   - Fonte da linha: trocar por https://rsssf.org/tablesg/guat0417cup.html
   Fontes: https://rsssf.org/tablesg/guat0417cup.html e https://es.wikipedia.org/wiki/Fútbol_en_Guatemala

5. MANTER e CORRIGE | gua-slv.csv | Copa Manuel Estrada Cabrera | Frente e conferência. Fica, pelo mesmo critério da decisão 4.
   - A 1ª edição, de 1911, teve 10 clubes em mata-mata (Corinto, Gay, Guatemala, Hércules, Michigan, Ohio, Olympic, Sport, Standard, United). Nada indica clubes escolhidos.
   - O troféu tem o nome do presidente da república. Uma tese citada no EFDeportes liga as taças de prata da época ao governo, mas nenhuma fonte diz quem organizou.
   - Na observação, trocar "/ organizador e caráter oficial a confirmar" por "/ troféu com o nome do presidente Manuel Estrada Cabrera, organizador não citado nas fontes / a 1ª edição de 1911 teve 10 clubes da capital em mata-mata, sem convite de promotor: fica no corte / antecessora sem unificação oficial da Copa de Guatemala (linha própria)".
   - Fonte da linha: trocar por https://rsssf.org/tablesg/guat0417cup.html
   Fonte: https://rsssf.org/tablesg/guat0417cup.html

6. MANTER e CORRIGE | gua-slv.csv | Copa del Ayuntamiento | Frente e conferência. Fica, pelo mesmo critério.
   - Só se conhece a final de 1917 (Allies 3-1 Andino).
   - O nome indica um troféu da prefeitura da capital. Nada mostra convite.
   - É a última copa antes da Liga Capitalina, de 1919.
   - Na observação, trocar "/ organizador e caráter oficial a confirmar" por "/ troféu da prefeitura (ayuntamiento) da Cidade da Guatemala, organizador não citado nas fontes / só a final é conhecida, sem sinal de convite: fica no corte / antecessora sem unificação oficial da Copa de Guatemala (linha própria)".
   - Fonte da linha: trocar por https://rsssf.org/tablesg/guat0417cup.html
   Fonte: https://rsssf.org/tablesg/guat0417cup.html

7. MANTER e CORRIGE | gua-slv.csv | Copa de Guatemala | Frente (a Copa Centenario e a Súper Copa de 2026 numa linha só?). Fica uma linha só.
   - A en.wikipedia diz: "The Copa de Guatemala is the top knock-out club football competition in Guatemala. Since 2003, it is named Copa Centenario."
   - A Wikipédia es (o artigo hoje se chama Supercopa de Guatemala) diz que a Supercopa de 2026 é a competição "anteriormente conocida como Copa Centenario". Ela é organizada pela Fedefut, com clubes das quatro divisões.
   - Pela seção 4, a mesma competição com outro nome é uma linha só. A RSSSF lista a Copa Centenario sob outro título, mas na mesma página das copas nacionais.
   - Na observação, trocar "que a RSSSF lista à parte e a Wikipédia es como a mesma copa" por "que a RSSSF lista sob outro título e as Wikipédias en ('Since 2003, it is named Copa Centenario') e es tratam como a mesma copa".
   - No fim da observação, acrescentar: "/ as copas da Cidade da Guatemala de 1904 a 1917 (Copa Centroamericana, Copa Manuel Estrada Cabrera e Copa del Ayuntamiento, linhas próprias) são as primeiras edições dela nas Wikipédias, sem unificação oficial".
   Fontes: https://en.wikipedia.org/wiki/Copa_de_Guatemala e https://es.wikipedia.org/wiki/Copa_de_Guatemala

##### Guatemala: as ligas departamentais de 1931-1941

8. CORRIGE (sem linha nova) | gua-slv.csv | Campeonato de la República | Frente (as ligas departamentais que mandavam o campeão). Ficam sem linha.
   - Pela seção 3, item 3, elas entrariam, porque classificavam para um campeonato nacional.
   - Mas nenhuma fonte as nomeia nem dá o período delas. A RSSSF só dá os clubes: Pensativo (Antigua Guatemala), Excelsior (Sacatepéquez), Municipal de Retalhuleu, Imperial de Cobán, Chiquimula, América e Xelajú (Quetzaltenango).
   - A Wikipédia es diz só que o campeão da capital jogava "con los campeones de las ligas de los departamentos de Guatemala".
   - Sem nome e sem anos, não há linha a escrever. A nota vai para a observação.
   - No fim da observação, acrescentar: "/ as ligas departamentais que mandavam os campeões (clubes de Antigua Guatemala e Sacatepéquez, Retalhuleu, Cobán, Chiquimula e Quetzaltenango, pela RSSSF) ficam sem linha: nenhuma fonte dá o nome nem o período delas".
   Fontes: https://www.rsssf.org/tablesg/guatchamp.html e https://es.wikipedia.org/wiki/Liga_Nacional_de_Fútbol_de_Guatemala

##### El Salvador

9. SAI | gua-slv.csv | Torneo de Reservas de la Primera División de El Salvador | Frente e conferência (idade, nome e início). Sai, porque é base.
   - Nenhuma fonte dá a idade exata.
   - Mas o presidente da Primera División, Samuel Gálvez, disse em 2025: "La Copa SISTEMA FEDECRÉDITO Reservas es el torneo juvenil más importante del país". A imprensa fala em "288 jóvenes futbolistas" e em "jóvenes promesas".
   - O torneio corre ao lado de um sub-17, com o apoio da Primera División e da FESFUT.
   - Para registro: o nome é "Torneo Reservas" (en.wikipedia, Primera División Reserves). A 1ª edição foi no Apertura de 1998. Parou de 2003 a 2009 e tem a forma atual desde 2009.
   - Precedente: as reservas da Liga Nacional de Honduras (de 15 a 20 anos) ficaram fora no bloco 1.
   - Se um dia aparecer um regulamento sem limite de idade, ele volta como `SLV;nacional;;Torneo de Reservas de la Primera División de El Salvador;;reservas;1998;atual;ativo;...`.
   Fontes: https://www.elsalvador.com/deportes/futbol/sistema-fedecredito-el-salvador-contenido-patrocinado/1239078/2025/ e https://en.wikipedia.org/wiki/Primera_División_Reserves_(El_Salvador)

10. MANTER | gua-slv.csv | Liga de Ascenso de Fútbol de El Salvador e Segunda División de El Salvador | Frente (linha própria ou a mesma da Segunda?). Ficam as duas linhas.
    - Em 7/5/2026 a FESFUT anunciou que "se suprime la Segunda y Tercera División" e criou uma liga nova (El Mundo).
    - Pela imprensa, a liga nova "sustituirá a las antiguas Segunda y Tercera División". Dos 24 clubes, "únicamente 18 disputaron el último campeonato de Segunda o Tercera División".
    - É a fusão de duas divisões, com clubes novos. Não é a Segunda com outro nome.
    - A Wikipédia es põe as duas no mesmo artigo, mas não diz que a lista de campeões continua. Não há unificação oficial nem pacote do projeto.
    - Pela seção 4, ficam separadas, com a nota cruzada que as duas linhas já têm.
    Fontes: https://diario.elmundo.sv/deportes/fesfut-anuncia-que-primera-division-tendra-10-equipos-y-lanza-una-nueva-liga-de-ascenso e https://www.elsalvador.com/deportes/futbol/fesfut-futbol-liga-de-ascenso/1283760/2026/

11. CORRIGE | gua-slv.csv | Liga Mayor de Fútbol Aficionado | Frente (o nível depois de 2026 e o início). Fica com divisao 3, a de hoje, e com o início vazio.
    - A en.wikipedia (ADFAS) a põe como "fourth tier" até 2025, com acesso à Tercera División. Ela registra a troca de nome para RedDFUT, anunciada em 9/3/2026.
    - Com a Tercera extinta, ela ficou logo abaixo da Liga de Ascenso. Nenhuma fonte de 2026 fala do acesso dela.
    - O congelamento de 2026/27 e 2027/28 vale para a pirâmide toda: até o acesso da Liga de Ascenso à Primera está suspenso. Por isso ele não tira as ADFA da pirâmide.
    - Nenhuma fonte dá o ano de início. A tabela da en.wikipedia começa em 2015-16, e a Tercera já rebaixava para as ADFA antes disso.
    - Na observação, trocar "/ 4º nível até 2025, 3º desde a Liga de Ascenso (a confirmar como fica o acesso) /" por "/ 4º nível até 2025 (Ronda de Ascenso à Tercera División), 3º desde a Liga de Ascenso de 2026 / a FESFUT congelou o acesso e o rebaixamento em 2026/27 e 2027/28, e as fontes de 2026 ainda não dizem como fica o acesso das ADFA /".
    - Na observação, trocar também "/ início a confirmar" por "/ início não dado nas fontes (a tabela da en.wikipedia começa em 2015/16, e a Tercera já rebaixava para as ADFA antes)".
    Fontes: https://en.wikipedia.org/wiki/ADFAS e https://diario.elmundo.sv/deportes/fesfut-anuncia-que-primera-division-tendra-10-equipos-y-lanza-una-nueva-liga-de-ascenso

12. CORRIGE | gua-slv.csv | Torneo de Copa de El Salvador | Frente (títulos por pontos e reconhecimento). Fica só a edição de 1991, a única copa jogada de fato.
    - A Wikipédia es diz que ela "se disputó oficialmente una sola vez como método de clasificación a la Recopa de la Concacaf", com a final em 10/4/1991.
    - A nota da página diz que a federação não conseguiu manter a copa. De 1991/92 a 1996/97, para a Recopa, ela chamou de "campeón de copa" o clube com mais pontos depois de duas das quatro voltas da liga. Não houve copa disputada.
    - O torneio de 1998 era a Copa Pilsener, depois "reconocido como Liga". Ele já está na observação da Primera División, e o slv-1 não o conta.
    - fim: `1998` → `1991`.
    - Trocar a observação inteira por: "Torneo de Copa / disputado de fato uma vez só, com a final em 10/4/1991, como vaga na Recopa da CONCACAF / de 1991/92 a 1996/97 a FESFUT deu o 'campeón de copa' ao clube com mais pontos depois de duas das quatro voltas da liga, sem copa disputada: esses títulos ficam fora, e não se sabe se a federação os reconhece / o torneio de 1998 (Copa Pilsener) foi depois reconhecido como de liga (ver a Primera División) / as edições de 1981 e 1982 não são oficiais (fora) / antecessora sem unificação da Copa Presidente (linha própria)".
    Fonte: https://es.wikipedia.org/wiki/Copas_nacionales_del_fútbol_salvadoreño

13. CORRIGE | gua-slv.csv | Copa Presidente | Frente (os anos não batem). Os anos batem, com uma exceção.
    - A RSSSF dá as edições por temporada (1999/00, 2005/06, 2006/07). A Wikipédia es as dá pelo ano em que foram jogadas (2000, 2005, 2006). São as mesmas três.
    - O "2014/15" da RSSSF (Águila 2-0 FAS) é, na Wikipédia es, a Copa Independencia de 2014, um jogo único de convite. Ele já está fora, pela observação.
    - A edição de 2026 existe: o El Diario de Hoy de 4/2/2026 fala dela, com clubes "de todas las divisiones profesionales".
    - Na observação, trocar "edições 1999/00, 2005/06, 2006/07 e 2014/15 (RSSSF) / a Wikipédia es dá 2000, 2005, 2006 e uma de 2026 sem resultado e diz que 2001 a 2004 foram abandonadas / a Copa Independencia de 2014 (jogo único de convite da EDESSA) fica fora" por "edições 1999/00, 2005/06, 2006/07 e 2026 (a Wikipédia es as dá pelo ano jogado: 2000, 2005, 2006 e 2026) / 2001 a 2004 abandonadas / a RSSSF põe como Copa Presidente 2014/15 o jogo Águila 2-0 FAS, que a Wikipédia es dá como a Copa Independencia de 2014 (jogo único de convite da EDESSA): fica fora".
    Fontes: https://es.wikipedia.org/wiki/Copas_nacionales_del_fútbol_salvadoreño, https://www.rsssf.org/tablese/elsalcuphist.html e https://www.eldiariodehoy.com/deportes/equipos-de-primera-division-deberan-cumplir-con-minimo-de-jugadores-en-copa-presidente/60084/2026/

14. MANTER | gua-slv.csv | Campeonato de la Zona Central, Campeonato de la Zona Occidental e Campeonato de la Zona Oriental | Frente (nome exato, organizador e período). Não reaberta.
    - As três são partes da Primera División desde a junção.
    - O nome e o organizador continuam sem fonte, e a observação já diz "a confirmar".
    Fonte: https://www.rsssf.org/tablese/elsalchamp.html

Abertas: 0.

# Frente: Nicarágua e Belize (nca-blz.csv)

#### CONCACAF, bloco 2: decisões das dúvidas da frente Nicarágua e Belize (nca-blz.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf2-rev\ncablz\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção": a FFB Top League segue como PARTE da Premier League of Belize, e o Apertura e o Clausura seguem como partes da Liga Primera de Nicaragua. Quando a dúvida da conferência é a mesma de uma frente, ela aparece uma vez só. Conferi concacaf.csv, cuw-hai.csv, os outros brutos do bloco 2 e conmebol-mundo.csv: nenhuma linha NCA ou BLZ se repete lá. Nenhuma decisão muda o nome da Liga Primera de Nicaragua (slug nca-1) nem da Premier League of Belize (slug blz-1, pai da FFB Top League e dos dois turnos). Na Premier League of Belize muda só a observação. A única linha renomeada (Tercera División de Nicaragua) não tem slug nem é pai de parte.

Critério para Belize (decisões 9 a 20), o mesmo do National Club Championship de Papua-Nova Guiné (revisão da Oceania) e do Challenge Trophy (bloco 1 da CONCACAF):
- A liga nacional é semiprofissional desde 1991, e a Premier League of Belize é de franquias: a entrada é por franquia, sem acesso. Nenhuma página da RSSSF de 2013 a 2025 marca acesso a ela.
- De 1998/99 a 2003 havia acesso: as First Divisions dos distritos eram o "Second Level" (RSSSF 1999/2000), com o Promotion Playoff da National Amateur First Division ("Lazio Guinea Grass promoted"). Em 2002/03 elas foram as "regional qualifiers" do B Tournament, o 2º nível.
- Desde então, as ligas distritais só alimentam o National Amateur Inter-District Club Championship, amador, sem acesso e sem título nacional. Pela seção 3, item 6, ele sai, e as ligas distritais ficam só com o período de 1998 a 2003 (o fim vira 2003, extinto, como o Challenge Trophy).
- Se uma fonte mostrar acesso à liga nacional depois de 2003, o fim delas se estende até lá (ver a decisão 21, ABERTA).

##### Nicarágua

1. CORRIGE | nca-blz.csv | Liga de Ascenso | Conferência e frente (os níveis não batem). A linha fica uma só, de 1984 a hoje, no 2º nível.
   - A RSSSF põe o 2º nível numa lista só, de 1984 a 2024/25, sem corte em 2021/22 (Matagalpa FC em 2021/22, Masachapa FC em 2022/23). A página de 2026/27 chama o 2º nível de "Liga de Ascenso".
   - A en.wikipedia "Liga Ascenso" (o artigo antigo "Segunda División de Nicaragua") dá "founded 2008" e segue a lista de campeões sem corte em 2020/21 e 2021/22.
   - Uma nota da La Prensa de 24/01/2020 (a página deu erro 403; li o resumo da busca) diz que a FENIFUT ia chamar a temporada 2020/21 de Liga de Ascenso, com 10 clubes em vez de 24, e passar a ter três categorias nacionais. É um enxugamento com troca de nome, não uma liga nova.
   - A frase da en.wikipedia (Tercera División) sobre um "novo 2º nível" de 2021/22 descreve esse enxugamento. Os clubes que sobraram foram para o 3º nível, que levou o nome de Campeonato Nacional de Segunda División (decisão 2).
   Na observação, trocar "/ a es.wikipedia dá a Liga Ascenso como a antiga Segunda División, fundada em 2008, e a en.wikipedia diz que ela foi criada em 2021/22 como um novo 2º nível, a confirmar /" por "/ nome Liga de Ascenso desde 2020/21, quando a FENIFUT enxugou o 2º nível (10 clubes em vez de 24) e passou a ter três categorias nacionais (La Prensa, 24/01/2020) / a en.wikipedia (Tercera División de Nicaragua) chama isso de um 2º nível novo de 2021/22, mas a RSSSF e a en.wikipedia (Liga Ascenso) seguem a lista do 2º nível sem corte: uma linha só /".
   Trocar também "/ rebaixa para a Tercera División" por "/ rebaixa para o Campeonato Nacional de Segunda División (3º nível, antiga Tercera División, linha própria)".
   Fonte: https://rsssf.org/tablesn/nica2champ.html

2. CORRIGE | nca-blz.csv | Tercera División de Nicaragua | Conferência e frente. Fica no 3º nível. Muda o nome para o de hoje, como a FFAS National League na Oceania.
   - A es.wikipedia diz que é a "tercera categoría de los torneos de fútbol organizados por FENIFUT", "más conocida como Campeonato Nacional de Segunda División", com 4 grupos de 8, acesso à Segunda División (a Liga de Ascenso) e rebaixamento para o Ascenso Departamental.
   - A en.wikipedia confirma: "the Campeonato Nacional de Segunda División became the third-tier of football in Nicaragua".
   Campo nome: Tercera División de Nicaragua → Campeonato Nacional de Segunda División. O inicio fica 1992 e a divisao fica 3.
   Observação nova inteira: "Campeonato Nacional de Segunda División desde 2020/21, quando o 2º nível passou a se chamar Liga de Ascenso / antes Tercera División de Nicaragua e Campeonato Nacional de Tercera División (a XVI edição foi em 2007/08, o que põe a 1ª por volta de 1992, a confirmar) / Campeonato Nacional de Fútbol de Tercera División Fernando Velarde (2006/07) / não confundir com a antiga Segunda División, que é a Liga de Ascenso (linha própria) / organizado pela FENIFUT / em grupos geográficos (4 grupos de 8 clubes na es.wikipedia) / a RSSSF lista os campeões de 2003/04 a 2015/16 / a en.wikipedia diz que, antes de 2021/22, o campeão subia direto à Liga Primera, o que mistura esta liga com a antiga Segunda División: aqui segue a RSSSF / acesso à Liga de Ascenso e rebaixamento para o Ascenso Departamental"
   Fonte: https://es.wikipedia.org/wiki/Tercera_División_de_Nicaragua

3. CORRIGE | nca-blz.csv | Ascenso Departamental | Frente (os 17 departamentos sem lista). Efeito da decisão 2. A linha regional fica uma só, no 4º nível: não há fonte com os campeonatos de cada departamento, e não vale abrir 17 linhas sem fonte.
   Na observação, trocar "que alimentam a Tercera División (es.wikipedia: rebaixamento para o Ascenso Departamental)" por "que alimentam o Campeonato Nacional de Segunda División, o 3º nível e antiga Tercera División (es.wikipedia: rebaixamento para o Ascenso Departamental)".
   Fonte: https://es.wikipedia.org/wiki/Tercera_División_de_Nicaragua

4. CORRIGE | nca-blz.csv | Liga de Managua | Frente. Fica: é o único campeonato conhecido antes do nacional de 1933, o topo de fato (seção 3, item 4).
   - Uma liga extinta tem o fim em ano. A RSSSF só tem a de 1926, e a observação já diz que de 1927 a 1932 não há notícia.
   Campo fim: ? → 1926. O inicio fica 1926 e a situacao fica extinto.
   Fonte: https://www.rsssf.org/tablesn/nica26.html

5. MANTER (sem linha nova) | nca-blz.csv | Campeonato Regional de Fútbol de la Región Autónoma de Costa Caribe Sur (não listado) | Frente. Fica fora.
   - É entre seleções de 8 municípios e não alimenta a pirâmide da FENIFUT nem dá vaga num título nacional (seção 3, item 6).
   Fonte: https://www.rsssf.org/tablesn/nica2025.html

6. MANTER (sem linha nova) | nca-blz.csv | ligas de Corn Island, Liga Rural de 2002, Liga Independiente de Fútbol Modificado de León e Liga de la Colonia 14 de Septiembre (não listadas) | Frente. Ficam fora.
   - São amadoras soltas, de bairro ou de futebol modificado, sem acesso conhecido ao Ascenso Departamental (seção 3, item 6).
   Fonte: https://www.rsssf.org/tablesn/nica02.html

7. MANTER | nca-blz.csv | Copa Primera | Frente. Fica separada da Copa de Nicaragua, sem parte.
   - A RSSSF põe as duas na mesma lista de vencedores, mas chama a de 2019 de 1ª edição. Não há unificação oficial, e o organizador mudou (a FENIFUT na antiga; a Liga Primera em 2019).
   - Antecessora sem unificação fica separada (seção 4). As duas observações já citam a outra.
   Fonte: https://www.rsssf.org/tablesn/nicacuphist.html

8. MANTER | nca-blz.csv | Copa de Nicaragua | Efeito da decisão 7. Fica como está (1966-2005, extinto).
   Fonte: https://www.rsssf.org/tablesn/nicacuphist.html

##### Belize: liga de cidade e ligas antigas

9. CORRIGE | nca-blz.csv | Belize City First Division | Conferência e frente (divisão 1, intermitente, fim ?, e se é a mesma da BDFA First Division). Não é REPETIDA. Entra só com o período de topo.
   - A RSSSF põe as duas em seções diferentes da lista de campeões: a de Belize City de 1919/20 a 1978/79, com a nota "this was the highest level competition in the country until the seventies", e a do distrito de Belize desde 1998/99 (o 1º campeão é o San Pedro Turquoise, de Ambergris Caye, fora da cidade). Em 2005/06 a RSSSF ainda tem a "Belize City First Division" ao lado da "Belize Rural First Division", dentro do mesmo distrito. São ligas de âmbito diferente.
   - A nota "connection with above unclear" de 2008/09 liga duas seções da própria página de 2008/09 (a "Belize City 1st Division" da Super League e a "Belize City First Division 2008/09"), não a liga antiga.
   - De liga de cidade só entra o período em que foi o campeonato de fato do país (seção 3, item 4), como a antiga que deixou de ser a principal (seção 3, item 3). Esse período acaba com a lista da RSSSF, em 1978/79. O nível fica 1, o mais alto que teve.
   Campos: fim ? → 1978; situacao intermitente → extinto.
   Na observação, trocar "/ a RSSSF tem edições em 2005/06 e 2008/09, com a ligação às antigas não clara / hoje no nível das ligas distritais (BDFA First Division, linha própria), a confirmar" por "/ a linha cobre só 1919/20-1978/79, o período em que foi o topo de fato do país (lista da RSSSF) / depois seguiu como liga de cidade (edições na RSSSF em 2005/06 e 2008/09, ao lado da Belize Rural First Division), fora do corte: de liga de cidade só entra o período de topo (seção 3, item 4) / não é a BDFA First Division (linha própria), liga do distrito inteiro desde 1998/99".
   Fonte: https://www.rsssf.org/tablesb/belizechamp.html

10. MANTER | nca-blz.csv | Belize Inter-District Championship | Frente (liga ou seleções). Fica tipo liga, divisao 1.
   - A en.wikipedia diz que "only in the 1970s a country-wide first league called the Interdistrict Championship established itself", e a RSSSF dá clubes como campeões nos anos 1970.
   - Nos anos 1950 os vencedores aparecem pelo nome do distrito, e a RSSSF não diz se eram seleções. Sem fonte, fica como está; a observação já registra isso.
   Fonte: https://en.wikipedia.org/wiki/Football_in_Belize

11. MANTER | nca-blz.csv | National Division | Frente (período deduzido). Fica 1984-1990. A RSSSF dá a seção "National Division" pelos participantes da Copa dos Campeões de 1984/85 a 1990/91 e diz que 1991 foi a 1ª temporada semiprofissional. A observação já marca o período "a confirmar".
   Fonte: https://www.rsssf.org/tablesb/belizechamp.html

##### Belize: o futebol amador abaixo da liga de franquias

12. SAI | nca-blz.csv | National Amateur Inter-District Club Championship | Conferência e frente (acesso à Premier League of Belize). Sai.
   - É o campeonato amador nacional da FFB, ao lado da liga semiprofissional de franquias. As páginas da RSSSF de 2013, 2022 e 2024 dão as fases e o campeão, sem nenhum acesso. A Wikipédia não cita acesso nem rebaixamento na Premier League of Belize.
   - A entrada na liga é por franquia: em 2018/19 o Altitude assumiu a franquia do Placencia Assassins (en.wikipedia, temporada 2018/19).
   - A nota "second level tournament" da RSSSF (2013) dá o nível, não acesso. Pela seção 3, item 6, amador sem acesso e sem título nacional sai, como o National Club Championship de PNG depois de 2006 e o Challenge Trophy depois de 1962.
   Fonte: https://www.rsssf.org/tablesb/belize2024.html

13. CORRIGE | nca-blz.csv | Premier League of Belize | Efeito da decisão 12. Muda só a observação. O nome e o slug blz-1 ficam.
   No fim da observação, acrescentar: " / sem acesso nem rebaixamento: a entrada é por franquia (em 2018/19 o Altitude assumiu a franquia do Placencia Assassins) / abaixo dela, desde 2004 as ligas distritais só alimentam o National Amateur Inter-District Club Championship (desde 2013), amador e sem acesso, fora do corte (seção 3, item 6)".
   Fonte: https://en.wikipedia.org/wiki/2018%E2%80%9319_Premier_League_of_Belize

14. CORRIGE | nca-blz.csv | National Amateur First Division | Efeito da decisão 12. Fica, com divisao 2 e fim 2003: dava acesso.
   - Em 1999/2000 a RSSSF tem o "Promotion Playoff (National Amateur First Division)", com "Lazio Guinea Grass promoted", e põe as First Divisions dos distritos sob o título "Second Level 1999/2000".
   Na observação, trocar "/ antecessora sem unificação do National Amateur Inter-District Club Championship (linha própria)" por "/ depois de 2003 o futebol amador nacional seguiu sem acesso documentado: B-League em 2004/05 e 2005/06 (a confirmar) e o National Amateur Inter-District Club Championship desde 2013, fora do corte (seção 3, item 6)".
   Fonte: https://www.rsssf.org/tablesb/belize00.html

15. CORRIGE | nca-blz.csv | BDFA First Division | Conferência e critério das decisões 12 a 14. A linha cobre só 1998-2003.
   - Em 1999/2000 ela é a "Belize First Division" do "Second Level", cujos dois primeiros iam ao torneio nacional de acesso. Por isso o nível mais alto é o 2º.
   Campos: divisao 3 → 2; fim atual → 2003; situacao ativo → extinto.
   Na observação, trocar "/ dá 2 vagas no National Amateur Inter-District Club Championship /" por "/ de 1998/99 a 2003 era o 2º nível, com o acesso pela fase nacional da National Amateur First Division (linha própria) / a linha cobre só 1998-2003: a liga segue, mas desde então só dá vagas no National Amateur Inter-District Club Championship, amador e sem acesso à liga nacional de franquias, fora do corte (seção 3, item 6) /". Trocar também "ligação com a Belize City First Division (linha própria) não clara" por "não é a Belize City First Division (linha própria, liga de cidade, topo até 1978/79)".
   Fonte: https://www.rsssf.org/tablesb/belize00.html

16. CORRIGE | nca-blz.csv | Orange Walk First Division, Stann Creek First Division, Cayo First Division, Corozal First Division, Toledo First Division e Belmopan First Division | Conferência e critério das decisões 12 a 15. Mesmo tratamento da BDFA First Division.
   - As seis aparecem em 1999/2000 no "Second Level" da RSSSF (Toledo como "Toledo District"), com vagas no Promotion Playoff. O nível mais alto é o 2º.
   Campos nas seis: divisao 3 → 2; fim atual → 2003; situacao ativo → extinto. O inicio fica (1984, 1972, 1998, 1998, 1998 e 1998).
   Na observação das seis, trocar "dá 2 vagas no National Amateur Inter-District Club Championship" por "de 1998/99 a 2003 era o 2º nível, com o acesso pela fase nacional da National Amateur First Division (linha própria) / a linha cobre só até 2003: a liga segue, mas desde então só dá vagas no National Amateur Inter-District Club Championship, amador e sem acesso à liga nacional de franquias, fora do corte (seção 3, item 6)". Na Belmopan First Division, trocar também "/ tem a Belmopan Second Division abaixo (linha própria)" por "/ tem uma Second Division abaixo (RSSSF 2024/25), fora do corte".
   Fonte: https://www.rsssf.org/tablesb/belize00.html

17. CORRIGE | nca-blz.csv | Belize Rural First Division | Conferência e critério. Mesmo tratamento. A RSSSF de 1999/2000 já tem a "Belize Rural North First Division" no "Second Level", e em 2002/03 a Belize Rural Football Association tinha "a team set to play in the B tournament".
   Campos: divisao 3 → 2; inicio 2002 → 1999; fim ? → 2003; situacao intermitente → extinto.
   Na observação, trocar "/ sem notícia depois de 2016/17 (Rural North) e ausente das 9 regiões do Inter-District de 2024, a confirmar" por "/ Belize Rural North First Division em 1999/2000 (RSSSF) / a linha cobre só 1999-2003, quando dava acesso / depois seguiu (Rural North até 2016/17), só com vagas em torneios amadores sem acesso, fora do corte (seção 3, item 6)".
   Fonte: https://www.rsssf.org/tablesb/belize03.html

18. CORRIGE | nca-blz.csv | Island League | Critério das decisões 12 a 17. A linha cobre só 2002/03, quando a liga de San Pedro foi "regional qualifier" do B Tournament, o 2º nível. Muda o nome para o daquela época.
   Campos: nome Island League → San Pedro Football Association First Division; divisao 3 (fica: abaixo do B Tournament); fim atual → 2003; situacao ativo → extinto.
   Observação nova inteira: "1ª divisão da San Pedro Football Association, de Ambergris Caye / em 2002/03 foi uma das 'regional qualifiers' do B Tournament, o 2º nível (RSSSF) / a linha cobre só 2002-2003 / depois a liga das ilhas virou a Island League (Ambergris Caye e Caye Caulker), que só dá vagas no National Amateur Inter-District Club Championship, amador e sem acesso, fora do corte (seção 3, item 6)"
   Fonte: https://www.rsssf.org/tablesb/belize03.html

19. SAI | nca-blz.csv | Belmopan Second Division | Conferência (ligas distritais). Sai. É a 2ª divisão de uma liga de associação e só aparece em 2024/25, quando a 1ª divisão já não dá acesso à liga nacional (decisão 16). A informação fica na observação da Belmopan First Division.
   Fonte: https://www.rsssf.org/tablesb/belize2025.html

20. SAI | nca-blz.csv | Mid-South League | Conferência e frente (nome e início a confirmar). Sai. Só aparece como uma das 9 regiões do National Amateur Inter-District Club Championship de 2024, sem acesso (decisão 12).
   Fonte: https://www.rsssf.org/tablesb/belize2024.html

21. ABERTA | nca-blz.csv | A-League 2004/05 e B-League 2004/05 e 2005/06 (não listadas) | Frente (A-League de 2004/05). As fontes não resolvem.
   - A RSSSF dá a A-League 2004/05 (Opening do Placencia Pirates) e a B-League, sem nível nem organizador, e põe a B-League de 2005/06 sob "Second Level 2005/06". Não há nota de acesso.
   - Falta: saber se a A-League ou a B-League davam acesso à liga nacional (National League da FFB de 2005 e 2006, BPFL depois).
   - Se davam: o fim da National Amateur First Division passa a 2005, com "A-League (2004/05) e B-League (2004/05 e 2005/06)" nos outros nomes. As ligas distritais das decisões 15 a 18 se estendem até 2005 só se a fonte mostrar que alimentavam essas ligas.
   - Se não davam: nada muda.
   Fonte: https://www.rsssf.org/tablesb/belize06.html

22. MANTER (sem linha nova) | nca-blz.csv | President's Cup de 2014 e Prime Minister's Cup de 2003 (não listadas) | Frente. Ficam fora.
   - O President's Cup 2014 não tem organizador nem critério de vaga na RSSSF. O Prime Minister's Cup 2003 foi de 8 convidados. Pela seção 3, item 6, torneio sem classificação sai.
   Fonte: https://www.rsssf.org/tablesb/belize2014.html

23. MANTER (sem linha nova) | nca-blz.csv | Super League of Belize e Champions of Champions Cup de 2008 (não listadas) | Frente. Ficam fora, pela D-221 (liga não filiada à federação) e pela regra das ligas dissidentes. A Super League já é citada na observação da Premier League of Belize.
   Fonte: https://en.wikipedia.org/wiki/Super_League_of_Belize

# Frente: República Dominicana, Cuba e Porto Rico (dom-cub-pur.csv)

#### CONCACAF, bloco 2: decisões das dúvidas da frente República Dominicana, Cuba e Porto Rico (dom-cub-pur.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf2-rev\domcubpur\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção". A Liga Mayor e o Campeonato Nacional de Fútbol (DOM) seguem partes da Liga Dominicana de Fútbol. O Torneo Nacional Superior, o Campeonato Nacional de Fútbol, a Puerto Rico Soccer League e a Liga Nacional de Fútbol de Puerto Rico seguem partes da Liga Puerto Rico Pro. Nenhuma decisão muda o nome de uma linha com slug (dom-1, cub-1, pur-1) nem o de um pai de parte. As duas dúvidas da conferência (Segunda División de Expansión e Copa LDF) são as mesmas da frente e aparecem uma vez só. Conferi concacaf.csv, cuw-hai.csv, os outros brutos do bloco 2 e as linhas MUNDO de conmebol-mundo.csv: nenhuma linha de DOM, CUB ou PUR se repete lá.

##### República Dominicana

1. SAI | dom-cub-pur.csv | Segunda División de Expansión | Conferência e frente (sub-23). Sai: é base.
   - A liga é sub-23 para todos, com uma exceção só: "El campeonato sub-23 permite la presencia de un jugador que sobrepase esa edad" (El Nuevo Diario, 27/9/2024).
   - A es.wikipedia diz: "En el 2022 se oficializó por parte de la LDF una competencia que sostiene el desarrollo de jugadores sub-23". Metade dos 18 times são reservas.
   - Pela seção 1, sub-23 para baixo é base e sai mesmo com acesso. Precedentes: a Gibraltar Intermediate League (sub-23 com até 5 acima da idade) e a Liga Revelação portuguesa.
   - A informação vai para a Liga Dominicana de Fútbol e para a LDF Serie B (decisões 2 e 3).
   Fonte: https://elnuevodiario.com.do/cibao-fc-consigue-su-tercer-titulo-corrido-en-la-liga-de-expansion-ldf/

2. CORRIGE | dom-cub-pur.csv | Liga Dominicana de Fútbol | Vem da decisão 1. O nome e o slug dom-1 não mudam (ela é pai da Liga Mayor e do Campeonato Nacional de Fútbol).
   - Na observação, trocar "desde 2025/26 com troca de clubes com a Segunda División de Expansión" por "em 2025 entraram três clubes da LDF Expansión (Salcedo, C.B.A. e Santa Fe), escolhidos para chegar a 12 (RSSSF), e o Atlético San Cristóbal caiu para ela em 2025/26".
   - No fim da observação, acrescentar " / abaixo, desde 2022, a LDF Expansión (Segunda División de Expansión, sub-23 com um jogador acima da idade, metade times reservas), que é base e fica fora, e as associações provinciais, sem acesso conhecido: a pirâmide listada termina aqui".
   Fonte: https://www.rsssf.org/tablesd/domrep2025.html

3. CORRIGE | dom-cub-pur.csv | LDF Serie B | Vem da decisão 1.
   - Na observação, trocar "/ sucedida em 2022 pela Segunda División de Expansión (linha própria)" por "/ em 2022 o 2º nível passou à LDF Expansión (Segunda División de Expansión), sub-23 e fora do inventário (base)".
   Fonte: https://es.wikipedia.org/wiki/Liga_Dominicana_de_Fútbol

4. MANTER e CORRIGE | dom-cub-pur.csv | Copa Liga Dominicana de Fútbol | Conferência e frente (repetida ou copa nova). Não é repetida: fica separada.
   - A RSSSF lista a Copa LDF como copa própria, "1st edition", e a chama de "a transitional tournament as the league changes to a fall-spring season". Jogaram só os 12 clubes da LDF.
   - A Copa Dominicana de 2015 e 2016 era da FEDOFUTBOL e aberta: em 2015 jogaram La Herradura, Bob Soles, Garrincha e outros clubes de fora da LDF.
   - Só a es.wikipedia junta as duas ("Copa Dominicana de Fútbol 2025"), sem fonte. O organizador, os participantes e os nove anos sem edição mostram outra copa.
   - No fim da observação, acrescentar " / separada da Copa Dominicana de Fútbol (da FEDOFUTBOL, 2015-2016, aberta a clubes de fora da LDF), que a Wikipédia es trata como a mesma copa".
   Fonte: https://www.rsssf.org/tablesd/domrepcuphist.html

5. MANTER e CORRIGE | dom-cub-pur.csv | Copa Dominicana de Fútbol | Frente (edições de 2017 a 2024). Fica com 2015-2016, extinta.
   - A RSSSF tem só 2015 e 2016. A es.wikipedia pula de 2016 para 2025, que é a Copa LDF (decisão 4). Nenhuma fonte tem edição de 2017 a 2024.
   - A copa nacional dos anos 1970 (final de 1972) não tem nome nem anos: fica sem linha, citada aqui.
   - Na observação, trocar "/ a Wikipédia es põe a Copa Liga Dominicana de Fútbol de 2025 (linha própria) como edição dela / a confirmar se houve edições de 2017 a 2024" por "/ em 2015 jogaram também clubes de fora da LDF / a Wikipédia es conta a Copa LDF de 2025 como edição dela, mas a RSSSF a lista como copa nova, da LDF e só com os 12 clubes da liga: linhas separadas (Copa Liga Dominicana de Fútbol) / nenhuma fonte tem edição de 2017 a 2024 / a RSSSF cita uma copa nacional nos anos 1970 (final de 1972), sem nome nem anos, que fica sem linha".
   Fonte: https://www.rsssf.org/tablesd/domrepcuphist.html

6. MANTER e CORRIGE | dom-cub-pur.csv | Supercopa de la República Dominicana | Frente (só está na es.wikipedia). Fica.
   - A LDF a apresentou em 7/2/2020: os dois finalistas de 2019 e os dois seguintes da tabela geral, com semifinais de ida e volta, final e troféu rotativo, antes da temporada (El Nuevo Diario).
   - As vagas são por posição na liga, sem promotor. Pelo critério do bloco 1, fica.
   - A observação atual erra em dois pontos: o organizador foi a LDF, e em 2019 não houve Copa para dar vaga.
   - Trocar a observação inteira por: "Supercopa LDF / da Liga Dominicana de Fútbol, antes da temporada de 2020, com os dois finalistas de 2019 e os dois seguintes da tabela geral (Pantoja, Cibao, Atlético Vega Real e Jarabacoa), semifinais de ida e volta e final (El Nuevo Diario, 7/2/2020) / a Wikipédia es a descreve como o jogo entre o campeão da LDF e o da Copa, mas em 2019 não houve Copa / só a edição de 2020 é conhecida / a RSSSF não a tem / fica pelas vagas por posição na liga".
   Fonte (a mesma): https://es.wikipedia.org/wiki/Supercopa_de_la_República_Dominicana

7. MANTER (sem linha) | dom-cub-pur.csv | Copa Independencia (não listada) | Frente. Fica fora porque é feminina.
   - A RSSSF põe a "III Copa Independencia" na página "Dominican Republic (Women) 2012", com a FEDOFUTBOL como fonte.
   - Na final de 2011 da página masculina, o gol é de "Dahiana Joseph".
   Fonte: https://www.rsssf.org/tablesd/domrep-wom2012.html

8. MANTER (sem linha) | dom-cub-pur.csv | associações provinciais e de cidade (não listadas) | Frente (AFDN, ASOFUTSADO, Torneo Metropolitano, torneios superiores de La Romana, Moca, Santiago e San Francisco de Macorís). Ficam fora.
   - A RSSSF de 2006-2007 descreve o Torneo Metropolitano e a Copa AFDN, mas não diz que eles mandavam clubes ao Campeonato Nacional. O de La Romana é um "city championship".
   - A regra 3 pede vaga no nacional, e nenhuma fonte a mostra. Se aparecer fonte, entra a 1ª divisão de cada associação, com o período da vaga.
   Fonte: https://www.rsssf.org/tablesd/domrep07.html

9. MANTER (sem linha) | dom-cub-pur.csv | Clásico Nordestano e Copa Salesiana (não listadas) | Frente. Ficam fora.
   - O Clásico Nordestano (2010-2014, chamado "Copa Gas Javier" em 2012) é um "regional tournament" amador, sem organizador nem critério de vaga.
   - A Copa Salesiana (2019/20) não tem nem campeão na lista. Nenhuma das duas é da federação ou dá acesso.
   Fonte: https://www.rsssf.org/tablesd/domrepcuphist.html

##### Cuba

10. SAI | dom-cub-pur.csv | Ligas Provinciales de Fútbol | Frente. Sai.
   - São amadoras e não têm acesso ao Campeonato Nacional, que desde 1978 é das seleções das províncias. Precedentes: "amadoras sem acesso saem" e as ligas regionais da FPF de Porto Rico.
   - A única vaga conhecida é a da Copa de Campeones y Subcampeones, que só teve 2006 e 2007. Ela não é o campeonato nacional, e não há anos nem organizador das ligas.
   - A informação vai para as decisões 11 e 12.
   Fonte: https://www.rsssf.org/tablesc/cuba07.html

11. CORRIGE | dom-cub-pur.csv | Torneo de Ascenso | Vem da decisão 10.
   - Na observação, trocar "/ sem 2º nível depois disso" por "/ sem 2º nível depois disso: a pirâmide listada termina aqui (as ligas provinciais de clubes, amadoras e sem acesso, ficam fora)".
   Fonte: https://www.rsssf.org/tablesc/cuba2011.html

12. MANTER e CORRIGE | dom-cub-pur.csv | Copa de Campeones y Subcampeones | Frente (se continuou). Fica com 2006-2007, extinta.
   - A RSSSF tem a 1ª edição em 2006 e a de 2007. A página de 2008 não tem copa.
   - As vagas são por título, sem promotor, e por isso a copa fica.
   - Na observação, trocar "/ só as edições de 2006 e 2007 são conhecidas na RSSSF" por "/ só as edições de 2006 e 2007 são conhecidas na RSSSF (a página de 2008 não tem copa) / organizador não citado, fica pelas vagas por título / as ligas provinciais de clubes, amadoras e sem acesso, ficam fora do inventário".
   Fonte: https://www.rsssf.org/tablesc/cuba05.html

13. MANTER (sem linha) | dom-cub-pur.csv | taças antigas de Cuba (Orense Fraternal 1913, Marañón 1914, Reina Victoria 1925, Campeones 1928, Armada 1928, Presidente Grau San Martín 1947) | Frente. Ficam fora: são troféus avulsos, sem organizador nem vaga (regra 6).
   Fonte: https://es.wikipedia.org/wiki/Campeonato_Nacional_de_Fútbol_de_Cuba

14. MANTER | dom-cub-pur.csv | Campeonato Cubano Profesional | Frente (período). Fica 1948-1956, pela RSSSF. A observação já traz a versão da Wikipédia es. Continua fora da cub-1 (decisão de 16/12).
   Fonte: https://www.rsssf.org/tablesc/cubachamp.html

15. MANTER (sem linha) | dom-cub-pur.csv | campeonato de Oriente (não listado) | Frente. Fica fora: não há fonte de nome, anos nem vaga. Se aparecer fonte, entra como estadual, com o período da vaga.
   Fonte: https://www.rsssf.org/tablesc/cubachamp.html

##### Porto Rico

16. MANTER | dom-cub-pur.csv | Liga Premier de Fútbol de Puerto Rico | Frente. Fica com divisão 1.
   - Numa liga extinta vale o nível mais alto que ela teve (seção 5.2).
   - A liga era da FPF ("under the jurisdiction of the Federación Puertorriqueña de Fútbol", "a new, unified league") e foi a oficial até 2005, enquanto a Liga Mayor era dissidente. Liga dissidente não conta na pirâmide (D-221).
   - A pur-1 não tem título dela porque a RSSSF dá 2003 como "apparently not played".
   Fonte: https://www.rsssf.org/tablesp/p-rico03.html

17. MANTER (sem linha) | dom-cub-pur.csv | Segunda División da Liga Nacional de Fútbol, 2014 e 2015 | Frente. Fica fora por falta de dados. A observação da LNF já a cita.
   Fonte: https://en.wikipedia.org/wiki/Liga_Nacional_de_Fútbol_de_Puerto_Rico

18. MANTER (sem linha) | dom-cub-pur.csv | Copa de Puerto Rico | Frente. Fica fora: a RSSSF não a cita, e a en.wikipedia não dá anos. Se aparecer fonte com anos e organizador, entra como copa extinta.
   Fonte: https://www.rsssf.org/tablesp/p-ricocuphist.html

19. MANTER (sem linha) | dom-cub-pur.csv | copas avulsas, de convite ou de patrocinador | Frente. Ficam fora.
   - As taças antigas são de festa ou de uma edição: San Juan Bautista, Copa 500, Fiestas de Boquerón, Alfonso XIII, Covadonga, Carnaval Atlético del Sur, Bouret e George Washington.
   - Também são avulsos ou de preparação: a Super Copa Gigante e a Copa Criolla (2014), a Copa Federación (2002), a Copa de Campeones (2005), o Torneo de Copa e a Recopa da LMFN (2006) e o torneio preparatório da FPF (2018).
   Fonte: https://www.rsssf.org/tablesp/p-ricocuphist.html

20. MANTER e CORRIGE | dom-cub-pur.csv | Copa Excelencia | Frente (organizador). Fica: é a copa da PRSL. A en.wikipedia diz: "The Puerto Rico Soccer League (PRSL) announced they will be celebrating their 3rd Cup of Excellence".
   - Na observação, trocar "/ organizador a confirmar" por "/ da Puerto Rico Soccer League, que fez a 3ª edição em 2017 (en.wikipedia)".
   Fonte (a mesma): https://www.rsssf.org/tablesp/p-ricochamp.html

21. MANTER (sem linha) | dom-cub-pur.csv | ligas regionais da FPF (Norte, Sur, Este, Oeste, Central, Metro) | Frente. Ficam fora: são amadoras e não têm acesso. A observação da Liga Puerto Rico Pro já as cita.
   Fonte: https://en.wikipedia.org/wiki/Puerto_Rican_football_league_system

##### Fecho da frente
- ABERTA: nenhuma.
- Saem 2 linhas: a Segunda División de Expansión (DOM) e as Ligas Provinciales de Fútbol (CUB). Nenhuma linha nova.
- Corrigidas 8 linhas: Liga Dominicana de Fútbol, LDF Serie B, Copa Liga Dominicana de Fútbol, Copa Dominicana de Fútbol, Supercopa de la República Dominicana, Torneo de Ascenso, Copa de Campeones y Subcampeones e Copa Excelencia.
- Depois das decisões: DOM com 5 competições e 2 partes, CUB com 4 e 0, PUR com 6 e 6 (sem mudança).

# Frente: Trinidad e Tobago, Guiana e Suriname (tri-guy-sur.csv)

#### CONCACAF, bloco 2: decisões das dúvidas da frente Trinidad e Tobago, Guiana e Suriname (tri-guy-sur.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf2-rev\triguysur\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção": as partes da TT Premier Football League (Port of Spain Football League, National League, Semi-Professional League) e da GFF Elite League (Champions of Champions, Carib League, NBIC Championship, GFF National Super League) ficam como estão. Quando a dúvida da conferência é a mesma de uma frente, ela aparece uma vez só. Conferi concacaf.csv, cuw-hai.csv, conmebol-mundo.csv (linhas MUNDO) e os outros seis brutos do bloco 2: nenhuma linha de tri-guy-sur.csv se repete lá. Nenhuma decisão muda o nome da TT Premier Football League (tri-1), da GFF Elite League (guy-1) nem da Suriname Major League (sur-1). A decisão 23 muda o nome de uma linha do Suriname (de SVB Eerste Divisie para SVB Hoofdklasse), e essa linha vira parte da Suriname Major League (decisão 26).

Critérios usados (os mesmos da Europa, da Oceania e do bloco 1):
- De uma liga de cidade só entra a 1ª divisão (seção 3, item 4). Precedente: a 2e e a 3e catégorie de Port-au-Prince, no bloco 1.
- Uma liga rival fora da federação sai quando o pacote do projeto não a conta. Precedentes: a Super League of Belize (D-221 B), a Canadian Soccer League depois de 2014 e a VVB belga. Ela só fica, como parte, quando o pacote a conta (a BPFL de Belize, o Asofútbol de Costa Rica).
- Uma copa antiga sem organizador conhecido fica quando tem várias edições e não há sinal de convite de promotor. Precedente: a Friendly Islands Biscuit Cup, na Oceania. Ela sai quando é copa de liga de cidade, quando é de jogo único ou quando nada mostra o alcance dela.

##### Trinidad e Tobago: a liga de Port of Spain e as copas dela

1. SAI | tri-guy-sur.csv | Port of Spain Second League | Conferência. Sai pela seção 3, item 4: de uma liga de cidade só entra a 1ª divisão, mesmo quando ela foi o título nacional. É o mesmo caso da 2e catégorie de Port-au-Prince (bloco 1, decisão 20 de cuw-hai). A informação vai para a observação da Port of Spain Football League (decisão 2). | https://www.rsssf.org/tablest/trinchamp.html

2. CORRIGE | tri-guy-sur.csv | Port of Spain Football League | Vem das decisões 1 e 3 a 7. A linha é parte da TT Premier Football League (decidido na junção). O nome não muda. Na observação, trocar "/ tinha 2ª divisão (Port of Spain Second League, linha própria)" por "/ tinha 2ª divisão (Second League, Second Class em 1931), com acesso (o Malvern subiu em 1946): a RSSSF lista campeões de 1911 a 1915, 1919, 1928 e 1944 / tinha copas próprias: a BDV Cup (Best Dark Virginia, SBDV Cup em 1933-1942, de 1910 a 1974, só para os clubes da 1ª divisão), a Bonanza Cup (1909-1928) e a POSL FL Cup (1965-1972) / a Wilson Cup (1911-1915 e 1946) e o President's Cup (1965-1972) eram copas de clubes da capital, sem organizador citado / tudo isso fica fora do inventário: de uma liga de cidade só entra a 1ª divisão (como a 2e catégorie de Port-au-Prince)". | https://www.rsssf.org/tablest/trincuphist.html

3. SAI | tri-guy-sur.csv | BDV Cup | Conferência. A RSSSF diz "apparently a type of league cup restricted to first division clubs": é copa da liga de Port of Spain. A seção 3, item 4 só aceita a 1ª divisão da liga de cidade. O precedente da Rīgas kauss vale só para a copa que foi a principal competição do país. Esta correu ao lado da liga e, desde 1927, ao lado do FA Trophy. Nota na decisão 2. | https://www.rsssf.org/tablest/trincuphist.html

4. SAI | tri-guy-sur.csv | Bonanza Cup | Conferência. Copa da liga de Port of Spain (em 1919, decidiu o título da liga). Mesmo motivo da decisão 3. Nota na decisão 2. | https://www.rsssf.org/tablest/trincuphist.html

5. SAI | tri-guy-sur.csv | POSL FL Cup | Conferência. "Port of Spain League Football League Cup": copa da liga de cidade. Mesmo motivo da decisão 3. Nota na decisão 2. | https://www.rsssf.org/tablest/trincuphist.html

6. SAI | tri-guy-sur.csv | Wilson Cup | Conferência e frente. Copa de clubes de Port of Spain (1911-1915 e, com o mesmo nome, 1946). A RSSSF não dá organizador, formato nem alcance. É copa local, e a seção 3, item 4 não aceita copa de cidade. Nota na decisão 2. | https://www.rsssf.org/tablest/trincuphist.html

7. SAI | tri-guy-sur.csv | President's Cup (1965-1972) | Conferência e frente. A RSSSF só dá os resultados, sem organizador, formato nem alcance. Os clubes conhecidos (Regiment, Police, Juniors, Maple, Defence Force) são todos da liga de Port of Spain, e a copa correu nos mesmos anos da POSL FL Cup. Nada mostra que fosse nacional: no máximo era copa de liga de cidade, que fica fora. Nota na decisão 2. | https://www.rsssf.org/tablest/trincuphist.html

##### Trinidad e Tobago: outras copas antigas

8. MANTER e CORRIGE | tri-guy-sur.csv | Gooden Chisholm Cup | Conferência e frente. Fica. São 43 anos de edições (1933-1975) na lista de copas da RSSSF, com clubes do norte e do sul de Trinidad: não é copa da liga de Port of Spain. Não há sinal de convite de promotor. A RSSSF diz que em 1934 o Casuals "won all available trophies", e ela estava entre esses troféus. Na observação, trocar "/ organizador não citado na RSSSF (a confirmar)" por "/ organizador não citado na RSSSF / fica no corte: 43 anos de edições na lista de copas da RSSSF, com clubes do norte e do sul, sem sinal de convite de promotor (critério das copas antigas sem organizador, como a Friendly Islands Biscuit Cup da Oceania)". | https://www.rsssf.org/tablest/trincuphist.html

9. ABERTA | tri-guy-sur.csv | Constantine Cup | Conferência e frente. A RSSSF só dá os vencedores (Malvern em 1974, 1975 e 1977; 1976 não conhecido), sem organizador, formato nem clubes. Uma busca não achou nada. Falta saber quem organizava e quem jogava. O que fazer em cada hipótese:
   - (a) se era copa da TTFA ou da National League, aberta aos clubes dela: MANTER, com o organizador na observação;
   - (b) se era troféu de jogo único, memorial ou de convite (o nome lembra Learie Constantine, morto em 1971): SAI.
   Recomendação: se a próxima rodada não achar fonte, SAI (três edições conhecidas, sem nada que mostre o alcance). | https://www.rsssf.org/tablest/trincuphist.html

10. MANTER | tri-guy-sur.csv | Sperling Cup, Hugh McClelland Cup, Hayward Shield, Red Cross Cup, Roy Joseph Cup e Hinds Memorial | Frente. Ficam.
   - A Sperling Cup tem vaga por título (campeão da TAFA x campeão da SAFA, pela RSSSF).
   - As outras cinco são campeonatos entre seleções regionais do país (norte, sul, nordeste). Entram com tipo selecoes, como no Brasil (seção 1).
   - A liga do sul (Southern Amateur Football Association) continua sem linha: a RSSSF não dá anos nem a lista dela, e a Sperling Cup não é o título nacional.
   | https://www.rsssf.org/tablest/trincuphist.html

11. MANTER (fora) | tri-guy-sur.csv | Allied Cup, McKinney Cup e Wincairns Trophy (não listadas) | Frente. Continuam fora: a Allied Cup teve uma edição só (1916), a McKinney Cup foi jogo de exibição (Everton x The Rest) e o Wincairns Trophy não tem formato. | https://www.rsssf.org/tablest/trincuphist.html

##### Trinidad e Tobago: liga rival e ligas nacionais

12. SAI | tri-guy-sur.csv | Trinidad and Tobago Premier Soccer League | Frente. Era uma liga profissional rival, fora da TTFA (1982-1983). O pacote tri-1 não a conta: em 1982 e 1983 ele conta o Defence Force, campeão da National League (D-41 B). Pelo critério das ligas rivais, sai, como a Super League of Belize (D-221 B) e a Canadian Soccer League depois de 2014. A informação vai para a observação da National League (decisão 13). | https://www.rsssf.org/tablest/trin82.html

13. CORRIGE | tri-guy-sur.csv | National League | Vem da decisão 12. A linha é parte da TT Premier Football League (decidido na junção). O nome não muda. No fim da observação, acrescentar: "/ em 1982 e 1983 correu ao lado a Trinidad and Tobago Premier Soccer League (TTPSL, Carib Professional League em 1983), liga profissional rival fora da TTFA, com 7 e 12 clubes (campeão as duas vezes: ASL Sports): fica fora do inventário, como a Super League of Belize / a lista da RSSSF conta os títulos dela, o tri-1 conta os do Defence Force (D-41 B)". | https://www.rsssf.org/tablest/trin82.html

14. MANTER | tri-guy-sur.csv | National League Division Two e Semi-Professional League | Frente. Ficam como estão.
   - A Division Two segue com início vazio e fim "?". A RSSSF só a mostra em 1978, e a Big Four Division e a Fourth Division de 1981 ficam na observação.
   - A Semi-Professional League fica com fim em 2001: de 1999 a 2001 foi a liga de acesso à PFL, pela RSSSF.
   | https://www.rsssf.org/tablest/trin98.html

##### Trinidad e Tobago: copas de hoje e ligas regionais

15. CORRIGE | tri-guy-sur.csv | FA Trophy | Frente. A Wikipédia en não tem edição depois de 2017-18, mas ainda a dá como disputada ("currently contested each December through March"). Não se sabe se ela acabou. As mudanças:
    - fim: de "2017" para "?";
    - situacao: de "extinto" para "intermitente";
    - na observação, trocar "/ última edição conhecida 2017 (RSSSF e Wikipédia en): continuação a confirmar" por "/ última edição conhecida 2017 (RSSSF e Wikipédia en) / a Wikipédia en ainda a dá como disputada de dezembro a março, sem edição depois de 2017-18: fim desconhecido".
    | https://en.wikipedia.org/wiki/Trinidad_and_Tobago_FA_Trophy

16. MANTER | tri-guy-sur.csv | TTPFL Knockout Cup e Super League Cup | Frente. Ficam com fim "?". A Wikipédia en só diz que a Knockout Cup "was introduced in the 2023 season", sem edições depois. A liga de reservas da TT Pro League segue sem linha: a Wikipédia en só diz que a liga planejava criá-la em 2007, sem anos nem formato. | https://en.wikipedia.org/wiki/TT_Premier_Football_League

17. MANTER (fora) | tri-guy-sur.csv | copas das associações regionais e ligas comunitárias (não listadas) | Frente. Continuam fora:
   - as copas das associações (EFA Trophy, NFA Trophy, SFA Cup, CFA Cup, Hugo Francis Cup, Emerald Cup, Superstar Cup...), como as copas das paróquias da Jamaica;
   - as ligas comunitárias que a RSSSF põe fora da pirâmide (Eddie Hart, Fyzabad, Mayaro, Arima, Point Fortin...).
   A North-Eastern FA (2012/13) e os nomes "Petrotrin Super League" e "Southwest Super League" ficam sem linha, porque nenhuma fonte mostra outra liga. Os nomes do sul já estão na observação da Southern FA Premier Division.
   | https://www.rsssf.org/tablest/trin2010.html

18. MANTER (fora) | tri-guy-sur.csv | Ascension Invitational League, Tobago Community Cup, Tobago Heritage Cup e President's Cup / Independence Bowl de 2001-2002 (não listadas) | Frente. Continuam fora. A Ascension Invitational League (2019 e 2022) tinha clubes convidados e sai como a OFC President's Cup, mesmo tendo sido jogada no lugar da liga em 2022. A nota já está na observação da TT Premier Football League. As outras não têm organizador nem formato. | https://www.rsssf.org/tablest/trin2022.html

##### Guiana

19. MANTER | tri-guy-sur.csv | NBIC Championship e Carib League | Conferência (nomes com patrocinador). Os nomes ficam, porque são os únicos conhecidos. A lista de campeões da RSSSF usa "NBIC Championship" (1998) e "Carib League" (1994/95-1997) como títulos das épocas. Os outros nomes também têm o patrocinador (NBIC Football Tournament, Carib National League, Carib Brewery League). É o caso da Rothmans Cup e da Friendly Islands Biscuit Cup, na Oceania. As duas são partes da GFF Elite League (decidido na junção). | https://www.rsssf.org/tablesg/guyanachamp.html

20. MANTER | tri-guy-sur.csv | GFF National Super League e Carib League | Frente. Ficam como estão.
   - A RSSSF chama o período de 2000/01 em diante de "National Football League", e a linha já tem esse nome na observação.
   - A Carib League fica numa linha só. A RSSSF diz que ela "later became a championship for the regional FA's and their sub-associations", mas o guy-1 conta os títulos de clube de 1994/95 a 1997, e isso já está na observação.
   - O Inter-Subassociation Tournament (1989, 1990) e o Inter-association Football Tournament (2013) seguem sem linha, por falta de dados.
   | https://www.rsssf.org/tablesg/guyanachamp.html

21. MANTER | tri-guy-sur.csv | GFF Super 16 Cup, Elite League Cup, GFF Super 8 e National Club Knock-out Tournament | Frente. Ficam. Continuam fora o Kashif and Shanghai (promotor, com clubes convidados), o Mayors Cup de Georgetown (convite) e as copas de patrocinador das associações (NaMilCo, Banks Beer Knock-out, GTT/Limacol, Turbo Knockout, Stag Revival...). | https://www.rsssf.org/tablesg/guyana2018.html

22. MANTER | tri-guy-sur.csv | as 9 ligas das associações regionais (da Georgetown Football League à Rupununi Football Association Champions League) e as Second Divisions de Georgetown e de Upper Demerara | Frente. Ficam como estão.
    - As 9 associações são a pirâmide da GFF abaixo da Elite League, que "operates on a system of promotion and relegation" (Wikipédia en). No Caribe, a pirâmide da federação entra mesmo amadora.
    - A dúvida sobre Bartica, Essequibo e Rupununi entrarem sempre no acesso já está na observação delas.
    - A Georgetown Football League fica com escopo local: a associação é da capital, e a liga foi o topo de fato antes de 1977/78.
    - A Georgetown Second Division fica, ao contrário da Port of Spain Second League (decisão 1). Ela é o 3º nível da pirâmide nacional de hoje (seção 3, item 1), e não a 2ª divisão de uma liga de cidade antiga.
    - Os anos de início seguem vazios. A RSSSF só dá o 1º campeão que conhece (Georgetown 1956, West Demerara 1990, Upper Demerara 1992, East Coast Demerara 1996, Berbice 1998, Essequibo 1999, East Bank e Rupununi 2000, Bartica 2006), e isso já está nas observações.
    | https://www.rsssf.org/tablesg/guyanachamp.html

##### Suriname: o topo antes e depois da Suriname Major League

23. CORRIGE | tri-guy-sur.csv | SVB Eerste Divisie | Conferência e frente. A linha se divide em duas, como no topo inglês: a Football League First Division (1888-1991) é parte da Premier League, e o 2º nível tem linha própria. A seção 3, item 3 dá o mesmo caminho: a linha antiga cobre só o período em que foi a principal.
    - Esta linha fica com o período de topo (1923/24 a 2023) e vira parte da Suriname Major League (decisão 26).
    - O 2º nível, de 2024 em diante, ganha linha nova (decisão 24).
    - A linha não tem slug. O id muda: sur-nac-svb-eerste-divisie passa à linha nova.
    As mudanças:
    - nome: de "SVB Eerste Divisie" para "SVB Hoofdklasse";
    - divisao: de "2" para "1";
    - fim: de "atual" para "2023";
    - situacao: de "ativo" para "extinto";
    - observação nova (texto inteiro): "Eerste Klasse (nos anos 1920 e 1930) / Hoofdklasse / Topklasse (2016/17) / Eerste Divisie (2017/18 a 2023) / liga da S.V.B., topo do país de 1923/24 a 2023 / a linha cobre só o período em que foi o topo: desde 2024 a liga segue com o nome Eerste Divisie no 2º nível, abaixo da Suriname Major League (SVB Eerste Divisie, linha própria) / os títulos de 1923/24 a 2023 são do campeonato surinamês no projeto (sur-1), sem os torneios anulados ou sem campeão (1929, 1941/42, 1955, 1958, 1960, 2019/20) / 1942-1945 sem liga: a M.V.O. (Militaire Voetbal Organisatie) organizou a Koningin Wilhelminabeker entre unidades militares (1943-1945), fora do inventário / ficam fora as tentativas da S.V.B. de 1914/15 e 1921, a do S.S.B. de 1919 e os títulos da R.K.S.C. de 1922 e 1923 (não oficiais) / até depois da 2ª Guerra só com clubes de Paramaribo / ficam fora as ligas das federações rivais, como no sur-1: a da K.V.B./N.G.V.B. (1924-1955, fora da FIFA, hoje a lidbond Nieuwe Generatie) e a da U.V.V. (1932/33)".
    | https://www.rsssf.org/tabless/surichamp.html

24. NOVA | tri-guy-sur.csv | SVB Eerste Divisie | Vem da decisão 23. A RSSSF de 2024 diz da Eerste Divisie: "due to the introduction of the Suriname Major League, this is now the second level". Linha: `SUR;nacional;;SVB Eerste Divisie;2;liga;2024;atual;ativo;continuação no 2º nível da liga da S.V.B. que foi o topo até 2023 (SVB Hoofdklasse, linha própria, parte da Suriname Major League) / 2º nível desde a criação da Suriname Major League, em 2024 / recebe os rebaixados da Suriname Major League (Wikipédia en) e os que sobem da SVB Tweede Divisie / em 2024 ninguém subiu: dois clubes do playoff de acesso foram expulsos da federação por manipulação de resultados (RSSSF) / fica fora do sur-1;https://www.rsssf.org/tabless/suri2024.html` | https://www.rsssf.org/tabless/suri2024.html

25. CORRIGE | tri-guy-sur.csv | Suriname Major League | Vem das decisões 23 e 24. O nome não muda (slug sur-1). Na observação, trocar "/ o projeto tem sur-1, que conta como um só campeonato os títulos da liga da S.V.B. desde 1923/24 (Hoofdklasse e Eerste Divisie, linha própria) e os da SML" por "/ o projeto tem sur-1, que conta como um só campeonato os títulos da liga da S.V.B. de 1923/24 a 2023 (SVB Hoofdklasse, linha própria, parte desta) e os da SML / a liga antiga segue desde 2024 no 2º nível (SVB Eerste Divisie, linha própria, fora do sur-1)". | https://en.wikipedia.org/wiki/Suriname_Major_League

26. PARTE | tri-guy-sur.csv | SVB Hoofdklasse (filho) → Suriname Major League (pai, slug sur-1) | Vem da decisão 23. Os dois são do Suriname. Frase: "Liga da S.V.B. que foi o topo do Suriname de 1923/24 a 2023, antes da Suriname Major League. Não houve unificação formal, mas o pacote sur-1 já conta os títulos dela como edições do campeonato surinamês, como a lista da RSSSF; desde 2024 a liga segue no 2º nível (SVB Eerste Divisie, linha própria)." O pacote sur-1 já tem essas edições. A observação dele diz: "a liga da federação oficial (S.V.B.), de 1923/24 a 2025/26". | https://www.rsssf.org/tabless/surichamp.html

##### Suriname: a federação rival

27. SAI | tri-guy-sur.csv | N.G.V.B.-competitie | Frente. Era a liga de uma federação rival e confessional (K.V.B., Katholieke Voetbalbond, depois N.G.V.B.), fora da FIFA, e o pacote sur-1 a deixa fora. Sai como as federações confessionais e paralelas da Europa (a RKF holandesa, a VVB belga) e como a Super League of Belize. A nota vai para a observação da SVB Hoofdklasse (decisão 23) e para a da lidbond Nieuwe Generatie (decisão 28). | https://www.rsssf.org/tabless/surichamp.html

28. CORRIGE | tri-guy-sur.csv | Competitie Nieuwe Generatie Voetbal Bond | Vem das decisões 27 e 29. Na observação:
    - trocar "é a antiga N.G.V.B., federação rival da S.V.B. até 1955 (N.G.V.B.-competitie, linha própria), que ficou como lidbond: sem unificação das ligas" por "é a antiga N.G.V.B., federação rival da S.V.B. até 1955, que ficou como lidbond / a liga da N.G.V.B. de 1924-1955 fica fora do inventário (federação rival, fora da FIFA e do sur-1)";
    - fazer também a troca de nível da decisão 29.
    | https://www.rsssf.org/tabless/surichamp.html

##### Suriname: o 3º e o 4º nível e as ligas das lidbonden

29. MANTER e CORRIGE | tri-guy-sur.csv | SVB Lidbondentoernooi, Randdistrictentoernooi e Interdistrictentoernooi (ficam) e as ligas das lidbonden (mudam de nível) | Frente. Os três torneios ficam como liga: são a própria divisão, e não uma fase.
    - A Wikipédia en (SVB Derde Divisie) dá ao Lidbondentoernooi "level on pyramid 3 (1973-2023), 4 (2024-present)", com os campeões e os vices das ligas das lidbonden.
    - Os três ficam separados, sem parte. A RSSSF lista os três com campeões próprios e diz que os dois antigos "were combined" em 2006.
    - Como o torneio é o 4º nível, as ligas das lidbonden, que mandam clubes a ele, ficam no 5º (ainda dentro do corte).
    As mudanças:
    - nas 18 ligas ativas (Competitie Albina Sport Bond, Competitie Brokopondo Sport Bond, Competitie Sport Bond Commewijne, Competitie Coronie Sport Bond, Competitie Moengo Sport Bond, Competitie Nickerie Voetbal Bond, Competitie Para Sport Bond, Competitie Saramacca Sport Bond, Competitie Wageningen Sport Bond, Competitie Sport- en Vormingscentrum Blauwgrond, Competitie Domburg Sport Bond, Competitie Kwatta Sport Bond, Competitie Sport Organisatie Leidingen en Omgeving, Competitie Lelydorp Sport Bond, Competitie Livorno Sport Organisatie, Competitie Meerzorg Sport Bond, Competitie Nieuwe Generatie Voetbal Bond, Competitie Wanica Sport Organisatie): divisao de "4" para "5"; na observação, trocar "4º nível nacional (3º até 2023)" por "5º nível nacional (4º até 2023), abaixo do SVB Lidbondentoernooi";
    - na Competitie Voetbal Bond Paramaribo Centraal: divisao de "3" para "4"; na observação, trocar "(3º nível na época)" por "(3º nível na época, e a liga no 4º)".
    | https://en.wikipedia.org/wiki/SVB_Derde_Divisie

30. REPETIDA | tri-guy-sur.csv | Competitie Pontbuiten Voetbal Bond (sai) e Competitie Wanica Sport Organisatie (fica) | Conferência e frente.
    - A RSSSF diz que "the Pontbuiten lidbond (P.V.B.) does not exist anymore" e que os clubes dela "appear to have entered the Wanica lidbond; possibly it was simply renamed".
    - A lidbond de Wanica não aparece como outra liga nas listas antigas da RSSSF, e as duas linhas não têm anos.
    - Fica uma linha só, a ativa.
    Na observação da Wanica, trocar "(randdistrict / os clubes do extinto Pontbuiten parecem ter ido para ela)" por "(randdistrict / antes Pontbuiten Voetbal Bond (P.V.B.): segundo a RSSSF, os clubes do P.V.B. parecem ter ido para a lidbond de Wanica, talvez numa simples troca de nome / clubes do P.V.B. ganharam o Randdistrictentoernooi em 1982, 1991 e 1997)". Se o código PON ficar sem uso, ele sai de subdivisoes.csv.
    | https://www.rsssf.org/tabless/suri3champ.html

##### Suriname: copas antigas

31. MANTER e CORRIGE | tri-guy-sur.csv | Emancipatiebeker, Dragtenbeker e Cup Bueno | Conferência e frente. Ficam. Cada uma tem várias edições na lista de copas da RSSSF (1927-1939, 1929-1939 e 1933-1936), entre os clubes da liga da S.V.B. Na época, a liga nacional era só de clubes de Paramaribo. A RSSSF não dá o organizador e não mostra convite de promotor. Na observação das três, trocar "organizador não citado na RSSSF (a confirmar)" por "organizador não citado na RSSSF / fica no corte: várias edições na lista de copas da RSSSF, entre os clubes da liga da S.V.B. (então só de Paramaribo), sem sinal de convite de promotor (critério das copas antigas sem organizador, como a Friendly Islands Biscuit Cup da Oceania)". | https://www.rsssf.org/tabless/suricuphist.html

32. SAI | tri-guy-sur.csv | Koningin Wilhelminabeker | Frente. A RSSSF diz que a M.V.O. organizou o futebol "temporarily" na guerra. Os participantes eram unidades militares ("Gecombineerde Troepen", "Vechtwagens"), e não clubes, e o inventário é de competições de clubes. A nota vai para a observação da SVB Hoofdklasse (decisão 23). | https://www.rsssf.org/tabless/suricuphist.html

33. MANTER (fora) | tri-guy-sur.csv | Walcott Cup, Amo Amateur Cup, Kampioenschap van de Kolonie (1934), Sterrentoernooi, Vierhoekstoernooi e JPF Trofee (não listadas) | Frente. Continuam fora.
    - A Walcott Cup e a Amo Amateur Cup eram entre seleções de federações de dois países.
    - O Kampioenschap teve uma edição só, entre seleções distritais.
    - As outras não têm lista nem organizador.
    | https://www.rsssf.org/tabless/surichamp.html

Total: 33 decisões, 1 delas ABERTA.
- Saem 10 linhas. São 7 de Trinidad e Tobago: a Port of Spain Second League, a BDV Cup, a Bonanza Cup, a POSL FL Cup, a Wilson Cup, o President's Cup de 1965-1972 e a Trinidad and Tobago Premier Soccer League. São 3 do Suriname: a N.G.V.B.-competitie, a Koningin Wilhelminabeker e a Competitie Pontbuiten Voetbal Bond (repetida).
- Entra 1 linha: a SVB Eerste Divisie de 2024 em diante.
- A SVB Hoofdklasse vira parte da Suriname Major League.
- Por país (competições / partes): TRI vai de 40/3 para 33/3, GUY fica com 16/4 e SUR vai de 34/0 para 31/1.

# Frente: Caribe norte (caribe-norte.csv)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf2-rev\caribenorte\decisoes.md

#### CONCACAF, bloco 2: decisões das dúvidas da frente Caribe norte (BER, BAH, CAY, TCA, VIR, VGB, AIA, MSR) (caribe-norte.csv) (26/12/2026)

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri nada das "Decididas na junção". As ligas de New Providence, Grand Bahama e Abaco seguem como partes da BFA Senior League. As de Saint Croix e de Saint Thomas e Saint John seguem como partes da U.S. Virgin Islands Premier League. O AFL Champions League segue como parte da AFA Senior Male League. As três dúvidas da conferência (Digicel Cup, Presidents Cup das Ilhas Virgens Britânicas e Grand Bahama Football League) são as mesmas de notas da frente e aparecem uma vez só. Não há repetida com concacaf.csv, cuw-hai.csv, conmebol-mundo.csv nem com os outros brutos do bloco 2: nenhum deles tem linha destes 8 países. Quase todas as páginas da RSSSF já estavam baixadas nos pacotes (data/coleta/<slug>/rsssf/).

Critérios usados, os mesmos da Europa, da Oceania e do bloco 1:
- fica a competição com vagas por título ou por posição na liga, mesmo sem organizador conhecido (Copa Fraternidad, Champions Cup irlandesa);
- saem os torneios de pré-temporada, os de um dia com jogos curtos e os de edição única sem critério de vaga;
- sai a competição fechada a uma categoria de times (militares, empresas), como as federações operárias e paralelas;
- nome de patrocinador só fica se for o único conhecido (Rothmans Cup).

##### Bermudas

1. CORRIGE | caribe-norte.csv | Bermuda Premier Division | Frente (datas da troca de nomes). A RSSSF chama o topo de "Division One" em 1967/68, de "First Division" até 1998/99 e de "Premier Division" desde 1999/00. Na observação, trocar "First Division (até a criação da Premier Division, nos anos 1990, a confirmar na RSSSF), Premier Division" por "First Division (até 1998/99, Division One em 1967/68), Premier Division (desde 1999/00)". O nome da linha não muda, e ela segue com o slug ber-1.
   Fonte: https://www.rsssf.org/tablesb/berm00.html

2. CORRIGE | caribe-norte.csv | Bermuda First Division | Frente (datas). A Second Division de 1998/99 era o 2º nível: o PHC subiu dela e foi campeão em 1999/00. Na observação, trocar "Second Division da B.F.U. desde 1963/64, First Division desde a criação da Premier Division (anos 1990, a confirmar na RSSSF)" por "Second Division da B.F.U. e da BFA de 1963/64 a 1998/99 (Division Two em 1967/68, Daihatsu Second Division em 1995/96, patrocínio), First Division desde 1999/00".
   Fonte: https://www.rsssf.org/tablesb/berm99.html

3. CORRIGE | caribe-norte.csv | Bermuda Second Division | Frente (fim do 3º nível). A linha junta duas coisas diferentes. A "Second Division" vista até 1998/99 era o 2º nível, que já está na Bermuda First Division. O único 3º nível antigo na RSSSF é a "Division Three" de 1967/68. Trocar:
   - nome: "BFU Division Three";
   - inicio e fim: 1967 e 1967; situacao: extinto;
   - observação inteira: "3º nível da B.F.U. (Bermuda Football Union), visto só em 1967/68, quando as divisões se chamavam Division One, Division Two e Division Three / período a confirmar na RSSSF / não confundir com a Second Division, que até 1998/99 foi o nome do 2º nível (Bermuda First Division, linha própria) / nos anos 1970 a RSSSF só mostra duas divisões / depois a Bermuda Commercial League (linha própria) foi o 3º nível";
   - fonte: https://www.rsssf.org/tablesb/berm68.html.
   A linha não tem slug nem é pai de parte.

4. MANTER e CORRIGE | caribe-norte.csv | Bermuda Commercial League | Frente (acesso regular). Fica como 3º nível. A RSSSF a chama de "Third Level" (1999/00), "A-Division (third level)" (2002/03), "Third to Fifth Level" (2006/07) e "Third and Fourth Level" (2008/09). Em 2008/09 o MR Onions e o Robin Hood subiram dela. Na observação:
   - trocar "(antes estava abaixo da Second Division)" por "(antes de 1999/00 ela já ficava logo abaixo da Second Division, que era então o 2º nível)";
   - trocar "/ a Commercial Cup, copa da liga, fica fora" por "/ a Commercial Cup, copa da liga, fica fora / em 2009/10 e 2010/11 a RSSSF mostra a Corona League, com clubes da antiga Commercial League (Tuff Dogs, BAA Wanderers, Robin Hood, Vasco Mariners), mas sem acesso visto e só com nome de patrocinador: fica fora".
   Fonte: https://www.rsssf.org/tablesb/berm09.html

5. SAI (não listar) | caribe-norte.csv | Corona League (não listada) | Frente. Fica fora. Em 2008/09 a RSSSF diz que "the commercial league will be discontinued". Nas tabelas de 2009/10 e 2010/11 não há acesso nem rebaixamento, e o nome é só de patrocinador. É amadora sem acesso (regra 6). A nota vai na decisão 4.
   Fonte: https://www.rsssf.org/tablesb/berm2010.html

6. MANTER | caribe-norte.csv | B.F.A. League, Bermuda Football Combination e Bermuda Football League | Frente (4 linhas de divisão 1). As três ficam, com linha própria. A RSSSF diz que a B.F.C. e a B.F.L. "both recognised the B.F.A. as the official federation". Não eram federações paralelas: eram as ligas de topo da federação, separadas pela segregação. A ber-1 começa só em 1963/64, e por isso não há parte. O mesmo vale para as duas Second Division delas.
   Fonte: https://www.rsssf.org/tablesb/bermchamp.html

7. SAI | caribe-norte.csv | Governor's Cup | Frente. Sai. A RSSSF diz que era "open to naval and military teams" e não dá organizador. Começou em 1913/14, antes da B.F.A., e seguiu até 1950 ao lado das copas civis. É uma competição fechada a uma categoria de times, não a copa da federação.
   Fonte: https://www.rsssf.org/tablesb/bermcuphist.html

8. CORRIGE | caribe-norte.csv | B.A.A. Cup | Vem da decisão 7. Na observação, trocar "/ sucedida pela Medal Competition (linha própria)" por "/ sucedida pela Medal Competition (linha própria) / antes dela houve a Governor's Cup (1913/14 a 1950), só de times militares e navais e sem organizador conhecido, que fica fora".
   Fonte: https://www.rsssf.org/tablesb/bermcuphist.html

##### Bahamas

9. CORRIGE | caribe-norte.csv | Grand Bahama Football League | Conferência e frente. A liga não continuou como liga regular. A RSSSF dá 2007 e 2008 como "not played". Em 2008/09 ela só vê na ilha uma liga de jovens ("apparently no senior league played"), e de 2009 a 2016 os campeões são "not known". O campeão de 2017 vem da en.wikipedia, sem explicação. Depois da fusão a ilha já não tinha vaga no título nacional. A linha segue como parte (junção, não reaberta). Trocar:
   - fim: de 2017 para 2006;
   - na observação, trocar "fundida em 2008 na BFA Senior League (linha própria), mas a RSSSF dá um campeão em 2017 (situação depois de 2008 a confirmar)" por "não disputada em 2007 e 2008 e fundida em 2008 na BFA Senior League (linha própria) / a RSSSF e a en.wikipedia dão ainda um campeão em 2017, sem dizer o que foi a edição: depois da fusão a ilha não tinha mais vaga no título nacional, e o período para em 2006".
   Fonte: https://www.rsssf.org/tablesb/bahamachamp.html e https://www.rsssf.org/tablesb/bahama09.html

10. MANTER | caribe-norte.csv | BFA Senior League | Frente (1ª final de 1990/91). O inicio 1990 fica. A final de maio de 1992 foi a "Second annual BFA Bahama Cup National Championship", e a observação já explica isso. A linha segue com o slug bah-1.
    Fonte: https://www.rsssf.org/tablesb/bahama92.html

11. SAI (não listar) e CORRIGE | caribe-norte.csv | Abaco Football League | Frente (copas de Abaco de 2013). Não entram. Em 2013 a ilha tinha liga, Knock-out Cup e Independence Cup, mas já não tinha vaga no título nacional: é amador sem acesso. Na observação, trocar "/ período a confirmar na RSSSF" por "/ período a confirmar na RSSSF / a RSSSF mostra ainda uma liga e duas copas de Abaco em 2013, já sem vaga no título nacional: ficam fora".
    Fonte: https://www.rsssf.org/tablesb/bahama2013.html

##### Ilhas Cayman

12. REPETIDA | caribe-norte.csv | Digicel Cup e CIFA President's Cup | Conferência (nome de patrocinador). São a mesma copa. A RSSSF diz que a Digicel Cup foi "succeeded by the President's Cup" depois de 2013. A en.wikipedia ("sponsored by Digicel") lista as duas numa tabela só. Sai a Digicel Cup e fica a CIFA President's Cup, com:
    - inicio: 2006;
    - observação inteira: "copa da CIFA desde 2006 / Digicel Cup (patrocínio, de 2006 a 2012/13), President's Cup desde 2013/14 / a RSSSF diz que a President's Cup sucedeu a Digicel Cup, e a en.wikipedia lista as duas como a mesma copa".
    Nenhuma das duas tem slug nem é pai de parte.
    Fonte: https://en.wikipedia.org/wiki/Cayman_Islands_Digicel_Cup

13. SAI (não listar) | caribe-norte.csv | Esso Football Fever (não listada) | Frente. Fica fora. São 3 edições (1992/93 a 1994/95), sem organizador, sem critério de vaga e só com o nome do patrocinador. Precedente: a Heineken Cup de Granada.
    Fonte: https://www.rsssf.org/tablesc/caymancuphist.html

14. MANTER e CORRIGE | caribe-norte.csv | CIFA Division Two | Frente. Fica como reservas. Desde 2022 só tem times B, e nenhuma tabela de 2022 a 2025/26 marca acesso. Na observação, trocar "desde 2022, sem acesso" por "desde 2022, sem acesso visto (a RSSSF a chama de 3º nível numa nota da Vice President's Cup, mas só há times B)".
    Fonte: https://www.rsssf.org/tablesc/cayman2026.html

15. NOVA | caribe-norte.csv | CIFA Vice President's Cup | É a copa da CIFA para os times da Division One e da Division Two, como o BFA Shield das Bermudas:
    `CAY;nacional;;CIFA Vice President's Cup;;copa;2022;2024;intermitente;Vice President Cup / copa da CIFA para os times da Division One e da Division Two (2º nível e times B), vista em 2022/23, 2023/24 e 2024/25 / não aparece em 2025/26 / continuação a confirmar na RSSSF;https://www.rsssf.org/tablesc/cayman2025.html`
    Fonte: https://www.rsssf.org/tablesc/cayman2024.html

##### Ilhas Virgens Britânicas

16. CORRIGE | caribe-norte.csv | BVIFA FA Cup | Conferência. As duas linhas ficam separadas. A RSSSF diz que a "Presidents Cup 2026 (first)" foi "contested between all clubs ... probably to be seen as successor to the FA Cup". O "Clash of the Big 4" de 2026 é a "BVIFA SuperCup 2026", "called Presidents Cup until last season". Houve uma 2ª Presidents Cup em outubro de 2026. Trocar a observação inteira por: "copa da BVIFA com todos os clubes / FA Cup em 2024 e 2025 / Presidents Cup em 2026 (duas edições no ano: a de maio e junho fecha a temporada 2025/26, a de outubro é da 2026/27), que a RSSSF vê como sucessora da FA Cup / não confundir com a President's Cup de 2017 a 2025, o 'Clash of the Big 4' entre os 4 primeiros da liga (BVIFA SuperCup, linha própria) / antecessora sem unificação: Terry Evans Knockout Cup (linha própria)".
    Fonte: https://www.rsssf.org/tablesb/brmaagd2026.html

17. CORRIGE | caribe-norte.csv | BVIFA SuperCup | Mesma dúvida. Trocar a observação inteira por: "'Clash of the Big 4', torneio pós-temporada entre os 4 primeiros da liga nacional, sem valer o título / President's Cup ou Presidents Cup de 2017 a 2025 (sem edição em 2019 e 2020), BVIFA SuperCup desde 2026 / não confundir com a Presidents Cup de 2026, com todos os clubes, que é a BVIFA FA Cup (linha própria) / a Heineken Challenge Cup de 2012 (linha própria) teve o mesmo formato, sem ligação conhecida".
    Fonte: https://www.rsssf.org/tablesb/brmaagd2026.html

18. NOVA | caribe-norte.csv | Heineken Challenge Cup | Frente. A RSSSF diz "4 best League teams qualified": vagas por posição, então fica no corte (critério do bloco 1). Não há fonte que a ligue à de 2017, e o patrocinador é o único nome conhecido:
    `VGB;nacional;;Heineken Challenge Cup;;copa;2012;2012;extinto;edição única em 2012, entre os 4 primeiros da liga nacional, com nome de patrocinador (o único conhecido) / organizador não citado na RSSSF / fica no corte pelas vagas por posição na liga / mesmo formato do Clash of the Big 4 de 2017 em diante (BVIFA SuperCup, linha própria), sem ligação conhecida;https://www.rsssf.org/tablesb/brmaagd2012.html`
    Fonte: https://www.rsssf.org/tablesb/brmaagd2012.html

19. SAI (não listar) | caribe-norte.csv | Men's Festival Cup 2020 e Emmet Caines Pre-Season Knockout 2023 (não listadas) | Frente. Ficam fora. O Emmet Caines é de pré-temporada, fora pela seção 1. O Festival Cup teve edição única em agosto de 2020, com a liga parada pela covid-19, sem organizador nem critério de vaga.
    Fonte: https://www.rsssf.org/tablesb/brmaagd2020.html e https://www.rsssf.org/tablesb/brmaagd2024.html

##### Ilhas Virgens Americanas

20. SAI (não listar) e CORRIGE | caribe-norte.csv | USVI President's Cup | Frente (a de 2008). Não é a mesma copa: a RSSSF chama a de 2014 de "first ever edition", e a de 2008 só tem dois jogos de clubes de Saint Croix, sem dados. Na observação, trocar "/ a President's Cup de 2008, de Saint Croix, a confirmar na RSSSF" por "/ a RSSSF chama a de 2014 de 'first ever edition': a President's Cup de 2008, com dois jogos conhecidos de clubes de Saint Croix, é outro torneio, sem dados, e fica fora".
    Fonte: https://www.rsssf.org/tablesu/usamaagd2015.html e https://www.rsssf.org/tablesu/usamaagd08.html

##### Anguilla

21. SAI (não listar) | caribe-norte.csv | League Commissioner's Cup 2020 e Soccerama (não listadas) | Frente. Ficam fora. O Commissioner's Cup teve uma edição, com semifinal e final, sem critério de vaga. O Soccerama é de um dia, com jogos de 2x10 minutos, como o de Antígua.
    Fonte: https://www.rsssf.org/tablesa/anguilla2020.html

22. MANTER | caribe-norte.csv | AFL Champions League | Frente. Não reabro: a junção já a pôs como parte da AFA Senior Male League.
    Fonte: https://www.rsssf.org/tablesa/anguilla2022.html

##### Turks e Caicos

23. MANTER (sem linha nova) | caribe-norte.csv | liga de Grand Turk (não listada) | Frente. Fica sem linha. As páginas da RSSSF de 1999 a 2026 não mostram liga de Grand Turk. Em 2016 o Grand Turk United FC jogou a própria Provo Premier League, que é a liga nacional.
    Fonte: https://www.rsssf.org/tablest/turkscaicos2016.html

Abertas: 0.

# Frente: Caribe leste (caribe-leste.csv)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf2-rev\caribeleste\decisoes.md (o texto completo está lá, 33 decisões numeradas no formato AÇÃO | arquivo | nome | o que fazer | fonte).

Não reabri as "Decididas na junção" (a SVGFF Knock-Out Cup fica extinta). Nenhuma repetida com os outros brutos. Nenhum nome de linha com slug muda.

ATG
1. MANTER | caribe-leste.csv | Antigua and Barbuda Premier Division | o início fica 1928 (a RSSSF diz que a liga foi fundada em 1928; Granada e Barbados seguem o mesmo uso) | rsssf antigchamp
2. MANTER (sem linha) | Barbuda, CTV Warriors Cup, JOMA Knock-Out 2022, Soccerama 2006 | ficam fora | rsssf antigcuphist

SKN
3. MANTER e CORRIGE | N1 League | divisão 1 (ramo paralelo de Névis, sem acesso nem queda; a en.wikipedia diz que a SKNFA organiza e põe nível 1). Troca na observação. Recomendo o mesmo para Saint-Barthélemy | en.wikipedia N1_League
4 e 5. MANTER | SKNFA Carnival Cup e SKNFA Easter Cup | vagas por posição | rsssf stkittscuphist
6. CORRIGE | SKNFA Division 2 | o fim passa de ? para 2007, pela última temporada vista | rsssf stkitts08
7. MANTER (sem linha) | Sandy Point e Champion of Champions Trophy de 1978 | ficam fora

DMA
8. MANTER e CORRIGE | DFA Champions Cup | não é repetida do President's Cup: a RSSSF põe em seção própria, 4 dos 8 clubes se repetem, sem unificação | rsssf domi2026
9. MANTER e CORRIGE | Dominica Intermediate Division | não é repetida: coexistiu com a First Division em 2012. A divisão 2 está certa (o nível mais alto que teve, em 1987/88) | rsssf domi2012
10. MANTER | Dominica First Division
11 e 12. MANTER e CORRIGE | DFA Nations Cup (20 clubes em 2018) e Patrick John's Cup (29 clubes) | sem convite. A observação troca "organizador a confirmar"
13. MANTER (sem linha) | All-Nations Tournament e Presidents Cup de 1986

LCA
14. CORRIGE | Saint Lucia District Leagues | a divisão passa de 3 para 1: foram o topo até os anos 1980 e não há liga nacional de clubes desde 2024. Dá 1 nas duas hipóteses. Troca na observação | rsssf stluciachamp
15. PARTE | SLFA President's Cup -> SLFA First Division (slug lca-1, nome igual) | a edição de 2015 é o título nacional (aberta aos 2 primeiros de 19 distritos) e o pacote lca-1 a conta. A de 2018 foi o torneio de acesso. Frase da relação e observações nas duas | rsssf stlucia2015
16. MANTER e CORRIGE | SLFA Second Division | uma linha só, com nota do acesso de 2018 pelo President's Cup
17. MANTER (sem linha) | Blackheart Knockout, Daren Sammy Cup e Carib Cup 1999

VIN
18. CORRIGE | Saint Vincent Regional Leagues | a divisão passa de 4 para 3: a Second Division acabou em 2022/23 e todos subiram ao Tier II. Fica uma linha só | rsssf stvin2023
19. CORRIGE | Bequia Football League | a divisão passa de 4 para 3: a RSSSF a lista no Regional Championship | rsssf stvinchamp
20. CORRIGE | Mustique Soccer League | a divisão passa de 4 para 3, pelo mesmo motivo
21. MANTER (sem linha) | Union Island, Canouan e Verral Shield

GRN
22. CORRIGE | Carriacou and Petite Martinique Football League | a divisão passa de 1 para 3: os Stingrays da ilha entraram no 2º nível | rsssf grenada2021
23. SAI | GFA Super Knockout | é o Waggy T, torneio de promotor (Wayne Redhead e equipe, prêmio em dinheiro), corre ao lado da GFA Super Cup desde 2024 | rsssf grenadawaggyhist
24. CORRIGE | GFA Super Cup | nota sobre o Waggy T
25. CORRIGE | GFA Cup | a observação perde o "(ver dúvidas)" e a Heineken Cup fica fora
26. MANTER | GFA First Division | as divisões de antes de 1983 ficam juntadas pelo nível

BRB
27. REPETIDA | Championship Cup x Barbados FA Cup | sai o Championship Cup. A copa da BFA é o "Knock-Out Tournament (Champions Cup)", e a final de 2026 é a do BFA Champions Cup. Na FA Cup: o fim vira atual, a situação vira intermitente e a observação é reescrita (texto inteiro no arquivo) | rsssf barb2019
28. MANTER e CORRIGE | Prime Minister's Cup | não é a FA Cup. Organizado na BFA, com comitê próprio e verba do Ministério dos Esportes. As vagas saem pela tabela de 2023, sem convite | nationnews 2024/07/10
29 a 32. SAI | Guinness Super 8 Cup, Carib/Multi-Choice Cup, Milisport Cup e Capellisport Super Cup | os clubes não vêm por posição: em 2006 entrou um rebaixado e um 4º de zona da 3ª divisão; em 1998 o BDF, empatado no topo, ficou de fora; em 2002/03 jogaram time de veteranos e seleção de liga local; em 2019 a única edição deixou fora o 3º e o 4º de uma zona. São só nomes de patrocinador ou de empresa, sem organizador
33. MANTER | Football Challenge Cup | antecessora sem unificação

# Frente: Ilhas francesas e holandesas (caribe-fra-ned.csv)

#### CONCACAF, bloco 2: decisões das dúvidas da frente Ilhas francesas e holandesas (GUF, GLP, MTQ, SMN, SXM, ARU, BON) (caribe-fra-ned.csv) (26/12/2026)

Arquivo: C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\2b8e9c56-1102-44f0-975b-b972a0c05588\scratchpad\concacaf2-rev\caribefraned\decisoes.md

Formato: AÇÃO | arquivo | nome exato da linha | o que fazer | fonte.

Não reabri as "Decididas na junção": o Championnat de la Ville e o Championnat de la Commune seguem PARTES da Régional 1 da Martinica, e o trecho de rascunho da Ligue de Saint-Martin já saiu. A decisão 18 troca outro trecho da mesma observação, o do district das îles du Nord, que era dúvida da conferência. As dúvidas da conferência sobre Saint-Barthélemy, o district das îles du Nord, a Coupe La Protectrice e os nomes de patrocinador são as mesmas das notas da frente: aparecem uma vez só. Conferi concacaf.csv, cuw-hai.csv, conmebol-mundo.csv, ofc.csv (linhas MUNDO) e os outros brutos do bloco 2. Nenhuma linha de caribe-fra-ned.csv se repete neles. A Coupe D.O.M. (concacaf.csv) e a Coupe des clubs champions de l'Outre-Mer (MUNDO) ficam separadas da Ligue des Antilles.

Critério usado, o mesmo do bloco 1 e da Oceania:
- fica a competição com vagas por título ou por posição na liga, mesmo sem organizador conhecido;
- sai a que tem clubes escolhidos ou composição sem regra, mesmo com organizador oficial (OFC President's Cup, Torneo Grandes de Centroamérica);
- sai a federação de fora da confederação e da FIFA, sem acesso a uma pirâmide de membro (precedente: a KTFF turco-cipriota, no bloco 3 da Europa);
- sai a copa de edição única com nome de empresa ou de mídia e sem organizador oficial (precedente: as copas de um ano só da Martinica, que a frente já deixou fora).

Nenhuma decisão muda o nome de uma linha com slug ou que seja pai de parte. A Ligue de Saint-Martin (slug smn-1) muda só a observação.

##### Guiana Francesa

1. MANTER e CORRIGE | caribe-fra-ned.csv | Championnat de Guyane | Frente (linha própria ou só observação). Fica em linha própria.
   - É antecessora sem unificação oficial (seção 4): a guf-1 não conta estes títulos.
   - A RSSSF diz "first championship held 1912, football league created 1962". Ela dá cinco títulos do ASL Le Sport Guyanais (1937, 1945, 1947, 1951/52 e 1957/58) e "unknown" nos outros anos até 1962.
   Na observação, trocar "/ organizador antes de 1962 a confirmar na RSSSF" por "/ a RSSSF não cita o organizador de antes de 1962 ('first championship held 1912, football league created 1962') / de 1958 a 1962 os anos também são desconhecidos".
   Fonte: https://www.rsssf.org/tablesf/frguychamp.html

2. MANTER (sem linha nova) | caribe-fra-ned.csv | Coupe des Arbitres, Coupe UNAF, Coupe des Savanes e copas municipais de Cayenne e de Kourou (não listadas) | Frente. Ficam fora.
   - Nenhuma é da Ligue de Football de la Guyane. As duas primeiras levam no nome a associação de árbitros (Coupe de l'AGAF, UNAF).
   - A lista de copas da RSSSF não dá organizador nem critério de vaga para elas.
   - As municipais seriam copas de cidade, que a regra 4 não aceita.
   Fonte: https://www.rsssf.org/tablesf/frguycuphist.html

3. MANTER (sem linha nova) | caribe-fra-ned.csv | Coupe des Guyanes (não listada) | Frente. Fica fora.
   - A fr.wikipedia não cita organizador. Ela diz só que a copa junta "les meilleurs clubs de Guyane, du Suriname et du Guyana".
   - A composição muda sem regra. O ASC Le Geldar jogou de 2008 a 2011, mesmo sem ser campeão. Foram 2 clubes do Suriname em 2009 e 2 da Guiana em 2010. Em 2012 um clube da Guiana entrou no lugar de outro.
   - Só a edição de 2012 e o Tournoi du plateau des Guyanes de 2014 trazem os clubes como campeão e vice.
   - Sem classificação definida, é o caso do Torneo Grandes de Centroamérica (bloco 1).
   - Se uma fonte mostrar vagas fixas por título, ela entra com pais CONCACAF e escopo internacional, de 2008 a 2014.
   Fonte: https://fr.wikipedia.org/wiki/Coupe_des_Guyanes_de_football

##### Guadalupe

4. MANTER e CORRIGE | caribe-fra-ned.csv | Première Division (GLP) | Frente e conferência (o 4º nível e o district das îles du Nord). Fica uma linha.
   - Até 2016/17 a RSSSF a mostra como uma divisão só, em grupos.
   - A fr.wikipedia dá três níveis regionais com 14 clubes cada (Régional 1, 2 e 3). Abaixo deles, "les quatre districts départementaux : Basse-Terre, Grande-Terre, Marie-Galante et îles du Nord".
   - O nome de hoje e o início continuam sem fonte.
   Na observação, trocar "4º nível da Ligue Guadeloupéenne, em grupos por district (Basse-Terre, Grande-Terre, Marie-Galante e îles du Nord, pela fr.wikipedia)" por "4º nível da Ligue Guadeloupéenne, em grupos por district (a fr.wikipedia cita os quatre districts départementaux: Basse-Terre, Grande-Terre, Marie-Galante e îles du Nord / o futebol de Saint-Martin tem campeonato próprio desde 1970, linha SMN, e nenhuma fonte mostra acesso dele à pirâmide de Guadalupe)".
   Fonte: https://fr.wikipedia.org/wiki/Championnat_de_Guadeloupe_de_football

5. MANTER | caribe-fra-ned.csv | Régional 1 (GLP) | Frente (as ligas de Grande-Terre e de Basse-Terre até 1943). Ficam só na observação.
   - A RSSSF dá só a fundação delas: a Ligue Sportive de la Grande-Terre em 1931 e a Union Sportive Basse-Terrienne em 1933. Em 1939 elas se fundiram na Fédération Sportive de Guadeloupe.
   - A lista não traz campeões por ilha. A nota de 1941 diz que foi "the first ever championship for the whole island".
   - Sem anos de edição, não há como fazer uma linha.
   - Se uma fonte der os anos, as duas entram como PARTE da Régional 1 (pai do mesmo país, slug glp-1): são fases classificatórias do título, como o Championnat de la Ville e o de la Commune na Martinica.
   Fonte: https://www.rsssf.org/tablesg/guadchamp.html

6. MANTER (sem linha nova) | caribe-fra-ned.csv | Coupe Générale des Eaux e Tournoi Guy Roch (não listados) | Frente. Ficam fora.
   - A Coupe Générale des Eaux aparece só como link na caixa de navegação da fr.wikipedia, sem descrição, anos nem organizador. O nome é de uma empresa.
   - O Tournoi Guy Roch é de pré-temporada. Em 2015 teve 8 clubes em 2 grupos, sem critério de vaga na RSSSF. É outro caso que o Trophée Yvon Lutbert (decisão 9), que só junta campeões.
   Fonte: https://rsssf.org/tablesf/frant2016.html

##### Martinica

7. CORRIGE | caribe-fra-ned.csv | Première Division (MTQ) | Frente (o 4º nível depois de 2016). fim: de "?" para "2015". A situação fica "extinto".
   - O campeão da Première Division jogou o Trophée Yvon Lutbert de 2015 ("winners Première Division", RSSSF) e o de 2016.
   - A reforma de agosto de 2016 deixou três níveis: Régional 1, 2 e 3 (fr.wikipedia).
   - O Trophée Yvon Lutbert de 2022 já junta só os campeões da R1, da R2 e da R3.
   Na observação, trocar "/ pode ter continuado com outro nome depois da reforma de 2016 (situação a confirmar)" por "/ o campeão jogou o Trophée Yvon Lutbert até 2016 / a reforma de agosto de 2016 deixou três níveis (Régional 1, 2 e 3, fr.wikipedia), e o Trophée Yvon Lutbert de 2022 junta só os campeões da R1, da R2 e da R3: última temporada em 2015/16".
   Fonte: https://fr.wikipedia.org/wiki/Championnat_de_Martinique_de_football

8. CORRIGE | caribe-fra-ned.csv | Régional 3 (MTQ) | Vem da decisão 7. É o último nível listado (regra 1 da seção 3). No fim da observação, acrescentar "/ desde a reforma de 2016 é o último nível da Ligue (a Première Division, 4º nível, acabou em 2015/16)".
   Fonte: https://fr.wikipedia.org/wiki/Championnat_de_Martinique_de_football

9. CORRIGE | caribe-fra-ned.csv | Trophée du Conseil Général | Frente (o organizador e o papel dele). Fica, mas com o nome, o tipo e o período de hoje.
   - É o mesmo torneio do Trophée Yvon Lutbert. A RSSSF junta os dois numa seção, com 1997 como 1ª edição.
   - Ele segue vivo: houve a edição de 2022, depois de "deux ans d'interruption dus au Covid".
   - Ele abre a temporada e é organizado pela Collectivité Territoriale de Martinique "avec le concours de la Ligue de Football".
   - As vagas são por título:
     - em 2015 e 2016, os campeões da Division d'Honneur, da P.H.R., da P.H. e da Première Division;
     - em 2022, o vencedor da Coupe de la Martinique e os campeões da R1, da R2 e da R3.
   - Não é amistoso de pré-temporada, porque só entram campeões. Fica como supercopa.
   Campos:
   - nome: de "Trophée du Conseil Général" para "Trophée Yvon Lutbert". O id muda. A linha não tem slug nem filhos.
   - tipo: de "copa" para "supercopa".
   - fim: de "2018" para "atual".
   - situação: de "extinto" para "ativo".
   Observação nova inteira: "Trophée du Conseil Général até 2011, Trophée Yvon Lutbert desde 2012 / torneio que abre a temporada da Martinica, do Conseil Général e hoje da Collectivité Territoriale de Martinique, com o concurso da Ligue de Football de la Martinique / vagas por título: em 2015 e 2016 os campeões da Division d'Honneur, da P.H.R., da P.H. e da Première Division, em 2022 os campeões da R1, da R2 e da R3 e o vencedor da Coupe de la Martinique / 1ª edição em 1997, 2005 cancelada, sem disputa em 2020/21 e 2021/22 (covid) / só entram campeões, por isso não é amistoso de pré-temporada".
   Fonte: https://www.rsssf.org/tablesm/martincuphist.html (a 1ª edição e os dois nomes). Os participantes de 2015 estão em https://rsssf.org/tablesf/frant2016.html. O organizador e a edição de 2022 estão em https://rci.fm/martinique/infos/Sport/Retour-du-Trophee-Yvon-Lutbert (imprensa local, porque o site da Ligue deu erro 403).

10. MANTER e CORRIGE | caribe-fra-ned.csv | Coupe Théolade | Frente (organizador e papel). Fica.
    - São 47 edições de 1927 a 1982 na lista de copas da RSSSF.
    - A Coupe Esso de 1951 foi "between champions and Coupe Théolade winners". A Théolade era a copa da ilha antes da Coupe de la Martinique (1952/53).
    - Não há sinal de convite nem de promotor.
    Na observação, trocar "/ organizador a confirmar na RSSSF" por "/ a RSSSF não cita o organizador / era a copa da ilha antes da Coupe de la Martinique (1952/53) e seguiu ao lado dela até 1982".
    Fonte: https://www.rsssf.org/tablesm/martincuphist.html

11. MANTER (sem linha nova) | caribe-fra-ned.csv | Challenge de la Ligue 2010 (não listado) | Frente. Fica fora. É de edição única, como as copas de um ano só da Martinica que a frente já deixou fora. Ele não está na lista de copas da RSSSF. A edição de 2010 da Coupe de la Ligue já está na linha própria.
    Fonte: https://www.rsssf.org/tablesm/martincuphist.html

##### Antilhas Francesas (linhas CONCACAF)

12. MANTER e CORRIGE | caribe-fra-ned.csv | Coupe La Protectrice | Conferência e frente (vaga ou convite, nome de patrocinador). Fica, com o nome da seguradora, o único conhecido.
    - São 14 edições, de 1952 a 1980, sempre entre clubes das ligas de Guadalupe e da Martinica (RSSSF).
    - Nenhuma fonte cita promotor nem convite.
    - A en.wikipedia (Ligue des Antilles) põe vencedores destes anos na lista "Before 2004", como forma antiga da Ligue des Antilles ("in its modern form was started in 2004"). Esses anos são 1947, 1954 a 1959, 1962, 1964 e 1979.
    - Não há unificação oficial nem pacote do projeto: as duas linhas ficam separadas.
    - O critério de vaga continua sem fonte. Se uma fonte mostrar clubes convidados, ela sai pela regra 6.
    Na observação, trocar "/ precursora em 1947 / critério de vaga e organizador a confirmar na RSSSF" por "/ a RSSSF cita um torneio precursor em 1947 / organizador e critério de vaga não citados na RSSSF nem na en.wikipedia / a en.wikipedia põe os vencedores entre os de antes de 2004 da Ligue des Antilles (linha própria), sem unificação oficial / fica no corte: copa regular entre clubes das duas ligas, sem sinal de convite ou de promotor".
    Fonte: https://en.wikipedia.org/wiki/Ligue_des_Antilles

13. CORRIGE | caribe-fra-ned.csv | Ligue des Antilles | Vem da decisão 12. No fim da observação, acrescentar "/ a en.wikipedia lista vencedores de antes de 2004 (1947 a 1997), que são da Coupe La Protectrice (linha própria) e da liga conjunta de 1996/97, sem unificação oficial".
    Fonte: https://en.wikipedia.org/wiki/Ligue_des_Antilles

14. SAI | caribe-fra-ned.csv | Coupe Radio Caraïbes | Conferência e frente (nome de patrocinador ou de promotor). Sai.
    - A RSSSF conhece só a edição de 1979/80 (Club Colonial 4-0 Red Star) e não tem "information on later tournaments".
    - O nome é de uma rádio, e nenhuma fonte cita a federação ou as ligas como organizadoras.
    - Jogo único com nome de mídia e sem organizador oficial é o caso da Coupe Esso de 1951 e das outras copas de um ano só da Martinica, que já ficaram fora.
    - Se uma fonte der uma liga como organizadora, ela volta como supercopa de vaga por título.
    Fonte: https://www.rsssf.org/tablesm/martinguadcuphist.html

##### Saint-Martin e Saint-Barthélemy

15. SAI | caribe-fra-ned.csv | Championnat de Saint-Barthélemy | Conferência e frente (a divisão de uma liga de ilha à parte, e se Saint-Barthélemy entra). Sai.
    - O futebol da ilha é do Comité Territorial de Football de Saint-Barthélemy. Ele não é membro da CONCACAF ("not a member of CONCACAF, they are limited to friendlies", en.wikipedia) nem da FIFA.
    - Ele não é da Ligue de Saint-Martin: a RSSSF diz que as duas ilhas têm "separate championships".
    - A liga não dá acesso a nenhuma outra, e a smn-1 a deixa fora.
    - É o precedente da KTFF turco-cipriota (bloco 3 da Europa). Com a saída, a dúvida da divisão some.
    - A linha "SMN;BL;Saint-Barthélemy;ilha" do subdivisoes.csv fica sem uso e sai com ela.
    Fonte: https://en.wikipedia.org/wiki/Football_in_Saint_Barth%C3%A9lemy

16. SAI | caribe-fra-ned.csv | Coupe de Saint-Barth | Vem da decisão 15. É a copa da mesma ilha, do mesmo comitê de fora da CONCACAF. Sai.
    Fonte: https://en.wikipedia.org/wiki/Saint-Barthelemy_Championships

17. SAI | caribe-fra-ned.csv | Rencontre des Champions | Vem da decisão 15. Sai.
    - Foi um jogo único em 2023 entre o campeão de Saint-Martin e o de Saint-Barthélemy, que é de uma liga fora da CONCACAF.
    - Nenhuma fonte cita organizador nem 2ª edição.
    - É um amistoso entre campeões, regra 6. A informação vai para a observação da Ligue de Saint-Martin (decisão 18).
    Fonte: https://www.rsssf.org/tablesf/frant2023.html

18. CORRIGE | caribe-fra-ned.csv | Ligue de Saint-Martin | Conferência e frente (o district das îles du Nord no 4º nível de Guadalupe, e o acesso antes de 2007). A linha fica SMN, com divisão 1. O slug smn-1 e o nome não mudam.
    - É a liga de um membro pleno da CONCACAF desde 2013 (en.wikipedia), com título próprio desde 1970 (RSSSF).
    - Nenhuma fonte (RSSSF, fr.wikipedia ou en.wikipedia) mostra acesso ou rebaixamento entre ela e a pirâmide de Guadalupe.
    - O "district des îles du Nord" que a fr.wikipedia põe no 4º nível de Guadalupe não muda o país da liga.
    Na observação, fazer duas trocas:
    - trocar "(o futebol das îles du Nord era um district da Ligue guadeloupéenne, que a fr.wikipedia põe no 4º nível de Guadalupe, a confirmar)" por "(nenhuma fonte mostra acesso entre os clubes de Saint-Martin e a pirâmide de Guadalupe / a fr.wikipedia ainda põe um district des îles du Nord no 4º nível de Guadalupe, mas a liga tem título próprio desde 1970 e a federação é membro da CONCACAF desde 2013)";
    - trocar "/ a liga de Saint-Barthélemy tem linha própria" por "/ ficam fora a liga e a copa de Saint-Barthélemy (desde 2003/04, do Comité Territorial de Football de Saint-Barthélemy, fora da CONCACAF e sem acesso a outra liga, como na smn-1) e a Rencontre des Champions de 2023 (jogo único entre os campeões de Saint-Martin e de Saint-Barthélemy)".
    Fonte: https://en.wikipedia.org/wiki/Saint_Martin_national_football_team

19. CORRIGE | caribe-fra-ned.csv | Deuxième Division (SMN) | Frente (os anos e a situação). A situação passa de "intermitente" para "extinto", e o fim fica "?".
    - A RSSSF só a mostra em 1999/00.
    - As páginas das Antilhas Francesas de 2015/16, 2017/18 e 2024/25 trazem em Saint-Martin só a "Ligue".
    No fim da observação, acrescentar "/ as páginas da RSSSF das Antilhas Francesas de 2015/16, 2017/18 e 2024/25 não têm 2º nível em Saint-Martin: o último ano é desconhecido".
    Fonte: https://www.rsssf.org/tablesf/frant2025.html

20. MANTER (sem linha nova) | caribe-fra-ned.csv | Trophée des Clubs Champions, Coupe de Noël, Coupe du 11 Novembre, Coupe du 14 Juillet e Ligue du Nord 2008/09 (não listados) | Frente. Ficam fora.
    - O Trophée des Clubs Champions é de edição única (2011/12).
    - As copas de feriado e a de Natal são torneios de ocasião, regra 6.
    - A Ligue du Nord de 2008/09 segue só na observação da Ligue de Saint-Martin. Foi uma temporada só, e a smn-1 a deixa fora.
    Fonte: https://www.rsssf.org/tablesf/frant2012.html

##### Sint Maarten e a ilha inteira

21. MANTER | caribe-fra-ned.csv | SXMFF Cup e SXMFF League Cup | Frente (se são a mesma copa). As duas ficam separadas, como estão.
    - A página de 2021 da RSSSF chama a copa de "SXMFF League Cup". Ela começa com uma rodada preliminar entre os quatro últimos da liga e não cita a copa de 2018.
    - Nenhuma fonte liga as duas.
    Fonte: https://www.rsssf.org/tabless/stmaarten2021.html

22. MANTER (sem linha nova) | caribe-fra-ned.csv | Firgos-beker (não listada) | Frente. Fica fora: é de edição única (1976) e o organizador é desconhecido.
    Fonte: https://www.rsssf.org/tabless/stmaartenchamp.html

23. MANTER e CORRIGE | caribe-fra-ned.csv | Division Excellence | Frente (organizador). Fica.
    - A RSSSF não cita o organizador.
    - Foi a liga conjunta dos clubes dos dois lados da ilha, com clubes de Saint-Barthélemy, nos anos em que Sint Maarten não teve liga própria (a sxm-1 não tem edições de 2011 a 2014).
    - Não há sinal de promotor. É uma liga conjunta, como a BeNe League.
    Na observação, trocar "/ organizador a confirmar (as duas federações da ilha?)" por "/ organizador não citado na RSSSF / nos anos dela Sint Maarten não teve liga própria / fica no corte como liga conjunta dos clubes das duas federações da ilha, sem sinal de promotor".
    Fonte: https://www.rsssf.org/tablesm/martinusdexc.html

24. MANTER e CORRIGE | caribe-fra-ned.csv | SXM Elite Championship | Frente (organizador). Fica.
    - A en.wikipedia a chama de "an all-island top level association football league", com "4 clubs from each side of the island".
    - Ela não cita organizador, e a RSSSF também não.
    Na observação, trocar "/ organizador a confirmar" por "/ organizador não citado na RSSSF nem na en.wikipedia ('all-island top level league', 4 clubes de cada lado) / edição única".
    Fonte: https://en.wikipedia.org/wiki/SXM_Elite_Championship

##### Aruba

25. MANTER | caribe-fra-ned.csv | Division di Honor | Frente (LIPROF, Torneo AVB 2021, Copa Amistad). Os três ficam fora, e a observação fica como está.
    - A LIPROF de 1990 é liga dissidente: federações paralelas saem.
    - O Torneo AVB 2021 não é oficial e foi jogado no lugar da liga.
    - A Copa Amistad não está na lista de copas da RSSSF.
    Fonte: https://www.rsssf.org/tablesa/arubacuphist.html

26. MANTER e CORRIGE | caribe-fra-ned.csv | Koningin Juliana Beker | Frente (organizador). Fica.
    - A RSSSF não cita organizadores.
    - Mas ela conta as dobradinhas de liga e copa com esta copa, com a Wilhelmina Wisselbeker até 1948 e com a Copa Betico Croes desde 2005. É a copa principal da época.
    Na observação, trocar "/ organizador a confirmar (a RSSSF conta a dobradinha com ela)" por "/ a RSSSF não cita o organizador, mas conta as dobradinhas de liga e copa com ela (e com a Copa Betico Croes desde 2005): era a copa principal de Aruba".
    Fonte: https://www.rsssf.org/tablesa/arubacuphist.html

27. CORRIGE | caribe-fra-ned.csv | Koningin Wilhelmina Wisselbeker | Vem da decisão 26. No fim da observação, acrescentar "/ organizador não citado na RSSSF, que a conta nas dobradinhas de liga e copa até 1948".
    Fonte: https://www.rsssf.org/tablesa/arubacuphist.html

##### Bonaire

28. MANTER | caribe-fra-ned.csv | Kampionato (e as outras linhas BON) | Frente (código BON x BOE). O código fica BON.
    - O formato manda o código dos slugs do projeto, e o slug é bon-1.
    - A junção já ligou a bon-1 a esta linha.
    - O "BOE" do campo pais do pacote é do pacote, não do inventário, e não muda nada aqui.
    - As divisões de baixo (A-Klasse e B-Klasse) não têm anos nas fontes. Ficam como estão na observação ("divisões de baixo não confirmadas").
    Fonte: https://www.rsssf.org/tablesb/bonairechamp.html

29. MANTER (sem linha nova) | caribe-fra-ned.csv | Day Cup e Torneo 60 Aña FFB (não listados) | Frente. Ficam fora.
    - O Torneo 60 Aña de 2020 é comemorativo (os 60 anos da federação), de edição única.
    - A Day Cup (2022-2024) não tem organizador nem critério de vaga nas fontes.
    Fonte: https://www.rsssf.org/tablesb/bonaire2023.html

30. MANTER e CORRIGE | caribe-fra-ned.csv | Kopa MCB | Conferência (nome de patrocinador). Fica com o nome do banco, o único conhecido.
    - Não é torneio de promotor. As vagas são pela posição na liga: a RSSSF diz "played between the top-3 at the halfway point of the regular stage of the league".
    - É uma copa dentro da temporada da liga.
    Na observação, trocar "/ organizador a confirmar" por "/ organizador não citado na RSSSF / vagas pela posição na liga (os 3 primeiros no meio da fase regular), sem promotor: fica no corte".
    Fonte: https://www.rsssf.org/tablesb/bonaire2013.html

Resumo: 30 decisões. Saem 4 linhas: a Coupe Radio Caraïbes, a liga e a copa de Saint-Barthélemy e a Rencontre des Champions. Também sai a subdivisão SMN BL. Nenhuma linha nova e nenhuma parte nova. 15 linhas corrigidas. O Trophée du Conseil Général vira Trophée Yvon Lutbert, como supercopa ativa. A Première Division da Martinica termina em 2015. ABERTA: 0.
