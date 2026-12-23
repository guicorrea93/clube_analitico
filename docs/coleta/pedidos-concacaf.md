# Pedidos da coleta CONCACAF

Recados do agente de coleta da América do Norte e Central (CONCACAF) para o agente 1 (banco e painel) e para o agente de
revisão, e as respostas deles. Cada liga termina com uma seção "Recado de fim de coleta — <slug> — <data>" no fim deste
arquivo (regras na seção 10 de `docs/agentes-internacionais-COMECE-AQUI.md`).

Guia do agente: `coleta/comum-concacaf/COMECE-AQUI.md`.

## 23/11/2026 — início

- Pasta comum `coleta/comum-concacaf/` montada, copiada de `coleta/comum-sulamerica/` (ogol, ESPN, RSSSF, Wikipédia, teste
  de carga e documentação).
- Primeira liga: México (`mex-1`), depois a ordem sugerida (`usa-1`, `crc-1`, `hon-1`, `gua-1`, `slv-1`, `pan-1`, `jam-1`,
  `tri-1`, `can-1`, `hai-1`).
- Escopo do México decidido pelo Guilherme: era amadora (1902/03-1942/43) entra; 1920/21 e 1921/22 com duas edições
  (Liga Nacional e Liga Mexicana), sem o Torneo del Centenario 1921; México 70, Prode 85 e México 86 como edições
  próprias. Invierno/Verano e Apertura/Clausura, uma edição cada; Clausura 2020 sem campeão.
- País novo no banco: México (`MEX`, CONCACAF). Nenhum país da CONCACAF está no banco ainda.

## Recado de fim de coleta — mex-1 — 23/11/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Mexicano (`mex-1`), 158 edições (1902/03 ao Clausura 2026), uma por título: era amadora
   (1902/03-1942/43; 1920/21 e 1921/22 com duas ligas), profissional (1943/44-1995/96, mais México 70, Prode 85 e México 86),
   Invierno/Verano (1996-2002) e Apertura/Clausura (2002 em diante). 26.606 jogos, 92 clubes, 76.536 gols (56.671 com autor,
   74%), 42.633 cartões, artilheiros em 152 edições. Fontes: RSSSF (uma página por temporada, tabelas finais `mexhist.html`,
   campeões `mexchamp.html`, artilheiros `mextops.html`), ESPN (`mex.1`, Apertura 2002 em diante: hora, estádio, público,
   gols com minuto, cartões; fase regular do Apertura 2025 e do Clausura 2026) e Wikipédia em inglês (2ª fonte do campeão e
   do vice). Campeão e vice batem com as duas listas em todas as edições.
2. **Commits:** `cb0355f` (24/11). Sem push.
3. **Teste de carga:** `mex-1: 158 edições, 26606 jogos, 92 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/mex-1/pacote/`;
   - **país novo: México (`MEX`, CONCACAF)**, em `paises.csv` do pacote. O México já foi à Copa do Mundo, mas é o primeiro
     país da CONCACAF no banco: conferir se a bandeira já está no painel;
   - duas edições sem campeão: 1930/31 (cancelada no começo e declarada deserta) e 2020 Clausura (pandemia); a classificação é a
     tabela do momento;
   - duas edições no mesmo ano: "1920/21 Liga Mexicana" e "1920/21 Liga Nacional" (e o mesmo em 1921/22), como LPF e APEA
     no Paulista; "1985 Prode 85" e "1986 México 86" têm `ano_inicio` 1985;
   - nomes de temporada: "1902/03", "1970 México 70", "1996 Invierno", "1997 Verano", "2002 Apertura", "2003 Clausura";
   - duas edições sem jogos (1911/12 e 1916/17: só a tabela) e quatro com jogos incompletos (`formato` começa por "jogos
     incompletos"): 1915/16, 1924/25 e as duas ligas de 1920/21 e de 1921/22;
   - os jogos da fase regular de 1970 a 2011 não têm grupo: os grupos eram só de classificação (todos jogam contra todos);
     México 70, Prode 85 e México 86, em que só se jogava dentro do grupo, têm.
5. **Decisões:**
   - do Guilherme (23/11): era amadora entra; duas ligas em 1920/21 e 1921/22, sem o Torneo del Centenario de 1921; México
     70, Prode 85 e México 86 como edições próprias;
   - decididas em 24/11, depois de pesquisa: o Pachuca AC da era amadora é o Pachuca de hoje: o clube conta a própria história desde 1892 (Pachuca Football Club, depois Pachuca Athletic Club), celebra os 3 títulos amadores (1904/05, 1917/18, 1919/20) e é tratado pela imprensa e pelas Wikipédias como o mesmo clube, com duas paradas (1922-1950 e 1952-1960) e a refundação de 1960 com o mesmo nome; Atlético Español (1971-1982) é o Necaxa (vendido a empresários
     espanhóis em 1971; a Televisa devolveu nome e cores em julho de 1982; todas as fontes tratam como o mesmo clube); 1930/31
     entra sem campeão (a federação declarou o campeonato deserto; as fontes divergem entre duas e quatro rodadas jogadas);
   - do agente: Centro Unión = América; Atlético Morelia = Morelia; Mazatlán (2020) é clube novo, separado do Morelia; nomes
     únicos no mundo: América do México, Santos Laguna, Real Club España, Deportivo Español de México, Sporting de México,
     Nacional de Guadalajara, Laguna de Torreón (lista completa em `coleta/mex-1/clubes_mex.py`).
6. **O que não deu para coletar:** jogos de 1911/12 e 1916/17 e parte dos de 1915/16, 1920/21, 1921/22 e 1924/25 (fonte que
   resolveria: jornais da época na Hemeroteca Nacional Digital da UNAM); o Guadalajara x Pumas do 1º turno de 1995/96 (pela
   tabela, 3-0); estádio só de 2002 em diante (ESPN) e nos jogos com "at X" (as linhas de estádio das páginas ainda não são
   lidas); cerca de 30 edições com diferença de um gol ou de um resultado entre a página e a tabela dela (erro da página,
   explicado no relatório).
7. **Onde a revisão deve olhar primeiro:** as identidades decididas em 24/11 (Pachuca AC = Pachuca, Atlético Español = Necaxa); a era amadora
   (1902/03-1942/43: tabelas e jogos com mais divergências); 1940/41 (tabela de campo x tabela oficial depois de três jogos
   dados aos adversários do Asturias); 1995/96 (jogo que falta); as 33 edições com tabela divergente no `conferencia.csv`.
8. **Próxima competição:** EUA (`usa-1`), depois de o Guilherme responder as decisões de escopo (MLS só ou também NASL e ASL;
   campeão da MLS Cup com a Supporters' Shield na observação).

## 24/11/2026 — EUA (usa-1): escopo

Pesquisado e decidido em 24/11 (o Guilherme pediu "pesquise a fundo e veja o que é mais pertinente"). A 1ª divisão é a
"Division I" da lista da RSSSF (`usachamp.html`): ASL I (1921/22-1932/33, só tabelas), 1967 com duas edições (United Soccer
Association e NPSL), NASL 1968-1984 (tabelas e playoffs; campeão = playoffs) e MLS 1996-2025 (campeão = MLS Cup; Supporters'
Shield na observação). Sem edição de 1985 a 1995. MLS 2026 depois da final de 18/12/2026. Clubes canadenses com país `CAN`
(país novo: Canadá). Detalhes em `coleta/comum-concacaf/COMECE-AQUI.md`, seção 6.

## Recado de fim de coleta — usa-1 — 24/11/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Norte-Americano (`usa-1`, 1ª divisão dos EUA), 63 edições, uma por título, como a lista
   "Division I" da RSSSF: ASL I (14 edições, 1921/22-1932/33), as duas ligas de 1967 (United Soccer Association e NPSL),
   NASL (17, 1968-1984) e MLS (30, 1996-2025). 8.708 jogos (todos da MLS), 134 clubes (13 do Canadá), 24.858 gols (21.918
   com autor, 88%), 30.061 cartões. Fontes: RSSSF (`usachamp.html`, `asli.html`, `nasl.html`, páginas da MLS) e ESPN
   (`usa.1`, 2002 em diante). Campeão e vice batem com a lista da RSSSF em todas as edições.
2. **Commits:** `5bace06` (24/11). Sem push.
3. **Teste de carga:** `usa-1: 63 edições, 8708 jogos, 134 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/usa-1/pacote/`;
   - **países novos: Estados Unidos (`USA`) e Canadá (`CAN`)**, em `paises.csv`; os dois já foram à Copa, mas conferir as
     bandeiras no painel;
   - 35 edições sem jogos (ASL, 1967, NASL, MLS 1997 e 1998): só a tabela, com campeão e vice; nas edições com divisões ou
     conferências, a classificação junta as tabelas e ordena por pontos;
   - pontuação fora do padrão na NPSL (1967), na NASL e na MLS de 1996-1999 (ponto por gol, shootout): a classificação é a
     tabela publicada, com `ajuste_pontos` vazio; a observação da edição explica;
   - duas edições em 1967 ("1967 USA" e "1967 NPSL"); de 1985 a 1995 não há edição (o país não teve 1ª divisão).
5. **Decisões** (24/11, depois de pesquisa, a pedido do Guilherme): o escopo acima; campeão da MLS = MLS Cup, com a
   Supporters' Shield como a melhor campanha na classificação; renomeação na mesma cidade é o mesmo clube (MetroStars = New
   York Red Bulls, Kansas City Wizards = Sporting KC, Dallas Burn = FC Dallas, San Jose Clash = Earthquakes, Montreal Impact =
   CF Montréal); mudança de cidade é outro clube; os clubes da NASL com nome de clube da MLS levam "(NASL)" (Seattle
   Sounders, Portland Timbers, Vancouver Whitecaps, San Jose Earthquakes); Philadelphia Field Club de 1921/22 = Bethlehem
   Steel (a RSSSF diz que o nome mudou); os dois New York Giants da ASL ficam com o último nome de cada um ("New York Soccer
   Club" e "New York Giants").
6. **O que não deu para coletar:** jogos da ASL I, de 1967 e da NASL (fonte: os livros de Colin Jose ou jornais da época); da
   MLS de 1997 e 1998 (fonte: arquivos da MLS); um DC United x New York Red Bulls de 2004. A MLS 2026 entra depois da final
   (18/12/2026).
7. **Onde a revisão deve olhar primeiro:** as identidades do item 5; a classificação das edições só com tabelas (divisões
   juntas por pontos; anos de dois turnos da ASL ficam com o turno de mais jogos); 2020 (pandemia e torneio MLS is Back).
8. **Próxima competição:** Costa Rica (`crc-1`), com as decisões de escopo ao Guilherme antes.

## 24/11/2026 — Costa Rica (crc-1): escopo

Decidido em 24/11 (pesquisa do agente; o Guilherme mandou seguir): a contagem oficial da UNAFUT, igual à lista da RSSSF
(`coschamp.html`, 123 títulos até o Clausura 2026). 1921 a 2006/07, um por ano (sem 1954 e 1956, não disputados); 1961 com
duas edições (Asofútbol e Federación); Apertura e Clausura de 2007/08 em diante. Sem país novo (CRC).

## Recado de fim de coleta — crc-1 — 24/11/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Costarriquenho (`crc-1`), 123 edições, uma por título, como a contagem oficial da UNAFUT
   (lista da RSSSF `coschamp.html`): 1921 a 1985 (sem 1954 e 1956, não disputados; 1961 com duas edições, Asofútbol e
   Federación), 1986/87 a 2006/07 (Apertura e Clausura como fases do ano a partir de 1997/98) e Apertura e Clausura de
   2007/08 até o Clausura 2026. 7.065 jogos (1996/97 em diante), 65 clubes, 19.008 gols (2.813 com autor), sem cartões.
   Fontes: RSSSF e ESPN (`crc.1`, só gols). Campeão e vice batem com a lista oficial em todas as edições.
2. **Commits:** `17766bf` (24/11). Sem push.
3. **Teste de carga:** `crc-1: 123 edições, 7065 jogos, 65 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/crc-1/pacote/`;
   - **país novo: Costa Rica (`CRC`)**, em `paises.csv`; já foi à Copa, conferir a bandeira;
   - edições sem jogos de 1921 a 1995/96 (só a tabela, com campeão e vice) e 1991/92 e 1993/94 sem nada além de campeão e
     vice; quatro edições com jogos incompletos (Apertura 2010, Clausura 2011, Apertura 2011 e Clausura 2012: tabela e fase final);
   - duas edições em 1961 ("1961 Asofútbol" e "1961 Federación").
5. **Decisões** (24/11, do agente, com o ok do Guilherme para seguir): o escopo acima; Carmen FC = Carmelita; Liberia Mía =
   Municipal Liberia; Municipal Puntarenas e Puntarenas FC separados (como na lista de campeões); homônimos com a cidade
   (Santos de Guápiles, Sporting de San José, Uruguay de Coronado, Progreso de San José, Paraíso de Cartago); a ESPN de
   2010/11 e 2011/12 não foi usada (jogos adiados repetidos e faltando).
6. **O que não deu para coletar:** jogos de 1921 a 1995/96 (fonte: jornais da época ou a UNAFUT); 1991/92 e 1993/94 (sem
   página); a fase regular de 2010/11 e de 2011/12; autores dos gols e cartões (a RSSSF quase não tem; a ESPN só traz
   gols, em poucos anos).
7. **Onde a revisão deve olhar primeiro:** 1998/99, 2000/01, 2002/03 e 2003/04 (divergências explicadas no relatório); as
   identidades do item 5; a classificação das edições só com tabela.
8. **Próxima competição:** Honduras (`hon-1`), com o escopo antes (era amadora de 1947-1964 em discussão).

## 24/11/2026 — resposta ao agente 1: usa-1, classificação de 2004

Corrigido no commit `bb8432b`. Em 2004 a tabela do Leste diverge dos jogos (falta um DC United x New York Red Bulls na
ESPN) e a junção das conferências só usava as tabelas que fecham; agora, quando elas não cobrem todos os clubes, entram
todas as tabelas da fase regular. DC United em 1º e Sporting Kansas City em 2º. A mesma conferência mostrou que em 1928/29,
1931 e 1932/33 (ASL, dois turnos) faltavam os clubes de um turno só; entraram depois dos outros. Nas 63 edições, o 1º é o
campeão e o 2º é o vice; teste de carga OK. É só recarregar o pacote.

## 24/11/2026 — Honduras (hon-1): escopo

Só a Liga Nacional (1965/66 em diante), como a liga conta. A Liga Amateur de Honduras (1947-1964) fica fora: era um
mata-mata entre campeões regionais, a RSSSF a lista à parte, a FENAFUTH não reconhece os títulos e quase não há dados.

## Recado de fim de coleta — hon-1 — 24/11/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Hondurenho (`hon-1`, Liga Nacional), 89 edições, uma por título, como a lista da RSSSF
   (`hondchamp.html`): um campeão por temporada de 1965/66 a 1996/97, Apertura e Clausura de 1997/98 ao Clausura 2026 e o
   torneio único de 1999; duas sem campeão (1972/73, abandonada, e Clausura 2020, pandemia). 5.391 jogos (1996/97 em
   diante), 55 clubes, 13.983 gols (2.529 com autor), sem cartões. Fontes: RSSSF e ESPN (`hon.1`, para hora, estádio e
   público). Campeão e vice batem com a lista em todas as edições; o 1º da classificação é sempre o campeão.
2. **Commits:** `6e59e93` (24/11). Sem push.
3. **Teste de carga:** `hon-1: 89 edições, 5391 jogos, 55 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/hon-1/pacote/`;
   - **país novo: Honduras (`HON`)**, em `paises.csv`; já foi à Copa, conferir a bandeira;
   - 35 edições só com a tabela (1965/66 a 1995/96 e Apertura 2010 a Clausura 2012), com campeão e vice;
   - duas edições sem campeão (1972/73 e 2020 Clausura), com a tabela do momento.
5. **Decisões:** escopo só com a Liga Nacional (24/11, depois de pesquisa a pedido do Guilherme: a Liga Amateur de
   1947-1964 era um mata-mata entre campeões regionais, a RSSSF a lista à parte e a liga não a reconhece); La Salle = San
   Pedro; Honduras = Honduras Progreso; Atlético Olanchano e Olancho FC separados; homônimos com a cidade ou o país (Olimpia
   de Tegucigalpa, Necaxa de Tegucigalpa, Real Sociedad de Tocoa, Platense de Puerto Cortés, San Pedro de Honduras,
   Atlántida de La Ceiba, Palestino de Honduras, Independiente de Honduras, Progreso de Honduras, Atlético Español de
   Honduras); a ESPN de 2010/11 e 2011/12 não completa a fase regular (faltam de 5 a 11 jogos por torneio) e não foi usada
   para isso.
6. **O que não deu para coletar:** jogos de 1965/66 a 1995/96 (fonte: jornais da época ou a Liga Nacional); a fase regular de
   2010/11 e 2011/12; autores dos gols e cartões na maior parte dos anos (a RSSSF quase não traz; a ESPN não traz lances).
7. **Onde a revisão deve olhar primeiro:** 1997 Apertura, 2002 Apertura, 2002 Clausura, 2005 Apertura e 2007 Clausura (um
   resultado diferente entre a página e a tabela dela); os jogos anulados e repetidos de 2002 Apertura e 2007 Clausura.
8. **Próxima competição:** Guatemala (`gua-1`), com o escopo antes.

## 24/11/2026 — Guatemala (gua-1): escopo

Só o Campeonato de Liga (Liga Nacional), de 1942/43 em diante, como a contagem oficial. A Liga Capitalina / Liga Mayor
(1919-1941, liga da capital) fica fora; a RSSSF a lista à parte.

## Recado de fim de coleta — gua-1 — 24/11/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Guatemalteco (`gua-1`, Liga Nacional), 101 edições, uma por título, como a lista da
   RSSSF (`guatchamp.html`, 100 títulos desde 1942) e a contagem oficial: um campeão por temporada de 1942/43 a 1998/99 e
   Apertura e Clausura de 1999/00 ao Clausura 2026 (2001: Reordenamiento; Clausura 2020 sem campeão). 6.836 jogos
   (1996/97 em diante), 73 clubes, 17.562 gols (2.954 com autor), sem cartões. Fontes: RSSSF e ESPN (`gua.1`, para hora,
   estádio e público). O campeão bate com a lista em todas as edições e é sempre o 1º da classificação.
2. **Commits:** 7fd2f61 (24/11, sem push).
3. **Teste de carga:** `gua-1: 101 edições, 6836 jogos, 73 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/gua-1/pacote/`;
   - **país novo: Guatemala (`GUA`)**, em `paises.csv`; nunca foi à Copa do Mundo: **baixar a bandeira**;
   - 48 edições só com a tabela (1942/43 a 1995/96 e Apertura 2010 a Clausura 2012);
   - a lista de campeões não traz o vice: o `vice` de `edicoes.csv` é o 2º da classificação.
5. **Decisões** (24/11): escopo só com a Liga Nacional, de 1942/43 em diante (a Liga Capitalina, 1919-1941, era a liga da
   capital e fica fora, como a contagem oficial); Halcones La Mesilla = Peñarol La Mesilla (a ESPN segue chamando de
   "Penarol"); Universidad / USAC; homônimos com o país (Aurora, Hércules, Racing, España, América e Eureka "de
   Guatemala"); pontos por vitória (2 ou 3) tirados da tabela publicada de cada temporada.
6. **O que não deu para coletar:** jogos de 1942/43 a 1995/96 (fonte: jornais da época ou a Liga Nacional); a fase regular de
   2010/11 e 2011/12; o vice na lista oficial; autores dos gols e cartões na maior parte dos anos.
7. **Onde a revisão deve olhar primeiro:** 1996/97, 1999 Apertura e 2000 Apertura (um jogo faltando ou um gol diferente na
   página); 1998/99 (grupo do rebaixamento sem placar); o vice das edições só com tabela.
8. **Próxima competição:** El Salvador (`slv-1`), com o escopo antes.

## Recado de fim de coleta — slv-1 — 25/11/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Salvadorenho (`slv-1`, Primera División), 111 edições, uma por título, como a lista da
   RSSSF (`elsalchamp.html`, 110 títulos), que é a contagem da imprensa de lá (FAS 20, Alianza 18, Águila 17): de 1926 a 1946
   os nove campeonatos nacionais entre os campeões das zonas (finais e semifinais como jogos; 1942, 1943 e 1946 só com a
   tabela); um campeão por temporada de 1948/49 a 1998/99 (em 1998/99, o Clausura); Apertura e Clausura de 1999/00 ao
   Clausura 2026; o Clausura 2023 (cancelado depois da tragédia no Cuscatlán) sem campeão. 6.026 jogos (1996/97 em diante,
   mais as finais de 1926 a 1938), 71 clubes, 15.505 gols (2.682 com autor), sem cartões. Fontes: RSSSF e ESPN (`slv.1`,
   2006 em diante: hora em 3.988 jogos, estádio em 3.515). Campeão e vice batem com a lista em todas as edições.
2. **Commits:** f343c14f (25/11, sem push).
3. **Teste de carga:** `slv-1: 111 edições, 6026 jogos, 71 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/slv-1/pacote/`;
   - **país novo: El Salvador (`SLV`)**, em `paises.csv`; a bandeira já existe (`painel/bandeiras/sv.png`);
   - um clube do México (`MEX`) entra pela liga salvadorenha: Tapachulteca (1975);
   - 52 edições sem jogos (1942, 1943, 1946, 1948/49 a 1995/96 e Apertura 2010 a Clausura 2012).
5. **Decisões** (24/11, ok do Guilherme: "siga"): entram 1926-1946 (oficiais na RSSSF, como a era amadora do México); ficam
   fora 1924-25 (não oficiais), os títulos só da Zona Central (1931-36, 1939-41, 1944-45), 1947 (parou depois de duas
   rodadas) e a Copa Pilsener 1998/99; o repechaje de 1996/97 (contra clube da 2ª) e as duas rodadas anuladas de 2022 ficam
   fora; jogo extra pela 4ª vaga vira "Desempate do 4º lugar". Clubes: Atlético Arabe Marte = Atlético Marte; Universidad /
   UES; Independiente / Nacional 1906 = Independiente de San Vicente; CD Metapán e Isidro Metapán separados; Sonsonate FC e
   CD Sonsonate separados; Inter FA e Hércules (vagas compradas em 2025) como clubes próprios, o Hércules de 2025 tratado como
   o histórico renascido; homônimos levam "de El Salvador" (Alianza, Hércules, Libertad, España, Atlante, Internacional,
   Leones, Once Deportivo, San Luis, Santa Clara, Tiburones) ou a cidade (Excélsior de Santa Ana, Platense de Zacatecoluca,
   Independiente de San Vicente).
6. **O que não deu para coletar:** jogos de 1942 a 1995/96 (fonte: jornais da época ou a FESFUT); a fase regular de 2010/11
   e 2011/12 (a ESPN tem os Aperturas, mas não fecha com as tabelas); autores e cartões na maior parte dos anos.
7. **Onde a revisão deve olhar primeiro:** 2002 Clausura (um gol a mais nos jogos do Atlético Balboa que na tabela); a
   identidade do Hércules de 2025 e do Independiente de 1948/49; a classificação de 2020/21 (duas fases de grupos).
8. **Próxima competição:** Panamá (`pan-1`), com o escopo antes.

## Recado de fim de coleta — pan-1 — 25/11/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Panamenho (`pan-1`: ANAPROF 1988-2009 e Liga Panameña de Fútbol), 66 edições, uma por
   título, como a lista da RSSSF (`panamachamp.html`, 63 títulos desde 1988) e a imprensa local: um campeão por temporada de
   1988 a 2000/01; Apertura e Clausura de 2001 ao Clausura 2026 (dois Aperturas em 2009, o último da ANAPROF e o primeiro da
   LPF; Apertura 2020 sem campeão); mais as duas temporadas da LINFUNA (1994/95 e 1995/96) como edições à parte. 4.520
   jogos, 33 clubes, 10.941 gols (1.090 com autor), sem cartões. Fonte: só a RSSSF (a ESPN não cobre o Panamá). Campeão e
   vice batem com a lista em todas as edições.
2. **Commits:** 83c08786 (25/11, no GitHub).
3. **Teste de carga:** `pan-1: 66 edições, 4520 jogos, 33 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/pan-1/pacote/`;
   - **país novo: Panamá (`PAN`)**, em `paises.csv`; **baixar a bandeira** (não há `painel/bandeiras/pa.png`);
   - duas edições na mesma temporada (`1994/95` e `1994/95 LINFUNA`; `1995/96` e `1995/96 LINFUNA`) e duas no mesmo ano
     (`2009 Apertura ANAPROF` e `2009 Apertura`): conferir se o painel as mostra separadas;
   - 15 edições sem jogos (1988 a 1995/96, 1999/00, os dois torneios de 2001 e Apertura 2010 a Clausura 2012).
5. **Decisões** (25/11, ok do Guilherme: "sim"): começa em 1988 (antes, só ligas regionais e campeões desconhecidos);
   Apertura e Clausura como edições de 2001 em diante; a final entre os campeões do Apertura e do Clausura (2002, 2005, 2006)
   fica fora, como supercopa; LINFUNA dentro, como edição à parte. Clubes: Deportivo La Previsora = San Francisco; Chorrillo
   / El Chorrillo / Municipal Chorrillo = CD Universitario; Sporting '89 = Sporting San Miguelito; River Plate FC = Colón
   River; Deportivo del Este = Potros del Este; Chiriquí FC (até 2001) e Atlético Chiriquí separados; Atlético Nacional (anos
   1990) e SD Atlético Nacional (2015 em diante) separados; homônimos levam "de Panamá" (Alianza, Atlético Nacional, SD
   Atlético Nacional).
6. **O que não deu para coletar:** jogos de 1988 a 1995/96 e de 2001 (a RSSSF não tem página); a fase regular de 1999/00 e de
   2010/11 e 2011/12; as rodadas 5 a 7 de 1996/97; hora, estádio e cartões (sem ESPN). Fonte que resolveria: jornais da
   época (La Prensa, Crítica) ou a LPF.
7. **Onde a revisão deve olhar primeiro:** 1997/98 (dois jogos só com o resultado), 2004 Apertura (um gol do Tauro) e 2008
   Apertura (empate e derrota invertidos entre San Francisco e Plaza Amador); a identidade dos dois Atlético Nacional e do
   Chiriquí FC x Atlético Chiriquí.
8. **Próxima competição:** Jamaica (`jam-1`), com o escopo antes.

## Recado ao agente 1 — pausa do agente CONCACAF — 25/11/2026

Para o agente 1 (banco e painel). O Guilherme pausou a coleta da CONCACAF; retomamos outra hora.

1. **Tudo no GitHub:** os sete pacotes da CONCACAF estão commitados e no GitHub: `mex-1` (cb0355f), `usa-1` (5bace06 +
   bb8432b, a correção de 2004), `crc-1` (17766bf), `hon-1` (6e59e93), `gua-1` (7fd2f61), `slv-1` (f343c14f) e `pan-1`
   (83c08786).
2. **Já no banco e liberadas no painel:** `mex-1`, `usa-1`, `crc-1`, `hon-1` e `gua-1` (conferido no banco só lendo, e no
   `LIBERADAS` de `gerar_dashboard_v2.py`).
3. **Falta carregar:** `slv-1` e `pan-1` (testes de carga OK: 111 edições, 6.026 jogos, 71 clubes; 66 edições, 4.520 jogos,
   33 clubes). Os pedidos de cada um estão nos recados de fim de coleta logo acima:
   - `slv-1`: país novo El Salvador (`SLV`), bandeira já existe (`painel/bandeiras/sv.png`); um clube do México
     (Tapachulteca, 1975);
   - `pan-1`: país novo Panamá (`PAN`), **falta a bandeira** (`pa.png`); edições paralelas na mesma temporada (`1994/95` e
     `1994/95 LINFUNA`, idem 1995/96; `2009 Apertura ANAPROF` e `2009 Apertura`): conferir se o painel as mostra separadas.
4. **Pendente do meu lado (sem pressa):** a MLS 2026 entra na `usa-1` depois da final (18/12/2026).
5. **Quando retomar:** Jamaica (`jam-1`), com o escopo antes; depois `tri-1`, `can-1`, `hai-1` e as outras 1ªs divisões.
   Guia: `coleta/comum-concacaf/COMECE-AQUI.md`.

## Recado ao agente 1 — leitor comum corrigido (plano, seção 2.3) — 25/11/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que mudou:** o `coleta/comum-concacaf/rsssf_concacaf.py` passou a juntar os autores de gol que a RSSSF quebra em duas
   ou mais linhas ("[A 9, B 68;" + "   C 87]"), como o `rsssf_sul.py` já fazia desde a0222fa9.
2. **Commit:** o deste recado (`Coleta CONCACAF: leitor comum com autores em duas linhas, sete ligas reimportadas e ranking FIFA`).
3. **Reimportadas as sete ligas, testes de carga OK.** Edições, jogos e clubes iguais; só sobem os gols com autor:
   - `mex-1`: 56.671 → 72.132 (+15.461);
   - `usa-1`: 21.918 → 22.327 (+409);
   - `crc-1`: 2.813 → 2.951 (+138);
   - `hon-1`: 2.529 → 2.564 (+35);
   - `gua-1`: 2.954 → 2.991 (+37);
   - `slv-1`: 2.682 → 2.788 (+106);
   - `pan-1`: 1.090 → 1.668 (+578).
   Conferido: nenhum jogo ficou com mais autores do que gols.
   Outras mudanças: a observação dos jogos que tinham só a primeira linha dos autores ficou vazia (os autores entraram);
   na `crc-1` 1998/99 a classificação passou a ser a tabela publicada da RSSSF (`cos99`), que agora fecha com os jogos
   (Saprissa 29V 12E 3D e 99 pontos, antes calculada como 28V 13E 3D e 97); campeão e vice iguais.
4. **Pedido:** recarregar as sete no banco (só muda `gols.csv` e o que depende dele: artilheiros e conferência).
5. **Também neste commit:** o `COMECE-AQUI.md` com a lista do ranking FIFA da CONCACAF (foto de 25/11, seção 3.1) e o
   README da documentação com as próximas competições pelo plano único. A próxima é o Canadá (`can-1`), com o escopo enviado
   ao Guilherme em 25/11.

## Recado de fim de coleta — can-1 — 25/11/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Canadense (`can-1`), 15 edições: as três ligas profissionais nacionais que a RSSSF junta
   como o topo do futebol canadense (`canchamp.html`): Canadian Professional Soccer League 1983 (temporada abandonada no
   meio, título nos playoffs), Canadian Soccer League 1987-1992 e Canadian Premier League 2019-2026. 922 jogos, 28 clubes
   (27 novos), 2.525 gols (quase sem autores). Fontes: RSSSF e ogol (fase regular de 2025 e a temporada 2026 inteira). Campeão
   e vice batem com a lista em todas as edições; os de 2026 (Cavalry 3-2 Atlético Ottawa, 21/11) com o ogol e a imprensa.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Canadense (can-1), 15 edições`).
3. **Teste de carga:** `can-1: 15 edições, 922 jogos, 27 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/can-1/pacote/`;
   - o país Canadá (`CAN`) já existe (clubes do `usa-1`);
   - o Vancouver Whitecaps é o mesmo clube do `usa-1` (Vancouver 86ers no CSL);
   - CSL 1987-1992 sem os jogos da fase regular (só tabelas e playoffs).
5. **Decisões** (25/11, ok do Guilherme: "sim"): só as ligas nacionais; ficam fora a National Soccer League (1922-1997) e as
   que a seguiram (regionais, de Toronto), o Canadian Championship (fase 2) e os canadenses da MLS (no `usa-1`). Clubes:
   Vancouver 86ers = Vancouver Whitecaps; York9 / York United = Inter Toronto; Ottawa Pioneers = Ottawa Intrepid; Kitchener
   Spirit = Kitchener Kickers; o Toronto Blizzard do CSL (refundado em 1986) leva "(CSL)"; FC Edmonton, Edmonton Brickmen e
   Edmonton Eagles separados; Montreal Supra e FC Supra du Québec separados.
6. **O que não deu para coletar:** os jogos da fase regular do CSL (fonte: jornais da época ou canadiansoccerhistory.com); os
   autores de gol da CPL (as páginas só trazem a artilharia da temporada); hora, estádio e cartões (sem ESPN).
7. **Onde a revisão deve olhar primeiro:** a CPL 2026 (só do ogol, conferir com a RSSSF quando sair); a classificação de 1983
   (temporada abandonada) e de 2019 (primavera e outono somados); a identidade Vancouver 86ers = Vancouver Whitecaps.
8. **Próxima competição:** Jamaica (`jam-1`), com o escopo antes.

## Recado de fim de coleta — jam-1 — 02/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Jamaicano (`jam-1`), 52 edições: a National League, hoje Jamaica Premier League, de
   1973/74 a 2025/26, como a lista da RSSSF (`jamchamp.html`, 50 títulos); 1978/79 e 2019/20 (abandonadas) sem campeão.
   5.460 jogos, 60 clubes, 12.941 gols (2.457 com autor), sem cartões. Fonte: RSSSF (a ESPN não cobre a liga). Campeão e
   vice batem com a lista em todas as edições.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Jamaicano (jam-1), 52 edições`).
3. **Teste de carga:** `jam-1: 52 edições, 5460 jogos, 60 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/jam-1/pacote/`;
   - **país novo: Jamaica (`JAM`)**, em `paises.csv`; **baixar a bandeira** (não há `painel/bandeiras/jm.png`);
   - 18 edições sem jogos (até 1996/97, fora as seis com a final; 1978/79; 2011/12 só com a tabela);
   - a fase "Final de turno" (finais de meio de temporada, 2001-2011) não conta na tabela.
5. **Decisões** (02/12, ok do Guilherme: "sim"): só a National League; o All-Island Championship (1933/34, 1951/52) fora;
   abandonadas sem campeão. Clubes: pela regra do plano, o Hazard United de May Pen (até 2000/01, campeão de 1992/93) é outro
   clube que o Portmore United (Hazard United em Portmore 2001-2003) — a RSSSF conta 8 títulos juntos, aqui 1 + 7; Seba United
   = Montego Bay United; homônimos com a cidade (Santos de Kingston, Benfica de Lime Hall, Waterside de Kingston).
6. **O que não deu para coletar:** a fase de liga até 1996/97 (sem páginas de 1985/86 a 1995/96; fonte: Gleaner / Jamaica
   Observer ou a JFF); os jogos só com o resultado de 1998/99 a 2002/03; a fase regular de 2011/12; hora, estádio e cartões.
7. **Onde a revisão deve olhar primeiro:** 1999/00 (a página avisa que faltam jogos), 2003/04 e 2004/05 (pontos que a página
   diz não fecharem), 2010/11 (dois jogos Tivoli x Benfica faltando); a divisão Hazard United / Portmore United.
8. **Próxima competição:** Curaçao (`cuw-1`), com o escopo antes.

## Recado de fim de coleta — cuw-1 — 02/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato de Curaçao (`cuw-1`), 96 edições: o campeonato da federação da ilha (C.V.B., hoje
   F.F.K.) de 1921 a 2025/26, como a lista da RSSSF (`curacaochamp.html`, 92 títulos); os torneios não terminados (1923/24,
   1939, 1946, 2023/24) sem campeão. 2.906 jogos, 50 clubes, 8.246 gols (974 com autor), sem cartões. Fonte: RSSSF (a ESPN
   não cobre a liga). Campeão e vice batem com a lista em todas as edições.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato de Curaçao (cuw-1), 96 edições`).
3. **Teste de carga:** `cuw-1: 96 edições, 2906 jogos, 50 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/cuw-1/pacote/`;
   - **país novo: Curaçao (`CUW`)**, em `paises.csv`; **baixar a bandeira** (não há `painel/bandeiras/cw.png`);
   - 60 edições sem jogos (anos sem página ou só com as tabelas); 1980, 1993, 1994, 1997 e 2000 com jogos incompletos.
5. **Decisões** (02/12, ok do Guilherme: "sim"): desde 1921; semiprofissional (1974 em diante) é a mesma competição;
   ficam fora a Kopa Antiano (regional, fase 4), a liga católica K.S.C. e a federação dissidente V.C.V.F. Clubes: homônimos
   do banco com a cidade (Veendam, Progreso, Stormvogels, Ajax, P.S.V., Arsenal, Independiente, Juliana, Volharding e
   Deportivo Portugués "de Willemstad"; Santa Cruz de Curaçao); Centro Deportivo Mahuma (anos 1960) e Centro Hubenil Mahuma
   (2009) separados.
6. **O que não deu para coletar:** os jogos de boa parte dos anos até 1999 (fonte: Amigoe di Curaçao, no Delpher, ou a
   F.F.K.); as tabelas que só têm jogos e pontos (1980, 1993, 1994); hora, estádio e cartões.
7. **Onde a revisão deve olhar primeiro:** 2000 (jogos sem placar), 2003/04 a 2006/07 (jogos só com o resultado na página),
   1937/38 (liga encurtada; Volharding saiu da federação) e as identidades dos clubes antigos.
8. **Próxima competição:** Haiti (`hai-1`), com o escopo antes.

## Recado de fim de coleta — hai-1 — 02/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Haitiano (`hai-1`), 69 edições, como a seção "Championnat National" da lista da RSSSF
   (`haitichamp.html`): a Coupe Vincent (1932/33 a 1971, 18 títulos, só o campeão) e o Championnat National de 1987/88 a
   2025/26, com os torneios de cada ano como edições à parte (Ouverture, Clôture/Fermeture, o terceiro turno de 2005/06, o
   Championnat Spécial de 2024 e 2025); três torneios abandonados sem campeão. 4.241 jogos, 53 clubes, 7.494 gols (995 com
   autor), sem cartões. Fonte: RSSSF (a ESPN não cobre a liga). Campeão e vice batem com a lista em todas as edições.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Haitiano (hai-1), 69 edições`).
3. **Teste de carga:** `hai-1: 69 edições, 4241 jogos, 53 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/hai-1/pacote/`;
   - **país novo: Haiti (`HAI`)**, em `paises.csv`; **baixar a bandeira** (não há `painel/bandeiras/ht.png`);
   - várias edições no mesmo ano (`2002 Ouverture` e `2002 Clôture`; três em 2005/06): conferir se o painel as mostra
     separadas;
   - 28 edições sem jogos (Coupe Vincent e anos sem página).
5. **Decisões** (02/12, ok do Guilherme: "sim"): Coupe Vincent dentro; Championnat de Port-au-Prince, Trophée des Champions e
   Super Huit fora; o terceiro turno de 2005/06 dentro (a RSSSF o conta; corrigido depois da proposta). Clubes: Racing Club
   Haïtien e Racing des Gonaïves separados; AS Capoise e JS Capoise separados; Valencia de Léogâne e Ajax des Cayes com a
   cidade; "ASD" (1992/93) só pela sigla.
6. **O que não deu para coletar:** os jogos da Coupe Vincent e de 1987/88 a 1997 (fonte: Le Nouvelliste ou a FHF); 1999 a
   2001, 2011 e 2012 só com as tabelas; hora, estádio e cartões.
7. **Onde a revisão deve olhar primeiro:** 2003 Ouverture e Clôture (jogos adiados que a página não completa), 2005/06
   Fermeture (W.O. do Dynamite) e a identidade dos clubes de sigla (ASD, ASC, USR, ASSL).
8. **Próxima competição:** Trinidad e Tobago (`tri-1`), com o escopo antes.

## Recado de fim de coleta — tri-1 — 02/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato de Trinidad e Tobago (`tri-1`), 113 edições, como a contagem de títulos da RSSSF
   (`trinchamp.html`, 112): Port of Spain Football League (1908-1973), National League (1974-1995), Semi-Professional League
   (1996-1998) e Professional League / TT Premier League (1999-2025/26); 1971 (não terminado) sem campeão. 2.578 jogos, 54
   clubes, 8.306 gols (267 com autor), sem cartões. Fonte: RSSSF (a ESPN não cobre a liga). O campeão bate com a lista em
   todas as edições; a lista não traz o vice (o vice é o 2º da classificação).
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato de Trinidad e Tobago (tri-1), 113 edições`).
3. **Teste de carga:** `tri-1: 113 edições, 2578 jogos, 54 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/tri-1/pacote/`;
   - **país novo: Trinidad e Tobago (`TRI`)**, em `paises.csv`; **baixar a bandeira** (não há `painel/bandeiras/tt.png`);
   - 90 edições sem jogos (quase toda a era até 1995: só o campeão), 81 sem vice.
5. **Decisões** (02/12, ok do Guilherme: "sim"): a Port of Spain Football League dentro (a RSSSF a soma nos títulos); ASL
   Sports (liga rival) em 1982 e 1983, como a lista; Tobago League, Second League e ligas locais fora. Clubes: Regiment =
   Defence Force; North East Stars e AC Port of Spain separados pela regra do plano (a RSSSF os soma); Everton, Nemesis e
   Queen's Park "de Port of Spain".
6. **O que não deu para coletar:** os jogos e as tabelas de quase toda a era até 1995 (fonte: Trinidad Guardian / Express
   ou a TTFA); o vice; hora, estádio e cartões.
7. **Onde a revisão deve olhar primeiro:** 1998 (rodadas faltando), 2003 (tabela "based on known and inferred results"),
   2006 e 2008 (um placar diferente da tabela) e a separação North East Stars / AC Port of Spain.
8. **Próxima competição:** Suriname (`sur-1`), com o escopo antes.

## Recado de fim de coleta — sur-1 — 02/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Surinamês (`sur-1`), 89 edições, uma por temporada da lista de campeões da RSSSF
   (`surichamp.html`, 83 títulos): a liga da federação oficial (S.V.B.) de 1923/24 a 2025/26; seis torneios não terminados,
   anulados ou sem título atribuído sem campeão (1929, 1941/42, 1955, 1958, 1960, 2019/20). 4.876 jogos, 103 clubes, 16.564
   gols (1.477 com autor), sem cartões. Fonte: RSSSF (a ESPN não cobre a liga). Campeão e vice batem com a lista em todas as
   edições (a lista não tem o vice em 4 delas).
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Surinamês (sur-1), 89 edições`).
3. **Teste de carga:** `sur-1: 89 edições, 4876 jogos, 103 clubes novos -> OK`.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/sur-1/pacote/`;
   - **país novo: Suriname (`SUR`)**, em `paises.csv`; **baixar a bandeira** (não há `painel/bandeiras/sr.png`);
   - 8 edições sem jogos e 46 com parte dos jogos (a classificação é a da página);
   - vitórias sem placar conhecido ("bt" na página): `resultado_especial` = `wo` sem gols, com a observação "vitória ... sem
     placar conhecido" (não é W.O.; o mesmo do `alg-1`): conferir se o painel mostra a observação.
5. **Decisões** (02/12, ok do Guilherme: "sim"): só a liga da S.V.B., de 1923/24 em diante; fora as tentativas de 1914/15 a
   1921, os títulos da R.K.S.C. (1922 e 1923) e as ligas rivais (K.V.B./N.G.V.B., U.V.V.); nos títulos que outras fontes dão
   a mais (Robinhood, Transvaal), a RSSSF. Fora também os torneios entre os primeiros (Sterrentoernooi, Vierhoekstoernooi) e
   a repescagem com a 2ª divisão; os desempates entre clubes da liga ficam como fases. Clubes: D.R.D. = De Roode Duivels;
   Jai Hind '92 = Jai Hind; Inter, SV e Real Moengotapoe separados; homônimos com a cidade (Transvaal, M.V.V., Velocitas,
   Xerxes, Atlas e outros "de Paramaribo"; Remo e Santos "de Nickerie").
6. **O que não deu para coletar:** os jogos de boa parte dos anos até 1999 e as rodadas que faltam de 1999/00 a 2005/06
   (fonte: De West / De Ware Tijd, no Delpher, ou a S.V.B.); os empates sem placar ("drw"); hora, estádio e cartões.
7. **Onde a revisão deve olhar primeiro:** 2001/02 a 2005/06 (rodadas faltando e resultados só com o vencedor), 1937
   (liga parada no meio), 2006/07 e 1932 (gols diferentes da tabela) e as identidades dos clubes de sigla (S.N.L., P.V.V.,
   M.V.V., HOB, WBC).
8. **Próxima competição:** Nicarágua (`nca-1`), com o escopo antes.

## Revisão de 03/12 — blocos "Antes da próxima coleta" e "Errado no ar" — 09/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão. Plano: `docs/revisao/plano-coleta-concacaf.md`.

1. **O que foi feito:** os dois primeiros blocos do plano, nas 13 ligas reimportadas (mex, usa, can, crc, hon, gua, slv, pan,
   jam, cuw, hai, tri, sur). O leitor comum (`rsssf_concacaf.py`) ganhou: data no título e no fim da linha do jogo, rodada e
   data zeradas no mata-mata, ano da data pela temporada, tabela com nome com número, posição sem ponto e soma errada.
   Também há código comum novo:
   - `classificacao_comum.py`: D-02, edição completada, tabela só com pontos, posição da página, rebaixados;
   - `conferir_pacote.py`: clube da fase de liga fora da classificação;
   - `baixar_ogol.py` e `nomes_ogol.py`: escudos.

   Varreduras do revisor numa cópia do banco com as 13 ligas (antes = pacotes do git): **2.707 → 860 achados**:
   - clube com 2 jogos no mesmo dia: 1.792 → 161;
   - semifinalista fora do top 4: 125 → 16;
   - jogou e não está na classificação: 98 → 46;
   - jogo repetido: 95 → 23.

   "Pódio x final" e "classificação x final" subiram (12 → 28 e 12 → 27). É efeito da própria varredura, não erro de dado: a
   disputa do 3º lugar agora tem a data certa (o mesmo dia da final) e o desempate do rebaixamento vem depois da final.
   `conferir_pacote.py`: 0 clube fora da classificação nas 13 ligas.
2. **Commit:** o deste registro.
3. **Teste de carga (13 ligas):** OK em todas:

   | Liga | Edições | Jogos | Clubes |
   |---|---|---|---|
   | mex-1 | 158 | 26.598 | 92 |
   | usa-1 | 63 | 8.708 | 135 |
   | can-1 | 15 | 922 | 28 |
   | crc-1 | 123 | 7.063 | 56 |
   | hon-1 | 89 | 5.389 | 55 |
   | gua-1 | 101 | 6.836 | 72 |
   | slv-1 | 111 | 6.026 | 72 |
   | pan-1 | 66 | 4.519 | 34 |
   | jam-1 | 52 | 5.450 | 55 |
   | cuw-1 | 96 | 2.906 | 50 |
   | hai-1 | 70 | 4.241 | 53 |
   | tri-1 | 113 | 2.577 | 53 |
   | sur-1 | 89 | 4.874 | 103 |
4. **Pedidos ao banco e ao painel:**
   - recarregar as 13 ligas (jam, cuw, hai, tri e sur ainda não estavam no banco);
   - rodar `baixar_escudos.py --ogol`. Os calendários do ogol de can, jam, hai, pan, sur, tri e cuw estão em
     `data/cache/ogol-<slug>/` (fora do git), e os `clubes.csv` agora têm os nomes do ogol (CL4-035);
   - clubes novos: Fuerte Aguilares (SLV, 1976/77), Colón C-3 (PAN, 2011/12) e Harrison Field Club (USA, ASL 1921/22-1922/23);
   - edição nova: Haiti 2025/26 Clôture (Violette campeão, Baltimore vice, sem jogos; HAI1-003);
   - o El Salvador 2020 Clausura fica sem campeão (D-43);
   - o painel não deve pintar pódio em edição sem campeão (parte de painel do CUW1-002 e do RC4-018).
5. **Ids corrigidos:**
   - **Bloco "Antes":**
     - item 1: HON1-001, CRC1-008, GUA1-005, SLV1-005, PAN1-004, USA1-005, USA1-006, MEX1-005, CAN1-005, JAM1-007,
       HAI1-002, CUW1-004;
     - item 2: JAM1-006, CUW1-003, HAI1-001, TRI1-009, SUR1-004, CRC1-007;
     - item 3: CAN1-001, CAN1-002, CRC1-006, SLV1-003, PAN1-001, TRI1-001, TRI1-005, CUW1-001, JAM1-001, SUR1-002;
     - item 5: MEX1-001, CUW1-002;
     - item 6: CRC1-001, CRC1-002, GUA1-001, GUA1-002, SLV1-004, TRI1-002, TRI1-003, TRI1-007, JAM1-002, JAM1-003, CUW1-005,
       SUR1-003 e MEX1-006 (D-32 a);
     - item 7: CRC1-012, GUA1-007, SLV1-006, PAN1-005;
     - item 8: HON1-002, PAN1-002, MEX1-003, JAM1-005, TRI1-006, CRC1-003, CRC1-005, SUR1-006;
     - item 9: CL4-035.
   - **"Errado no ar" e outros:** USA1-001, USA1-002, CRC1-004, SLV1-001 (D-43), SLV1-002, TRI1-004, SUR1-001, HAI1-003,
     CAN1-003, GUA1-003 e GUA1-004.
   - **Em parte:**
     - CRC1-009: a ESPN casou de novo sozinha onde a data ficou certa;
     - HON1-003: 21 dos 32 anos da lista da Wikipédia já saem da página; o resto fica para o bloco de Honduras;
     - USA1-003: só o Fall River 1923/24 = 44; os outros ajustes ficam para o bloco dos EUA;
     - PAN1-003: o dia que não existe (2023-04-31) fica sem data; falta pôr 2023-03-31.
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **Datas propostas:** algumas propostas de `revisao/CCC/datas_ano_errado.csv` estão erradas, e o leitor segue a página.
     Exemplos:
     - Haiti 2025/26 Ouverture: o revisor propõe nov/2026; a temporada é nov/2025 a fev/2026;
     - Suriname 2018/19: a página começa em nov/2018;
     - Curaçao 2010/11, 2003/04 e 2006/07: a proposta põe datas depois do fim da temporada;
     - Trinidad 2003: o jogo de jan/2004 seria em 2005;
     - Jamaica, mata-mata de 2018/19, 2023/24 e 2025/26: o dia certo vem do título ("Semifinal [May 5]"), não só o ano.
   - **SUR1-006:** a final de 1977/78 fica em 22 e 29/03/1978, não 1979. A temporada termina em 1978, e o "Wedstrijd van
     het Jaar 1978" abre a seguinte.
   - **SUR1-001:** 1966 fica sem vice (Robinhood 6º, como a página). O Leo Victor da Wikipédia en ainda não tem 2ª fonte.
   - **JAM1-003:** o "Constant 3-0 Waterside" sai, com o motivo; falta confirmar no Gleaner.
7. **O que falta (próximos passos, na ordem do plano):**
   - o bloco de cada liga: os ids de média e baixa que sobraram;
   - quem perde a repescagem do rebaixamento: "Relegation Playoff" não marca mais rebaixado, e o perdedor só fica marcado
     quando a página diz "Relegated";
   - México 1968/69: um jogo de rebaixamento rotulado "Desempate do título" (MEX1-004);
   - Suriname 1962: uma fase "Final" Leo Victor x N.A.K.S. com o Transvaal campeão;
   - Suriname 1961: o De Ster com -1 ponto na tabela final (o leitor não lê ponto negativo).
8. **Próxima competição:** a Nicarágua (`nca-1`) segue parada até o Guilherme mandar. O escopo foi enviado em 02/12, sem
   resposta.

## Revisão de 03/12 — bloco de Trinidad e Tobago (`tri-1`) — 09/12/2026

1. **O que foi feito:** os 3 ids de Trinidad que sobraram depois dos dois primeiros blocos (os outros 8 do bloco já
   estavam feitos: TRI1-001 a 007 e 009).
2. **Commit:** o deste registro.
3. **Teste de carga:** `tri-1` 113 edições, 2.577 jogos, OK; conferência: 0 clubes fora da classificação. Varreduras do
   revisor nas 13 ligas: 860 achados, os mesmos de antes do bloco.
4. **Pedidos ao banco e ao painel:** recarregar `tri-1` (campeão de 1982 e 1983 mudou; 54 vices novos; 7 clubes novos:
   Belmont Battalion, Providence, CCI Falcons, Tesoro Palo Seco, Forest Reserve Estate Police, La Brea Angels, ECM Motown).
5. **Ids corrigidos:**
   - **TRI1-008 (D-41 B):** 1982 e 1983 com o Defence Force, campeão da National League; o ASL Sports (TTPSL, liga rival)
     na observação; vice Forest Reserve Estate Police nos dois anos (Wikipédia en).
   - **TRI1-010:** vices de 1912 a 1997 pela lista da Wikipédia en (texto guardado em
     `data/coleta/tri-1/wiki/lista_campeoes.wikitext`), conferida com as páginas `trinAAAA` da RSSSF; onde a Wikipédia diz
     "Unknown", o 2º da página da RSSSF (1912 Local Forces, 1940 Belmont Battalion). A fonte de cada vice fica na
     classificação (`explicacoes.VICES_OUTRAS_FONTES`). Edições sem vice: de 81 para 27.
   - **TRI1-011:** "TT Premier Football League" de 2023 em diante.
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **1984 fica sem vice:** as fontes não fecham. A página da RSSSF (trin84) põe ASL Sports 1º e Defence Force 2º, a
     lista da RSSSF dá o título ao Defence Force e a Wikipédia põe o ECM Motown em 2º. O campeão segue a lista.
   - **Ficam sem vice** 1919-1937 (menos 1931, que tem tabela), 1939, 1941-1945 e 1996: "Unknown" na Wikipédia e sem o 2º
     na RSSSF; 1971 não terminou.
   - **Clubes:** Tesoro Palo Seco separado do United Petrotrin, Forest Reserve Estate Police separado do Police FC e CCI
     Falcons separado do Central Falcons (nenhuma fonte diz que são o mesmo). Regiment (vice de 1963 e 1967) = Defence
     Force, como a regra de 02/12; Malvern United = Malvern; Maple Club = Maple.
7. **O que falta:** o bloco de cada liga, na ordem do plano: Jamaica, Haiti, Costa Rica, Guatemala, El Salvador,
   Honduras, Panamá, México, EUA, Canadá (Curaçao e Suriname sem id aberto; o CL4-006 do Suriname é baixo, no fim).
8. **Próxima competição:** a Nicarágua (`nca-1`) segue parada até o Guilherme mandar.


## Revisão de 03/12 — bloco da Jamaica (`jam-1`) — 10/12/2026

1. **O que foi feito:** os 4 ids da Jamaica que sobraram depois dos dois primeiros blocos (os outros 6 do bloco já
   estavam feitos: JAM1-001, 002, 003, 005, 006 e 007).
2. **Commit:** o deste registro.
3. **Teste de carga:** `jam-1` 52 edições, 5.672 jogos (eram 5.450: +228 de 2011/12, -6 do playoff repetido de 1997/98),
   OK; conferência: 0 clubes fora da classificação. Varreduras do revisor nas 13 ligas: 836 achados (eram 860).
4. **Pedidos ao banco e ao painel:** recarregar `jam-1`. A fase "Final de turno" passa a se chamar "Desempate - final de
   turno" (fora da tabela, como o plano 2.2). Jogos de 2011/12 com fonte "ogol" (`fonte_id` "ogol:<id>").
5. **Ids corrigidos:**
   - **JAM1-004:** 1997/98 com os jogos da liga na "Primeira fase" (eram "Final"); o playoff lido uma vez só (6 jogos, sem
     a repetição do fim da página), com as datas da ida e da volta (15 e 22/04, 25/04 e 03/05/1998).
   - **JAM1-008:** "Final de turno" renomeada "Desempate - final de turno" (24 jogos, 2000/01 a 2012/13 e 1997/98).
   - **JAM1-009:** 2011/12 com os 228 jogos do ogol (198 da fase regular, 15 do grupo do título e 15 do rebaixamento);
     classificação e campeão como antes (a tabela final da página fecha com os jogos: 0 divergências).
   - **JAM1-011:** ordem das fases de 2000/01 e 2004/05: Primeira, final de turno, Segunda, Terceira, mata-mata.
   - **De quebra:** 3 jogos de liga que estavam na "Final de turno" voltaram à "Primeira fase" (2008/09 Portmore x Rivoli
     de 22/02/2009; 2010/11 Tivoli x Benfica de 14/11/2010 e Benfica x Tivoli de 16/01/2011): vinham logo depois do título
     "Round N" que segue a final de turno.
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **JAM1-004:** o "Mid-season Final" de 1997/98 (Arnett x Waterhouse, abandonado) fica, na fase "Desempate - final de
     turno", como as finais de turno das outras temporadas (o revisor sugeria tirar). Não conta na tabela nem na campanha
     (abandonado).
7. **O que falta:** o bloco de cada liga, na ordem do plano: Haiti, Costa Rica, Guatemala, El Salvador, Honduras, Panamá,
   México, EUA, Canadá; o CL4-006 do Suriname (baixo) no fim.
8. **Próxima competição:** a Nicarágua (`nca-1`) segue parada até o Guilherme mandar.


## Revisão de 03/12 — bloco do Haiti (`hai-1`) — 10/12/2026

1. **O que foi feito:** os 2 ids do Haiti que sobraram (os outros 3 do bloco já estavam feitos: HAI1-001, 002 e 003).
2. **Commit:** o deste registro.
3. **Teste de carga:** `hai-1` 70 edições, 4.241 jogos, OK; conferência: 0 clubes fora da classificação. Jogos e
   classificação iguais: varreduras sem mudança (836).
4. **Pedidos ao banco e ao painel:** recarregar `hai-1` (só a observação da edição de 1996 mudou).
5. **Ids corrigidos:**
   - **HAI1-004 (D-42 A):** 1996 segue com o Aigle Noir (lista da RSSSF); a divergência na observação da edição: a
     Wikipédia (en e fr) dá o título ao Racing FC (Gonaïves), vencedor da final contra o Tempête; a nota [*2] da lista da
     RSSSF diz que isso parece incorreto.
   - **HAI1-005:** sem confirmação, o Victory segue um clube só. As páginas da RSSSF de 2013 e 2014 dizem "Victory SC
     (Jacmel)" (Port-au-Prince de 2002 a 2010); a Wikipédia en põe o clube em Port-au-Prince hoje (e em Jacmel na
     temporada 2010/11); não achei fonte que diga que o clube mudou de cidade ou que o de Jacmel é outro. A dúvida fica
     no relatório (`explicacoes.EXPLICACOES`, 2013 e 2014 Ouverture).
6. **Onde segui outra coisa que a sugestão do revisor:** nada (o HAI1-005 pedia separar só se confirmado).
7. **O que falta:** o bloco de cada liga, na ordem do plano: Costa Rica, Guatemala, El Salvador, Honduras, Panamá, México,
   EUA, Canadá; o CL4-006 do Suriname (baixo) no fim.
8. **Próxima competição:** a Nicarágua (`nca-1`) segue parada até o Guilherme mandar.


## Revisão de 03/12 — bloco da Costa Rica (`crc-1`) — 10/12/2026

1. **O que foi feito:** os 6 ids da Costa Rica que sobraram (CRC1-009, que estava em parte, 010, 011, 013, 014 e 015); os
   outros 9 do bloco já estavam feitos (CRC1-001 a 008 e 012).
2. **Commit:** o deste registro.
3. **Teste de carga:** `crc-1` 123 edições, 7.063 jogos, 57 clubes (+1: Rohrmoser), OK; conferência: 0 clubes fora da
   classificação (as 9 linhas de tabela não lidas de cos60, cos83 e cos2015 já estavam no pacote anterior: tabelas de
   desempate e da 2ª divisão). Varreduras do revisor nas 13 ligas: 828 achados (eram 836; "Final com jogos demais" 33 -> 25).
4. **Pedidos ao banco e ao painel:**
   - recarregar `crc-1`;
   - fase nova **"Grande final"** (mata-mata, `fases.csv` tipo `mata_mata`): a decisão entre os vencedores da fase regular
     e do mata-mata, depois da "Final";
   - **escudos (CRC1-015):** os calendários do ogol de 2006/07 a 2025/26 estão em `data/cache/ogol-crc-1/` e o
     `clubes.csv` traz "ogol:<nome>:<anos>" de 24 clubes (`baixar_escudos.py --ogol`). Os clubes antigos (Orión,
     Gimnástica Española, La Libertad, Brujas, Turrialba, Barrio México...) não estão no ogol desses anos: ficam para a
     Wikipédia es de cada clube no `baixar_escudos.py` (PAGINAS), que é do agente 1.
5. **Ids corrigidos:**
   - **CRC1-009:** o 2º passo do casamento com a ESPN aceita até 3 dias (ou até 10 com o mesmo placar, jogo remarcado);
     jogo da página sem data, só com o mesmo placar e dentro do período da edição. Os casos do revisor (quartas de 2010
     Apertura, semifinais e final de 2011 Apertura) já tinham a data certa desde o bloco "Antes"; nenhum casamento atual
     mudou com a regra nova.
   - **CRC1-010:** 1971 a 1979 com a "Aggregate Table" (8 a 12 clubes, na ordem publicada: os da fase final em cima);
     1992/93 com a "First Stage" (12 clubes, só jogos e pontos). Clubes novos na regra: Rohrmoser (1971), "AD
     Guanacasteca" desde 1976 e "San José" de 1979 = Barrio México ("Dep. México were renamed San José", cos79);
     "Limonese" (cos93, sic) = Limonense. Tabela publicada cortada em partes seguidas fica na ordem da página (antes ia por
     pontos): muda a ordem de clubes empatados em 1939, 1941, 1952, 1964 e 1989/90.
   - **CRC1-011:** fase "Grande final" em 1997/98, 2018 Apertura, 2019 Apertura, 2021 Apertura, 2022 Clausura, 2022
     Apertura, 2023 Clausura e 2024 Apertura (2 jogos cada); campeão e vice iguais.
   - **CRC1-013:** nome oficial "Primera División de Costa Rica Invierno 2007" ... "Verano 2017" (D-03); a temporada (id da
     edição) segue "2007 Apertura" etc.
   - **CRC1-014:** "Alexander Madrigal 49+", "John Jairo García 47+" e "Johnny Woodly 83peb" sem o minuto no nome (49, 47;
     83 de pênalti: "peb" é erro de "pen").
   - **CRC1-015:** a parte da coleta (calendários e nomes do ogol); o resto é do agente 1 (item 4).
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **CRC1-010, 1992/93:** só a 1ª fase, como sugerido; a ordem do topo é a do campeão e do vice da lista (Herediano,
     Cartaginés), o resto pela tabela da 1ª fase (a "Second Stage" e a "Final Round" não têm todos os clubes).
7. **O que falta:** o bloco de cada liga, na ordem do plano: Guatemala, El Salvador, Honduras, Panamá, México, EUA,
   Canadá; o CL4-006 do Suriname (baixo) no fim.
8. **Próxima competição:** a Nicarágua (`nca-1`) segue parada até o Guilherme mandar.


## Revisão de 03/12 — bloco da Guatemala (`gua-1`) — 10/12/2026

1. **O que foi feito:** os 4 ids da Guatemala que sobraram (GUA1-006, 008, 009 e 010); os outros 5 do bloco já estavam
   feitos (GUA1-001 a 005 e 007).
2. **Commit:** o deste registro.
3. **Teste de carga:** `gua-1` 101 edições, 6.836 jogos, OK; conferência: 0 clubes fora da classificação (as 32 linhas de
   tabela não lidas já estavam no pacote anterior). Varreduras do revisor nas 13 ligas: 827 achados (eram 828).
4. **Pedidos ao banco e ao painel:** recarregar `gua-1`. **Escudos (GUA1-010):** os calendários do ogol de 2006/07 a 2025/26
   estão em `data/cache/ogol-gua-1/` e o `clubes.csv` traz "ogol:<nome>:<anos>" de 30 clubes (`baixar_escudos.py
   --ogol`). Os clubes antigos (Tipografía Nacional, Juventud Retalteca, Escuintla, Galcasa, IRCA, Tally Juca, Finanzas...)
   não estão no ogol desses anos: ficam para a Wikipédia es no `baixar_escudos.py` (PAGINAS), que é do agente 1.
5. **Ids corrigidos:**
   - **GUA1-006:** 1997/98, o "Championship Playoff" (hexagonal, 30 jogos) na "Fase final" (era "Final").
   - **GUA1-008:** "Tr?ito Montepe" e "Miguel Fern?ez" (a própria ESPN de 2006-2009 traz assim) viram "Transito
     Montepeque" e "Miguel Fernandez", a grafia da ESPN nos outros jogos (sem acento: o mesmo jogador soma os gols); a nota
     do W.O. de Municipal x Mixco (2024 Clausura) junta na linha do jogo: sai o autor "Feb 4] players simultaneously" do
     Antigua x Zacapa e a observação "Municipal fielded five foreign" desse jogo.
   - **GUA1-009:** `num_clubes` = clubes da classificação: 1961/62 12, 1965/66 12, 1969/70 10, 1970/71 10, 1971 10, 1978
     12, 1988/89 12, 1998/99 12 (os da 2ª divisão na repescagem não contam). O 1996/97 da lista do revisor já estava
     com 12.
   - **GUA1-010:** a parte da coleta (calendários e nomes do ogol); o resto é do agente 1 (item 4). O `baixar_ogol.py` agora
     lê o menu `name="id"` (a página da Guatemala tem também o menu das rodadas); o `nomes_ogol.py` tira o "Dep." e casa
     "Halcones FC" (2009-2014) com o Peñarol La Mesilla e "Xinabajul Huehue" com o Xinabajul.
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **GUA1-008:** "Transito Montepeque" e "Miguel Fernandez" sem acento (o revisor sugeria "Tránsito", "Fernández"): é como a
     ESPN escreve os outros gols deles, e assim os gols do mesmo jogador ficam juntos.
7. **O que falta:** o bloco de cada liga, na ordem do plano: El Salvador, Honduras, Panamá, México, EUA, Canadá; o CL4-006
   do Suriname (baixo) no fim.
8. **Próxima competição:** a Nicarágua (`nca-1`) segue parada até o Guilherme mandar.


## Revisão de 03/12 — bloco de El Salvador (`slv-1`) — 10/12/2026

1. **O que foi feito:** os 5 ids de El Salvador que sobraram (SLV1-007 a 011); os outros 6 do bloco já estavam feitos
   (SLV1-001 a 006).
2. **Commit:** o deste registro.
3. **Teste de carga:** `slv-1` 111 edições, 6.026 jogos, 73 clubes (+1: CD Hércules), OK; conferência: 0 clubes fora da
   classificação (as 17 linhas de tabela não lidas já estavam no pacote anterior). Gols: 2.796 (eram 2.791: jogos cujos
   autores agora fecham com o placar). Varreduras do revisor nas 13 ligas: 826 achados (eram 827; sai o "'Grupo Grupo'").
4. **Pedidos ao banco e ao painel:**
   - recarregar `slv-1`;
   - **CD Hércules** (D-29 g): clube novo, o de 2025 e 2026; o "Hércules de El Salvador" fica só com 1927 a 1929/30 e o
     escudo de 1904 (o `clubes.csv` do CD Hércules traz o nome da ESPN "C.D. Hércules" e o do ogol);
   - **Ferrocarril -> Ferrocarril de Santa Ana** (nome de exibição);
   - **escudos (SLV1-011):** os calendários do ogol dos Aperturas de 1998 a 2026 (o ogol põe o Clausura em outra
     competição) estão em `data/cache/ogol-slv-1/` e o `clubes.csv` traz "ogol:<nome>:<anos>" de 29 clubes. Os clubes
     antigos (Once Municipal, Juventud Olímpica, ADET, Vista Hermosa, Sonsonate FC, San Salvador FC, Atlante, Santa Anita,
     Once Lobos, Quequeisque...) ficam para a Wikipédia es no `baixar_escudos.py` (PAGINAS), que é do agente 1.
5. **Ids corrigidos:**
   - **SLV1-007:** sem os autores "Estadio Juan Torres (Usulutan" (estádio numa linha própria, elsal99), "... penalties:"
     (a lista da disputa de pênaltis, elsal99 e elsal09: Mauricio Do Santos e Manuel Martínez com o nome certo), "2nd half"
     (elsal03: o 3º gol do William Reyes, de pênalti, sem minuto) e "Victor Vel?uez" (a ESPN traz assim; vira "Victor
     Velasquez", como nos outros jogos dela).
   - **SLV1-008:** 2022 Apertura com os grupos "A" e "B" (eram "Grupo A" e "Grupo B").
   - **SLV1-009 (D-29 g):** o Hércules de 2025 é o "CD Hércules", separado do campeão de 1927 a 1929/30.
   - **SLV1-010:** "Ferrocarril de Santa Ana" (1938 a 1950/51).
   - **SLV1-011:** a parte da coleta (calendários e nomes do ogol); o resto é do agente 1 (item 4). O `baixar_ogol.py` aceita
     o menu `name="id_edicao"`; o `nomes_ogol.py` casa "CD Vencedor" (El Vencedor), "Inter Santa Tecla" (Inter FA) e
     "Platense Municipal" (Platense de Zacatecoluca), conferidos com os clubes do pacote nos mesmos anos. "Inca Aruba" é do
     Apertura 2026, ainda em andamento.
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **SLV1-007:** "Victor Velasquez" sem acento (o revisor sugeria "Velásquez"): é como a ESPN escreve os outros gols dele.
7. **O que falta:** o bloco de cada liga, na ordem do plano: Honduras, Panamá, México, EUA, Canadá; o CL4-006 do Suriname
   (baixo) no fim.
8. **Próxima competição:** a Nicarágua (`nca-1`) segue parada até o Guilherme mandar.


## Revisão de 03/12 — bloco de Honduras (`hon-1`) — 10/12/2026

1. **O que foi feito:** os 4 ids de Honduras que sobraram (HON1-004 a 007) e o resto do HON1-003 (estava em parte); os
   outros do bloco já estavam feitos (HON1-001 e 002).
2. **Commit:** o deste registro.
3. **Teste de carga:** `hon-1` 89 edições, 5.389 jogos, 54 clubes (-1: o Progreso de Honduras juntou no Honduras
   Progreso), OK; conferência: 0 clubes fora da classificação (as 15 linhas de tabela não lidas já estavam no pacote
   anterior). Varreduras do revisor nas 13 ligas: 826 achados (os mesmos; a varredura não olha os rebaixados).
4. **Pedidos ao banco e ao painel:**
   - recarregar `hon-1`;
   - **rebaixados novos** (situação "rebaixado"; a fonte na observação da linha da classificação), ver item 5;
   - **Progreso de Honduras** sai do cadastro (1969/70 vai para o Honduras Progreso);
   - **escudos (HON1-007):** os calendários do ogol de 1997/98 a 2025/26 estão em `data/cache/ogol-hon-1/` e o
     `clubes.csv` traz "ogol:<nome>:<anos>" de 22 clubes. Os clubes antigos que o ogol não tem ficam para a Wikipédia es no
     `baixar_escudos.py` (PAGINAS), que é do agente 1.
5. **Ids corrigidos:**
   - **HON1-003:** os 14 rebaixados que faltavam, pela coluna "Descendido" da Wikipédia es (texto em
     `data/coleta/hon-1/wiki/liga_nacional.wikitext`): 1967/68 San Pedro (perdeu a repescagem), 1982 Independiente
     (Atlético Independiente), 1985 Universidad (a RSSSF também: "NB: Universidad relegated"), 1989/90 Curaçao, 1995/96
     Broncos, 1999 Real Maya, 2001 Clausura Broncos, 2003 Apertura Real Patepluma, 2006 Clausura Hispano, 2011 Clausura
     Hispano, 2012 Clausura Platense, 2023 Clausura Honduras Progreso, 2024 Clausura Vida e 2026 Clausura Victoria. Os 1967/68
     Atlético Español e 1985 Tela Timsa (ganharam a repescagem) já não estavam marcados.
   - **HON1-004 (D-65 c):** o "Progreso" de 1969/70 é o Honduras Progreso.
   - **HON1-005:** 1974 com 3 pontos por vitória; a regra dos pênaltis na observação da edição (`pontos_fora`) e sem o
     "ajuste de pontos" (era de +11 a +23 em todos os clubes).
   - **HON1-006:** autores "Denilson Costa (37" (minuto 37), "Pompilio Cacho 90+" (90), "80 pen" (o 3º gol do Wilson
     Palacios, de pênalti, minuto 80) e "Yerbi Hern?ez" (a ESPN traz assim; vira "Yerbi Hernandez", como ela escreve os
     outros "Hernandez").
   - **HON1-007:** a parte da coleta (calendários e nomes do ogol); o resto é do agente 1 (item 4).
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **HON1-003, Real Patepluma:** a Wikipédia o põe como descendido no Clausura 2004, mas ele foi excluído por dívidas
     depois do Apertura 2003 (RSSSF hond04) e não jogou o Clausura: o rebaixamento fica no Apertura 2003.
   - **HON1-003, Palestino:** a Wikipédia o põe no Apertura 1997, mas ele jogou o Clausura 1998 (9º): fica como está, no
     Clausura 1998 (junto do Independiente), como a página.
   - **HON1-005:** sem "ajuste de pontos" (o revisor sugeria os pontos dos pênaltis ali): a classificação é a tabela
     publicada e a regra fica na observação, como nas ligas antigas dos EUA (D-17).
7. **O que falta:** o bloco de cada liga, na ordem do plano: Panamá, México, EUA, Canadá; o CL4-006 do Suriname (baixo) no
   fim.
8. **Próxima competição:** a Nicarágua (`nca-1`) segue parada até o Guilherme mandar.


## Revisão de 03/12 — bloco do Panamá (`pan-1`) — 10/12/2026

1. **O que foi feito:** os 3 ids do Panamá que sobraram (PAN1-006, 007 e 008) e o resto do PAN1-003 (estava em parte); os
   outros do bloco já estavam feitos (PAN1-001, 002, 004 e 005).
2. **Commit:** o deste registro.
3. **Teste de carga:** `pan-1` 66 edições, 4.519 jogos, OK; conferência: 0 clubes fora da classificação, 0 linhas de tabela
   não lidas. Gols: 1.665 (eram 1.667: saem os dois "autores" que eram notas). Varreduras do revisor nas 13 ligas: 826 (os
   mesmos).
4. **Pedidos ao banco e ao painel:** recarregar `pan-1`.
5. **Ids corrigidos:**
   - **PAN1-003:** San Francisco 2-1 CD Universitario (2023 Apertura) em 2023-03-31 (a página diz "[Apr 31]").
   - **PAN1-006:** os 24 autores com lixo: notas que viravam autor ("all games 1-0 to the winners", "date?", o "Oct 31?"
     colado no Óscar Vargas), placar parcial no lugar do minuto (9 gols de 2007 e 2008: ficam sem minuto), "~90"/"~10"
     (o minuto), "45+"/"90+", "Valenzuela79"/"McTaggart59" (minuto colado) e "70püen" (pênalti aos 70).
   - **PAN1-007:** sem artilheiro na LINFUNA 1994/95 e 1995/96 (só a final; a contagem de gols só vale com 10 jogos ou mais).
   - **PAN1-008:** mando trocado em Plaza Amador x Alianza de 2024-02-03 (fica Alianza 0-2 Plaza Amador) e Alianza x Plaza
     Amador de 2024-04-14 (fica Plaza Amador 1-1 Alianza): o ogol (edição 182028) confirma o transfermarkt.
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **PAN1-008:** Tauro x Alianza (2014-10-18/19) e CD Universitario x Atlético Veragüense (2017-04-30) ficam como a RSSSF:
     o calendário do ogol desses anos não tem os jogos, e só com o transfermarkt são duas fontes contra uma.
7. **O que falta:** o bloco de cada liga, na ordem do plano: México, EUA, Canadá; o CL4-006 do Suriname (baixo) no fim.
8. **Próxima competição:** a Nicarágua (`nca-1`) segue parada até o Guilherme mandar.


## Revisão de 03/12 — blocos do México, EUA, Canadá e o CL4-006 do Suriname — 10/12/2026

1. **O que foi feito:** o resto do plano, de uma vez (o Guilherme pediu para corrigir tudo o que faltava): México (MEX1-002,
   004, 007, 008, 009, 010, 011), EUA (USA1-003, 004, 007 a 016), Canadá (CAN1-004, 006, 007) e o CL4-006 do Suriname. Com isso
   os 117 ids do plano estão tratados.
2. **Commit:** o deste registro.
3. **Teste de carga:** OK em `mex-1` (158 edições, 26.598 jogos), `usa-1` (63 edições, 8.710 jogos: +2 de 2004), `can-1` (15
   edições, 922 jogos) e `sur-1` (89 edições, 4.873 jogos: -1, a final da JPF Trofee de 1962); conferência: 0 clubes fora
   da classificação nas quatro. Varreduras do revisor nas 13 ligas: 802 achados (eram 826; "fase em inglês" 16 -> 0,
   "semifinalista fora do top 4" 16 -> 13, "fase fora de ordem" 18 -> 16).
4. **Pedidos ao banco e ao painel:**
   - recarregar `mex-1`, `usa-1`, `can-1` e `sur-1`;
   - **clubes renomeados ou juntados:** "Nautico" -> "Nautico de Paramaribo" (sur-1); Toronto Metros-Croatia -> Toronto
     Blizzard (junta); "New York Soccer Club" -> "New York Giants (1923)"; "New York Giants" (da ASL) -> "New York Nationals";
     novo "Fall River FC (1932)";
   - **coluna nova `observacao` no `clubes.csv` do mex-1** (a cidade de cada época do Atlante e do Necaxa, D-29 d): o
     carregador hoje lê só nome, região e cidade; pedido ao agente 1 levá-la ao `clube.observacao` (e usá-la em "Títulos
     por estado");
   - **fase nova "Desempate do rebaixamento"** (mex-1, era "Playoff do rebaixamento"; fora da tabela) e "Repescagem" (play-in
     de 2020 da MLS);
   - **escudos:** calendários do ogol em `data/cache/ogol-mex-1/` (1996 a 2026, 32 clubes com nome do ogol) e
     `data/cache/ogol-usa-1/` (só a MLS, 33 clubes com nome do ogol); os clubes antigos (México antes de 1996, NASL, ASL, CSL) ficam para o
     `baixar_escudos.py` (PAGINAS), que é do agente 1 (MEX1-009, USA1-015).
5. **Ids corrigidos:**
   - **MEX1-002:** colunas de média ("GAVG") e de saldo ("DIF" ou sem título) saem da linha: 1961/62 Guadalajara 41, 1924/25
     América 22..., 1937/38 Marte 10, 1910/11 Reforma 9, 1912/13, Clausura 2020 (Pachuca 14...): ajuste 0. Ficam os ajustes
     com nota de punição na página (Veracruz 2018 e 2019: "deducted 6 points"; ADO 1945/46 "[*]"; Aurrerá 1926/27).
   - **MEX1-004:** fase "Desempate do rebaixamento" (39 jogos, 14 edições); os 3 jogos de 1972/73 que estavam em fases do
     título (Laguna 3-0 Zacatepec, Pachuca 0-0 Zacatepec, Zacatepec 1-0 Pachuca) também. Os clubes do rebaixamento deixam de
     subir na classificação (1970/71: Pachuca e Atlas eram 3º e 4º).
   - **MEX1-007:** "Joao Paulo Diaz" -> "Paulinho" e "Uros Durdevic" -> "Uros Djurdjevic" na artilharia (o nome dos gols, da
     ESPN).
   - **MEX1-008:** 368 autores com anotação no nome, todos limpos (minuto com apóstrofo curvo, tempo do jogo, autogol "ag",
     "(olímpico", nome em dúvida, "50en"/"49oen" = pênalti, "45seg" = minuto 1...); mesmo total de gols (72.142).
   - **MEX1-010:** a divergência com a Wikipédia es em 1902/03 fica no relatório; os 3 jogos seguem a RSSSF (ver item 6).
   - **MEX1-011 (D-29 d):** Atlante e Necaxa um clube só cada, com a cidade de cada época na observação do clube.
   - **USA1-003:** Colorado 2001 = 23 pontos (5V 8E; a Wikipédia en também) e o Jersey City Celtics de 1921/22 com nota; os
     outros "ajustes" (1924/25 Philadelphia, 1925/26 e 1928/29 Newark, 1930 New York Nationals e J&P Coats, 1932 Boston,
     1932/33 NY Americans e Queens) são os pontos que a Wikipédia en também dá: ficam, com nota.
   - **USA1-004:** 1996 com o mando certo (a página põe o visitante primeiro): 160 jogos da fase regular e 16 de playoff,
     com o público de cada jogo; a final (campo neutro) como a página.
   - **USA1-007:** MLS Cup como "Final" em 2001, 2002 e 2010.
   - **USA1-008:** tabelas de 1999 (shootout) e 2002 (prorrogação) lidas; a classificação é a tabela publicada + os jogos
     dos playoffs (D-02, como as outras edições).
   - **USA1-009:** os 2 jogos de 2004 (MetroStars 0-1 DC United, 01/10; final do Leste DC United 3-3 New England, 4-3 nos
     pênaltis, 06/11).
   - **USA1-010 (D-33 A):** artilheiro só da fase regular, somando os clubes: 2025 Messi 29, 2019 Vela 34, 2018 Martínez 31,
     2014 Wright-Phillips 27, 2010 Wondolowski 18, 2011 Wondolowski e De Rosario 16 (bate com a Chuteira de Ouro nesses anos).
   - **USA1-011:** os 417 autores de 1996 sem os assistentes no nome.
   - **USA1-012 (D-65 a), USA1-013 (D-65 b):** ver item 4.
   - **USA1-014:** Detroit Cougars 1968 com 48-65.
   - **USA1-016:** 1996 em quartas, semifinais e final; 2020 com o play-in em "Repescagem".
   - **CAN1-004:** CSL 1987 (Edmonton 7-6-7, Toronto 6-8-6), 1988 (Toronto 8-13-7) e 1990 (Vancouver 17-6-3, Winnipeg
     7-8-11, Edmonton 6-6-14) pela Wikipédia en: sem ajuste (ficam só as punições verdadeiras de 1992).
   - **CAN1-006:** artilheiro da CPL de 2019 a 2026 pela Wikipédia en.
   - **CAN1-007:** os playoffs de 2025 já tinham data (bloco "Antes"); as 4 datas de 2026 ficam com nota.
   - **CL4-006:** "Nautico de Paramaribo".
   - **De quebra (Suriname 1962):** sai a final da JPF Trofee (Leo Victor 4-2 N.A.K.S.), outra competição.
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **MEX1-007, artilharia:** "Uros Djurdjevic" (o nome dos gols da ESPN), não "Uroš Đurđević".
   - **MEX1-010:** a Wikipédia es inverte dois mandos e muda uma data, mas a RSSSF dá o campo de cada jogo (coerente com o
     mandante dela) e a nota do jornal citada para 01/01/1903 é a lista de jogos marcados: fica a RSSSF.
   - **USA1-003:** os ajustes que a Wikipédia en confirma ficam (o revisor pedia tirar os "inventados"; não são).
   - **USA1-008:** a classificação de 1999 e 2002 soma os jogos dos playoffs, como todas as edições depois da D-02 (o revisor
     pedia a fase regular, como era antes da D-02).
   - **CAN1-007:** as 4 datas de 2026 ficam (sem 3ª fonte: o canpl.ca monta o calendário por JavaScript).
7. **O que falta (fora da lista de ids):**
   - quem perde a repescagem do rebaixamento só fica marcado com "Relegated" na página;
   - Suriname 1961: o De Ster com -1 ponto (o leitor comum não lê ponto negativo);
   - os escudos dos clubes antigos (agente 1).
8. **Próxima competição:** a Nicarágua (`nca-1`) segue parada até o Guilherme mandar.


## Reconferência de 10/12 — os 5 consertos antes da próxima liga — 11/12/2026

1. **O que foi feito:** os itens 1 a 5 do parecer de 11/12 (`docs/revisao/reconferencia-2026-12-10.md`, seção 8), na ordem.
2. **Commit:** o deste registro.
3. **Teste de carga:** OK nas 13 ligas, 0 clubes fora da classificação; `sur-1` 4.870 jogos (-3, o triangular de 1973/74),
   `usa-1` 134 clubes. Varreduras do revisor nas 13 ligas: 800 achados (eram 802; "jogou e não está na classificação" 46 -> 41).
4. **Pedidos ao banco e ao painel:** recarregar as 13 ligas (a regra dos rebaixados mudou em todas; a D-02 da jam-1; o
   Suriname; a Guatemala; as datas do México). Clube que desistiu sem jogar e a página diz que caiu entra no fim da
   classificação sem números (Guatemala 2025 Clausura, Zacapa). Campeão ou vice que também caiu leva "rebaixado" na
   observação da linha (a coluna situação guarda um valor só: Panamá 2014 e 2015 Clausura).
5. **Ids corrigidos:**
   - **Item 1, rebaixados** (`classificacao_comum.rebaixados_do_ano`): lê também "X relegated", "A and B relegated", "X are
     relegated", "A promoted, B relegated", "Relegated from first level: X", "Relegated in playoffs: ...", "X lost ... and were
     relegated" e as linhas "Relegated" das tabelas do próprio trecho (repescagem, liguilla, Tabla Anual das edições só com
     tabela); o perdedor do playoff de rebaixamento sem frase (Costa Rica 1955 UCR, 1966 Turrialba), só na última edição da
     temporada e só se a tabela o marca "Relegation Playoff". Fecha RC5-055 (cuw: os 9, menos o Hubentud 2001/02, que a
     página não decide), RC5-056 (mex), RC5-060 (crc), RC5-061 (gua), RC5-062 (slv), CRC1-012, GUA1-007 (inclusive 2025
     Clausura Zacapa), SLV1-006 e PAN1-005 (2012 Cl Colón C-3; 2014 Cl Río Abajo e 2015 Cl CAI La Chorrera com o
     rebaixamento na observação). Rebaixados nas 13 ligas: mex 34 -> 55, crc 59 -> 65, gua 61 -> 89, slv 57 -> 75, pan 14 ->
     17, jam 48 -> 50, cuw 24 -> 35, hai 38 -> 47, sur 40 -> 66.
   - **Item 2, RC5-063** (`classificacao_comum.d02`): os jogos das fases que começam por "Desempate" não entram na soma
     (`_sem_desempates`): Jamaica 2012/13 volta a ter o Portmore em 3º com 58. Fecha também o JAM1-002.
   - **Item 3, Suriname:** RC5-066 (1973/74: o trecho começa depois do triangular de acesso; a classificação é a Final
     Table, M.V.V. 3º; saem os 3 jogos do triangular e o Amarjoti, que só jogou ele), RC5-067 (1969: Leo Victor 3º pela
     disputa do 3º lugar), SUR1-003 (1975/76 7º a 10º pela tabela final da 1ª fase, Tuna, Fortuna, Shanti Del, Santos; 1956
     pela tabela do meio do campeonato, 1957/58 pela ordem da Final Table, 1976/77 pela tabela de 21/03, com os 10), SUR1-002
     (Transvaal 2025/26 8-6-10, sem ajuste) e RC5-065 (1961 De Ster 16 jogos, 0-1-15, -1 ponto, ajuste -2, rebaixado).
   - **Item 4, GUA1-001:** 2011 Apertura vice Comunicaciones e 2012 Clausura vice Municipal (as finais da guat2012).
   - **Item 5, RC5-057:** México 1959/60, 1962/63, 1964/65 e 1965/66 com as datas no ano de início
     (`ler_rsssf._ANOS_DAS_DATAS`).
   - **De quebra:** Honduras 2012 Clausura: cai o Necaxa, não o Platense ("Necaxa sold their license to Platense and were
     relegated instead of them", hond2012; a Wikipédia dá o Platense). Panamá: o Atlético Veragüense cai no 2011 Clausura
     (a tabela agregada soma os três torneios até ele), não no 2010.
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **RC5-055, Hubentud 2001/02:** não marcado (a página só diz "Relegation Playoff"; o revisor escreveu "provável").
7. **O que falta:** a lista "Depois, junto com a próxima liga" do parecer.
8. **Próxima competição:** a Nicarágua (`nca-1`) segue esperando o Guilherme.

## Reconferência de 10/12 — a lista "Depois, junto com a próxima liga" — 15/12/2026

1. **O que foi feito:** a lista "Depois, junto com a próxima liga" do parecer de 11/12
   (`docs/revisao/reconferencia-2026-12-10.md`, seção 8), inteira, sem começar liga nova.
2. **Commit:** o deste registro.
3. **Teste de carga:** OK nas 13 ligas, 0 clubes fora da classificação; `sur-1` 4.857 jogos (-13: os jogos da Eerste
   Klasse 1955 anulada e da Knock-out 1955, o N.G.V.B. de 1953 e o amistoso de 1960). Varreduras do revisor nas 13
   ligas: 705 achados (eram 800; "clube 2 jogos no mesmo dia" e datas repetidas caíram com as datas com "?" vazias).
4. **Pedidos ao banco e ao painel:** recarregar as 13 ligas (o leitor comum mudou: datas com "?" vazias, data depois do
   lugar, notas que não viram autor; a D-02 parte dos pontos da tabela publicada).
5. **Ids corrigidos:**
   - **MEX1-004:** 1968/69 Oro x Jabatos (13/03) e os replays viram "Desempate do rebaixamento"; a classificação calculada
     não soma as fases "Desempate" (1970/71 e 1971/72, e pela mesma regra 1925/26, 1932/33, 1933/34, 1955/56, 1963/64,
     1969/70 e 1972/73 a 1984/85). No empate de pontos, quem ganhou o desempate do rebaixamento fica à frente (1982/83
     Morelia sobre o Zacatepec).
   - **USA1-008:** a D-02 soma aos pontos da tabela publicada os dos jogos a mais (`classificacao_comum.d02`): 1996 DC
     United 62 (46 + 16), 1999 DC United 70 (57 + 13), LA Galaxy 67. Nos outros anos dá o mesmo de antes. Nos playoffs,
     o empate (shootout) ainda vale 1 ponto aos dois: 2 jogos de 1999 não têm os pênaltis na página.
   - **USA1-010:** artilheiros de 1996 a 2002, 2006 e 2007 pelas páginas de temporada da Wikipédia en ("Top
     goalscorer"): 1996 Lassiter 27, 1997 Jaime Moreno 16, 1998 Stern John 26, 1999 Stern John, Roy Lassiter e Jason
     Kreis 18, 2000 Diallo 26, 2001 Pineda Chacón 19, 2002 Carlos Ruiz 24, 2006 Cunningham 16, 2007 Luciano Emilio 20
     (`explicacoes.ARTILHEIROS_OUTRAS_FONTES`). A "MLS Golden Boot" de 1996 a 2004 é por pontos (gol 2, assistência 1;
     1997 Preki 12 gols): não serve para artilheiro.
   - **RC5-058:** J&P Coats 1930 com 9 V, ajuste 0 (`CONSERTA_TEXTO` asli 355; a nota de 1930 sem ele).
   - **CAN1-007:** 28 jogos de 2026 com a data local das páginas de temporada dos clubes na Wikipédia en (Atlético Ottawa,
     Forge, HFX e Vancouver; guardadas em `data/coleta/can-1/wiki/clube_2026_*`; `outras_fontes.data_clubes_wiki`), entre
     eles os 4 do achado. HFX x Forge (0-0) fica 02/08, do ogol: a página do HFX dá 02/08 e a do Forge 03/08 (nota no jogo).
   - **PAN1-008:** 2017 Clausura, 30/04: Atlético Veragüense x CD Universitario 1-1 (`CORRIGE`).
   - **RC5-071:** Panamá 1996/97, San Francisco 4º (semifinalista) e Árabe Unido 5º; os números ficam os da tabela.
   - **GUA1-005:** "Second Leg" sem data no mata-mata não herda a data da ida (2005 Clausura, Municipal x Suchitepéquez
     sem data).
   - **SLV1-005:** data depois do lugar no colchete: 2000 Clausura semifinais 22 e 23/06, 1996/97 3º lugar 20/07, 2002
     Clausura desempate do 4º lugar 08/05.
   - **HON1-005:** 1974 com o ajuste dos pontos dos pênaltis (pontos − 3V − E; Motagua +2, Olimpia +10, Real España +7),
     com a nota na linha.
   - **RC5-059:** data com "?" ("[Apr 2?]", "[date?]", "[dates?; inferred]", "[dates unknown]") deixa o jogo sem data, em
     todas as ligas (Curaçao 2003/04 Jong Holland x Inter; e o mesmo em jam, gua, hon, crc, pan, tri, sur, hai, cuw).
   - **RC5-064:** jogo de final de turno sem data no título fica sem rodada e sem data (1997/98 Arnett x Waterhouse); as
     outras finais de turno da Jamaica também saem sem a rodada de cima.
   - **RC5-068:** Suriname 1953 sem o N.G.V.B. (N.A.K.S. 4-1 Sonny Boys) e 1960 sem o amistoso Leo Victor 7-2 Robinhood
     (fim do trecho em "N.G.V.B. AAAA" e "Friendly Match"); 1960 recalculado.
   - **RC5-069:** Suriname 1955/56 só com o Stadskampioenschap, numa "Fase única"; notas partidas juntadas
     (`CONSERTA_TEXTO` suri55): Robinhood x Voorwaarts de 05/06 anulado (repetido em 03/02/1956), M.V.V. x Transvaal
     12/06, Sonny Boys x M.V.V. 14/08.
   - **RC5-070:** autores sem lixo em jam, tri, sur e hai (0 na varredura; eram 40, 4, 91 e 126): `autores.py` das 4 ligas
     (placar parcial, "~60", "90+", "90+pen", "90+12", "(X?)", " ?") e o leitor comum (`_autores`: a nota "[NB: ...]",
     "[date?]", "[red card: ...]" e a data com o resto de uma nota ao lado não viram autor; o texto da coluna da direita
     sai). De quebra, a data dessas linhas ("[Dec 15]   ... ineligible") agora vale para os jogos de baixo (jam, tri, sur,
     hai: cerca de 60 jogos com a data certa).
6. **Onde segui outra coisa que a sugestão do revisor:**
   - **USA1-010:** a lista é a dos artilheiros das páginas de temporada, não a da Golden Boot (que até 2004 é por pontos).
   - **CAN1-007:** HFX x Forge de agosto fica com a data do ogol (as duas páginas divergem).
   - **RC5-059:** a data incerta fica vazia (a sugestão dava as duas saídas).
7. **O que falta:** nada da lista. O revisor reconfere.
8. **Próxima competição:** a Nicarágua (`nca-1`) segue esperando o Guilherme.

## Recado de fim de coleta — nca-1 — 15/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Nicaraguense (`nca-1`), 94 edições, uma por título da lista de campeões da RSSSF
   (`nicachamp.html`, 94 títulos), de 1933 ao Clausura 2026. 4.678 jogos, 48 clubes, 13.676 gols (3.389 com autor), sem
   cartões. Fonte: RSSSF (a ESPN não cobre a liga; o ogol só para os escudos, em `data/cache/ogol-nca-1/`). Campeão e vice
   batem com a lista em todas as edições (Diriangén 34 títulos, Real Estelí 22, como a lista); 59 tabelas conferidas com
   os jogos, nenhuma divergente.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Nicaraguense (nca-1), 94 edições`).
3. **Teste de carga:** `nca-1: 94 edições, 4678 jogos, 48 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/nca-1/pacote/`;
   - **país novo: Nicarágua (`NCA`)**, em `paises.csv`; **baixar a bandeira** (não há bandeira da Nicarágua em
     `painel/bandeiras/`);
   - escudos: 16 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 46 edições sem jogos (1933 a 1984, 1986 e 1992 a 1994 só com o campeão; 1994/95 com campeão e vice) e 10 com parte dos
     jogos (a classificação é a da página ou só campeão e vice);
   - vitórias sem placar ("bt" na página): `resultado_especial` = `wo` sem gols, com a observação "vitória ... sem placar
     conhecido" (como no `sur-1`).
5. **Decisões** (15/12, opção A do escopo, escolhida pelo Guilherme): a lista inteira da RSSSF; os anos "not played" sem
   edição; Apertura e Clausura como títulos em 2003/04, 2004/05 e de 2017/18 em diante; de 2005/06 a 2016/17 um título por
   temporada (o Apertura e o Clausura são fases; a final entre os campeões decide). Clubes pela lista de fundações da RSSSF
   (`nicafound.html`): MINT = Walter Ferretti; Municipal Jalapa = ART Jalapa; Export Sébaco = Club Sport Sébaco; San
   Francisco FC = Masachapa FC (San Francisco Masachapa); Indígenas de Matagalpa = Matagalpa FC; separados Deportivo Jalapa e
   ART Jalapa, Deportivo Masachapa e San Francisco Masachapa, Real Estelí e Atlético Estelí, Chinandega FC e VCP
   Chinandega. Homônimos com a cidade ou o país: América de Managua, Juventus de Managua, Ferrocarril de Managua, Club
   Atlético de Managua, La Salle (Nicarágua), León (Nicarágua), UCA (Nicarágua).
6. **O que não deu para coletar:** tabelas e jogos de 1933 a 1984 (só o campeão) e de 1985 a 1996/97 (só finais e
   semifinais); a fase de liga de 1997/98 e de 2011/12; os artilheiros (as páginas têm listas por torneio, não lidas: ficou
   só a contagem automática em 4 edições); hora, estádio e cartões. Fonte que resolveria: La Prensa / El Nuevo Diario da
   época ou a FENIFUT.
7. **Onde a revisão deve olhar primeiro:** 1989 (a final da página é a de 1990 repetida; saiu, vale a lista), 1998/99
   (tabela da 25ª rodada, fora da conferência; classificação calculada), 1999/00 (rebaixamento do Chinandega revogado),
   2006/07 (sem final entre os campeões na página), as edições de 2005/06 a 2016/17 (temporada com dois torneios) e as
   identidades Club de Sébaco (2001/02) x Deportivo Sébaco (2014-2018), separados sem fonte. Varreduras do revisor
   (`varredura.py` e `datas_repetidas.py`, com a nca-1 carregada numa cópia do banco): 72 achados, e três viraram consertos
   (2005/06: o América x Real Estelí de 30/10, não jogado e mandado jogar de novo, saiu, e o de 16/11 ficou com a data certa;
   1997/98: os jogos adiados sem data não herdam mais a data da rodada). O resto é esperado: edições com só campeão e vice
   (clubes que jogaram fora da classificação), 1995/96 (o único jogo com data é da 1ª fase) e 2011/12 e 2013/14 (a lista
   não dá vice: vale a tabela acumulada ou a calculada, e não o finalista do Clausura).
8. **Próxima competição:** República Dominicana (`dom-1`), com o escopo antes.

## Recado de fim de coleta — dom-1 — 16/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Dominicano (`dom-1`), 48 edições, uma por título da lista de campeões da RSSSF
   (`domrepchamp.html`): o Campeonato Nacional de 1970 a 2000/01 e de 2005 e 2006, a Liga Mayor de 2001/02 a 2014 e a Liga
   Dominicana de Fútbol de 2015 a 2025/26. 1.623 jogos, 45 clubes, 4.405 gols (397 com autor), sem cartões. Fonte: RSSSF (a
   ESPN não cobre a liga; o ogol só para os escudos, em `data/cache/ogol-dom-1/`). Campeão batendo com a lista em todas as
   edições (Moca FC 13 títulos, como a nota da RSSSF; Atlético Pantoja 6; Cibao FC 5); tabelas conferidas com os jogos, só
   2007 diverge (um empate sem placar, explicado).
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Dominicano (dom-1), 48 edições`).
3. **Teste de carga:** `dom-1: 48 edições, 1623 jogos, 45 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/dom-1/pacote/`;
   - **país novo: República Dominicana (`DOM`)**, em `paises.csv`; **baixar a bandeira** (não há bandeira da República
     Dominicana em `painel/bandeiras/`);
   - escudos: 14 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 29 edições sem jogos (só o campeão; 1994 com o vice) e 2 com parte dos jogos (2005 e 2006);
   - vitórias sem placar ("bt" na página): `resultado_especial` = `wo` sem gols, como no `sur-1` e na `nca-1`.
   - junto vai um conserto na `nca-1`: a fonte da classificação das edições sem jogos dizia "lista de campeões da Wikipédia
     em inglês" (veio do `hon-1`); agora diz "lista de campeões da RSSSF (nicachamp.html)". Só a coluna `fonte` mudou.
5. **Decisões** (16/12, opção A do escopo, escolhida pelo Guilherme): o Nacional até 2000/01 e de 2005 e 2006 (o mais alto
   nos anos sem Liga Mayor; os de 2001/02 a 2003/04 eram o 2º nível e ficam de fora); 2019 com Apertura e Clausura como fases
   (decide a Gran Final). Identidades: Don Bosco (Moca) = Moca FC (a nota da RSSSF dá 13 títulos ao Moca até 2015: 9 do Moca
   FC e 4 do Don Bosco); Don Bosco (Jarabacoa) = SDB Jarabacoa = Jarabacoa FC (o ogol o chama de "Don Bosco" desde 2023);
   Romana FC = Delfines del Este ("Romana FC were renamed Delfines del Este"); CD/Deportivo/Atlético Pantoja e Barcelona
   FC/Barcelona Atlético (a RSSSF conta juntos); Escuela Jorge Bauger = Bauger FC. Separados sem fonte de continuidade: San
   Cristóbal FC e Atlético San Cristóbal, Domingo Savio e Atlético Vega Real, Puerto Plata e Atlántico FC, Baninter e
   Jarabacoa FC. Homônimos com o país: Sporting, Santos, San Cristóbal FC e Atlético San Cristóbal (nomes de clubes da
   Venezuela).
6. **O que não deu para coletar:** jogos e tabelas de 1970 a 2004/05 (só o campeão); a 1ª fase completa de 2005 e 2006;
   artilheiros; hora, estádio e cartões; autores só onde a página traz (397 gols). Fonte que resolveria: Listín Diario / Hoy
   da época ou a Fedofútbol.
7. **Onde a revisão deve olhar primeiro:** as identidades Moca FC = Don Bosco (Moca) e Jarabacoa FC = Don Bosco (Jarabacoa)
   (a Wikipédia e o ogol não deixam claro), 2005 e 2006 (Nacional por províncias, com a seleção sub-17 em 2006), 2007 (empate
   sem placar fora dos jogos). Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 40
   achados, todos esperados (29 edições só com o campeão; 2005, 2006 e 2023 com o 3º lugar no mesmo dia da final ou depois
   dela; clubes de 2005 e 2006 fora da classificação de campeão e vice); nenhum clube com dois jogos no mesmo dia.
8. **Próxima competição:** Guiana (`guy-1`), com o escopo antes.

## Recado de fim de coleta — guy-1 — 16/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Guianense (`guy-1`), 22 edições, uma por título do "National Championship" da lista de
   campeões da RSSSF (`guyanachamp.html`), de 1977/78 a 2025: Champions of Champions, Carib League, NBIC, National Football
   League / Super League / Premier League e Elite League. 1.036 jogos, 45 clubes, 3.548 gols (469 com autor), sem cartões.
   Fonte: RSSSF (a ESPN não cobre a liga; o ogol só para os escudos, em `data/cache/ogol-guy-1/`). Campeão batendo com a lista
   em todas as edições (Alpha United 5; Santos, Fruta Conquerors e GDF 3); tabelas conferidas com os jogos, nenhuma
   divergente (a acumulada de 2015/16, sem os playoffs, fica fora).
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Guianense (guy-1), 22 edições`).
3. **Teste de carga:** `guy-1: 22 edições, 1036 jogos, 45 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/guy-1/pacote/`;
   - **país novo: Guiana (`GUY`)**, em `paises.csv`; **baixar a bandeira** (não há bandeira da Guiana em
     `painel/bandeiras/`);
   - escudos: 18 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 4 edições sem jogos (1977/78, 1990, 1996, 1997: só o campeão) e 5 com parte dos jogos (1991/92, 1994/95, 1995/96, 2000/01,
     2012);
   - 2013/14: empate decidido nos pênaltis com ponto extra ao vencedor: `ajuste_pontos` na classificação (como em Honduras
     1974, HON1-005);
   - vitórias sem placar ("bt"/"lt"): `resultado_especial` = `wo` sem gols, como no `sur-1`.
5. **Decisões** (16/12, opção A do escopo, escolhida pelo Guilherme): os 22 títulos da lista; as ligas regionais ficam de
   fora; 1996 e 1997 só com o campeão (as páginas da Carib Brewery League desses anos são das seleções regionais); 1998 = o
   NBIC de 1998/99 (final em 24/01/1999); sem os classificatórios (2000/01, 2009/10, 2012, 2012/13) e sem os playoffs de
   acesso; 2015/16 com o Genesis e o Finale como fases e o Championship Playoff decidindo; 2016/17 só a fase de liga (o
   "League Leaders Tournament" e o "Big Four" não valiam o título). Identidades pelas tabelas: Conquerors = Fruta
   Conquerors, GDF = Guyana Defence Force, Police = Guyana Police Force, Bakewell Topp XX = Topp XX, Real Victoria Kings =
   Victoria Kings; dois Beacons (YSM Beacons de Bartica e Beacon FC de Georgetown, pelo que a página diz de cada ano).
   Homônimos com o país: Arsenal, Botafogo, Santos e Western Tigers (Guiana).
6. **O que não deu para coletar:** os jogos de 1977/78, 1990, 1996 e 1997; a 1ª fase completa de 1991/92, 1994/95 e 1995/96;
   parte dos jogos de 2000/01 e 2012; artilheiros; hora, estádio e cartões. Fonte que resolveria: Stabroek News / Kaieteur
   News da época ou a GFF.
7. **Onde a revisão deve olhar primeiro:** os dois Beacons (1992 a 2000/01), 1996 e 1997 (campeões da lista sem a página do
   torneio), 1998 (o título é o NBIC de 1998/99), 2013/14 (pontos dos pênaltis). Varreduras do revisor (`varredura.py` e
   `datas_repetidas.py`, numa cópia do banco): 13 achados, e um virou conserto (datas "[Oct ?]" e "[Jul ?]" herdavam a data
   de cima: 2 clubes com dois jogos no mesmo dia); o resto é esperado (edições só com o campeão ou com parte dos jogos;
   2009/10 com o 3º lugar no dia da final).
8. **Próxima competição:** São Cristóvão e Névis (`skn-1`), com o escopo antes.

## Recado de fim de coleta — skn-1 — 16/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato São-Cristovense (`skn-1`), 50 edições, uma por título da lista de São Cristóvão da RSSSF
   (`stkittschamp.html`), de 1951/52 a 2025/26. 2.295 jogos, 34 clubes, 7.208 gols (906 com autor), sem cartões. Fonte:
   RSSSF (a ESPN e o ogol não cobrem a liga). Campeão batendo com a lista em todas as edições (Newtown United 16, Village
   Superstars 9, St. Paul's United 8, como a contagem da RSSSF); tabelas conferidas com os jogos, nenhuma divergente (2006/07
   com a tabela da fase final consertada).
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato São-Cristovense (skn-1), 50 edições`).
3. **Teste de carga:** `skn-1: 50 edições, 2295 jogos, 34 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/skn-1/pacote/`;
   - **país novo: São Cristóvão e Névis (`SKN`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos: o ogol não tem a liga (nenhum clube com nome do ogol);
   - 24 edições sem jogos (só o campeão) e 10 com parte dos jogos (a classificação é a tabela publicada); 2 pontos por vitória
     até 2000/01;
   - vitórias sem placar ("bt"): `resultado_especial` = `wo` sem gols, como no `sur-1`.
   - **achado para o banco e para a revisão:** o leitor de tabelas copiado do `hon-1` toma o subtítulo da tabela ("Final
     Table:", "Table:", "Aggregate Table:") como nome de grupo, e quando a fase tem duas tabelas os jogos herdam esse "grupo"
     (`partidas.csv`, coluna `grupo`). Consertado na `skn-1`; nos pacotes já no GitHub são cerca de 6.000 jogos: crc-1 492,
     hon-1 465, gua-1 90, slv-1 444, pan-1 245, jam-1 1.530, cuw-1 845, tri-1 711, nca-1 450, dom-1 441, guy-1 390. O conserto
     nesses pacotes espera o ok do Guilherme.
5. **Decisões** (16/12, opção A do escopo, escolhida pelo Guilherme): os 50 títulos; a liga regional de Névis fica de fora;
   2008/09 só a Super League 2009 (a Premier League foi anulada); sem os playoffs de acesso (2023: no meio da página);
   2019/20 com o Super Six e a final em novembro e dezembro de 2020 (a página dá as datas sem o ano). Identidades pelas
   tabelas: Superstars = Village Superstars (nota da lista), Cayon FC = Cayon Rockets (nunca os dois no mesmo ano),
   Strikers / Trinity Strikers / St. Thomas Trinity United = St. Thomas Trinity Strikers, Conaree United = Conaree; separados
   sem fonte Old Road United e United Old Road Jets, Saddlers FC / SPD United / Saddlers United. Homônimos com o país: Rovers
   FC, Manchester United, Blackpool, Santos, Benfica e Chelsea (São Cristóvão e Névis).
6. **O que não deu para coletar:** os jogos de 1951/52 a 1998 (só o campeão; 1976 a tabela); a fase de liga completa de
   1999 a 2007/08 e de 2011/12; artilheiros; hora, estádio e cartões. Fonte que resolveria: SKNFA, The Democrat / SKN
   Observer da época.
7. **Onde a revisão deve olhar primeiro:** Cayon FC = Cayon Rockets e os Strikers, 2008/09 (a Super League no lugar da
   Premier anulada), 2005/06 (a 15ª rodada repete a 14ª), 2019/20 (datas de 2020). Varreduras do revisor (`varredura.py` e
   `datas_repetidas.py`, numa cópia do banco): 43 achados; três viraram consertos (datas de 2001/02, 2005/06 e 2019/20);
   ficam um da página (2006/07: o Cayon em dois jogos em 28/03/2007, um abandonado) e os esperados (24 edições só com o
   campeão; 1996, 1997, 1999 e 2001/02 com parte dos jogos).
8. **Próxima competição:** Porto Rico (`pur-1`), com o escopo antes.

## Conserto do grupo falso nos jogos — 16/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão. Com o ok do Guilherme (16/12), o achado do recado da `skn-1`
foi consertado em todas as ligas que usam o leitor copiado do `hon-1`: o subtítulo da tabela ("Final Table:", "Table:",
"Aggregate Table:", "Halfway Table:") e as linhas de nota antes da tabela ("[date?]", "for the Mid-Season Final.", "[End of
Oct]") não viram mais nome de grupo.

- **O que mudou:** só a coluna `grupo` de `partidas.csv` e de `tabelas_publicadas.csv`, em `crc-1` (492 jogos), `hon-1`
  (465), `gua-1` (90), `slv-1` (444), `pan-1` (325), `jam-1` (1.530), `cuw-1` (858), `tri-1` (711), `nca-1` (450), `dom-1`
  (441) e `guy-1` (390); a `skn-1` já saiu consertada. Classificação, conferência, edições, fases e relatórios iguais
  (comparado arquivo a arquivo antes e depois).
- **Pedido ao banco:** recarregar esses 11 pacotes (no banco, por exemplo, o `hon-1` tem 465 jogos com grupo "Final Table"
  ou "Table").
- **Ficaram** só os grupos de verdade: A/B/C (Guatemala, El Salvador), Zona Oriente/Centro/Occidente (El Salvador), Circuito
  Norte/Sur e Zona Norte/Sur (República Dominicana).

## Recado de fim de coleta — pur-1 — 16/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Porto-Riquenho (`pur-1`), 88 edições, uma por título da linha oficial da lista de campeões
   da RSSSF (`p-ricochamp.html`), de 1911 ao Apertura 2026: Torneo Nacional Superior, Campeonato Nacional, Puerto Rico Soccer
   League, Liga Nacional e Liga Puerto Rico. 1.197 jogos, 80 clubes, 5.297 gols (223 com autor), sem cartões. Fonte: RSSSF (a
   ESPN não cobre a liga; o ogol só para os escudos, em `data/cache/ogol-pur-1/`). Campeão batendo com a lista em todas as
   edições; tabelas conferidas com os jogos, só 2014 diverge (gols de um W.O. que a tabela não conta, explicado).
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Porto-Riquenho (pur-1), 88 edições`).
3. **Teste de carga:** `pur-1: 88 edições, 1197 jogos, 80 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/pur-1/pacote/`;
   - **país novo: Porto Rico (`PUR`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos: 17 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 64 edições sem jogos (até 1997/98 só o campeão; 1999/00, 2000/01 e 2012 só a tabela; PRSL 2010) e 3 com parte dos
     jogos (1998/99, 2011, 2016); 2 pontos por vitória até 1999/00.
5. **Decisões** (16/12, opção A do escopo, escolhida pelo Guilherme): a linha oficial; fora a Liga Mayor de Fútbol
   dissidente (1997-2005) e a Copa Excelencia 2017; os resultados de 1911-1949 da RSSSF ("status of matches uncertain") não
   entram; a LMFN de 2006 e 2007 é o Campeonato Nacional da lista; 2016 com o Apertura e o Clausura como fases e a final.
   Identidades pelas tabelas: Atléticos Fraigcomar = Fraigcomar (separado dos Atléticos de Río Piedras), "Carolina" em
   1998/99 = Nacional de Carolina, dois Leones (Ponce e Maunabo), Diablos Rojos (los Suizos) = Suizos FC; Roosevelt, Guayama
   e Don Bosco dos títulos antigos = os de mesmo nome depois. Homônimos com o país: River Plate Ponce, Sevilla FC, Don
   Bosco, España FC e Deportivo Español (Porto Rico).
6. **O que não deu para coletar:** jogos e tabelas de 1911 a 1997/98; os jogos de 1999/00, 2000/01, 2012 e a maior parte de
   1998/99, 2011 e 2016; artilheiros; hora, estádio e cartões. Fonte que resolveria: El Nuevo Día / El Vocero da época ou a
   FPF.
7. **Onde a revisão deve olhar primeiro:** Roosevelt, Guayama e Don Bosco antigos = modernos (sem fonte de continuidade
   além do nome), 2001/02 (placar invertido consertado pela tabela), 2013 e 2014 (W.O. pela tabela). Varreduras do revisor
   (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 74 achados; um virou conserto (2005: rodadas sem data
   herdavam a de 27/11); o resto esperado (65 edições só com o campeão ou a tabela; 1998/99 com parte dos jogos; 2007 com o
   3º lugar no dia da final).
8. **Próxima competição:** Cuba (`cub-1`), com o escopo antes.

## Recado de fim de coleta — cub-1 — 16/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Cubano (`cub-1`), 107 edições, uma por título da lista de campeões da RSSSF
   (`cubachamp.html`), de 1912 a 2025: os clubes até 1977 e as seleções das províncias de 1978/79 em diante. 3.724 jogos, 48
   clubes, 8.663 gols (3.459 com autor), sem cartões. Fonte: RSSSF (a ESPN não cobre a liga; o ogol só para os escudos, em
   `data/cache/ogol-cub-1/`). Campeão batendo com a lista em todas as edições (Villa Clara 14, Real Iberia e Centro Gallego
   8, La Habana, Juventud Asturiana e Pinar del Río 7, como a contagem da RSSSF); tabelas conferidas com os jogos (as de
   1999/00 a 2004/05 que não fecham, porque faltam jogos nas páginas, ficam fora da conferência, explicado).
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Cubano (cub-1), 107 edições`).
3. **Teste de carga:** `cub-1: 107 edições, 3724 jogos, 48 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/cub-1/pacote/`;
   - **país novo: Cuba (`CUB`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos: 16 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 69 edições sem jogos (até 1977 quase só o campeão; de 1978/79 a 1995 o campeão e o vice) e 9 com parte dos jogos; 2
     pontos por vitória até 1998; 1999/00 a 2002/03 com os empates decididos nos pênaltis e ponto extra (ajuste de pontos,
     como em Honduras 1974);
   - de 1978 em diante os "clubes" são as seleções das províncias (como a RSSSF conta).
5. **Decisões** (16/12, opção A do escopo, escolhida pelo Guilherme): os 107 títulos; fora o Campeonato Cubano Profesional
   (1948-1956, a 2ª coluna da lista); 1956 = o Torneo Nacional de dezembro de 1955; 2022, 2023 e 2025 com Apertura e
   Clausura como fases. Identidades: Ciudad de La Habana (até 2010) = La Habana (2011 em diante), a capital, e a antiga
   província de La Habana (até 2010) = Provincia de La Habana (como a RSSSF conta); Real Iberia inclui o Iberia FBC; La
   Habana FC (1916) = "La Habana" dos anos 1960 (a RSSSF conta juntos); Industriales (anos 1960-70 e 2004/05-2009/10) é um só.
   Homônimos com o país: Olimpia SC, Deportivo Español, Cerro, Racing e Azucareros (Cuba).
6. **O que não deu para coletar:** os jogos de 1912 a 1965 (menos os desempates e finais de 1917, 1927, 1930, 1932 e
   1956) e de 1978/79 a 1995 (menos 1980, 1992 e 1996); parte da 1ª fase de 1999/00 a 2004/05; artilheiros; hora, estádio e
   cartões. Fonte que resolveria: Granma / Juventud Rebelde da época ou a AFC.
7. **Onde a revisão deve olhar primeiro:** La Habana × Provincia de La Habana (a divisão de 2011), 1999/00 a 2004/05
   (tabelas fora da conferência), 1966 e 1967 (datas no começo do jogo), 1956. Varreduras do revisor (`varredura.py` e
   `datas_repetidas.py`, numa cópia do banco): 93 achados; 8 viraram consertos (vices de 1927, 1930, 1932 e 1956 pela
   página; o desempate do 8º lugar de 1980; a liga provincial de 2008/09 fora; o "Play-In" de 2025); o resto é esperado
   (edições só com o campeão; 3º lugar no dia da final).
8. **Próxima competição:** Santa Lúcia (`lca-1`), com o escopo antes.

## Recado de fim de coleta — lca-1 — 16/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Santa-Lucense (`lca-1`), 26 edições: os 25 títulos da lista de campeões da RSSSF
   (`stluciachamp.html`), de 1997 a 2023 (2014 não houve), e o campeonato de 2020, abandonado sem campeão. 538 jogos, 52
   clubes, 1.706 gols (155 com autor), sem cartões. Fonte: RSSSF (a ESPN não cobre a liga; o ogol só para os escudos, em
   `data/cache/ogol-lca-1/`). Campeão batendo com a lista em todas as edições; as tabelas de 2018, 2019, 2021, 2022 e 2023
   (as edições com todos os jogos) fecham com os jogos.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Santa-Lucense (lca-1), 26 edições`).
3. **Teste de carga:** `lca-1: 26 edições, 538 jogos, 52 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/lca-1/pacote/`;
   - **país novo: Santa Lúcia (`LCA`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos: 19 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 5 edições sem jogos (1998, 2004/05, 2007/08, 2008, 2009: só o campeão) e 16 com parte dos jogos; 2020 sem campeão
     (a classificação é a tabela da parada); em 2000, 2003/04 e 2005/06 o empate com gols vale 2 pontos e o 0-0 vale 1
     (ajuste de pontos).
5. **Decisões** (16/12, opção A do escopo, escolhida pelo Guilherme): os 25 títulos e 2020; de cada página só o
   campeonato nacional de clubes (2015 = a President's Cup, o título da lista; 2005/06 = a "Fruta and Wibdeco Football
   Competition", sem o torneio de classificação de abril; 2003/04 sem a "Final Round" de março, de clubes que a página não
   sabe se são da 1ª divisão). Fora os campeões de 1980 a 1988 (a lista não sabe se eram nacionais ou distritais) e a
   Semi-Professional League de 2024 em diante (seleções dos distritos). Tabelas do meio do campeonato (2003/04, 2010, 2011)
   fora da classificação; nas edições com o mata-mata na página (1997, 2000, 2001, 2005/06, 2006/07, 2010) a
   classificação vai pela fase alcançada. Identidades: VSADC = VSDAC; GSYO = GYSO = Ghetto Stars; Northern United =
   Northern United All Stars = Super J Northern United; Elite Challengers (2005/06) = Challengers. Homônimos com o país:
   Northern United, Police e Juventus (Santa Lúcia).
6. **O que não deu para coletar:** os jogos de 1998, 2004/05, 2007/08, 2008 e 2009; a maior parte da fase de liga de
   1997 a 2017 (as páginas têm parte dos jogos, e os jogos sem placar, " - ", ficam de fora); a final de 2015 e as
   quartas de final de 2005/06; tabelas finais de 2002, 2003/04, 2010, 2012 (e completas de 2011 e 2016); artilheiros;
   hora, estádio e cartões. Fonte que resolveria: a SLFA ou a imprensa local (The Voice, St. Lucia Star).
7. **Onde a revisão deve olhar primeiro:** o Platinum FC (a RSSSF o põe em Vieux Fort North; o ogol chama o campeão de
   2018, 2019 e 2021 de "FC Platinum Babonneau"), separado do FC Platinum de 2005/06 (zona Norte, da liga de Babonneau):
   se o ogol estiver certo, são o mesmo clube. Também Elite Challengers = Challengers, e NYAH (Castries) separado de
   Nyabinghi (Marchand). Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 29 achados;
   8 viraram consertos (o mata-mata de 1997, 2001, 2006/07 e 2010 e os semifinalistas de 2000 e 2005/06 na
   classificação; as quartas de 2001; a ordem das fases de 2015); os 21 que ficam são esperados (edições só com o
   campeão ou sem tabela final; 3º lugar no dia da final).
8. **Próxima competição:** Antígua e Barbuda (`atg-1`), com o escopo antes.

## Recado de fim de coleta — atg-1 — 16/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Antiguano (`atg-1`), 53 edições: os 52 títulos da lista de campeões da RSSSF
   (`antigchamp.html`), de 1961 a 2025/26, e o campeonato de 2019/20, abandonado sem campeão. 2.328 jogos, 48 clubes,
   7.663 gols (1.360 com autor), sem cartões. Fonte: RSSSF (a ESPN não cobre a liga; o ogol só para os escudos, em
   `data/cache/ogol-atg-1/`). Campeão batendo com a lista em todas as edições; as tabelas de 2002/03 a 2025/26 fecham com os
   jogos, menos as explicadas.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Antiguano (atg-1), 53 edições`).
3. **Teste de carga:** `atg-1: 53 edições, 2328 jogos, 48 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/atg-1/pacote/`;
   - **país novo: Antígua e Barbuda (`ATG`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos: 30 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 27 edições sem jogos (1961 a 1996/97 só o campeão, menos 1974/75 com a tabela; 2011/12 só a tabela) e 4 com parte
     dos jogos (1997/98, 1998/99, 2000/01, 2001/02); 2 pontos por vitória em 1974/75; 2019/20 sem campeão (a classificação
     é a tabela da parada); 2022/23 a 2024/25 com fase regular e fase final (grupos que somam a campanha da fase regular).
5. **Decisões** (16/12, opção A do escopo, escolhida pelo Guilherme): os 52 títulos e 2019/20; de cada página só a Premier
   Division (2000/01 sem o "Qualifying Playoff" de acesso; as repescagens de acesso e queda ficam de fora). Fora 1968 ("not
   awarded", sem dados) e 2026/27 (em andamento). Identidades como a RSSSF: Parham FC = J and J Construction; Pan Am Jets =
   Arsenal; Liberta FC dos títulos de 1984/85 e 1986/87 separado do Liberta Black Hawks (fundado em 1991); Empire = Realto.
   Pelas páginas: Goldsmitty = Smitty; Jennings Grenades = Grenades (separado do Jennings United); Potters = Potters Tigers.
   1974/75: os nomes com patrocinador (Instrade Empire, National Supastars, Seejay Hoppers, Club Caribbee Five Islands)
   ligados aos clubes. Homônimos com o país: Aston Villa, Police e West Ham (Antígua).
6. **O que não deu para coletar:** os jogos de 1961 a 1996/97 (e os títulos dos anos "not known"); parte dos jogos de
   1997/98, 1998/99, 2000/01 e 2001/02; os jogos de 2011/12; os empates sem placar ("drw") de 1999/00 e 2002/03; hora,
   estádio e cartões. Fonte que resolveria: a ABFA ou o Antigua Sun / Antigua Observer da época.
7. **Onde a revisão deve olhar primeiro:** o Celtics de 2012/13 (o ogol o chama de "Goldsmitty Celtic", o mesmo do
   Goldsmitty/Smitty de 2009/10 e 2010/11; a RSSSF não liga os dois, e ficaram separados); o Aston Villa de 2018/19 em
   diante (o ogol diz "Aston Villa Lions"; ficou separado do Villa Lions, que jogou até 2010/11); o 1974/75 (Rolce Jets e
   La Valbonne Antejets podem ser o Pan Am Jets; Benjies Freeman's Village pode ser o Freemansville). As divergências
   explicadas de 1999/00, 2002/03, 2004/05 e 2005/06. Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa
   cópia do banco): 37 achados; 4 viraram consertos (os jogos sem data de 1998/99); os 33 que ficam são esperados (edições
   só com o campeão ou a tabela; tabelas de 1997/98 e 1998/99 sem todos os clubes; as quatro finais de 1999/00, duas
   abandonadas; o intervalo de datas "Jan 4-7" de 2001/02).
8. **Próxima competição:** São Vicente e Granadinas (`vin-1`), com o escopo antes.

## Recado de fim de coleta — vin-1 — 16/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Vicentino (`vin-1`), 19 edições: os 17 títulos do campeonato nacional de clubes da lista
   da RSSSF (`stvinchamp.html`, "National Club Championship"), de 1961 a 2026, e os campeonatos de 2007/08 e 2020/21,
   abandonados sem campeão. 768 jogos, 34 clubes, 2.711 gols (228 com autor), sem cartões. Fonte: RSSSF (a ESPN não cobre a
   liga; o ogol só para os escudos, em `data/cache/ogol-vin-1/`). Campeão batendo com a lista em todas as edições; as tabelas
   de 2017, 2019/20, 2022/23, 2024/25 e 2026 (as edições com todos os jogos) fecham com os jogos.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Vicentino (vin-1), 19 edições`).
3. **Teste de carga:** `vin-1: 19 edições, 768 jogos, 34 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/vin-1/pacote/`;
   - **país novo: São Vicente e Granadinas (`VIN`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos: 19 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 3 edições sem jogos (1961, 2012, 2014/15: só o campeão) e 9 com parte dos jogos; 2007/08 e 2020/21 sem campeão (a
     classificação é a tabela da página); 2005/06 com jogos sem mando e sem data (a grade de resultados do 1º turno).
5. **Decisões** (16/12, opção A do escopo, escolhida pelo Guilherme): os 17 títulos e os dois abandonados; de cada página só
   o campeonato nacional (1998/99 o "Hairoun Club Championship"; 2003/04 a "System 3 National League", só com os jogos do
   System 3; a "Guinness Club Championship" de 2004, campeão Samba, fica de fora); os campeonatos regionais da lista, a 1ª e
   a 2ª divisões e as copas fora. Tabelas: a de 2010/11 (só os resultados conhecidos) fora da classificação; 2016 com a
   "Final Table" (4 primeiros) e a tabela de abril para o resto; 2013/14 pela fase alcançada (zonas e Super 8). Identidades:
   nomes sem o patrocinador (Nemwil Hope International = Hope International, Universal Mufflers Samba = Samba, Digicel
   Jebelle = Jebelle, JG Stingers = Stingers...); BESCO Pastures = Pastures United (o ogol também); North Leeward Predators =
   Predators of Fitz Hughes = North Leeward; Parkside Rollers = Parkside Rovers; Pepsi (Sion Hill) = Sion Hill; a seleção
   sub-20 do país jogou ("SVG Under-20"). Homônimo com o país: Hotspurs (São Vicente).
6. **O que não deu para coletar:** os jogos de 1961, 2012 e 2014/15; a maior parte dos jogos de 1998/99 a 2016 (e 5 de
   2018/19); a final do Super 8 de 2013/14; hora, estádio e cartões. Fonte que resolveria: a SVGFF ou o Searchlight / The
   Vincentian da época.
7. **Onde a revisão deve olhar primeiro:** North Leeward Predators (o ogol tem "North Leeward FC" em 2014 e 2022 e
   "Predators FC" em 2019; ficaram juntos); Parkside Rovers (2013/14) = Parkside Rollers; Pepsi = Sion Hill (1998/99); a
   seleção sub-20 no campeonato (2003/04, 2005/06, 2010/11). Varreduras do revisor (`varredura.py` e `datas_repetidas.py`,
   numa cópia do banco): 11 achados, todos esperados (edições só com o campeão; tabelas de 2013/14 sem os jogos; edições
   com parte dos jogos; o System 3 com dois jogos em 05/02/2004, como a página dá). Os consertos foram feitos antes da
   varredura (a grade de 2005/06, "System 3" lido como número na tabela, o "Digicel Jebelle  FC" de 2009/10).
8. **Próxima competição:** Granada (`grn-1`), com o escopo antes.

## Recado de fim de coleta — grn-1 — 16/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Granadino (`grn-1`), 35 edições: os 30 títulos da lista de campeões da RSSSF
   (`grenadachamp.html`), de 1962 a 2025, e as 5 edições sem campeão que têm página (2004, 2009 e 2010 abandonadas, 2016
   sem final, 2019/20 abandonada depois de um jogo). 1.635 jogos, 35 clubes, 5.196 gols (as páginas não dão os autores),
   sem cartões. Fonte: RSSSF (a ESPN não cobre a liga; o ogol só para os escudos, em `data/cache/ogol-grn-1/`). Campeão
   batendo com a lista em todas as edições; as tabelas de 2007 em diante fecham com os jogos, menos as explicadas.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Granadino (grn-1), 35 edições`).
3. **Teste de carga:** `grn-1: 35 edições, 1635 jogos, 35 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/grn-1/pacote/`;
   - **país novo: Granada (`GRN`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos: 25 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 10 edições sem jogos (1962 a 1997 só o campeão, menos 1986 com a tabela; 2001 só a tabela) e 8 com parte dos jogos;
     2 pontos por vitória em 1986; 5 edições sem campeão (a classificação é a tabela da página, quando há).
5. **Decisões** (16/12, opção A do escopo, escolhida pelo Guilherme): os 30 títulos e as 5 sem campeão; de cada página só a
   1ª divisão (2005 sem o torneio de pré-temporada); fora as copas, as divisões de baixo, as ligas regionais, a GFA Club
   Championship de 2020 e 2026 (em andamento). Tabelas: 2002 (depois da 1ª rodada) fora da classificação; 2021/22 com a "Final
   Table" de depois da punição ao Chantimelle (a "Original Final Table" fora da conferência). Datas: as rodadas 1 a 12 de
   2021/22 (sem o ano na página) em 2021; os blocos de várias rodadas de 1999 sem data. Identidades: nomes sem o patrocinador
   (Anchor Queens Park Rangers, Capital Bank Hurricane, ASOMS Paradise, Demerara Mutual Life GBSS, Cable Vision SAFL,
   VanSigns St. John's Sports...); SAFL = St. Andrew's Football League (o campeão de 1999 da lista é o clube); GBSS = Grenada
   Boys Secondary School; Carenage FC = Carenage United. Homônimos com o país: Boca Juniors, Police e Shamrock (Granada).
6. **O que não deu para coletar:** os jogos de 1962 a 1997 (menos a final de 1998) e os títulos dos anos "not known";
   parte dos jogos de 1999 a 2006 e de 2009; os jogos de 2001; os autores dos gols; hora, estádio e cartões. Fonte que
   resolveria: a GFA ou a The Grenadian Voice / Grenada Informer da época.
7. **Onde a revisão deve olhar primeiro:** 1996 (a lista: "Queens Park Rangers [or Barba Super Stars ?]"; ficou o QPR);
   2016 (sem campeão: Paradise ganhou a fase regular e diz ser campeão; Hard Rock foi o último no playoff); 2018/19 (derrota
   0-0 para os dois no Eagles x Happy Hill); 1986 (os nomes da fonte: Honved, Uprising Roots, Ball Wizzards). Varreduras do
   revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 41 achados; 28 viraram consertos (as datas de 1999
   e de 2021/22); os 13 que ficam são esperados (edições só com o campeão ou a tabela; 2002 com uma rodada; 2009 sem
   tabela).
8. **Próxima competição:** Bermudas (`ber-1`), com o escopo antes.

## Recado de fim de coleta — ber-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Bermudense (`ber-1`), 63 edições: os 62 títulos da liga unificada da lista de campeões
   da RSSSF (`bermchamp.html`: Bermuda Football Union de 1963/64, depois Premier Division, até 2025/26, com o vice de cada
   um) e 2020/21, abandonado sem campeão. 2.323 jogos, 34 clubes, 8.229 gols (1.008 com autor), sem cartões. Fonte: RSSSF (a
   ESPN não cobre a liga; o ogol só para os escudos, em `data/cache/ogol-ber-1/`). Campeão e vice batendo com a lista; as
   tabelas de 2002/03 em diante fecham com os jogos, menos as explicadas.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Bermudense (ber-1), 63 edições`).
3. **Teste de carga:** `ber-1: 63 edições, 2323 jogos, 34 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/ber-1/pacote/`;
   - **país novo: Bermudas (`BER`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos: 20 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 22 edições sem jogos (1977/78 a 1994/95 e outras dos anos 1960 e 1970: só o campeão e o vice) e 14 com parte dos
     jogos; 2 pontos por vitória nas tabelas dos anos 1960 e 1970; 2020/21 sem campeão.
5. **Decisões** (opção A do escopo, escolhida pelo Guilherme): só a liga unificada; de cada página só a 1ª divisão (fora
   copas, divisões de baixo, a liga profissional ISL League e a Dudley Eve Cup de 1996/97); as ligas separadas de antes de
   1963 (B.F.A., B.F.C., B.F.L.) ficam para depois, como competições próprias (as páginas já estão baixadas em
   `data/coleta/ber-1/rsssf/`). Tabelas: 1997/98 (depois da 9ª rodada) fora da classificação; 1974/75 pela ordem das "Final
   Standings" (jogos e pontos). Identidades pela lista: PHC Zebras = Pembroke Hamilton Club; Dandy Town Hornets = Dandy Town
   SC; North Village Community Club = Red Devils = Rams; Somerset Trojans = Somerset Cricket Club; Boulevard Blazers =
   Boulevard Community Club; Devonshire Colts e Devonshire Cougars separados. Homônimo com o país: Vasco da Gama
   (Bermudas).
6. **O que não deu para coletar:** os jogos de 1977/78 a 1994/95 e parte dos de 1963/64 a 1976/77 e 1997/98 a 1999/00;
   hora, estádio e cartões. Fonte que resolveria: a Royal Gazette e o Bermuda Sun da época.
7. **Onde a revisão deve olhar primeiro:** os nomes curtos das rodadas ("Colts" = Devonshire Colts; "Rangers" =
   Southampton Rangers; "Devonshire" em 1995/96 = Devonshire Colts); 2000/01 (o "Relegated" do Devonshire Colts da 2ª
   divisão desfeito no da 1ª); as divergências explicadas de 1995/96, 2000/01, 2001/02 e 2007/08. Varreduras do revisor
   (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 35 achados; 3 viraram consertos (a data do desempate de
   2000/01); os 32 que ficam são esperados (edições só com a tabela ou só com o campeão e o vice).
8. **Próxima competição:** Barbados (`brb-1`), com o escopo antes. As ligas antigas de Bermudas ficam na lista do que falta
   (fase 4).

## Recado de fim de coleta — brb-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Barbadiano (`brb-1`), 67 edições: os 66 títulos da lista de campeões da RSSSF
   (`barbchamp.html`), de 1937/38 a 2026, e 2020, abandonado sem campeão. 2.250 jogos, 51 clubes, 7.662 gols (1.752 com
   autor), sem cartões. Fonte: RSSSF (a ESPN não cobre a liga; o ogol só para os escudos, em `data/cache/ogol-brb-1/`).
   Campeão batendo com a lista em todas as edições; as tabelas de 2003 em diante fecham com os jogos, menos 2019 (explicado).
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Barbadiano (brb-1), 67 edições`).
3. **Teste de carga:** `brb-1: 67 edições, 2250 jogos, 51 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/brb-1/pacote/`;
   - **país novo: Barbados (`BRB`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos: 29 clubes com o nome do ogol no `clubes.csv` (`baixar_escudos.py --ogol`);
   - 33 edições sem jogos (até 1997 só o campeão, menos 1950, 1951, 1952, 1961, 1964, 1966 e 1967) e 13 com parte dos
     jogos; 2 pontos por vitória nas tabelas antigas; 2020 sem campeão; 2003, 2018 e 2019 com zonas e mata-mata.
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme): os 66 títulos e 2020; de cada página só a 1ª divisão
   (fora copas, divisões de baixo, o Super 8 e as repescagens); fora a liga da Challenge Cup de antes de 1937 (na lista das
   copas). Identidades: Weymouth Wales = New South Wales = Pan-Am Wales (como a RSSSF conta); nomes sem o patrocinador
   (Bayer Pride = Pride of Gall Hill, Budg-Buy = Brittons Hill, CBC Benfica, Spice Paradise...); BDF = Barbados Defence
   Force; Ivy Rovers separado do Benfica (os dois de Ivy); a seleção sub-21 do país jogou em 2001 e 2002 ("Barbados
   U-21"). Homônimos com o país: Benfica, Paradise, Empire, Everton, Rangers, Cosmos e Carlton (Barbados).
6. **O que não deu para coletar:** os jogos de 1937/38 a 1997 (menos parte de 1950 a 1952) e parte de 1998 a 2002 e 2004;
   hora, estádio e cartões. Fonte que resolveria: a BFA ou o Barbados Advocate / Nation da época.
7. **Onde a revisão deve olhar primeiro:** 2004 (os "Inferred Results", sem data nem mando certo, e os dois jogos com
   "Ellerton (or Eden Stars?)"); 2019 (Weymouth Wales x Empire a mais na página); "College" (1966) = Harrison College;
   Rovers (1937/38, Kensington) separado do Pickwick Rovers. Varreduras do revisor (`varredura.py` e `datas_repetidas.py`,
   numa cópia do banco): 52 achados; 9 viraram consertos (as datas de 2000 e 2004); os 43 que ficam são esperados (edições
   só com o campeão; 2001 sem tabela; 3º lugar no dia da final em 2003 e 2018).
8. **Próxima competição:** Montserrat (`msr-1`), com o escopo antes.

## Recado de fim de coleta — msr-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Montserratense (`msr-1`), 9 edições: os 8 títulos conhecidos da lista de campeões da
   RSSSF (`montserratchamp.html`), de 1974 a 2016, e 1996/97 (a Carib Football League, abandonada depois da erupção do
   vulcão Soufrière Hills, sem campeão). 3 jogos, 7 clubes, 2 artilheiros (Ottley Laborde, Police: 21 em 2001 e 8 em 2002/03).
   Fonte: RSSSF (a ESPN e o ogol não têm a liga). Campeão batendo com a lista em todas as edições.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Montserratense (msr-1), 9 edições`).
3. **Teste de carga:** `msr-1: 9 edições, 3 jogos, 7 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/msr-1/pacote/`;
   - **país novo: Montserrat (`MSR`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - sem escudos pelo ogol (a liga não está lá);
   - liga de dado mínimo: 2000 e 2001 com a tabela final, 2002/03 com o campeão e o vice, o resto só o campeão; 1996/97 sem
     campeão (só 2 jogos). Talvez não valha mostrar no site antes de ter mais dado (decisão do Guilherme).
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme): os 8 títulos e 1996/97; fora 2018 ("not contested")
   e o torneio de 1º de setembro de 1996 (da mesma página, outro). Identidades como a RSSSF: o Police de 1974 separado do
   Royal Montserrat Police Force; Ideal SC = Ideal Boys SC = Ideal Printers; MVO Tremors; SDA Trendsetters. Homônimo com o
   país: Police (Montserrat).
6. **O que não deu para coletar:** os jogos de quase todas as edições; os anos "not known" (1976 a 1995, 2017, 2019); hora,
   estádio e cartões. Fonte que resolveria: a MFA ou o Montserrat Reporter da época.
7. **Onde a revisão deve olhar primeiro:** Police (1974) x Royal Montserrat Police Force (a RSSSF separa; podem ser o mesmo
   clube). Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 8 achados, todos esperados
   (edições só com o campeão ou só com a tabela; 1996/97 sem classificação).
8. **Próxima competição:** Belize (`blz-1`), com o escopo antes.

## Recado de fim de coleta — blz-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Belizenho (`blz-1`), 55 edições: a liga nacional de Belize de 1991 (a 1ª temporada
   semiprofissional) ao Apertura 2026, os 53 títulos da lista de campeões da RSSSF (`belizechamp.html`, com o vice), e 2011
   e 2020 Clausura, abandonados sem campeão. 2.908 jogos, 63 clubes, 2.098 gols com autor. Fonte: RSSSF (a ESPN não cobre a
   liga). Campeão batendo com a lista em todas as edições.
2. **Commit:** o deste recado (`Coleta CONCACAF: Campeonato Belizenho (blz-1), 55 edições`).
3. **Teste de carga:** `blz-1: 55 edições, 2908 jogos, 63 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/blz-1/pacote/`;
   - **país novo: Belize (`BLZ`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `blz-1` (calendários em `data/cache/ogol-blz-1/`, só o
     Opening: o Closing é outra competição no ogol; 16 clubes com nome no ogol);
   - dois torneios por temporada de 2009 em diante ("AAAA Apertura" e "AAAA Clausura", como Honduras e Nicarágua): o painel
     conta a participação uma vez por ano (EC-019).
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme): de 2002/03 a 2004 a BPFL (a liga dissidente, com os
   clubes da liga nacional; fora o torneio "A" da federação); 2021 Apertura e 2022 Clausura o FFB Top League, que substituiu
   a Premier League; o "2006" da BPFL (agosto a dezembro) é "2006/07", como a página, para não repetir o "2006" da National
   League; fora a liga de Belize City (1919/20 a 1978/79), a Inter-District (1952 a 1979/80) e o Clausura 2026/27 (em
   andamento). Identidades pelas notas da RSSSF: Verdes = Real Verdes = Hankook Verdes; Belmopan Bandits = Internacional FC
   = Belmopan FC; Griga United = Dangriga Jaguars = Grigamandala = Griga Tropical; San Pedro Sea Hawks = Ambergris Turquoise
   = San Pedro FC (de 2001/02); La Victoria Dolphins (1998/99) = San Pedro Dolphins; Sagitún = Midsouth FC; Altitude =
   Altitude Assassins (separado do Placencia Assassins). Homônimos com o país: Juventus, Lazio, Southern United, Police United
   e Boca FC (Belize).
6. **O que não deu para coletar:** os jogos de 1991/92 a 1994/95 (só o campeão e o vice) e parte de 1991 e 1995/96 a
   1997/98; a fase regular de 2012 Clausura (só as tabelas das zonas); hora, estádio e cartões. Fonte que resolveria: a FFB
   ou o Amandala / The Reporter da época.
7. **Onde a revisão deve olhar primeiro:** as identidades que a RSSSF não liga (Placencia Pirates x Placencia Assassins,
   Toledo Ambassadors x Freedom Fighters, Benque Viejo United x Benque Viejo DC United, Acros Lake x Pickstock Lake); o
   Corozal FC dos anos 1990 (a página de 1998/99 diz que virou o Sagitún, a de 1999/00 que virou o La Victoria: fica o La
   Victoria); 2018 Clausura (a final anulada e a final que vale na mesma fase). Varreduras do revisor (`varredura.py` e
   `datas_repetidas.py`, numa cópia do banco): 29 achados; 13 viraram consertos (as datas do quadrangular de 1999/00 e
   2000/01, o FC Belize excluído em 2015 Apertura); os 16 que ficam são esperados (edições só com o campeão ou com parte dos
   jogos, jogos anulados de quem desistiu, 2011 Clausura abandonado antes da final, as duas datas repetidas da página).
8. **Próxima competição:** Aruba (`aru-1`), com o escopo antes.

## Recado de fim de coleta — aru-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Arubano (`aru-1`), 89 edições: os 87 títulos da A.V.B. na lista de campeões da RSSSF (`arubachamp.html`, com o vice), de 1930/31 a 2025/26, e 1933/34 e 2019/20, abandonados sem campeão. 1944 entra com o campeão desconhecido (Aruba Juniors ou Hollandia), sem classificação. São 2.481 jogos, 49 clubes e 803 gols com autor. Fonte: RSSSF, com as páginas da temporada (`arubaAA.html`, `arubaAAAA.html`) e as seções de Aruba das páginas das Antilhas Holandesas (`nedantAA.html`, de 1959 a 1984). A ESPN não cobre a liga. O campeão bate com a lista em todas as edições, e as 26 edições com todos os jogos fecham com as tabelas da página.
2. **Commit:** o deste recado (`Coleta CONCACAF: as 8 últimas do ranking (aru-1, dma-1, cay-1, tca-1, vir-1, bah-1, vgb-1, aia-1)`).
3. **Teste de carga:** `aru-1: 89 edições, 2481 jogos, 49 clubes novos -> OK` (0 clubes fora da classificação; 13 linhas de tabela não
   lidas, de outras competições das páginas, como a Copa Richmond 2003, a C-Klasse de 1955 e a Kopa Antiano, ou de
   tabelas de outro momento, como a da metade de 1954 e a de 1934/35 com os anulados).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/aru-1/pacote/`;
   - **país novo: Aruba (`ARU`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - sem escudos pelo ogol: ele só tem a Division di Honor 2026/27, em andamento (e a página dessa edição traz o menu
     de temporadas da liga alemã: a `aru-1` ficou fora do `baixar_ogol.py`);
   - a edição 1944 não tem classificação (campeão desconhecido): o painel deve mostrar "campeão desconhecido", não um buraco.
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme):
   - entram as três eras da lista: o Escudo Rodger (1930/31 a 1959), a era das Antilhas (1960 a 1985) e o campeonato depois do status aparte (1986 a 2025/26);
   - das páginas das Antilhas, só a seção "Aruba <temporada>": a Kopa Antiano, Curaçao e Bonaire ficam de fora;
   - também ficam fora a LIPROF de 1990 (a liga dissidente, em itálico na lista), o Torneo AVB 2021 (não oficial), o futebol da refinaria de Lago, as copas, as divisões de baixo, a repescagem com a 2ª divisão (Promotion/Relegation, Silver League) e a 2026/27 (em andamento);
   - identidades: Racing Club Aruba = R.C.A. = RCA Solito; Deportivo Nacional = Nacional; Juventud Tanki Leendert = JTL = Tanki Leendert; Independiente Caravel = Caravel;
   - ficam separados: o Independiente Porto Caravel (fusão de 2018/19), o Arsenal que entrou no R.C.A. em 1954 e o SV Arsenal de 1990-91, e o Jong San Nicolas e o FC San Nicolas, cada um à parte do San Nicolas Juniors;
   - homônimos com o país: Estrella, Deportivo Nacional, Hollandia, Trappers, Republiek, Jong Holland, Volharding, Velocitas, Atomic, Lasalle, Universal, Estudiantes, Sporting, Standard e os dois Arsenal (Aruba).
6. **O que não deu para coletar:**
   - 22 anos sem página da RSSSF, só com o campeão (e o vice); 1930/31 e 1989 têm página, mas sem resultados;
   - 21 anos só com a tabela final (1942 a 1976);
   - 18 anos com parte dos jogos (1933/34, 1975 a 1984, 1990, 1991, 1993, 1994, 1998 a 2002, 2004/05 e 2011/12);
   - hora, estádio e cartões.
   Fonte que resolveria: os jornais que a RSSSF usa (Amigoe di Curaçao, no Delpher; El Despertador e Arubaanse Courant, na Biblioteca Nacional de Aruba) ou a A.V.B.
7. **Onde a revisão deve olhar primeiro:**
   - as classificações montadas com a tabela da fase final e a da fase regular, nas edições com parte dos jogos: 1973, 1976, 1977, 1981, 1993, 1994, 2002 e 2011/12 (`COMPLETA_COM` no `importar.py`);
   - as identidades sem fonte (Lasalle = La Salle; os dois Arsenal; os San Nicolas);
   - as finais decididas fora de campo: 1983 (o 1º jogo, abandonado e dado ao Dakota) e 1985 (a final jogada de novo e abandonada; o título dado ao Estrella);
   - 2003/04: o desempate do 2º lugar, depois da fase final.
   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 80 achados; 16 viraram consertos (datas que os jogos herdavam da linha de cima: o 3º jogo n/p da melhor de três de 1934/35, as datas de 22/06 e 29/06 de 1954 escondidas ao lado de uma nota em quatro linhas, '[June ?]' em 1999 e '[Jun/Jul]', '[Jul]', '[?]' e '[Aug]' em 2001; mais duas que a varredura não pegou, '[Aiug 13]' em 1991 e '[tba]' em 2010/11); os 64 que ficam são esperados (51 edições só com o campeão, só com a tabela ou com parte dos jogos; 9 clubes que desistiram ou foram expulsos, com os jogos anulados, ou edições só com a tabela do topo ou da fase final, como 1991, 1999 e 2000; 1954 sem final, com o campeão da tabela e o desempate do vice; e as finais de 1985, jogada de novo, e de 2012/13, melhor de cinco). Também: em 2001 o "Nacional 5-3 Brazil Jrs." aparece duas vezes na página (linhas 42 e 70); a tabela "based on known results" conta os dois, por isso ficaram, mas pode ser a mesma linha repetida.
8. **Próxima competição:** as 8 últimas do ranking foram coletadas juntas (multiagente, 22/12); depois os 6 territórios fora do ranking, se houver fonte, com o escopo antes.

## Recado de fim de coleta — dma-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Dominiquense (`dma-1`), 62 edições: os 59 títulos da lista de campeões da RSSSF (`domichamp.html`, 1958 a 2026; 1985 dividido entre Kensborough United e Harlem Bombers), e 1975, 2017/18 e 2021, abandonados sem campeão. 1.343 jogos, 50 clubes, 1 gol com autor. Fonte: RSSSF (a ESPN não cobre a liga). O campeão bate com a lista em todas as edições.
2. **Commit:** o deste recado (`Coleta CONCACAF: as 8 últimas do ranking (aru-1, dma-1, cay-1, tca-1, vir-1, bah-1, vgb-1, aia-1)`).
3. **Teste de carga:** `dma-1: 62 edições, 1343 jogos, 50 clubes novos -> OK` (0 clubes fora da classificação; 3 linhas de tabela não lidas, de outras competições da página: o grupo da Nation Cup 2018 e a Division II de 1964).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/dma-1/pacote/`;
   - **país novo: Dominica (`DMA`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - **título dividido em 1985** (D-07): coluna `co_campeao` do `edicoes.csv` (Harlem United), com o Kensborough United no campeão; os dois com situação "campeao" na classificação, sem vice;
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `dma-1` (calendários em `data/cache/ogol-dma-1/`, 46
     temporadas, de 1964/65 a 2025; 16 clubes com nome no ogol).
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme):
   - "Division I" até 1987 e "Premier League" depois são o mesmo campeonato;
   - a temporada leva o nome da página ("2001/02" é o "2002" da lista, "2009/10" é o "2010"; 2009 e 2009/10 são temporadas diferentes; "2020" é a página "2019/20");
   - ficam fora os anos "unknown", 2022 ("not held"), 1980 e 2010/11 (fora da lista), as copas e as divisões de baixo;
   - pontos: 2 por vitória até 1979 e 3 de 1987 em diante.

   Identidades pelas notas da RSSSF:
   - Harlem United = Harlem Rovers = Harlem Bombers;
   - Cedar United = Thunderbirds = Domfruit Rovers;
   - Combermere SC = LIAT = Emeralds;
   - Kensborough United = Antilles/RIC Kensbro (o ACS Kens é outro clube);
   - Bath Estate FC = Centre Bath Estate;
   - Dublanc FC = Dublanc Strikers;
   - South East FC = Sagicor South East;
   - Portsmouth Bombers = Northern Concrete & Steel/LA Enterprises Bombers (não é o Harlem Bombers);
   - Aicons FC = Quick Zone Icons;
   - Kubuli All Stars = St. Joseph = Bottlers Saint Joseph.

   Homônimos com o país: Arsenal, Empire, Shamrock, Blackburns e Portsmouth (Dominica).
6. **O que não deu para coletar:**
   - os jogos dos 11 títulos sem página (1961, 1981, 1983, 1985, 1989, 1991 a 1996);
   - os jogos das páginas só com o campeão (1958, 1959, 1976, 1998, 2003/04, 2007/08) ou só com a tabela (1987, 1997, 2001, 2001/02);
   - a maior parte dos jogos de 1963-1979 (só os "Known results"), de 1999 a 2011/12 e de 2013/14;
   - os placares dos "bt"/"lt" e dos "drw";
   - autores dos gols (só 1), hora, estádio e cartões.

   Fonte que resolveria: a DFA ou os jornais da época (The Chronicle, Dominica Star, The Sun).
7. **Onde a revisão deve olhar primeiro:**
   - **Identidades que a RSSSF não liga:** Bottlers Saint Joseph (1987-88) = Kubuli All Stars, ligado só pelo padrão de nome; Guinness Stars x Blue Stars; Superwoods United (vice de 1999) x Dublanc; JD Rocks x Black Rocks.
   - **1974:** Harlem Rovers x Spartans "awd", sem dizer a quem.
   - **1977:** a página dá o Harlem Rovers como "presumably annulled", mas a tabela ainda o conta.
   - **1979:** um jogo repetido (o mesmo jogo com o mando trocado), descartado.
   - **2001/02:** a classificação junta o playoff final e os dois grupos.

   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 36 achados; 1 virou conserto (1999: a última rodada, sem data, herdava a data de 19/9 e deixava o Harlem com 2 jogos no mesmo dia; agora fica '[date unknown]'); os 35 que ficam são esperados (edições só com o campeão ou só com a tabela, jogos soltos ou parciais com a classificação da lista de campeões ou do topo da tabela, e 1975 abandonado sem classificação). Também: 2006/07 traz o 7º e o 8º do "Top of Final Table" sem números (o ACS Zebbians rebaixado fica só no relatório); em 1968 só dois clubes jogaram a Div. I, mas a página não chama o Combermere SC de vice.
8. **Próxima competição:** as 8 últimas do ranking foram coletadas juntas (multiagente, 22/12); depois os 6 territórios fora do ranking, se houver fonte, com o escopo antes.

## Recado de fim de coleta — cay-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Caimanês (`cay-1`), 55 edições: a liga nacional da CIFA de 1970/71 a 2025/26, os 55 títulos da lista de campeões da RSSSF (`caymanchamp.html`, sem vice; 1982/83 não teve liga). Os playoffs de campeonato entram como fases. 3.074 jogos, 75 clubes, 409 gols com autor (quase todos de 2007/08 a 2009/10), nenhum cartão. Fonte: RSSSF; a ESPN não cobre a liga e o ogol só entra nos escudos. O campeão bate com a lista em todas as edições. 19 das 20 edições com os jogos completos fecham com as tabelas da página; as outras 35 têm só parte dos jogos.
2. **Commit:** o deste recado (`Coleta CONCACAF: as 8 últimas do ranking (aru-1, dma-1, cay-1, tca-1, vir-1, bah-1, vgb-1, aia-1)`).
3. **Teste de carga:** `cay-1: 55 edições, 3074 jogos, 75 clubes novos -> OK` (0 clubes fora da classificação; 12 linhas de tabela não
   lidas, das tabelas da 2ª divisão e de outros torneios das páginas).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/cay-1/pacote/`;
   - **país novo: Ilhas Cayman (`CAY`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `cay-1` (calendários em `data/cache/ogol-cay-1/`, 34
     temporadas, de 1970/71 a 2025/26; 16 clubes com nome no ogol);
   - 35 edições têm "jogos incompletos" (fonte de jornal). A classificação delas é a tabela mais completa da página. Às vezes os números são de outro momento da temporada: a coluna `fonte` diz qual tabela. Às vezes ela tem só o topo: 1984/85 fica com 3 clubes, os do "Top Final Table".
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme):
   - 1987, 1988 e 2022 são de um ano só, como na lista; em 1978/79, "Division One/Two" são as duas metades da própria liga depois do 1º turno (fases da edição);
   - pontos: 2 por vitória até 1993/94, com 1987 de 3; 3 de 1994/95 em diante; de 1997/98 a 1999/00 o empate ia aos pênaltis, com ponto a mais para quem ganhava;
   - fora: a 2ª divisão (também a "Division One" de 2008/09 em diante), os playoffs de acesso, as copas, as ligas de Cayman Brac e das comunidades e a CIFA Master League 2006;
   - em 1970/71, 1971/72, 2001/02 e 2006/07 quem desistiu ou foi expulso tem os jogos anulados (ficam sem valer) e fica fora da classificação;
   - 1970/71: os dois empates Scotia x Police ("drw") entram como 2-2, pela tabela de confrontos e pela nota da página;
   - 2018/19: a derrota dada aos dois clubes em Tigers x North Side fica sem vencedor; a classificação é a tabela da página;
   - identidades pelas notas da RSSSF: Scholars International = Western Scholars; By-Rite Stars = Benfica; Hadsphaltic Eagles = Royal Eagles = Eagles United; Strikers FC = PC/SR/RC Strikers (o George Town SC fica à parte); Innkeepers = Holiday Inn Strikers = DJ Lions; Western Union FC = Money Express = WD United; Cayman National Bank = CNB (com a fusão de 1997);
   - homônimos com o país: Juventus, Saprissa, Celtic, Ajax, Boca Juniors, Police, Strikers FC, Barclays, Cable & Wireless, Leeds United e Honduras (Ilhas Cayman).
6. **O que não deu para coletar:**
   - os jogos que faltam nas 35 edições com parte deles (fonte de jornal até 2007/08);
   - 2000/01, 2011/12 e 2024/25 só com a tabela final, e 2002/03 sem tabela final;
   - os autores com "?" (o jogo fica com o texto); os artilheiros das páginas; hora, estádio e cartões.

   Fonte que resolveria: o arquivo do Cayman Compass (que a RSSSF usa) e a CIFA.
7. **Onde a revisão deve olhar primeiro:**
   - as identidades presumidas: Bodden Town Nissan = Nissan United; PC East End = East End United;
   - as separadas por falta de fonte: Commodity Strikers x Strikers FC; Cable & Wireless (1971/72) x Cable & Wireless Exiles (1978/79); Barclays, Barclays Eagles e West Bay Eagles;
   - o CNB depois da fusão de 1997 com o West Bay United;
   - a classificação das edições com parte dos jogos, que junta o "Top Final Table" com os números de uma tabela de outro momento;
   - 1984/85, só com 3 clubes; 1988/89, o CNB sem campanha ("no record given") fica fora;
   - os 2-2 de 1970/71.

   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 62 achados; 40 sumiram com os consertos (datas herdadas da linha de cima em 1971/72, 1973/74, 1985/86, 2001/02, 2002/03 e 2003/04, que viraram "[date unknown]" ou perderam a nota grudada; dois jogos do WD United, expulso, que ainda contavam em 2006/07, agora anulados; um jogo da 2ª divisão listado na 1ª em 1993/94, que saiu); os 22 que ficam são esperados (clubes que desistiram ou foram expulsos, com jogos anulados ou n/p; clubes sem campanha na página, como NETFA, CNB e Boca Juniors; 1984/85 só com o topo da tabela; tabelas sem os jogos em 2000/01, 2002/03, 2011/12 e 2024/25; 1987 sem final; 3º lugar e final no mesmo dia em 1988; dois jogos do Scholars no mesmo dia na página de 2006/07). Também: o "Ramoons Rangers" de 1983/84 (dois jogos, fora da tabela de 13/02; seria o Ropers Rovers?) e o Boca Juniors de 1992/93, que desistiu sem a página dizer se os jogos foram anulados (ficaram valendo).
8. **Próxima competição:** as 8 últimas do ranking foram coletadas juntas (multiagente, 22/12); depois os 6 territórios fora do ranking, se houver fonte, com o escopo antes.

## Recado de fim de coleta — tca-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Turco-Caicense (`tca-1`), 27 edições: os 27 títulos da lista de campeões da RSSSF
   (`turkscaicoschamp.html`), de 1999 a 2025/26, cada um uma edição (2020/21 não teve campeonato). 2001 é a Micro Soccer
   League (jogos de menos de 30 minutos, com mata-mata) e 2002 o Men's Summer Tournament (grupos e mata-mata). De 2019/20 em
   diante, Apertura, Clausura e a final da PPL são fases da temporada. São 885 jogos, 45 clubes e 21 gols com autor. Fonte:
   RSSSF (a ESPN não cobre a liga). Campeão batendo com a lista em todas as edições.
2. **Commit:** o deste recado (`Coleta CONCACAF: as 8 últimas do ranking (aru-1, dma-1, cay-1, tca-1, vir-1, bah-1, vgb-1, aia-1)`).
3. **Teste de carga:** `tca-1: 27 edições, 885 jogos, 45 clubes novos -> OK` (0 clubes fora da classificação; 1 linha de tabela não
   lida: o Blue Hills FC de 2022/23, que desistiu).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/tca-1/pacote/`;
   - **país novo: Turks e Caicos (`TCA`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `tca-1` (calendários em `data/cache/ogol-tca-1/`, 28
     temporadas, de 1998/99 a 2025/26; 16 clubes com nome no ogol);
   - 2014 e 2014/15, 2019 e 2019/20 são duas edições que começam no mesmo ano civil (o painel conta a participação uma vez
     por ano, EC-019);
   - 2007/08 tem só a tabela final; 2000 e 2005/06 têm parte dos jogos.
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme): os 27 títulos da lista, com a Micro Soccer League de
   2001 e o torneio de verão de 2002. Ficam de fora as copas (President's/Turks Head/PPL Cup, CMBS, Fidelity, FA Cup), o
   KPMG Provo 7 Championship de 2001 e o 2026/27 (em andamento). Em 2019/20 o SWA Sharks foi declarado campeão como vencedor
   do Apertura: o Clausura foi abandonado pela covid-19 e o playoff cancelado. Identidades como a contagem de títulos da lista:
   Academy Eagles = AFC Academy = Academy = Academy Jaguars; o Academy Eagles júnior de 2018 a 2019/20 fica à parte
   ("Academy Eagles (2018)"); PWC Athletic = KPMG United; Teachers FC = Pedagogue FC; Provopool FC = ProvoPool Celtic;
   Trailblazers FC = Mango Reef Trailblazers. Separados por falta de fonte: Tropic All Stars, Caribbean All Stars e Provo
   Haitian Stars; Masters e RMC Master Hammer. Homônimo com o país: Police FC (Turks e Caicos).
6. **O que não deu para coletar:** 3 jogos de 2000 (só um placar provável) e as últimas rodadas de 2005/06; os jogos de
   2007/08 (só a tabela); o placar de 5 jogos de 2001 (a página diz só quem venceu); hora, estádio e cartões; quase todos os
   autores dos gols. Fonte que resolveria: a TCIFA ou os jornais da época (Turks and Caicos Weekly News, Turks and Caicos
   Sun).
7. **Onde a revisão deve olhar primeiro:**
   - as identidades da Academy (Jaguars x Eagles júnior em 2018, 2019 e 2019/20; qual dos dois seguiu de 2021/22 em diante);
   - os três "All Stars" separados;
   - 2001 (a tabela sem os gols sofridos ficou com os gols dos resultados conhecidos);
   - 2002/03 (o 9-0 tirado da tabela de um lado só; o Master Hammer fica com o ajuste de -3);
   - 2014/15 e o Apertura 2022/23 (os jogos anulados de quem desistiu ficam fora das edições).

   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 22 achados; nenhum virou conserto; os 22 que ficam são esperados (13 de clube com 2 jogos no mesmo dia, como a página dá: a Micro Soccer League de 2001, com jogos curtos e semifinal, 3º lugar e final em 31/03, os dois HAB x SWA Sharks de 07/04/2012, o Grand Turk United, de outra ilha, com dois jogos por visita em 2016, e um jogo não disputado em 2014/15; 6 de fase fora de ordem, pódio x final e classificação x final em 2002 e 2017, das disputas de colocação no dia da final; 2007/08 só com a tabela final; clubes que desistiram com os jogos anulados: Flamingo e Trailblazers em 2014/15, Blue Hills em 2022/23).
8. **Próxima competição:** as 8 últimas do ranking foram coletadas juntas (multiagente, 22/12); depois os 6 territórios fora do ranking, se houver fonte, com o escopo antes.

## Recado de fim de coleta — vir-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Virginense Americano (`vir-1`), 19 edições: o título nacional das Ilhas Virgens
   Americanas, como a seção "Overall championship" da lista de campeões da RSSSF (`usamaagdchamp.html`), com os 18 títulos
   de 1997/98 a 2025 (com o vice) e a 2019/20, abandonada pela covid-19, sem campeão. São 150 jogos (135 disputados e 15
   "n/p" da 2019/20), 18 clubes, 74 gols com autor e 1 artilheiro da página (Amon Bascome, UWS, 30 gols em 2018/19).
   Fonte: RSSSF (a ESPN e o ogol não têm a liga). O campeão bate com a lista em todas as edições.
2. **Commit:** o deste recado (`Coleta CONCACAF: as 8 últimas do ranking (aru-1, dma-1, cay-1, tca-1, vir-1, bah-1, vgb-1, aia-1)`).
3. **Teste de carga:** `vir-1: 19 edições, 150 jogos, 18 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/vir-1/pacote/`;
   - **país novo: Ilhas Virgens Americanas (`VIR`)**, em `paises.csv`; **baixar a bandeira** (não há em
     `painel/bandeiras/`; no banco só existe `VIN`, de São Vicente);
   - sem escudos pelo ogol (a página do país no ogol não tem nenhuma edição);
   - liga de dado mínimo: quase todas as edições têm só 4 jogos (semifinais, 3º lugar e final; em 2013/14 a final em ida e
     volta, com 2 clubes). Só 2018/19 e 2019/20 têm fase de liga. Talvez não valha mostrar no site antes de ter as ligas das
     ilhas (decisão do Guilherme).
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme): entra só a fase nacional, o quadrangular final entre
   os 2 primeiros de Saint Croix e os 2 de Saint Thomas/Saint John ("Association Club Championship", "Federation Cup",
   "USVI Championship"; "Premier League Championship" em 2024 e 2025, com o mesmo formato), e a Premier League com as duas
   ilhas em 2018/19 e 2019/20. A 1997/98 entra só com o campeão e o vice da lista. Ficam de fora as ligas de Saint Croix e
   de Saint Thomas, os anos sem disputa, os torneios não oficiais da lista (UWS Upsetters em 2000/01 e Waitikubuli em
   2002/03) e as copas. Identidades: United We Stand = UWS = UWS Upsetters (como a lista conta); Helenites = Hellenites;
   Unique = Unique and Tropical = Unique Tropical; Laraza = La Raza = LRVI FC; Waitikubuli United = TSG Kairi United;
   Skills = Consumer Skills. Homônimos com o país: Rovers e Haitian Stars (Ilhas Virgens Americanas; o Haitian Stars também existe nas Ilhas
   Virgens Britânicas).
6. **O que não deu para coletar:** o 3º lugar de 2001/02 (sem clubes e sem placar), o placar do 3º lugar de 2006/07 ("bt"),
   as datas de 1999/00, os jogos da fase nacional de 1997/98 e o local da maioria dos jogos (o leitor não tira o estádio
   do título da rodada); hora e cartões. Fonte que resolveria: a USVISA ou o Virgin Islands Daily News / St. Croix Avis
   da época.
7. **Onde a revisão deve olhar primeiro:** o "Positive Vibes Victory" de 2016/17, que fica separado do Positive Vibes e do
   Haitian Victory (pode ser a fusão dos dois); Haitian Stars x Haitian Victory; o Rovers 4-1 Positive Vibes de 2004/05,
   que a página marca com "[1-4?]" (o autor do 1º gol, Collister Fahie, jogava no Positive Vibes). Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 25 achados; 0 viraram consertos; os 25 que ficam são esperados (24 de "pódio x final" e "classificação x final" em 12 edições, porque a disputa do 3º lugar e a final têm a mesma data na página da RSSSF e a varredura toma o 3º lugar como última fase; 1 de "na classificação sem jogar" na 1997/98, que tem só o campeão e o vice da lista, sem jogos da fase nacional). Datas repetidas: 0 edições.
8. **Próxima competição:** as 8 últimas do ranking foram coletadas juntas (multiagente, 22/12); depois os 6 territórios fora do ranking, se houver fonte, com o escopo antes.

## Recado de fim de coleta — bah-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Bahamense (`bah-1`), 27 edições: os 26 títulos nacionais da lista de campeões da RSSSF (`bahamachamp.html`, de 1991/92 a 2025/26) e 2020, abandonado sem campeão (covid-19). São 916 jogos, 29 clubes e 122 gols com autor. Fonte: RSSSF (a ESPN não cobre a liga). O campeão bate com a lista em todas as edições.
2. **Commit:** o deste recado (`Coleta CONCACAF: as 8 últimas do ranking (aru-1, dma-1, cay-1, tca-1, vir-1, bah-1, vgb-1, aia-1)`).
3. **Teste de carga:** `bah-1: 27 edições, 916 jogos, 29 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/bah-1/pacote/`;
   - **país novo: Bahamas (`BAH`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `bah-1` (calendários em `data/cache/ogol-bah-1/`, 26
     temporadas, de 1991/92 a 2023; 14 clubes com nome no ogol; o "Caledonia Celtic" de 2008 ficou sem clube: nada o liga
     ao Caledonia FC de 2008/09);
   - de 1991/92 a 2002/03 as edições são só a final nacional (1 jogo) ou só o campeão: o painel não deve tratá-las como liga de pontos corridos.
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme):
   - De 1991/92 a 2002/03 o título saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama. A edição é só essa final, como a Coupe Vincent do Haiti; as duas ligas regionais ficam de fora.
   - De 2008/09 em diante é a BFA Senior League. As temporadas têm o rótulo da lista: "2011" é a temporada 2010/11 e "2013" é o ano civil.
   - Ficam de fora as 5 temporadas sem final nacional, 2008, 2021, a Grand Bahama FL, a NPFL antiga, a liga de Abaco e 2026/27.
   - A final de 1999/00 ficou em 22/10/2000: a página dá só "[Oct 22]", e em outubro de 1999 a liga de 1999/2000 nem tinha começado.
   - 2024/25 (fase final em duas divisões) e 2016/17 (2ª fase em Championship e Shield): a classificação é a ordem das duas tabelas, uma depois da outra.
   - 2014/15 e 2016/17, com o campeão só noticiado, ficam sem vice.
   - Em 2013 só o VBS fica rebaixado: a página diz que todos os outros jogaram a 2013/14.
   - Identidades: Bears FC = IM Bears = Beck's Bears = Tropigas; United FC = JS Johnson United = Britam United ("apparently"); Freeport RFC = Pub on the Mall Red Dogs; University of the Bahamas FC = College of the Bahamas = UB Mingoes; Lyford Cay FC = Westside SC-Renegades; Western Warriors SC = Western Warriors Titans; Inter Nassau FC U-17 = Seventeen FC.
   - As reservas são clubes à parte: Lyford Cay Warriors, Western Warriors Gladiators e Baha Juniors Yellow.
   - Homônimos com o país: Boca FC (Bahamas), Future Stars (Bahamas) e University of the West Indies (Bahamas), por
     causa do de Barbados.
6. **O que não deu para coletar:**
   - a final de 1992/93 a 1994/95 e de 1996/97 a 1998/99 (só o campeão);
   - os jogos que faltam em 2009/10 (dos 72, 13 só com o vencedor, 23 sem resultado e 1 empate sem placar);
   - quase todos os jogos de 2015/16 e da 2ª fase de 2016/17;
   - os playoffs de 2014/15;
   - uns 4 jogos de 2013/14;
   - hora, estádio e cartões.

   Fonte que resolveria: a BFA, os jornais The Tribune e The Nassau Guardian, e o ogol para a era da final nacional.
7. **Onde a revisão deve olhar primeiro:**
   - as identidades que a RSSSF dá como "apparently" (United FC = JS Johnson United = Britam United) ou que não liga (Future Titans FC x Future Stars; IM Cubs x Bears; Caledonia FC);
   - a tabela final de 2013/14, que não fecha;
   - as tabelas noticiadas e inconsistentes de 2016/17;
   - a ordem de 2024/25 (as divisões da fase final).

   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 7 achados; 0 viraram consertos; os 7 que ficam são esperados (6 'na classificação sem jogar' nas edições que só têm o campeão: United FC em 1992/93 a 1994/95 e Cavalier FC em 1996/97 a 1998/99, sem a final na RSSSF; e o Kickers FC em 2017/18, que desistiu e teve os 4 jogos anulados, 'withdrew; results annulled', por isso fica fora da classificação). Nenhuma edição tem datas repetidas.
8. **Próxima competição:** as 8 últimas do ranking foram coletadas juntas (multiagente, 22/12); depois os 6 territórios fora do ranking, se houver fonte, com o escopo antes.

## Recado de fim de coleta — vgb-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato das Ilhas Virgens Britânicas (`vgb-1`), 16 edições: a liga nacional de 2009/10 a
   2025/26, os 16 títulos da seção "BVI Championship" da lista de campeões da RSSSF (`brmaagdchamp.html`), com os dois
   torneios de 9 por lado (2014/15 e 2015/16). São 1.034 jogos, 18 clubes e 618 gols com autor. Fonte: RSSSF (a ESPN não cobre a
   liga). O campeão bate com a lista em todas as edições, e as 11 edições com todos os jogos fecham com as tabelas da página.
2. **Commit:** o deste recado (`Coleta CONCACAF: as 8 últimas do ranking (aru-1, dma-1, cay-1, tca-1, vir-1, bah-1, vgb-1, aia-1)`).
3. **Teste de carga:** `vgb-1: 16 edições, 1034 jogos, 18 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/vgb-1/pacote/`;
   - **país novo: Ilhas Virgens Britânicas (`VGB`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `vgb-1` (calendários em `data/cache/ogol-vgb-1/`, 12
     temporadas, de 2009/10 a 2025/26; 13 clubes com nome no ogol; o "Rhe Vibe CT105" de 2022/23 ficou sem clube: seria
     o Positive FC só por eliminação);
   - nome da competição: "Campeonato das Ilhas Virgens Britânicas". O gentílico "virginense" serviria também para as Ilhas
     Virgens Americanas (`vir-1`).
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme):
   - entram os torneios de 9 por lado de 2014/15 e 2015/16, que a lista põe na liga nacional com a nota "(9-a-side)". A
     contagem de títulos da RSSSF (14) os deixa de fora; aqui o nome oficial leva "(9 por lado)";
   - "2018" e "2021" são os rótulos da lista (a Wikipédia: 2017-18 e 2020-21); 2018/19 não foi disputado;
   - ficam de fora a liga de Tortola (1968-2005), a de Virgin Gorda (1996-2008), as copas, a First Division de 2014 e a
     2026/27 (em andamento);
   - identidades pelas páginas: Sugar Boys = Sugar Boyz; St Lucian Stars = Lucian Stars; VG Ballstars = Ball Stars =
     Ballstarz; Virgin Gorda United = VG United; Panthers FC = HBA Panthers = Police Panthers; One Love United = One Love;
   - Wolues FC fica com "u", como em todas as páginas;
   - homônimos com o país: Lion Heart (Ilhas Virgens Britânicas), por causa do Lion Heart de Samoa Americana, e
     Haitian Stars (Ilhas Virgens Britânicas), por causa do das Ilhas Virgens Americanas;
   - 2021 (Super Six): as vitórias e derrotas nos pênaltis entram como empates;
   - 2019/20: as datas de julho a dezembro de 2020 levam o ano à mão (a liga parou pela covid-19).
6. **O que não deu para coletar:**
   - parte dos jogos de 2009/10, de 2011/12 (a página começa na 8ª rodada) e de 2013/14;
   - os grupos dos torneios de 9 por lado;
   - os autores da maioria dos gols (quase nenhum em 2024/25 e 2025/26);
   - hora, estádio e cartões.

   Fonte que resolveria: a BVIFA ou os jornais BVI Beacon / Island Sun.
7. **Onde a revisão deve olhar primeiro:**
   - Wolues FC: a ilha fica em branco, porque a página de 2009/10 diz "[from Tortola]" e a lista diz "Virgin Gorda". Também
     falta saber se é o antigo VP Wolves;
   - a classificação das edições com parte dos jogos: 2009/10, 2014/15 e 2015/16 vão pela fase alcançada;
   - os clubes que saíram e ficam em último com os resultados valendo: Sea Argo em 2019/20, One Caribbean em 2022/23 e
     Positive em 2025/26;
   - as notas de duas linhas consertadas em `explicacoes.CONSERTA_TEXTO`.

   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 5 achados; 0 viraram consertos; os 5 que ficam são esperados (em 2012/13 e 2015/16, 4 achados: a disputa do 3º lugar foi no mesmo dia da final, segundo a página, e a varredura toma o 3º lugar como a última fase, mas a final do banco bate com o campeão e o vice; em 2025/26, 1 achado: o Wolues tem dois jogos em 15/03/2026 na página, um deles um W.O. contra o Positive, que desistiu).
8. **Próxima competição:** as 8 últimas do ranking foram coletadas juntas (multiagente, 22/12); depois os 6 territórios fora do ranking, se houver fonte, com o escopo antes.

## Recado de fim de coleta — aia-1 — 22/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Anguilano (`aia-1`), 27 edições: os 26 títulos da lista de campeões da RSSSF
   (`anguillachamp.html`, 1997/98 a 2026, sem o vice) e 2019, abandonada sem campeão ("apparently abandoned"). 653 jogos,
   22 clubes, 12 gols com autor, 1 artilheiro (Glenville Allen, Kicks United, 14 em 2010/11). Fonte: RSSSF (a ESPN e o ogol
   não têm a liga). Campeão batendo com a lista em todas as edições; as 11 edições com todos os jogos (2012/13, 2014/15,
   2015/16 e 2018 a 2026) fecham com as tabelas da página.
2. **Commit:** o deste recado (`Coleta CONCACAF: as 8 últimas do ranking (aru-1, dma-1, cay-1, tca-1, vir-1, bah-1, vgb-1, aia-1)`).
3. **Teste de carga:** `aia-1: 27 edições, 653 jogos, 22 clubes novos -> OK` (0 clubes fora da classificação).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/aia-1/pacote/`;
   - **país novo: Anguila (`AIA`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - sem escudos pelo ogol (o ogol tem só a página do país, sem a liga);
   - 2000/01 tem 5 pontos por vitória e 3 pelo empate (`pontos_vitoria` = 5 em `edicoes.csv`; a classificação é a tabela
     da página);
   - fase nova "Disputa do 5º lugar" (playoff de 2022);
   - liga de dado mínimo até 2011/12 (quase só o campeão e o topo da tabela).
5. **Decisões** (22/12, opção A do escopo, escolhida pelo Guilherme): os 26 títulos e 2019; 1999/00 não disputada (furacão
   Lenny); "2018" e "2019" como a lista (as páginas dizem 2017/18 e 2018/19); 2021, abandonada pela covid-19, com o Roaring
   Lions campeão declarado (classificação = tabela da parada); em 2004 a final única, em 2005/06 a final mata-mata e em 2020 e
   2022 o playoff decidiram o título; fora as copas, a Digicel/AFL Champions League, a Development League, a Super Four 2026
   (pós-temporada: o campeão é o Attackers, 1º da tabela), o Preseason Tournament 2021 e o torneio Orlando Johnson.
   Identidades: Spartans International e ALHCS Spartans são dois clubes; o ALHCS Spartans Int'l (2017/18 em diante) fica
   como continuação do ALHCS; Attackers = Sunset Attackers = Sunset Homes Attackers; Enforcers = Police FC; Uprising = Up
   Rising. Homônimo com o país: Attackers (Anguila).
6. **O que não deu para coletar:** os jogos de 1997/98 a 2011/12 e de 2013/14 (só o campeão, a tabela, o topo dela ou parte
   dos jogos); os placares de 2019; o artilheiro de 2007/08 (sem o número de gols); hora, estádio e cartões. Fonte que
   resolveria: a AFA, o anguillasports.com ou The Anguillian da época.
7. **Onde a revisão deve olhar primeiro:** o ALHCS Spartans Int'l x Spartans International (fusão ou continuação do
   ALHCS); 2019 (a WFR dá o Kicks United campeão); a linha do Attackers corrigida em 2026; 2016/17 sem vice (tabela de 4
   rodadas). Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 14 achados; nenhum virou conserto; os 14 que ficam são esperados (10 de "na classificação sem jogar" em edições que a página dá só com o campeão ou a tabela, sem jogos — 1997/98, 1998/99, 2000/01, 2001/02, 2002/03, 2010/11, 2011/12, 2013/14 —, no Jam Boyz de 2006/07, que desistiu antes das rodadas conhecidas, e em 2019, abandonada sem placar; 2 de "jogou e não está na classificação" em 2008/09 e 2009/10, em que a página tem só o topo da tabela final; e "pódio x final" e "classificação x final" em 2020, em que a disputa do 3º lugar e a final foram no mesmo dia, 12/07, e a varredura pega a fase errada como a última).
8. **Próxima competição:** as 8 últimas do ranking foram coletadas juntas (multiagente, 22/12); depois os 6 territórios fora do ranking, se houver fonte, com o escopo antes.

## Recado de fim de coleta — guf-1 — 23/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Franco-Guianense (`guf-1`), 63 edições: os 61 títulos da Ligue de Guyane na lista de
   campeões da RSSSF (`frguychamp.html`, sem o vice), de 1962/63 a 2024/25, e 2020/21 e 2021/22, abandonados sem campeão.
   São 3.113 jogos, 46 clubes e 0 gols com autor, mais 9 artilheiros (2004/05 a 2006/07). Fonte: RSSSF, as páginas de
   temporada `frguyAA.html` e `frguyAAAA.html`. A ESPN não cobre a liga. O campeão bate com a lista em todas as edições.
   Das 21 edições com todos os jogos, 18 fecham com as tabelas da página. 2002/03, 2005/06 e 2008/09 têm uma diferença
   da própria página, explicada em `docs/coleta/guf-1.md`.
2. **Commit:** o deste recado (`Coleta CONCACAF: os 6 territórios fora do ranking (guf-1, glp-1, mtq-1, sxm-1, smn-1, bon-1)`).
3. **Teste de carga:** `guf-1: 63 edições, 3113 jogos, 46 clubes novos -> OK` (0 clubes fora da classificação, 0 linhas de
   tabela não lidas).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/guf-1/pacote/`;
   - **país novo: Guiana Francesa (`GUF`, CONCACAF)**, em `paises.csv`; **baixar a bandeira**. Não confundir com a Guiana
     (`GUY`, da `guy-1`): por isso o nome é "Franco-Guianense";
   - escudos pelo ogol: calendários em `data/cache/ogol-guf-1/` (67 temporadas no menu, de 1936/37 a 2025/26; download
     em andamento em 23/12, com o ogol lento: os nomes do ogol entram no `clubes.csv` num commit seguinte). O ogol às vezes devolve a página de outra liga no mesmo
     endereço: conferir o título da página;
   - pontuação 4-2-1 (vitória, empate, derrota) de 1996/97 em diante e 3-2-1 em 1992/93, com `pontos_empate` e
     `pontos_derrota` em `edicoes.csv`, como no `tah-1`. Nos anos antigos sem tabela completa a pontuação fica vazia;
   - quatro jogos com derrota dada aos dois clubes (2014/15: Grand Santi x Matoury e Kourou FC x Sinnamary; 2022/23: Agouado x
     Saint-Georges e Agouado x Montjoly). Entram como `awd` sem placar, com a observação; a classificação conta as duas derrotas;
   - liga de dado mínimo até 1995/96: quase só o campeão e algumas tabelas finais.
5. **Decisões** (23/12, opção A do escopo, escolhida pelo Guilherme):
   - entra a era da liga (criada em 1962): a Division d'Honneur até 2016/17 e a Régional 1 desde 2017/18;
   - 2019/20 entra como título (Olympique de Cayenne, 1º da tabela da parada pela covid-19);
   - 2024/25 tem as 10 últimas rodadas canceladas; o campeão (US Sinnamary) é o 1º da tabela, e os dois excluídos ficam no fim;
   - em 1996/97 a página diz que a tabela final está errada; o Sinnamary, campeão pela lista, fica em 1º e o Geldar em 2º;
   - ficam fora:
     - os 5 títulos de antes da liga (todos do ASL Le Sport Guyanais, com o ano incerto);
     - as copas;
     - a Promotion d'Honneur / Régional 2 (e a "Première Division" de 1972/73 e 1988/89, que era a 2ª divisão);
     - a Régional 3;
     - a repescagem;
     - a 2025/26, que não está na RSSSF;
   - identidades:
     - CSC de Cayenne = AS Club Colonial = CSCC (renomeado em 2006/07);
     - ASL Sport Guyanais = ASL Le Sport Guyanais;
     - ASC Le Geldar = Geldar;
     - SC Kouroucien = SC Kourou;
     - AS Jahouvey = ASJ Mana ("Mana" até 2004);
     - AOJ Mana ("Mana" de 2005 em diante);
     - US Saint-Élie = AS Saint-Elie;
     - Transit Macouria = "Transit";
   - ficam à parte: KC Kourou, Kourou FC, AS Etoile Matoury, ED Matoury, AS Matoury, AS Sinnamary, Mana SMA, AC Macouria,
     FC Montsinery, e o AS Oyapock separado do FC Oyapock;
   - homônimos com o país: Racing Club e Red Star (Guiana Francesa), e Saint-Laurent (Guiana Francesa), por prevenção.
6. **O que não deu para coletar:**
   - 26 títulos sem página, só com o campeão; 1964/65 e 2001/02 com página só com o campeão;
   - 1984/85 e 1994/95 só com os dois primeiros;
   - 8 edições só com a tabela (1985/86, 1988/89, 1990/91, 1992/93, 2000/01, 2019/20, 2020/21 e 2024/25);
   - 4 com parte dos jogos (1981/82, 1996/97, 1997/98 e 1998/99);
   - a pontuação dos anos antigos;
   - os autores dos gols, a hora, o estádio e os cartões.

   Fonte que resolveria: a Ligue de Football de la Guyane, o France-Guyane da época ou a France Football (a página de 1999/00
   traz os pontos dela).
7. **Onde a revisão deve olhar primeiro:**
   - as identidades sem fonte: "Mana" de 1990/91 e 1992/93 = AS Jahouvey; US Saint-Élie = AS Saint-Elie; o AS Sinnamary de
     1985/86 separado do US Sinnamary; o AS Oyapock separado do FC Oyapock;
   - 1996/97, com a tabela que a página diz estar errada;
   - 1998/99, com a tabela dos jogos conhecidos e a ordem pelos pontos finais entre colchetes;
   - os rebaixamentos que a página desfaz em nota: 2009/10, o Oyapock no lugar do Olympique; 2015/16, o Cosma ficou e o
     Iracoubo caiu (`NAO_REBAIXADOS` e `REBAIXADOS_OUTRAS_FONTES`);
   - os quatro jogos com derrota dada aos dois clubes.

   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 45 achados. 3 viraram consertos: em
   2004/05, "[later]" e "[Sep 10?, replay]" não eram lidos como data, e o jogo refeito Iracoubo x Sinnamary herdava o 14/05
   do jogo anulado. Mais as datas herdadas que a varredura não pega:
   - os dias duplos e intervalos ("Round 22 [May 24,25]", "[Feb 14,15?]", "[Mar 17-19]"), que ficam sem data;
   - os "[played later]" de 1998/99 e 2003/04;
   - o "[Apr 21, replay]" de 2010/11;
   - os "[tba]" de 2021/22.

   Os 42 que ficam são esperados: 38 de "na classificação sem jogar", nas edições só com o campeão, o vice ou a tabela; e 4 de
   "clube 2 jogos no mesmo dia" em 1999/00, em que a página põe dois jogos adiados da 19ª rodada em 7 de maio, o mesmo dia
   da 20ª (fica como a página).
8. **Próxima competição:** os 6 territórios fora do ranking foram coletados juntos (multiagente, 23/12): a CONCACAF fica completa na 1ª divisão.

## Recado de fim de coleta — glp-1 — 23/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Guadalupense (`glp-1`), 88 edições: os 86 títulos da lista de campeões da RSSSF (`guadchamp.html`, de 1937 a 2025/26) e 1945/46 e 1958/59, com o campeão desconhecido ("unknown").
   - Números: 4.012 jogos, 58 clubes (52 de Guadalupe e 6 da Martinica, de 1996/97), nenhum gol com autor e 18 artilheiros (listas das páginas de 2002/03, 2003/04 e 2005/06).
   - Fonte: RSSSF, com as páginas da temporada (`guadAA.html`), a do Etoile de 1966 a 1981 (`guadetoile.html`), a da liga conjunta com a Martinica de 1996/97 (`tablesm/martinguad97.html`) e, de 2009/10 em diante, a seção de Guadalupe das páginas `tablesf/frantAAAA.html`. A ESPN não cobre a liga.
   - O campeão bate com a lista em todas as edições. Das 20 edições com todos os jogos, 18 fecham com as tabelas da página; 2003/04 e 2006/07 têm erro de gols da própria tabela, explicado no relatório.
2. **Commit:** o deste recado (`Coleta CONCACAF: os 6 territórios fora do ranking (guf-1, glp-1, mtq-1, sxm-1, smn-1, bon-1)`).
3. **Teste de carga:** `glp-1: 88 edições, 4012 jogos, 58 clubes novos -> OK` (0 clubes fora da classificação, 0 linhas de tabela não lidas).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/glp-1/pacote/`;
   - **país novo: Guadalupe (`GLP`)**, em `paises.csv`; **baixar a bandeira** (não há `gp.png` em `painel/bandeiras/`);
   - **país novo também: Martinica (`MTQ`)**, em `paises.csv`, para os 6 clubes da liga conjunta de 1996/97. Ele vem também na `mtq-1`; baixar a bandeira (`mq.png`);
   - **pontuação 4-2-1**: colunas `pontos_empate` e `pontos_derrota` do `edicoes.csv`, como na tah-1. 1953/54 é 3-2-1 e 1946/47 é 2-1-0. Nas edições só com o campeão a pontuação fica vazia, porque não é conhecida;
   - **posições com buraco** na classificação das edições sem tabela (ex.: 1946/47 só com o 1º e o 5º; 1968/69 com o 1º, o 2º e o 8º). O painel deve mostrar a posição da página, não uma numeração seguida;
   - **1958/59** fica sem classificação (campeão desconhecido) e **1945/46** só com o 4º (CS Moulien). O painel deve mostrar "campeão desconhecido";
   - **1996/97**: a classificação são só os 6 clubes de Guadalupe, com o Etoile (3º na tabela conjunta) como campeão. A posição na tabela conjunta vai na observação; os jogos têm os 12 clubes;
   - escudos pelo ogol: o endereço da edição (`/edicao/division-d-honneur-2026-27/223631`) devolveu uma página genérica
     em 23/12 (ogol lento); o agente principal tenta de novo, e os nomes do ogol entram no `clubes.csv` num commit seguinte;
5. **Decisões** (23/12, opção A do escopo, escolhida pelo Guilherme):
   - entra a lista inteira, com as quatro eras: 1937 a 1943, antes e logo depois da fusão das ligas de Grande-Terre e de Basse-Terre; 1944/45 e 1945/46, com dois grupos e uma final; a liga única de 1946/47 em diante (Division d'Honneur, Régional 1 desde 2017/18, grupos e playoff de 2020/21 a 2022/23); e os casos especiais;
   - 1996/97 é a liga conjunta das Antilhas. O campeão de Guadalupe é o Etoile, como a lista; os 6 da Martinica entram como adversários (país MTQ, nome da página, sem sufixo);
   - 2019/20 e 2020/21 foram abandonados, com o título dado ao AS Gosier. A classificação é a tabela da parada; em 2020/21, a do playoff do título e depois a do rebaixamento;
   - ficam fora 1938 (não disputado), os campeões da Coupe D.O.M. (nota [*1]), a Ligue des Antilles, as copas, as divisões de baixo e a 2ª divisão de 1996/97;
   - identidades:
     - CS Moulien = CSM = CS Moule;
     - Juventus de Sainte-Anne = ASG Juventus;
     - o Solidarité Scolaire e o Red Star mudaram de Pointe-à-Pitre para Baie-Mahault;
     - SC Baie-Mahault = Sporting Club B/M;
     - CA Marquisat = Club Amical Marquisat, outro clube que o Amical Club;
     - JS Capesterre é outro clube que o CS Capesterrien;
     - Olympic Marie-Galante e Olympic Morne-à-l'Eau são clubes diferentes;
   - homônimos com o país: Racing Club, Red Star, Arsenal, Juventus, Zénith, AS Dragon e Intrépide (Guadalupe; o Intrépide da Martinica é outro clube). Etoile de Morne-à-l'Eau e La Gauloise de Basse-Terre levam a cidade, porque a Martinica também tem um Etoile e um La Gauloise.
6. **O que não deu para coletar:**
   - 56 edições só com o campeão, 21 delas com algumas posições da página; 1945/46 e 1958/59 com o campeão desconhecido;
   - 6 edições só com a tabela final: 1987/88 e 1988/89, só com jogos e pontos; 2019/20, 2020/21, 2024/25 e 2025/26;
   - 6 edições com parte dos jogos: 1944/45, 1953/54, 1996/97, 2000/01, 2002/03 e 2021/22;
   - autores dos gols, hora, estádio e cartões.

   Fonte que resolveria: a Ligue Guadeloupéenne de Football ou os jornais da época (France-Antilles).
7. **Onde a revisão deve olhar primeiro:**
   - **1996/97:** a classificação só com os clubes de Guadalupe (`SO_DO_PAIS` no `importar.py`) e os nomes dos 12 clubes, que precisam bater com os da `mtq-1`;
   - **as identidades presumidas:** US Rosienne = USR; US Gosier = AS Gosier; Siroco (Gosier) = Siroco; Arsenal (Grand-Bois) = Arsenal. Ficam separados o AJCS e o AJSS, e o Sporting de 1987/88 e o SC Baie-Mahault;
   - **2023/24:** a tabela numera os clubes fora da ordem das linhas, e vale o número (`ORDEM_DA_PAGINA`);
   - **2006/07:** os 2 gols do CSM x Phare;
   - **2005/06:** o Phare 0-3 CSM deduzido ("inferred; awarded?; reported 1-0").

   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 71 achados. 1 virou conserto (3 achados): a linha repetida "Phare 2-1 Arsenal" da rodada 18 de 2002/03, descartada. Antes da 1ª varredura, 48 linhas de data já tinham virado "[date unknown]": 24 de dois dias ou intervalo ("[Mar 8,9]", "Round 10 [Dec 20,21]", "[Apr 4-6]", "[Jan 8.9]"), 15 "[played later]"/"[later, inferred]"/"[inferred]" e 9 de data só com o mês ou com "?".

   Os 68 achados que ficam são esperados:
   - 62 "na classificação sem jogar": edições só com o campeão, com as posições da página, só com a tabela, e 2021/22, só com as tabelas dos grupos;
   - 2 "jogou e não está na classificação": em 1953/54 a página tem só os jogos do Arsenal; em 1996/97 os 6 da Martinica ficam só nos jogos;
   - 2 "clube 2 jogos no mesmo dia" em 2010/11: a página dá 18/03 a CSM 0-1 AS Dragon, da rodada 18, e aos jogos da rodada 19;
   - "pódio x final" e "classificação x final" em 2021/22: a disputa do 3º lugar e a final foram no mesmo dia, 29/06, e a varredura pega a fase errada como a última.
8. **Próxima competição:** os 6 territórios fora do ranking foram coletados juntos (multiagente, 23/12): a CONCACAF fica completa na 1ª divisão.

## Recado de fim de coleta — mtq-1 — 23/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Martinicano (`mtq-1`), 108 edições: as 108 linhas da lista de campeões da RSSSF (`martinchamp.html`, de 1919 a 2025/26, sem o vice). São 105 títulos, 1934 anulado (o Intrépide estava na frente) e 1983 e 1986/87 com o campeão desconhecido. 4.454 jogos, 65 clubes (59 de Martinica e 6 de Guadalupe), 0 gols com autor e 6 artilheiros das linhas "Topscorer" (1991/92, 2005/06, 2007/08, 2008/09 e 2021/22). As páginas da RSSSF:
   - `martinpre61.html`, de 1919 a 1977/78, um bloco por ano;
   - `martinAA.html`, de 1978/79 a 2008/09;
   - `martinguad97.html`, a liga das Antilhas de 1996/97;
   - a seção de Martinica das `frantAAAA.html`, de 2009/10 em diante.

   A ESPN não cobre a liga. O campeão bate com a lista em todas as edições. Das 20 edições com todos os jogos, 18 fecham com as tabelas da página; 2005/06 e 2006/07 têm divergências da própria página, explicadas no relatório.
2. **Commit:** o deste recado (`Coleta CONCACAF: os 6 territórios fora do ranking (guf-1, glp-1, mtq-1, sxm-1, smn-1, bon-1)`).
3. **Teste de carga:** `mtq-1: 108 edições, 4454 jogos, 65 clubes novos -> OK` (0 clubes fora da classificação, 0 linhas de tabela não lidas).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/mtq-1/pacote/`;
   - **país novo: Martinica (`MTQ`)**, em `paises.csv`. O `paises.csv` traz também **Guadalupe (`GLP`)**, por causa dos 6 adversários de 1996/97. **Baixar as bandeiras** (não há em `painel/bandeiras/`);
   - pontuação 3-2-1 e 4-2-1: as colunas `pontos_empate` e `pontos_derrota` estão em `edicoes.csv` (o carregador já aceita, como na tah-1);
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `mtq-1` (calendários em `data/cache/ogol-mtq-1/`, 106
     temporadas, de 1919/20 a 2025/26; 36 clubes com nome no ogol; o "Entente Lucéenne" de 2021/22 ficou sem clube);
   - 1934, 1983 e 1986/87 não têm classificação: o painel deve mostrar "anulado" e "campeão desconhecido", não um buraco;
   - os 6 clubes de Guadalupe de 1996/97 usam os nomes da glp-1: Arsenal (Guadalupe), Racing Club (Guadalupe), Red Star (Guadalupe), Etoile de Morne-à-l'Eau, Siroco e CS Bouillante. A glp-1 usa os nomes daqui para os 6 da Martinica (Aiglon du Lamentin, RC Rivière-Pilote e Rapid Club Lorrain,
     acertados na integração).
5. **Decisões** (23/12, opção A do escopo, escolhida pelo Guilherme):
   - entra a lista inteira;
   - nos anos de final (1923 a 1933, 1939, 1940, 1944 e 1945), a edição é só a final entre o campeão de Fort-de-France e o do resto da ilha, escrita à mão em `EXTRAS`. 1927 é o triangular. Os resultados soltos dos campeonatos regionais ficam de fora;
   - 1946 a 1950/51: grupos e o "Championship play-off";
   - 1996/97 é a liga das Antilhas, que é o título da lista; a liga local foi a 2ª divisão e fica de fora;
   - fora também a Ligue des Antilles, as copas, as divisões de baixo e as repescagens;
   - datas de dois dias ou de intervalo ("[Jan 25,26]", "[Oct 4-6]", "[Feb 21 or 22]") viram data desconhecida;
   - identidades: Aiglon du Lamentin = Aiglon = L'Aiglon; RC Rivière-Pilote = Racing Club (Rivière-Pilote) = RCR Pilote; Rapid Club Lorrain = RC Lorrain = Rapid Club; Essor-Préchotain = Essor (de 1956/57 em diante); Etoile de Basse-Pointe = Etoile;
   - ficam separados: o Essor (Le Robert) dos anos 1920 e 1930; Golden Lion e RC Saint-Joseph; JA Trénelle e CO Trénelle; US Ducos e FR Durivage; o Racing Club de Fort-de-France; o Stade Franciscain;
   - homônimos com o país: Golden Star, Eclair, Excelsior, Racing Club, Santana, New Club, New Star, Olympique, Renaissance e Avenir (Martinica).
6. **O que não deu para coletar:**
   - 22 anos só com o campeão;
   - 20 anos só com a tabela final, quase todas só com os jogos e os pontos;
   - 46 edições com parte dos jogos: as 15 finais, os "Known results" de 1935 a 1960/61, as finais e os playoffs de 1970/71 e 1976/77 a 1979/80, 1991/92, 1996/97, 1999/00, 2000/01, 2020/21 e 2021/22;
   - os autores dos gols, a hora, o estádio e os cartões.

   Fonte que resolveria: a Ligue de Football de la Martinique, o France-Antilles da época (Archives de Martinique) ou a France Football.
7. **Onde a revisão deve olhar primeiro:**
   - as classificações das edições só com tabela de pontos ou só com a ordem (`_tabela_pagina`): 1935 (tabela do meio do campeonato), 1953/54 (3º a 5º empatados), 1957/58 (só 4 posições), 1969/70 (4 desclassificados fora) e 1970/71 (só o topo dos 4 grupos);
   - 2022/23: a ordem da Poule Haute e da Poule Basse (`ORDEM_TABELAS`);
   - 1996/97: pontos 4-2-1 presumidos;
   - as identidades sem fonte (os dois Essor, os dois Trénelle, Rapid Club = RC Lorrain).

   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 61 achados. Nenhum virou conserto: as datas que os jogos herdavam da linha de cima já tinham sido consertadas antes, pela conferência das linhas de data. Eram datas de dois dias ou de intervalo, "[Dec/Jan]", "[Nov 22 (Oct 22?)]" e datas presas à continuação das notas da coluna da direita, como "[Oct 31]" de 2009/10, "[Mar 13]" e "[May 14]" de 2002/03. Os 61 que ficam são esperados:
   - 52 "na classificação sem jogar", em edições só com o campeão, só com a tabela ou só com as tabelas dos grupos;
   - 8 "jogou e não está na classificação" (1943, 1946 a 1949/50, 1954/55 e 1957/58), clubes dos resultados conhecidos que nenhuma tabela da página traz;
   - 1 "clube 2 jogos no mesmo dia": o Club Franciscain em 25/04/2004. A própria página dá essa data ao jogo de novo com o Golden Star e ao jogo com o US Robert; a mesma edição aparece em `datas_repetidas`.
8. **Próxima competição:** os 6 territórios fora do ranking foram coletados juntos (multiagente, 23/12): a CONCACAF fica completa na 1ª divisão.

## Recado de fim de coleta — sxm-1 — 23/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato de Sint Maarten (`sxm-1`, a liga do lado holandês de São Martinho), 15 edições: os 14
   títulos da lista de campeões da RSSSF (`stmaartenchamp.html`, de 1975/76 a 2025/26, sem o vice; 2002 e 2005 com "(?)")
   e a SMSF League de 2001, disputada, com o campeão desconhecido. São 344 jogos, 24 clubes e 1 gol com autor. Fonte:
   RSSSF, com uma página por temporada (`stmaartenAA.html`, `stmaartenAAAA.html`); a `stmaarten02` não tem link em
   nenhuma página e foi achada por sondagem. A ESPN não cobre a liga. O campeão bate com a lista em todas as edições, e
   as 5 edições com todos os jogos (2016/17, 2020/21, 2021/22, 2023/24 e 2024/25) fecham com as tabelas da página.
2. **Commit:** o deste recado (`Coleta CONCACAF: os 6 territórios fora do ranking (guf-1, glp-1, mtq-1, sxm-1, smn-1, bon-1)`).
3. **Teste de carga:** `sxm-1: 15 edições, 344 jogos, 24 clubes novos -> OK` (0 clubes fora da classificação). As 2 linhas
   de tabela não lidas são as tabelas zeradas da SXMFF League Cup 2023, que foi cancelada; ela está na página de 2022/23
   e fica fora.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/sxm-1/pacote/`;
   - **país novo: Sint Maarten (`SXM`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - `paises.csv` também traz **Saint-Martin (`SMN`)**, o país do Flamingo de 1975/76; o código e o nome devem ser os
     mesmos da `smn-1`;
   - escudos pelo ogol: o endereço da edição (`/edicao/campeonato-de-sao-martinho-paises-baixos-2022/181761`) devolveu uma
     página genérica em 23/12 (ogol lento); o agente principal tenta de novo, e os nomes do ogol entram no `clubes.csv` num commit seguinte;
   - a edição 2001 não tem classificação (campeão desconhecido): o painel deve mostrar "campeão desconhecido", não um buraco;
   - liga de dado mínimo até 2015 (quase só o campeão).
5. **Decisões** (23/12, opção A do escopo, escolhida pelo Guilherme):
   - entram os 14 títulos da lista e a 2001 (os 7 participantes estão na página; a tabela da página é de um torneio misto Saint Martin/Sint Maarten e fica fora);
   - ficam fora os anos "not known" sem página e os "not played" (2011 a 2014, 2017/18 e 2019/20), as copas (Firgos-beker, SXMFF Cup, League Cup, Super Cup), o torneio de empresas de 2014 e os torneios da ilha inteira (Division Excellence 2011/12 e 2012/13, SXM Elite 2022/23);
   - 2005 e 2005/06 (C&D nos dois) ficam como na lista, embora possam ser o mesmo título;
   - em 2018/19 o título saiu do playoff: a classificação vai pela fase alcançada e, abaixo, pela tabela da fase regular;
   - 2005/06 tem o NAGICO como vice, pela final da página (empate sem placar e 3-1 nos pênaltis; o jogo fica fora);
   - em 2021/22, o jogo não disputado com o Reggae Lions, excluído da liga, fica fora;
   - em 2018/19, os jogos do Funmakers, que desistiu, ficam anulados;
   - identidades: C&D = C&D Connection, e o D&P Connection é outro clube; Hot Spurs = Hottspurs = Hott Spurs = "Veendam/Hot Spurs A"; Veendam = "Veendam/Hot Spurs B"; United Super Stars = United Superstars; 758 Boyz = 758 Boys; PSV = Politie Sport Vereniging;
   - o Flamingo de 1975/76 é de Saint-Martin: fica como "Flamingo (Saint-Martin)", país SMN;
   - homônimos com o país: PSV, Victory Boys, Veendam, Funmakers e Belvedere (Sint Maarten); Shell e Ennia (Sint Maarten), por serem nomes de empresa.
6. **O que não deu para coletar:**
   - 2001 sem campeão;
   - os jogos de 2002, 2005, 2005/06, 2006/07 e 2015, que têm só o campeão;
   - os jogos de 2025/26 (só as tabelas);
   - a maior parte de 1975/76, 2018/19 e 2022/23 (muitos jogos só com o vencedor ou empatados sem placar);
   - autores dos gols (só 1), hora, estádio e cartões.
   Fonte que resolveria: a SXMFF (página no Facebook), The Daily Herald e, para 1975/76, o Amigoe di Curaçao no Delpher.
7. **Onde a revisão deve olhar primeiro:**
   - 2005 x 2005/06 (título duplicado?) e os "(?)" de 2002 e 2005;
   - a classificação de 2018/19 pela fase alcançada, e os 29 pontos do Young Strikers na tabela (8-4-6 dá 28);
   - o Flamingo de 1975/76 contra o Flamingo da `smn-1`.
   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 10 achados; nenhum virou conserto,
   porque as datas herdadas tinham sido consertadas antes: "[Jan 24,25, 1976]", o jogo de 4/11/2018 "postponed and played
   sometime in Dec", "[Apr 6,7]" e "[May 4,5]" de 2018/19. Os 10 que ficam são esperados:
   - 7 de "na classificação sem jogar": as edições só com o campeão ou só com as tabelas (2002, 2005, 2005/06, 2006/07, 2015 e 2025/26) e o A.R.C. em 1975/76, que folgou na única rodada da página;
   - "pódio x final" e "classificação x final" em 2018/19: a disputa do 3º lugar e a final foram no mesmo dia (29/06), e a varredura pega a fase errada como a última;
   - "jogou e não está na classificação" em 2018/19: o Funmakers desistiu, e os resultados dele foram anulados.
8. **Próxima competição:** os 6 territórios fora do ranking foram coletados juntos (multiagente, 23/12): a CONCACAF fica completa na 1ª divisão.

## Recado de fim de coleta — smn-1 — 23/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato de Saint-Martin (`smn-1`, o lado francês de São Martinho), 54 edições: os 52 títulos da
   seção "Saint-Martin" da lista de campeões da RSSSF (`stmartinchamp.html`, 1970/71 a 2024/25, sem o vice), mais 1970
   (campeão desconhecido, com as tabelas dos dois grupos) e 2018/19 (abandonada, sem campeão). 308 jogos, 22 clubes,
   nenhum gol com autor, 2 artilheiros (John Addi "Cham" e Ryan Steward, Junior Stars, 14 gols em 2010/11). Fonte: RSSSF, com as páginas
   `tabless/stmartinAA.html` até 2008/09 e, de 2009/10 em diante, a seção de Saint-Martin das páginas das Antilhas Francesas
   (`tablesf/frantAAAA.html`). A ESPN não cobre a liga. O campeão bate com a lista em todas as edições. As 4 edições com
   todos os jogos da fase de liga (2013/14, 2015/16, 2016/17 e 2020/21) fecham com as tabelas da página. Fica 1 divergência,
   que é da própria página: 2018/19, na linha do United Stars.
2. **Commit:** o deste recado (`Coleta CONCACAF: os 6 territórios fora do ranking (guf-1, glp-1, mtq-1, sxm-1, smn-1, bon-1)`).
3. **Teste de carga:** `smn-1: 54 edições, 308 jogos, 22 clubes novos -> OK` (0 clubes fora da classificação; 2 linhas de
   tabela não lidas, de competições que ficam de fora: a Division d'Excellence 2013/14 e o torneio de clubes de Saint-Martin
   e Sint Maarten de 2000/01).
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/smn-1/pacote/`;
   - **país novo: Saint-Martin (`SMN`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - o `paises.csv` traz também **Sint Maarten (`SXM`)**, de 2 clubes do grupo B de 1970 (Antillian Racing Club e Shell
     (Sint Maarten)). Conferir o nome com o pacote da `sxm-1`;
   - o `edicoes.csv` traz as colunas `pontos_empate` e `pontos_derrota` (3-2-1 em 1999/00 e 2000/01; 4-2-1 de 2008/09 em
     diante); `pontos_vitoria` fica em branco nas edições só com o campeão até 2007/08;
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `smn-1` (calendários em `data/cache/ogol-smn-1/`, 48
     temporadas, de 1970/71 a 2022/23; 9 clubes com nome no ogol);
   - 1970 e 2018/19 não têm campeão: o painel deve mostrar "campeão desconhecido" em 1970 e "abandonado" em 2018/19.
5. **Decisões** (23/12, opção A do escopo, escolhida pelo Guilherme):
   - entram os 52 títulos e as duas edições sem campeão (1970, 2018/19);
   - 2017/18 (furacões Irma e Maria) e 2019/20 não foram disputadas; depois de 2021/22 a temporada é por ano ("2023");
   - em 1999/00 (quadrangular), 2014/15, 2015/16 ("SMFA Playoff") e 2020/21 entram a fase regular e a fase final, que
     decidiu o título;
   - ficam fora a liga de Saint-Barthélemy, a Division d'Excellence, a Ligue du Nord 2008/09, as copas, a Rencontre des
     Champions 2023 e a 2ª divisão;
   - identidades: Orléans Attackers = Attackers = Attackers SM; Saint-Louis Stars = St.-Louis = Saint-Louis ACSM; Junior
     Stars = Junior; FC Marigot A = FC Marigot e FC Marigot B à parte (2016/17); presumidos o Juniors (= Junior Stars) e o
     Concordia (= FC Concordia) de 1970;
   - homônimos com o lugar: Sporting Club (Saint-Martin), Tigers (Saint-Martin), Jeunesse (Saint-Martin), Dynamo
     (Saint-Martin), Shell (Sint Maarten).
6. **O que não deu para coletar:**
   - 39 anos só com o campeão (1970/71 a 1998/99, 2001/02, 2003/04 a 2007/08, 2021/22 e 2023/24);
   - 1970 só com as tabelas dos grupos, e 2000/01 e 2024/25 só com a tabela final;
   - parte dos jogos em 1999/00, 2002/03, 2008/09 a 2012/13, 2014/15 e 2023; em 2020/21, uma semifinal e o placar da final;
   - autores dos gols, hora, estádio e cartões.
   Fonte que resolveria: a Ligue de Football de Saint-Martin (saintmartinfootball.com) ou os jornais locais da época.
7. **Onde a revisão deve olhar primeiro:**
   - 1999/00: a tabela de confrontos simétrica do quadrangular, lida só na metade de cima e sem mando, e o W.O. duplo de
     Jah Rebels x Orléans Attackers como não disputado;
   - as classificações escritas à mão (`TOPO_PAGINA`: 1970, 2002/03, 2010/11 e 2011/12) e as linhas do fim
     (`FIM_DA_CLASSIFICACAO`: a 1ª fase de 1999/00 e os desistentes de 2000/01);
   - 2011/12: os dois "annulled?" anulados (o FC Concordia terminou invicto); 2020/21: o "possibly annulled" valendo;
   - 2009/10 e 2012/13 sem vice (tabelas da 6ª e da 3ª rodada);
   - as identidades presumidas de 1970 (Juniors e Concordia).
   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 48 achados. Nenhum virou conserto;
   2 consertos vieram da conferência à mão (a rodada que os jogos do SMFA Playoff de 2015/16 herdavam e o "[forfeit
   Marigot]" de 2018/19 como W.O.). As datas em dúvida ou herdadas ("[tba]", "[Mar ?]", "Round 8 [Mar 25?]", "[Jan 29,30]",
   "[dates?; originally fixtured ...]") já tinham virado "[date unknown]" antes da varredura. Os 48 que ficam são esperados:
   - 42 de "na classificação sem jogar", nas edições sem jogos (só o campeão, só a tabela ou as tabelas dos grupos) e nos
     clubes de 1999/00 e 2002/03 que só aparecem nas tabelas;
   - 1 de "jogou e não está na classificação" em 2023: 1 placar e só o campeão declarado;
   - "pódio x final" e "classificação x final" em 2015/16: a disputa do 3º lugar e a final foram no mesmo dia, 22/05;
   - "jogo repetido" e 2 de "clube 2 jogos no mesmo dia" em 2015/16: FC Concordia x Orléans Attackers aparece em 19/03 na
     5ª e na 10ª rodada, as duas contadas na tabela final, que fecha. É também a única data repetida.
8. **Próxima competição:** os 6 territórios fora do ranking foram coletados juntos (multiagente, 23/12): a CONCACAF fica completa na 1ª divisão.

## Recado de fim de coleta — bon-1 — 23/12/2026

Para o agente 1 (banco e painel) e para o agente de revisão.

1. **O que foi feito:** Campeonato Bonairiano (`bon-1`), 52 edições: os 51 títulos oficiais da liga da B.V.B. (F.F.B. desde 1988) na lista de campeões da RSSSF (`bonairechamp.html`, com o vice desde 1967/68), de 1960/61 a 2024/25, e 2019/20, abandonado pela covid-19, sem campeão. São 1.258 jogos, 15 clubes e 379 gols com autor. Fonte: RSSSF. De 1967 a 2010 a liga está nas seções "Bonaire" das páginas das Antilhas Holandesas (`nedantAA.html`, e também aruba67 e aruba68); de 2013 em diante, na seção "Kampionato" das páginas `bonaireAAAA.html`. A ESPN não cobre a liga. O campeão bate com a lista em todas as edições, e as 17 edições com todos os jogos (1968/69, 2003/04, 2006/07 a 2010 e 2013 a 2024/25, com 2019/20 até a parada) fecham com as tabelas da página.
2. **Commit:** o deste recado (`Coleta CONCACAF: os 6 territórios fora do ranking (guf-1, glp-1, mtq-1, sxm-1, smn-1, bon-1)`).
3. **Teste de carga:** `bon-1: 52 edições, 1258 jogos, 15 clubes novos -> OK` (0 clubes fora da classificação). Há 7 linhas de tabela não lidas, todas esperadas: a Kopa MCB 2015, o Torneo ACM 2009 e a Kopa Antiano 1977/78, que são outras competições das páginas, e a tabela da metade de 2015/16, com o Estrellas, que desistiu e teve os jogos anulados.
4. **Pedidos ao banco e ao painel:**
   - carregar `data/coleta/bon-1/pacote/`;
   - **país novo: Bonaire (`BOE`)**, em `paises.csv`; **baixar a bandeira** (não há em `painel/bandeiras/`);
   - escudos pelo ogol: calendários em `data/cache/ogol-bon-1/` (57 temporadas no menu, de 1962 a 2021/22; download em
     andamento em 23/12: os nomes do ogol entram no `clubes.csv` num commit seguinte); poucos escudos (em 2021, só o Real Rincon);
   - a 2019/20 fica sem campeão e sem vice (abandonada); a classificação é a tabela da parada;
   - liga de dado mínimo até 2012: muitos anos só com o campeão e o vice.
5. **Decisões** (23/12, opção A do escopo, escolhida pelo Guilherme):
   - entram os 51 títulos oficiais e 2019/20; ficam fora os três torneios de transição que a lista não conta (2000/01, 2002/03 e 2005/06), os anos sem liga (1964/65, 1966/67, 1973/74, 1982 e 2011) e a 2025/26, suspensa em junho de 2026, sem campeão;
   - das páginas das Antilhas, só a seção "Bonaire <temporada>": Curaçao, Aruba e a Kopa Antiano ficam de fora; na nedant02, o "Bonaire 2001" é o torneio de transição e fica fora (entra o "Bonaire 2002", que é a 2001/02);
   - em 2007/08 entra só o campeonato da FFB, com a liga unificada (os jogos de antes da unificação valem); a Pre-Temporada e a liga da FDF, abandonada, ficam fora;
   - também ficam fora as copas (Kopa MCB, Kopa FFB/FFB Cup, Super Cup, Day Cup, Torneo 60 Aña) e as divisões de baixo (A-Klasse e B-Klasse);
   - identidades: Real Rincon = Real (Rincon) = SV Real; Atlétiko Tera Corá = ATC = A.T.C. = SV Atlético (Tera Kòrá); Estrellas = SV Estrellas; o Atlétiko Flamingo (clube novo em 2008) fica separado do Flamingo dos anos 60 a 80;
   - homônimos com o país: Juventus, Vitesse, Uruguay, Young Boys, Independiente, Deportivo e Flamingo (Bonaire).
6. **O que não deu para coletar:**
   - 24 anos só com o campeão (17 deles com o vice), sem os jogos;
   - 4 anos só com as tabelas: 1967/68 (só a ordem dos quatro primeiros), 1973, 1974/75 e 1999/00;
   - 7 anos com parte dos jogos: 1976, 1977, 1983, 1988 (a final sem placar), 1997, 2001/02 e 2004/05;
   - as finais de 1996 e 2012, que a lista dá sem data nem mando;
   - hora, estádio e cartões.
   Fonte que resolveria: os jornais que a RSSSF usa (Amigoe di Curaçao, no Delpher) ou a F.F.B.
7. **Onde a revisão deve olhar primeiro:**
   - as classificações montadas com a tabela da fase final e a da fase regular, nas edições com parte dos jogos: 1977, 1999/00, 2001/02 e 2004/05 (`COMPLETA_COM` no `importar.py`);
   - os ajustes de pontos das tabelas, que a página não explica: -2 para o S.U.N.T. em 1973 e +3 para o Juventus em 2007/08;
   - 2007/08: o Uruguay 4-3 ATC, em que a decisão de dar o jogo ao ATC foi revogada (vale o 4-3, como a tabela);
   - o Flamingo x Atlétiko Flamingo, separados sem fonte.
   Varreduras do revisor (`varredura.py` e `datas_repetidas.py`, numa cópia do banco): 37 achados; 3 viraram consertos. Em 2001/02, o W.O. ATC x Real Rincon, sem data, herdava o 25/08 (dois achados de "2 jogos no mesmo dia"). Em 1977, os triangulares da decisão tinham a fase "Final" e agora são "Fase final" e as duas repetições. Antes da varredura já tinham sido consertadas as datas herdadas que ela não pega: "Moved Matches [Apr/May]" e "[Jul 29-Aug 3]" em 2007/08, "[Mar]" e "[Apr]" em 2004/05, e as notas da coluna da direita grudadas na linha da data de baixo, em 1968/69, 2006/07, 2007/08, 2009, 2010, 2014, 2016/17 e 2024/25. Os 34 que ficam são esperados:
   - 31 de "na classificação sem jogar": as 28 edições sem jogos e 1983, 1988 e 2001/02, com parte dos jogos;
   - 2 de "jogou e não está na classificação": 1976, só com o 1º jogo e a decisão do título, sem tabela; e o Estrellas de 2015/16, que desistiu e teve os jogos anulados;
   - 1 de "2 jogos no mesmo dia": o Vitesse em 21/04/2010, que completou nesse dia dois jogos abandonados, como a página põe.
8. **Próxima competição:** os 6 territórios fora do ranking foram coletados juntos (multiagente, 23/12): a CONCACAF fica completa na 1ª divisão.
