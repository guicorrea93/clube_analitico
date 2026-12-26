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
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `guf-1` (calendários em `data/cache/ogol-guf-1/`, 67
     temporadas, de 1936/37 a 2025/26; 28 clubes com nome no ogol; sem clube só dois de 2025/26, fora do escopo). O ogol
     às vezes devolve a página de outra liga no mesmo endereço: conferir o título da página;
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
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `glp-1` (calendários em `data/cache/ogol-glp-1/`, 81
     temporadas; 25 clubes com nome no ogol; sem clube o "AS Moulienne" de 2024/25 e o "USR Sainte-Rose", que nada liga
     a um clube do pacote);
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
     página genérica em 23/12 (ogol lento); o agente principal tenta de novo, e os nomes do ogol entram no `clubes.csv` num commit seguinte
     (feito no mesmo dia, a partir da edição 2020/21, `/edicao/sxmff-league-2020-21/163993`: 13 clubes com o nome do ogol);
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
   - escudos pelo ogol: rodar `baixar_escudos.py --ogol` para a `bon-1` (calendários em `data/cache/ogol-bon-1/`, 57
     temporadas, de 1962 a 2021/22; 10 clubes com nome no ogol); poucos escudos (em 2021, só o Real Rincon);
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

## Pendências da revisão: reconferência de 15/12 e adendos de 16/12 — 23/12/2026

Para o agente de revisão (reconferir) e para o agente 1 (banco e painel). Ordem do Guilherme (23/12): fazer só as pendências, sem passar à fase 2. Commit: `Coleta CONCACAF: pendências da revisão (reconferência de 15/12 e adendos de 16/12)`.

### 1. Código comum (`coleta/comum-concacaf/`)

- `classificacao_comum.rebaixados_do_ano`: frase negada ou desfeita não marca (`_REL_NEGADO`: "reprieved", "readmitted", "escaping relegation", "remained at the top", "relegation annulled"): RC5-108 (slv-1 1981), RC5-114 (sur-1, com conserto na liga também); a última edição de uma página de várias temporadas para no título da seguinte (`_TITULO_TEMPORADA`): RC5-107 (slv-1 1989/90); linha de tabela sem números ("11.Toni's Store Jugglers Relegated") e nota toda entre colchetes ("[Bassa and Liberta relegated; ...]") marcam: VIN1-002, parte do ATG1-001. Efeito em outras ligas (conferido contra a página): cay-1 1989/90 Nissan United e 2024/25 Future SC e sur-1 1971 Jai Hind deixam de ser rebaixados ("relegated but (later) reprieved").
- `rsssf_concacaf.py`: nota de várias linhas recuadas é juntada ao jogo (GUY1-003, GUY1-004; Honduras 2007 Clausura e Haiti 2003 Clôture ganharam o "awarded" da linha de baixo); "awarded to X" em jogo sem placar e sem negação ("revoked", "on appeal", "temporarily", "originally", "no points", "replay") vira W.O. para X, e o jogo dado a um lado não é "jogo repetido" (GUY1-003); intervalo de datas ("[Nov 26-30]", "[Feb 1,2]", "(Oct 2,3)", "[?, Aug 16-19]") deixa o jogo sem data, com "data entre dd/mm/aaaa e dd/mm/aaaa (a página dá só o intervalo)" na observação (ATG1-013). **Decisão do Guilherme (23/12): isso vale nas 41 ligas** (cerca de 3 mil jogos, quase todos rodadas de fim de semana, que antes ficavam com o 1º dia: crc-1 458, hon-1 286, gua-1 242, slv-1 211, pan-1 181, cay-1 269, nca-1 105, ber-1 88...).
- O "Desempate do título" continua fora da soma no comum (o México não soma os desempates de 1925/26 a 1984/85); o RC5-113 (Haiti) foi feito na liga, com as fases do mata-mata.
- `documentar.py`: a ficha separa "Edições com menos jogos que o esperado" e "... com mais jogos" (DOM1-015, PUR1-013, CUB1-020, ATG1-017, GUY1-013, VIN1-014, a parte da ficha). `nomes_ogol.py`: sai o apelido "Don Bosco" -> "Jarabacoa FC" da dom-1 (D-81, DOM1-018); entram os da mtq-1, guf-1 e glp-1 (ogol dos territórios).
- Achado na conferência, consertado como o RC5-108: crc-1 1989/90 Palmares ("eventually reprieved", cos89) sem a marca (NAO_REBAIXADOS da liga).

### 2. Por liga

**`slv-1`, `crc-1`, `gua-1`, `hai-1`, `mex-1`, `cuw-1`, `nca-1`** (slv-1: 111 edições, 6026 jogos, 0 clubes novos -> OK; crc-1: 123 edições, 7063 jogos, 0 clubes novos -> OK; gua-1: 101 edições, 6799 jogos, 0 clubes novos -> OK; hai-1: 70 edições, 4241 jogos, 0 clubes novos -> OK; mex-1: 158 edições, 26598 jogos, 0 clubes novos -> OK; cuw-1: 96 edições, 2906 jogos, 0 clubes novos -> OK; nca-1: 94 edições, 4678 jogos, 0 clubes novos -> OK)

- RC5-107: slv-1 1989/90: o código comum já resolveu (o fim da última edição da elsalhist agora para no título da temporada seguinte). Só o Chalatenango fica rebaixado; Cojutepeque, CD Metapán e Dragón perderam a marca. Não mexi em nenhum arquivo da liga, só reimportei.
- RC5-108: slv-1 1981: o código comum já resolveu (a frase negada 'reprieved' não marca mais). O Águila (9º) ficou sem 'rebaixado'. Não mexi em nenhum arquivo da liga.
- RC5-109: crc-1 1949: o código comum NÃO resolvia. O La Libertad seguia rebaixado como perdedor da repescagem, porque o _perdedor_playoff não lê o 'readmitted'. Conserto na pasta da liga: NAO_REBAIXADOS em coleta/crc-1/explicacoes.py, aplicado em coleta/crc-1/importar.py logo depois de rebaixados_do_ano (no modelo da aia-1). O La Libertad fica sem a marca e com a observação 'não rebaixado: perdeu a repescagem para o Uruguay, mas foi readmitido na 1ª divisão (RSSSF cos49)'.
- RC5-110: gua-1 2008 Clausura: o código comum NÃO resolvia. A nota tem várias linhas: 'Heredia relegated' está na l.493 e 'thereby escaping relegation' só na l.495, e o _REL_NEGADO olha uma linha por vez. Conserto com NAO_REBAIXADOS em coleta/gua-1/explicacoes.py e importar.py. O Heredia fica sem a marca, com o motivo na observação; o Malacateco segue rebaixado. Pus também uma linha em EXPLICACOES.
- RC5-111: gua-1 1998/99, em coleta/gua-1/edicoes.py: (1) a fase da edição passa a ler o título 'Relegation Playoff' da l.315 como 'Grupo do rebaixamento' (antes era 'Desempate do rebaixamento'). O 'Relegation Playoffs:' da l.391, a repescagem contra clubes da 2ª divisão, segue como desempate. (2) O trecho agora para no título 'Guatemala Cup ["Aqua Cup"] 1998/99' (l.426). Saíram 37 jogos da copa: grupos A, B e C, que estavam como 'Desempate do rebaixamento', e as 2 'Semifinais'. Por isso o Suchitepéquez saiu do 4º lugar. (3) A página só dá o resultado ('home win'/'draw'/'-') de 12 jogos do grupo, então a soma dava 28 jogos por clube. Do 7º ao 12º entram a ordem e os números da tabela acumulada publicada (guat99 l.319-326, 32 jogos), pela nova TABELA_ACUMULADA_PARTE em coleta/gua-1/importar.py: 7 Cobán 44, 8 Escuintla 40, 9 Carchá 38, 10 Sacachispas 37, 11 Suchitepéquez 34, 12 Xelajú MC 26 (rebaixado). Pus EXPLICACOES na edição. O tipo 'Grupo do rebaixamento' já estava no NIVEL_FASE (nível 0) e entra na soma.
- RC5-113: hai-1, em coleta/hai-1/edicoes.py: fases por edição. 2018 Clôture: 'Playoff [Dec 27...]' vira 'Final' (Arcahaie 1-2 Don Bosco). 2017 Clôture: 'Playoff [Dec 17...]' vira 'Semifinal' (Racing G 2-0 Mirebalais). Voltam à soma: Don Bosco 21 jogos e 32 pontos, Arcahaie 19 jogos, Racing des Gonaïves 21 jogos e 34 pontos, Mirebalais 18 jogos (os números de 773deb0b). As posições não mudam. Pus EXPLICACOES nas duas edições. A regra do México não foi mexida.
- RC5-112: mex-1, regra que o revisor recomendou: o 'rebaixado' fica e o motivo vai na observação. Criei CAIU_E_FICOU em coleta/mex-1/explicacoes.py, aplicado em importar.py como observação da linha (com um assert de que a marca existe). Pus também a observação da edição em coleta/mex-1/edicoes.py. Casos: 1987/88 Correcaminos UAT (ficou com a franquia do Deportivo Neza, RSSSF mex88) e 2013 Clausura Querétaro (ficou com a franquia do Jaguares de Chiapas, que se mudou para Querétaro, RSSSF mex2013 e mex2014).
- RC5-055: cuw-1 2001/02: criei REBAIXADOS_OUTRAS_FONTES em coleta/cuw-1/explicacoes.py e importar.py (no modelo da aia-1/hon-1). O Hubentut Fortuna (10º) fica 'rebaixado', com a observação 'jogou a 2ª divisão em 2002/03 (RSSSF nedant03: "Hubentut Fortuna won the 2nd level"; "Hubentut Fortuna at 2nd level")'. Conferi que os outros 8 do id continuam marcados: 1932 M.S.Z., 1969/70 Wacker, 1976 Dep. Portugués, 2003/04 Inter Willemstad, 2004/05 Santa Cruz, 2014 Vesta, 2015 Sithoc, 2016 Jong Colombia.
- nca-1 (DOM1-002): nca-1, em coleta/nca-1/importar.py: o NIVEL_FASE ganhou 'Fase final do Apertura/Clausura' 3, 'Semifinal do Apertura/Clausura' 4 e 'Final do Apertura/Clausura' 5; a 'Final' da temporada segue 6. Isso vale nas 12 temporadas de 2005/06 a 2016/17. A ordem das fases no pacote continua a da página: as fases ' do Apertura/Clausura' ficam no nível 0 só para ordenar, senão as do Apertura iam para depois do Clausura e os ids dos jogos mudavam. Mudou a ordem em 3 edições: 2005/06 (Bluefields 8º -> 6º, foi à fase final do Clausura), 2009/10 (Diriangén 4º -> 3º) e 2014/15 (Juventus 6º -> 5º).
- Números: Só a gua-1 mudou: jogos 6836 -> 6799. Saíram os 37 jogos da Guatemala Cup ('Aqua Cup') 1998/99, que entravam como fases da liga. Edições (101) e clubes ficam iguais. Nas outras 6 ligas, edições, jogos e clubes não mudaram. Comparando com o HEAD, também há jogos que perderam a data e ganharam a nota 'data entre ... (a página dá só o intervalo)', e notas de várias linhas juntadas, mas isso é efeito do código comum novo: slv-1 212 jogos, crc-1 458, gua-1 cerca de 230, hai-1 26, cuw-1 4, nca-1 105.

**`sur-1`** (sur-1: 89 edições, 4857 jogos, 0 clubes novos -> OK)

- RC5-114: O código comum NÃO resolveu: a marca vinha da regra do perdedor da repescagem, que não lê o «remained at the top level». Agora 1950/51 P.V.V. fica sem situação, com a observação «não rebaixado: ...Xerxes were promoted but P.V.V. remained at the top level; joga 1952». A lista NAO_REBAIXADOS fica em coleta/sur-1/explicacoes.py e é aplicada no importar.py depois de rebaixados_do_ano.
- RC5-117: 1926: CORRIGE ("1926","suri26:54") deixa o Ajax 5-0 Transvaal (awd) como anulado, e ele sai da soma. Excelsior e Transvaal ficam no fim, sem números, com a fonte «RSSSF (desistiu; todos os resultados anulados)», sem a marca de rebaixado e com a observação «readmitidos em abr/1927». A ordem dos desistentes ficou fixa (alfabética, como a página); antes dependia do hash de um conjunto. Arquivos: explicacoes.py e importar.py.
- RC5-118: 1955/56: Billiton rebaixado pela nova lista REBAIXADOS_OUTRAS_FONTES em explicacoes.py. A causa real: o leitor comum, em «A, B and C relegated», só marca os dois últimos. Robinhood passa a ter a linha da Top Final Table (8 J, 6-1-1, 39-8, 13 pts) pela nova _campeao_da_top_final no importar.py.
- RC5-115: importar.py, nova _juntar_parcial: a tabela parcial só completa a tabela final, não a substitui mais. 1977/78 fica Voorwaarts, Transvaal, Robinhood e M.V.V. com os números da Final Table do Championship Playoff, depois Indramaju 7, Santos 7, Leo Victor 5, Tuna 3, Paloeloe 3 e Coronie Boys 2 (tabelas de 10/01 dos dois grupos), com Paloeloe e Coronie Boys rebaixados. 1976/77 Robinhood volta a 18 J, 15-1-2, 60-9, 31 pts (Top Final Table) e os outros seguem a tabela de 21/03.
- RC5-116: 1956 fica sem vice nas edicoes e na situação. Regra nova sem_vice() no importar.py: edição incompleta sem vice na lista da RSSSF não tem vice (só 1956 cai nela). A ordem dos 6 continua, com a observação «ordem do meio do campeonato (tabela at halfway stage)» (ORDEM_DO_MEIO em explicacoes.py).
- RC5-119: 1962: a classificação calculada agora lê a punição «[-2]» da linha da página quando J, V, E, D e pontos fecham (_punicao no importar.py). Fica 3º Voorwaarts 16 e 4º Coronie Boys 15 (ajuste -2), como na tabela de 03/12.
- SUR1-003: Fecham as duas partes que faltavam: 1976/77 Robinhood com a linha da Top Final Table (CC5-N03, via RC5-115) e 1956 sem vice (CC5-N04, via RC5-116). 1963/64, 1969, 1973/74, 1975/76 e 1957/58 continuam como na reconferência de 15/12.
- Números: Edições, jogos e clubes iguais: 89 edições, 4857 jogos, 0 clubes novos. Partidas: 1926 Ajax x Transvaal (suri26:54) passa de awd 5-0 para anulado (n/p, sem placar); por isso os gols de 1926 na conferência caem de 18 para 13. Classificação: 1977/78 passa de 6 para 10 linhas (entram M.V.V., Santos, Leo Victor e Paloeloe). Efeito da regra de RC5-115 em dois casos que não estavam na lista: o campeão Robinhood de 1971 passa de 2 J (tabela de 01/04) para 16 J, 10-4-2, 41-16, 24 pts, e o de 1975/76 de 15 J (tabela de 07/11) para 19 J, 16-2-1, 56-16, 34 pts. As duas linhas vêm da Top Final Table da página, conferida.

**`dom-1`** (dom-1: 48 edições, 1623 jogos, 8 clubes novos -> OK)

- DOM1-001: D-81 A: o cadastro foi separado em dois. 'Don Bosco Jarabacoa' cobre 2005 a 2014 (Jarabacoa, Don Bosco, Don Bosco (Jarabacoa), SDB Jarabacoa): campeão de 2005, vice de 2012/13 e 2014. 'Jarabacoa FC' fica de 2015 em diante. Mudei as REGRAS e a função clube() em coleta/dom-1/clubes_dom.py e reescrevi a docstring.
- DOM1-002: No coleta/dom-1/importar.py, NIVEL_FASE ganhou 'Semifinal do Apertura/Clausura' = 4 e 'Final do Apertura/Clausura' = 5. Um ORDEM_FASE à parte mantém a ordem das fases no fases.csv e os ids dos jogos iguais. Classificação de 2019 agora: 3º Atlético San Cristóbal, 4º Jarabacoa FC, 5º Vega Real, 6º Moca, 7º Atlántico, 8º O&M, 9º Delfines, 10º San Francisco, 11º Barcelona.
- DOM1-003: 2019: a punição publicada na tabela do outro torneio (o Clausura) agora entra na classificação final (importar.py, classificação com e.torneios, e MOTIVO_AJUSTE). Moca FC fica com 30 pts, ajuste -1, e a observação '1 ponto a menos por incidentes na semifinal do Apertura'.
- DOM1-004: Em REBAIXADOS_OUTRAS_FONTES['2025/26'] de coleta/dom-1/explicacoes.py: Atlético San Cristóbal com situação 'rebaixado' e a nota 'excluído pela FIFA (manipulação de resultados) e rebaixado à LDF Expansión', citando RSSSF domrep2025 e domrep2027 e a Wikipédia en.
- DOM1-005: D-82 A: 'bancredicard' passa a ser Barcelona Atlético (clubes_dom.py), e o cadastro Bancredicard deixou de existir. Os títulos de 1991, 1992 e 1994 passam ao Barcelona Atlético. 'rsssf:Bancredicard:1991-1994' entra nos nomes do clube como nome de época (NOME_DE_EPOCA no importar.py).
- DOM1-006: D-83 A: 'La Romana' de 2005 e 2007 vira cadastro próprio, 'La Romana'. Só o Romana FC de 2014 continua no Delfines del Este. Isso inclui o jogo de 04/09/2005, que agora é Bayaguana x La Romana (clubes_dom.py).
- DOM1-007: D-84 A: em 2006 nenhuma equipe fica ligada a clube. As seis com nome de clube de outro ano ganham cadastros de 2006: San Cristóbal, La Romana, Puerto Plata, Bayaguana, Salcedo e Castillo, todos com '(seleção provincial)' no nome, que é como a Wikipédia es chama o campeão. O vice de 2006 passa a ser 'San Cristóbal (seleção provincial)'. O campeão La Vega fica como está, e EXPLICACOES['2006'] anota a divergência da Wikipédia en (clubes_dom.py, explicacoes.py).
- DOM1-008: Coloquei 11 jogos em CORRIGE com {'inverter': True} (explicacoes.py). O preparar de coleta/dom-1/conferir.py troca mandante e visitante, placar, pênaltis, placar oficial, W.O. e autores, e anota na observação o que a página escreve e por que mudou. Os 11 conferem com o casos.txt. O jogo de 2018-09-26, que só o transfermarkt inverte, ficou de fora (ver nao_feitos).
- DOM1-009: CONSERTA_TEXTO de '{' para '[' em domrep2018:317 e :321 e em domrep2024:117 (linhas de linhas()). Datas novas: 2018-09-16, 2018-09-18, 2024-05-05 e 2024-05-05.
- DOM1-010: VICES_WIKI no importar.py: vice Moca FC em 2001/02 e 2004/05, com a fonte 'Wikipédia es (Primera División..., tabela de campeões da Liga Mayor; a RSSSF não dá o vice)' e a nota 'vice só na Wikipédia es'. Também entrou 'Wikipédia es (vice)' nas fontes dessas duas edições e na observação delas (edicoes.py).
- DOM1-011: Preenchi TOPS e TOPS_FONTE (importar.py) só onde duas fontes se conferem (D-75), 10 edições: 2015, 2016, 2018 a 2024 (Wikipédia es da LDF mais as páginas das temporadas, e a en da LDF) e 2007 (RSSSF domrep07a 'Topscorer' mais a Wikipédia en 'Best scorers'). Deu 11 linhas, porque em 2024 há dois artilheiros. O resto está em nao_feitos.
- DOM1-012: EXPLICACOES['1975'] diz que a mesma página da RSSSF também põe o Moca em 3º em 1975, que a Wikipédia es conta o título e que a en dá 'Unknown'. EXPLICACOES['1984'] anota que a en dá 'Unknown'. O título continua com o Moca FC.
- DOM1-013: Em conferir.py, a regra de 'tabela parcial' não vale mais para a tabela de uma zona quando há outra zona com clubes diferentes na mesma fase. Em 2020 a Zona Norte passa a ser conferida (2 tabelas ok) e entra no tabelas_publicadas. Os oito clubes ficam com a fonte 'RSSSF (domrep2020 ...)'.
- DOM1-014: Em ler_rsssf.py, cada tabela leva a fase do último título acima dela. As tabelas da liguilla de 2018 e de 2021 a 2025/26 passam a ter a fase 'Fase final' no tabelas_publicadas, e o grupo já estava vazio. Nada mudou na classificação nem no fases.csv.
- DOM1-018: Com OGOL_FORA no importar.py, o 'ogol:Don Bosco' sai dos nomes do Jarabacoa FC. O ogol usa outra página (237269) nos jogos de 2023 a 2026, e o escudo do Jarabacoa FC fica só pelo 'ogol:Jarabacoa FC:2018-2022' (página 57127). O APELIDOS em comum-concacaf/nomes_ogol.py continua como está (ver alertas).
- DOM1-016 (não é erro): D-85 A (respondida em 16/12, recomendação): Baninter fica separado do Don Bosco Jarabacoa até aparecer uma 2ª fonte. Só a Primera División es, sem citação, dá 2001-02 e 2002-03 ao 'SDB Jarabacoa', e a en diz 'won its first title in 2005'. O pacote já estava assim; só registrei a decisão na docstring de coleta/dom-1/clubes_dom.py.
- DOM1-017 (não é erro): D-86 A (respondida em 16/12, recomendação): Salcedo (2005) e Salcedo FC (2025/26) ficam separados, porque a data de fundação de 1992 (Wikipédia es) não prova a continuidade. O pacote já estava assim; registrei na docstring do clubes_dom.py. Pela D-84, o Salcedo de 2006 agora é 'Salcedo (seleção provincial)'.
- DOM1-015 (não feito): O conserto é no comum: o rótulo 'Edições com menos jogos que o esperado' da seção 3 está em coleta/comum-concacaf/documentar.py, e rodar o documentar.py escreve em documentacao/, que eu não posso tocar. A docstring do coleta/dom-1/baixar_rsssf.py já fala em República Dominicana. Fica para o agente principal: trocar o rótulo para 'Edições com número de jogos diferente do esperado' e rodar o documentar.py dom-1.
- DOM1-008 (parte) (não feito): O jogo de 2018-09-26 (Universidad O&M 0-1 Atlético San Francisco, liguilla de turno único) só é invertido pelo transfermarkt, e a própria revisão marca 'a conferir'. Fica o mando da RSSSF até aparecer uma 2ª fonte (está anotado no comentário do CORRIGE).
- DOM1-011 (parte) (não feito): Pela D-75, ficaram sem artilheiro: 2017, porque a es dá Armando Maita com 11 e a en dá Maita, Mauro Gómez e Woodensky Cherenfant com 10; 2025/26, porque a es dá Daniel Jamesley com 26 e a en com 20; e a Liga Mayor de 2001/02, 2004/05, 2009, 2011/12, 2012/13 e 2014, que só tem a Wikipédia en. Os gols com autor da RSSSF também não confirmam 2009 e 2011/12 (cobertura parcial: Manuel Pérez 3 e Jonathan Faña 8, contra 10 e 9 da en).
- Números: dom-1: edições 48 -> 48 e jogos 1623 -> 1623 (as mesmas ids). Clubes 45 -> 52: entram 8 novos (Don Bosco Jarabacoa, La Romana e os seis '(seleção provincial)' de 2006) e sai 1 (Bancredicard, que passa a ser o Barcelona Atlético). Artilheiros 0 -> 11. Tabelas conferidas de 2020: 1 -> 2. Os motivos são as decisões D-81 a D-84 e os ids DOM1-011 e DOM1-013.

**`guy-1`** (guy-1: 22 edições, 1036 jogos, 1 clubes novos -> OK)

- GUY1-001: D-99 A: Pouderoyen juntou-se ao Seawall United. Em coleta/guy-1/clubes_guy.py a regra "pouderoyen( fc)?" agora aponta para "Seawall United", o cadastro "Pouderoyen" saiu e o Seawall ficou com a cidade Pouderoyen, na região West Demerara. O nomes_fonte passou a "rsssf:Pouderoyen:1992-1998|rsssf:Seawall:2010-2012|rsssf:Seawall United:2009". A nota da RSSSF ("Seawall FC were formerly called Pouderoyen FC") está no docstring e no relatório de 2009/10.
- GUY1-002: D-100 A: o clube de Bartica passou a se chamar "Beacons (Bartica)" (CLUBES, REGRAS e clube() em clubes_guy.py). O "YSM Beacons" do NBIC 1998 ficou com o de Bartica, e a dúvida está na observação da edição 1998 (OBS_EDICAO em explicacoes.py) e no relatório. O Beacon FC de Georgetown não mudou.
- GUY1-003: Resolvido pelo código comum, sem mexer na liga. Na reimportação, em 1995/96, Uitvlugt x Pele FC (21/01/1996) virou W.O. para o Pele, Cougars x Uitvlugt (19/02/1996) virou W.O. para o Uitvlugt, os dois com a nota inteira, e o Uitvlugt 1-3 Pele de 11/02 perdeu a nota "jogo repetido".
- GUY1-004: O comum não juntava estas notas porque a continuação vem ao lado da data "[Oct 27]" ou dos autores. Pus a nota inteira na linha do jogo com CONSERTA_TEXTO (guyana01:414-417 e guyana2019:71-74, em explicacoes.py). Em 2000/01, Topp XX x Beacon continua "awd" sem gols (derrota para os dois) por um CORRIGE: sem ele, a nota inteira viraria W.O. para o Beacon. Em 2019, GDF 2-1 Victoria Kings ficou com a nota inteira, e os 3 autores dos gols passaram a ser lidos. Em ler_rsssf.py, a função nova _nao_compareceu faz "n/p" com "[X dns]" virar W.O. para o outro lado: Milerock x Santos (05/12/2000) agora é W.O. para o Milerock.
- GUY1-005: Em coleta/guy-1/conferir.py, eh_mata() aceita "Final" só como palavra inteira, além de "Finalíssima". O Finale de 2015/16 passou a liga/pontos_corridos em fases.csv, e o formato da edição ficou "pontos corridos + mata-mata + pontos corridos + mata-mata" (os dois torneios). Não há outra fase da liga que comece por "Final...".
- GUY1-006: Em importar.py, PRIMEIRA_FASE_MATA = {"1992", "1998"}: em 1992 a Primeira fase virou mata_mata/jogo_unico e em 1998 mata_mata/ida_volta, e as duas edições ficaram com o formato "mata-mata". Em 1994/95 e 1995/96 os grupos A e B entraram como nota (EXPLICACOES e OBS_EDICAO), não nos jogos: a página dá só o topo das tabelas, e em 1994/95 os jogos nem formam dois grupos fechados (Pouderoyen 4-1 Botafogo junta os dois lados).
- GUY1-007: TOPS e TOPS_FONTE em importar.py com as duas temporadas que têm duas fontes (D-75): 2000/01 Matthew Pollard (Netrockers), 16 gols, e 2019 Delon Lanferman (Den Amstel), 9 gols, os dois conferidos nas páginas da RSSSF. artilheiros.csv tinha 0 linhas e agora tem 2.
- GUY1-008: 2010 e 2016/17 continuam sem marca de rebaixado. A nota de que a Wikipédia en marca e a RSSSF não ("replaced" na página de 2017/18) está em EXPLICACOES e na observação da edição (OBS_EDICAO).
- GUY1-009: A observação do Paradise em 2000/01 agora é "pontos da tabela com (?) na RSSSF; a conta V/E/D dá 23 (não é punição)" (MOTIVO_AJUSTE em explicacoes.py, lido em importar.py); o ajuste de -1 fica. A dúvida "[15 2 5 47?]" de Victoria Kings e Camptown entrou na observação da edição e no relatório.
- GUY1-010: A classificação curta fica (D-37). O importar.py agora conta, nas edições com tabela parcial, os clubes com jogos fora da classificação e põe isso na observação da edição: 1991/92 com 1 (Pele FC), 1994/95 com 8 e 1995/96 com 7, com os nomes.
- GUY1-011: Em edicoes.py, o nome_oficial de 2009/10 passou a "GFF Super League 2009"; o rótulo 2009/10 fica, com uma nota na observação.
- GUY1-012: Em clubes_guy.py, a cidade do Den Amstel passou de "Pouderoyen" para "Den Amstel" (região Essequibo Islands-West Demerara).
- GUY1-013 (não feito): O texto "menos jogos que o esperado" e o hash do último commit vêm de coleta/comum-concacaf/documentar.py e da ficha em coleta/comum-concacaf/documentacao/guy-1.md, que não posso mexer. O conserto é o mesmo do DOM1-015 no documentar.py, mais regerar a ficha depois do commit.
- Números: Edições 22 -> 22 e jogos 1.036 -> 1.036, sem mudança. Clubes 45 -> 44: o Pouderoyen juntou-se ao Seawall United (D-99), e o \"YSM Beacons\" virou \"Beacons (Bartica)\" (no teste de carga: 1 clube novo, 2 apagados). Gols com autor 469 -> 472 (os 3 de GDF 2-1 Victoria Kings em 2019, que a nota cortada escondia). Artilheiros 0 -> 2 (2000/01 e 2019). Em 2000/01, Milerock x Santos passou de n/p para W.O.; a classificação é a tabela publicada e não muda.

**`pur-1`** (pur-1: 90 edições, 1228 jogos, 4 clubes novos -> OK (conferência: 0 clube(s) fora da classificação, 11 linha(s) de tabela não lidas, todas de outras competições das páginas: Liga Mayor p-rico02, LMFN p-rico05, Segunda p-rico08))

- PUR1-001: 2010 (D-117 A): a p-rico2010 entra como a edição 2010, com 31 jogos (grupos A e B com tabela, semifinais de ida e volta, 3º lugar, final River Plate 1-0 e 2-0 Islanders). Vice é o Puerto Rico Islanders (clube novo, Bayamón). Fajardo FC também entra como clube novo, separado do Atlético Fajardo de 2016. As 2 tabelas de grupo conferem com os jogos. Arquivos: edicoes.py (_PAGINAS; saiu o insert com _SO_CAMPEAO), clubes_pur.py (Islanders, Fajardo FC, "Huracán FC", "Puerto Rico United SC"/"United" em 2010), ler_rsssf.py (grupo do título vale para as tabelas) e conferir.py (tabela de grupo não é mais tomada como parcial).
- PUR1-002: D-118 A: criei as edições 1982 (Brujos de Guayama) e 1990 (Guayama Cruz Azul), só com o campeão (Guayama FC). A fonte e a observação são do futbolboricua e da Wikipédia en. Em 1994 fica o Don Bosco, com a nota do "Rafael Santiago" das Wikipédias. Arquivos: edicoes.py (_FORA_DA_LISTA, nota de 1994), explicacoes.py e importar.py (fonte da linha).
- PUR1-003: D-119 A: o San Juan FC de 1915 e 1920 passa ao Real San Juan FC, com o nome de época "rsssf:San Juan FC:1915-1920" (5 títulos). Saiu o cadastro "San Juan FC (1915–1920)" (clubes_pur.py).
- PUR1-004: D-120 A: Interguayamés FC, Atlético Guayamés, Brujos de Guayama e Guayama Cruz Azul passam ao Guayama FC, com os nomes de época (1964, 1976-77, 1982-87, 1990) em nomes_fonte: 11 títulos. Saíram 3 cadastros (clubes_pur.py). O importar.py agora grava os nomes da lista de campeões como rsssf:<texto da lista>, e não mais como wikipedia:<nome de exibição>, também nos clubes que têm jogos.
- PUR1-005: D-121 A: os Vaqueros de Bayamón (2005) passam ao Bayamón FC, com o nome de época "rsssf:Vaqueros:2005" (clubes_pur.py).
- PUR1-006: D-122 A: o "Guaynabo" do Apertura 2023 (7 jogos e a linha da tabela) vai para o Guaynabo Gol. A regra de 2023 fica antes da do Guaynabo FC, que segue com 2024 Clausura e 2026 (clubes_pur.py). Nota na edição (explicacoes.py).
- PUR1-007: 1998/99: vice Academia Quintana (VICES_PAGINA) e 3 pontos por vitória (edicoes.pontos_vitoria). A classificação traz o 1º e o 2º com os pontos do topo da tabela final, 36 e 33 (PONTOS_PAGINA em ler_rsssf.py). Os outros 7 ficam fora, pela D-38.
- PUR1-008: 2016: a classificação tem os 14 clubes. Campeão e vice da final ficam no topo; os outros vêm pela soma das tabelas do Apertura e do Clausura (pontos, saldo, gols pró), com a fonte "soma das tabelas publicadas". Nota sobre o Apertura que não fecha e sobre a Wikipédia (Mayagüez e Ballista). Arquivos: explicacoes.SOMA_TABELAS e importar.classificacao.
- PUR1-009: 2000/01: gols pró e contra vazios na classificação (explicacoes.GOLS_FORA, importar.classificacao), com observação na edição. A tabela publicada guarda o que a página escreve. 1999/00 ganhou a nota da página (276 x 286, GD -10).
- PUR1-010: 2005: os 15 jogos e as 8 linhas das tabelas agora estão nos grupos 1 e 2 (o fases.csv dá "2 grupos"). Os 4 jogos de "Rounds 1-2" ficaram sem rodada (as rodadas 3 e 4 do grupo 2 seguem certas). A rodada 1 do grupo 1 "[Oct 23; inferred]" fica sem data (CONSERTA_TEXTO p-rico05:179). Arquivos: ler_rsssf.py e explicacoes.py.
- PUR1-011: 2025 Apertura: troquei o mando dos dois DS Edusoccer x San Juan FC (CONSERTA_TEXTO p-rico2026:38 e :119). Agora 10/08 é San Juan 2-2 Edusoccer e 04/10 é Edusoccer 3-2 San Juan. Nota na edição. O de 13/09 (uma fonte só) fica como está.
- PUR1-012: 2011: "Match Against Fourth Place" vira Quartas de final e "Match Against Third Place" vira Semifinal, as duas como mata-mata (FASES em ler_rsssf.py). 2023 Clausura: o "Round 1" do Playoff Stage vira "Quarterfinals" (CONSERTA_TEXTO p-rico2023:172) e passa a Quartas de final, mata-mata de jogo único. A classificação não muda.
- PUR1-013: Feita só a parte do relatório: em docs/coleta/pur-1.md (importar.relatorio) o texto é "Pontos: 2 por vitória até 1999/00 (1998/99 com 3); 3 de 2000/01 em diante". Contagem de edições, 2010 e identidades também atualizadas, e a observação do competicao.json (90 edições). A ficha fica para o agente principal (ver nao_feitos).
- PUR1-014: "2024" virou "2024 Apertura" e "2025" virou "2025 Clausura" (temporada e nome_oficial). Arquivos: edicoes._PAGINAS e ler_rsssf.RENOMEIA, que traduz as chaves da lista de campeões. Nota em cada edição.
- PUR1-015: O nome de exibição passa a "Millonarios FC". A grafia da lista fica como nome da fonte: rsssf:Millionarios FC:1959 (clubes_pur.py).
- PUR1-016: Don Bosco (Porto Rico): cidade e região San Juan (clubes_pur.py).
- PUR1-017: D-123 A: cadastro próprio "CF Maunabo" para o "Club de Fútbol (Maunabo)" de 2001/02, que é o 4º, com 14 jogos. Mudei a regra e o caso especial em clube() (clubes_pur.py). Os Leones de Maunabo ficam com 2013 e 2015.
- PUR1-018: 2026 Apertura: o 5-0 dado fica como está. A observação do jogo e a explicação da edição dizem que o transfermarkt dá 3-0 e a Wikipédia en dá 2-3 de campo (explicacoes.OBS_JOGO e importar.gravar).
- PUR1-019: 2014: o "FC Leones (Ponce)" fica no Leones FC de Ponce. A dúvida (a Wikipédia en liga o time ao Leones de Maunabo) está na observação da edição (explicacoes.OBS_EDICAO, que agora entra no edicoes.csv) e no relatório.
- PUR1-013 (parte da ficha) (não feito): Separar "menos" de "mais" jogos na ficha ("2013 (79 de 78)") é no coleta/comum-concacaf/documentar.py, código comum que eu não posso tocar. Fica para o agente principal.
- Números: pur-1: edições 88 -> 90 (1982 e 1990 pela D-118). Jogos 1197 -> 1228 (os 31 da Supercopa DirecTV 2010, D-117). Clubes no clubes.csv 80 -> 78. Saíram 5 cadastros juntados pela D-119 a D-121: San Juan FC (1915–1920), Interguayamés FC, Atlético Guayamés, Brujos de Guayama, Vaqueros de Bayamón. Entraram 3: CF Maunabo (D-123), Puerto Rico Islanders e Fajardo FC (2010). Millionarios FC foi renomeado Millonarios FC. Na carga: 4 clubes novos e 6 apagados do teste (os cadastros que saíram).

**`cub-1`** (cub-1: 107 edições, 3729 jogos, 7 clubes novos -> OK)

- CUB1-001: 1980: coleta/cub-1/ler_rsssf.py (linhas) passa a ler a posição empatada '=8.'. Ficou 8º Guantánamo (ganhou o desempate por W.O.) e 9º Santiago de Cuba, e Holguín, Sancti Spíritus, Matanzas, Ciego de Ávila e Granma em 10º a 14º. Todos com a fonte RSSSF (cuba80); antes 'calculada'.
- CUB1-002: explicacoes.REBAIXADOS_OUTRAS_FONTES agora aceita lista e o importar.py aplica cada item. Marquei 1980: os 6 de baixo, com a nota da reestruturação (D-113). 1982: Matanzas, que perdeu o Promotion/Relegation Playoff. 2009/10: os 8 'Ascenso' e o Santiago de Cuba, que perdeu a repescagem de dez/2010 (cuba2011). O Cienfuegos de 2009/10 ganhou a nota de que voltou pela repescagem (NOTAS_CLASSIFICACAO). São 16 marcas: segui o recado de 16/12, que inclui o Santiago.
- CUB1-003: 2025 (importar.py, NIVEL_FASE): Clausura 2, Disputa do 3º lugar do Clausura 4, Final do Clausura 6, Repescagem 1. Agora: 3º Guantánamo, 4º Villa Clara, 5º Cienfuegos, 6º Las Tunas, 7º Ciego de Ávila, 8º Artemisa (perdedores do Play-In) e depois o Apertura. 2022 e 2023 não mudaram.
- CUB1-004: 2002/03: 3º Cienfuegos e 4º Pinar del Río, com a nota da página. É um passo geral novo no importar.py (_fim): o 3º da coluna 'Third' da lista (ler_rsssf.terceiros) sobe para o 3º lugar quando está mais abaixo.
- CUB1-005: importar.py, SOMA_TABELAS/_soma_tabelas. Em 1999/00, 2000/01 e 2001/02 a classificação é a soma das tabelas publicadas (grupos da 1ª fase + 2ª fase) mais os jogos de semifinal, 3º lugar e final. O ajuste são os pontos dos pênaltis. Ordem pela D-02: final, semifinalistas (3º da lista antes), resto da 2ª fase na ordem da tabela, eliminados da 1ª fase por pontos/saldo/gols. Ex.: 2000/01 La Habana 36 jogos e 76 pts, Granma 11º, Provincia 16º. Em 2003: tabela da 2ª fase + fase final; os 6 eliminados na 1ª fase ficam com o que a tabela do grupo dá (quase só pontos).
- CUB1-006: Nota de várias linhas na coluna da direita (ler_rsssf._nota_em_coluna). A continuação volta para o jogo da nota e sai do jogo, título ou linha de autores de baixo. Em 2003 o Ciego de Ávila 3-0 Santiago de Cuba volta a ser normal e o Matanzas x Cienfuegos fica 0-3 dado. Em 2004/05 o Sancti Spíritus 1-1 Santiago de Cuba (01/09) volta a valer e o 1-2 de 04/09 perde o 'jogo repetido'. Também consertou notas em 1927, 2001/02, 2007/08, 2008/09, 2010/11, 2013, 2014, 2022, 2023 e 2025. Tirei de TABELAS_FORA a 2ª fase de 2003 e as tabelas do Sancti Spíritus de 2004/05: as duas fecham com os jogos agora.
- CUB1-007: explicacoes.CORRIGE com W.O. para o lado da nota: 1980 Guantánamo w/o Santiago; em 2001/02 Holguín, Sancti Spíritus, Cienfuegos (2 jogos) e Industriales. Os 2 jogos de 2003 (La Habana x Camagüey e Matanzas x Cienfuegos) ficam 0-3 dados pelo conserto do CUB1-006.
- CUB1-008: edicoes.py (Edicao.pontos_vitoria): 3 pontos por vitória de 1997 em diante. Em 1998 o ajuste fica 0 (Villa Clara 11-3-1 = 36). Em 1997 o Villa Clara tem 26 pontos, mais que os 20 possíveis com 2 por vitória.
- CUB1-009: Grupos gravados nos jogos (ler_rsssf.tabelas_texto guarda o título de cima de 'Final Table:'; conferir.preparar lê os grupos também pelos títulos da página e marca jogo entre grupos como interzonal; nome sem 'Grupo', ex. 'A', 'Ocidental'). Ganharam grupo: 1999/00 a 2004/05, 2013, 2017, 2018, 2019, 2022, 2023 e 2025 (Apertura). Em 2007/08 a 2009/10 todos jogam contra todos (30 jogos cada): o grupo fica só nas tabelas e os jogos seguem sem grupo, de propósito.
- CUB1-010: 1998: 'Hexagonal final' (liga) e Final, antes 'Quartas de final'. 1999/00 e 2000/01: 'Third Place Matches' viram 'Disputa do 3º lugar'. 2013: 'Primeira fase' (grupos) e 'Segunda fase'. 2025: a ordem do pacote fica Apertura, Repescagem, Final do Apertura, Clausura, 3º lugar, Final (ORDEM_FASES).
- CUB1-011: ler_rsssf.VICES_PAGINA ganhou os vices e a fonte diz como cada página dá o vice (VICES_COMO): 1931 e 1933 Real Iberia, 1941 CD Centro Gallego, 1948 Deportivo España (Cuba), 1949 Juventud Social Ceiba (clube novo).
- CUB1-012: 3º da lista (cubachamp, coluna Third) em 1978/79 a 1996, sem números. 1997: as 6 linhas do hexagonal só com os pontos (SO_PONTOS). 1956: Deportivo Minas e Juventud Católica de Placetas empatados em 3º (D-02).
- CUB1-013: importar.TOPS com as 10 temporadas que têm duas fontes (página da RSSSF + Wikipédia es): 1982, 1999/00, 2000/01, 2001/02, 2002/03, 2003, 2004/05, 2006, 2009/10, 2014. Tirei a contagem dos gols com autor: as 7 linhas de uma fonte só saíram.
- CUB1-014: D-109 A (clubes_cub.py): 'La Habana'/'Habana' de 1962 a 1977 vira o clube novo 'Habana (seleção provincial)', com os títulos de 1965, 1966 e 1967. O La Habana FC fica só com 1916.
- CUB1-015: D-110 A (clubes_cub.py): o Azucareros de 2004/05 vira o clube novo 'Azucareros (2004)'. 'Azucareros (Cuba)' fica de 1960 a 1980.
- CUB1-016: D-111 A (clubes_cub.py): 'Industriales' fica de 1960 a 1977 (títulos de 1963, 64, 72 e 73). O de 1999/00 a 2009/10 vira o clube novo 'Industriales (1999)'.
- CUB1-017: D-112 A (edicoes.py): os campeões ficam e as observações de 1913, 1914, 1916, 1918 e 1930 ganham a nota [Pra 13] da lista ('championship leader').
- CUB1-018: edicoes.py: 1912 entra com os 5 jogos da cuba12 e a observação certa; a tabela de depois da 2ª rodada fica fora. Clube novo Euskeria SC. 1948 com a tabela final da cuba48 (6 clubes; Deportivo España (Cuba) e Universidad de La Habana novos; 'Hispano' = CD Hispano-América) e a nota do desempate. 1934 com a nota da tabela parcial.
- CUB1-019: autores.eh_autores ignora o subtítulo '[Grupo C vs Grupo D]'. O falso autor do Pinar del Río 0-1 Matanzas de 1999/00 saiu.
- CUB1-020: Só a parte da cub-1 (edicoes.py): a observação de pontuação de 2000/01 a 2002/03 cita a página de cada temporada, e não só '(RSSSF cuba00)'. Os textos da ficha ficam para o documentar.py (ver nao_feitos).
- CUB1-009 (2007/08 a 2009/10) (não é erro): Nas três temporadas os 16 clubes jogam todos contra todos: 240 jogos, 30 por clube, e todos os 120 pares se enfrentam. Os grupos (Zona/Llave A-D, Grupo A-D) servem só para a classificação; cuba2010: '4 group winners and best 4 other clubs overall qualify'. Por isso os grupos ficam nas tabelas publicadas e os jogos seguem sem grupo.
- CUB1-020 (parte da ficha) (não feito): 'menos jogos que o esperado' (são jogos a mais em 2008/09, 2009/10, 2015 e 2016) e 'No banco: ainda não' / 'pacote ainda não commitado' saem de coleta/comum-concacaf/documentar.py, que não posso mexer. É o mesmo defeito do DOM1-015 e do GUY1-013. Depois, regerar a ficha.
- CUB1-011 (1912 e 1925) (não feito): Os vices de 1912 (SC Hatüey) e 1925 (CD Hispano-América) só aparecem na Wikipédia es. A página da RSSSF não dá: sem 2ª fonte, ficam sem vice, como a revisão pede.
- CUB1-013 (outras temporadas) (não feito): Não baixei a cubatops.html. Sem duas fontes que se conferem, as temporadas ficam sem artilheiro. 2007/08 tem RSSSF 22 = en 22, mas a es dá 21, e a revisão não a pôs entre as 10: deixei de fora. 2005/06, 2008/09 e 2012 têm só es + en.
- Números: cub-1: edições 107 -> 107; jogos 3724 -> 3729 (os 5 jogos de 1912 da cuba12, CUB1-018); clubes 48 -> 55: Habana (seleção provincial), Azucareros (2004) e Industriales (1999), separados pelas D-109 a D-111; Euskeria SC, Deportivo España (Cuba), Universidad de La Habana e Juventud Social Ceiba, novos de 1912, 1948 e 1949. Outros números: linhas de classificação 493 -> 525 (3º da lista, 1997, 1948, 1912, vices, 1956); artilheiros 7 -> 11; gols com autor 3459 -> 3460.

**`lca-1`** (lca-1: 26 edições, 536 jogos, 1 clubes novos -> OK)

- LCA1-001 (2010): 2010 completada pela D-02 (D-134 A): do 1º ao 4º pelo mata-mata, como estava; do 5º ao 8º os eliminados na 1ª fase pela tabela de 23/08 (Rovers United 9, Challengers 7, Roots Alley Ballers 3, GSYO 1), com os números dela, a fonte 'tabela parcial' e uma nota. Roots Alley Ballers e GSYO agora saem rebaixados pela linha 'Relegated: Roots Alley Ballers FC, GSYO FC' (o código comum já lia a linha; faltava o clube estar na classificação). Arquivos: explicacoes.ELIMINADOS_TABELA e importar.py, no ramo ORDEM_POR_FASE.
- LCA1-002: Artilheiro de 2021: Sherwin Simon, Northern United (Santa Lúcia), 7 gols, fonte 'RSSSF (stlucia2021) e Wikipédia en'. 2018 fica fora pela D-75, com a divergência na observação da edição (RSSSF 6 e 6, Wikipédia 7 e 6). Arquivos: importar.py (TOPS e TOPS_FONTE) e edicoes.py.
- LCA1-003: A contagem dos gols com autor só vale em edição com todos os jogos (não incompleta e jogos = esperados). Sai o Teran John de 2017. Arquivo: importar.py.
- LCA1-004: Orion vira 'Orion (Santa Lúcia)' (regra e CLUBES em clubes_lca.py, mais a nota dos homônimos no começo do arquivo).
- LCA1-005: 2003/04: saem as cópias do bloco '[date unknown]' (stlucia03:74 Orion 3-0 Pakis e :75 Northern United 4-0 Nyabinghi), porque ficam as primeiras (:57 e :58). O 1-1 VSADC x Pioneers sem data (:76) fica, com a observação 'pode ser repetição do Pioneers 1-1 VSADC de 19/11/2003 ou de 03/12/2003'. Arquivo: explicacoes.CORRIGE. Campeão e classificação não mudam.
- LCA1-006: Os dois Platinum continuam separados (D-133 A), cada um com a divergência das fontes na nova coluna 'observacao' do clubes.csv. O carregador já lê essa coluna. Arquivos: clubes_lca.OBS_CLUBE e importar.py.
- LCA1-008: 2016, Platinum FC n/p Ciceron Seagulls [Ciceron dns]: vira W.O. para o Platinum FC, sem placar (CORRIGE esp wo_m).
- LCA1-009: O texto do ajuste de 2000 e 2005/06 passa a ser 'empate com gols vale 2 pontos e 0-0 vale 1 (o ajuste é a diferença para 3-1-0)'. Saiu '(a classificação é a tabela publicada)' da observação de 2003/04, porque ali a classificação é só o campeão. Em 1999 entrou a nota da pontuação presumida pela RSSSF ('it is assumed score draws gave 2 points to both teams'). Arquivos: importar.py e edicoes.py.
- LCA1-010: Novo _sem_rodada() em ler_rsssf.py. 'Round ?' zera a rodada até o próximo 'Round N', e um bloco de data depois de rodada com a data no título e sem jogo não herda a rodada. Ficaram sem rodada os 7 jogos de 2011 (de 11/09 a 25/09) e os 6 de 2016 (do '[date unknown]' a 14/12). As outras edições não mudaram.
- LCA1-011: 2011, rodada 4 ('[Jul 9-10]'): com o código comum novo os 4 jogos tinham ficado sem data. Entraram as datas da Wikipédia en, 09/07 para Northern United x Pakis e VSADC x Challengers e 10/07 para Big Players x Square United e Lancers x Rovers United, com a nota da fonte. A nota do intervalo sai. CORRIGE agora aceita 'data' (conferir.py).
- LCA1-012: 2016: os dois jogos de 14/12 ficam com a data da RSSSF e levam na observação a divergência da Wikipédia en (fim em 08/12; Platinum 3-0 RV Juniors em 08/12). CORRIGE agora aceita 'obs'.
- LCA1-013: 2017: Ti Rocher e VSADC os dois em 3º, com posição repetida e nota. O Young Roots fica sem marca de rebaixado, com a nota 'abaixo da linha de corte... a página não diz Relegated'. Arquivos: importar.py (posição dividida da página) e explicacoes.NOTAS_CLASSIFICACAO.
- LCA1-014: 2002: o jogo Northern United 3-1 Challengers foi para a fase 'Primeira fase', grupo 'B', e o fases.csv dá 'grupos' com 2 grupos. Arquivos: CORRIGE fase, explicacoes.GRUPO_DO_JOGO e NUM_GRUPOS, conferir.py e importar.py.
- LCA1-015: Cidades preenchidas: 1987 All Starz e Allez (Anse La Raye), B1 FC (Marchand), T-Valley FC (Bois Dinde Jacmel) e Fire Strikers (Desruisseaux), pela stluciafound no cache do revisor; GMC United (Gros Islet) e Knights SC (Vieux Fort), pela stlucia2019; Victory Eagles SC (Vieux Fort), pela Wikipédia en. El Niños, Juventus e Ti Rocher ficam vazias. Arquivo: clubes_lca.py.
- regressão bt/lt (2003/04): Com o código comum novo, a nota 'bt' passou a vir junto com 'data entre ...', e o GSYO x VSADC de 15-16/11/2003 saía como 'W.O.: ...; bt; ...'. O importar.py agora reconhece o 'bt'/'lt' no começo da nota (_so_vencedor, _nota_jogo) e volta a escrever 'vitória do GSYO sem placar conhecido', com a nota do intervalo. O código do resultado continua 'wo' (isso é o LCA1-007).
- 2 jogos de 2003/04 sem data: Conferido: são o stlucia03:57 e o :58 (bloco '[Nov 29,30]'). Perderam o 29/11 porque o código comum novo deixa sem data o jogo de intervalo e escreve 'data entre 29/11/2003 e 30/11/2003' na nota. Está certo pela regra nova. O :33 a :35 ('[date unknown]') já não tinham data no git.
- LCA1-007 (não feito): bt/lt gravado como W.O.: depende do código novo de resultado 'vitória sem placar' do agente 1, como mandado. Só consertei a regressão do texto (ver 'feitos').
- LCA1-001 (2016) (não feito): A D-134 A manda Ciceron Seagulls e Rovers United 'sem posição, na lista embaixo da D-38, com a marca de rebaixado'. O pacote não tem como dizer isso: no esquema, classificacao_final.posicao é NOT NULL. No gerador, a lista embaixo sai só dos clubes com jogo e sem linha na classificação, e o 'rebaixado' sai só de linha da classificação. Nem a RSSSF nem a Wikipédia en ('It is unknown who finished 4th through 8th') dão posição, e inventar 7º e 8º seria inventar dado. Por isso os dois rebaixados ficaram na observação da edição de 2016 e no relatório. O Ciceron já aparece na lista da D-38, porque tem jogo. O Rovers United não aparece, porque só tem jogos sem placar. Falta o agente 1 aceitar linha sem posição (ou uma lista de rebaixados da edição) no carregador ou no painel.
- Números: Edições: 26, sem mudança. Jogos: 538 -> 536, porque saíram as duas cópias de 2003/04 do LCA1-005 (2003/04: 26 -> 24 jogos, 73 -> 66 gols). Clubes: 52, sem mudança. O 'Orion' virou 'Orion (Santa Lúcia)', e por isso o testar_carga dá '1 clubes novos'. Na classificação de 2010 entraram 4 linhas (5º ao 8º), e a de 2017 tem o 3º repetido. Artilheiros: sai 2017 (Teran John) e entra 2021 (Sherwin Simon, 7).

**`atg-1`** (atg-1: 53 edições, 2433 jogos, 0 clubes novos -> OK)

- ATG1-001: Agora há 10 rebaixados a mais. 1997/98: Swamp e Hoppers entram nas linhas feitas à mão (LINHAS_A_MAO, em explicacoes.py), 9º e 10º, com "Relegated". 1998/99: Attackers e Glanvilles, 9º e 10º, com nota de que a página não dá a ordem entre os dois. 1999/00: o código comum já marca o Liberta; o Bassa fica sem a marca, com a nota da Qualifying Playoff 2000 (NAO_REBAIXADOS, que agora aceita lista). 2002/03: Freemansville, Villa Lions, Liberta e Lion Hill, e 2022/23: Liberta 16º ("the bottom-2"), pela REBAIXADOS_OUTRAS_FONTES, que agora aceita lista por temporada. O código está em importar.py.
- ATG1-002: Celtics passa a ser o mesmo clube que o Smitty (D-137 A). A regra (gold)?smitty( celtic)?|celtics aponta para "Smitty" em clubes_atg.py. O clubes.csv guarda os nomes de época Goldsmitty:2009, Smitty:2010, Celtics:2012 e o nome do ogol, Goldsmitty Celtic.
- ATG1-003: Villa Lions e Aston Villa viraram um clube só, "Aston Villa (Antígua)", de St. John's (D-138 a A). O Aston Villa de 1974/75 fica no mesmo clube (D-138 b A), com a dúvida explicada no relatório de 1974/75. Os nomes de época são Villa Lions FC (1983), Villa Lions, Villa e Aston Villa. Arquivo: clubes_atg.py.
- ATG1-004: Classificação de 1997/98 refeita à mão, com as posições da página: Empire, English Harbour (J 18, 29 pts), SAP, Bassa, Swamp 9º (18 J, 17 pts) e Hoppers 10º (16 J, 8 pts). Parham, Liberta, Glanvilles e Old Road ficam na lista de quem jogou fora da classificação (D-38). Arquivos: explicacoes.LINHAS_A_MAO e importar.py.
- ATG1-005: 1999/00 agora sai igual à sugestão, depois dos consertos ATG1-006 e 007: Empire 18 J 14-4-0 34-9 46 pts; English Harbour 18 J 8-4-6 16-23 28; Jennings 16 J 5-6-5 21; Parham 16 J 5-5-6 20. As tabelas dos grupos fecham: 3 conferidas e 0 divergentes, antes 1 e 2.
- ATG1-006: Os 15 jogos "drw" entram como "emp", sem placar (7 em 1999/00, 5 em 2000/01, 1 em 2001/02, 2 em 2002/03), com a observação "empate sem placar conhecido (a página diz só drw)". O leitor (ler_rsssf.py, linhas() e ler()) passa a reconhecer o drw; a soma de conferir.py conta o empate sem gols; importar.py grava o "emp". 2002/03 passou a fechar (antes tinha 1 tabela divergente).
- ATG1-007: 1998/99: o Parham ganha 2-0 do Liberta por decisão fora de campo. Bastou consertar o erro de digitação "awraded" com CONSERTA_TEXTO, na linha 35 da antig99. 1999/00: virou W.O. do Parham (CORRIGE antig00:143 com esp wo_m), como a tabela do grupo B conta.
- ATG1-008: 23 entradas de CONSERTA_TEXTO juntam as notas que continuam em outra linha. Elas estão nas páginas antig99, antig00, antig05, antig07, antig09, antig2011, antig2015 e antig2017. Os 5 jogos que levavam pedaço de nota de outro jogo ficaram limpos, as 8 notas cortadas estão completas, e os 3 jogos de 2014/15 voltaram a 25/01. Com isso, 7 autores de gol a mais de 2010/11 passaram a ser lidos.
- ATG1-009: 2011/12 agora tem os 90 jogos do ogol (D-139 A), tirados do cache 40804.json pela função jogos_ogol do importar.py; a edição ganhou o campo jogos_ogol em edicoes.py. Cada jogo tem fonte "ogol" e só o placar; a data e a rodada do ogol ficam na observação. A classificação continua a tabela da RSSSF. A diferença de 1 gol em All Saints United, Willikies e Empire está na observação da edição e no relatório. Formato "pontos corridos", fontes "RSSSF; ogol".
- ATG1-010: Entraram: o vice de 1983, Empire (VICES_LISTA, nota [*4] da lista); o Tryum 3º em 1984/85; e o Tryum 9º, rebaixado, em 1985/86 (LINHAS_A_MAO). Os rebaixados de 1983/84 (Empire) e 1994/95 (Tryum) ficaram só na observação da edição: veja nao_feitos.
- ATG1-011: Gravados os 7 artilheiros que as duas fontes confirmam, com a grafia da Wikipédia en; a grafia da RSSSF vai na fonte. São 2000/01 e 2001/02 Conrad Whyte, 2002/03 Rackley Thomas, 2004/05 Peter Byers, 2006/07 Ranjae Christian, 2008/09 Stefan Smith e 2024/25 Raheem Deterville. Ficam em TOPS e TOPS_FONTE, no importar.py.
- ATG1-012: De 2022/23 a 2024/25, os jogos depois do título "Final Stage" viram a "Fase final", com o grupo da página: 4, 3 e 2 grupos. A mudança está em FASE_FINAL_STAGE (ler_rsssf.py) e em preparar() (conferir.py), que agora mantém o grupo nessa fase. A classificação continua a Overall Final Table e não mudou. O total de jogos esperados é a soma da tabela geral.
- ATG1-013: Conferido: o código comum já deixa sem data os jogos de intervalo, com a nota "data entre ...", em 1997/98 e 2001/02. Faltava a rodada, e acrescentei SEM_RODADA (explicacoes.py, aplicado em ler()). Ficam sem rodada os 9 jogos de 1997/98 depois da 12ª rodada e, em 2001/02, os de dezembro depois da "Round 15?" e os de depois da "Round 18?".
- ATG1-014: A linha "Parham Ppd English Harbour" deixou de ser lida como nome de grupo: tabelas_texto, em ler_rsssf.py, agora descarta como grupo as linhas com ppd, awd, n/p ou bye. A tabela de 1997/98 ficou sem grupo. O jogo adiado fica de fora, com nota no relatório.
- ATG1-015: O clubes.csv agora usa o rótulo rsssf com o nome da lista: rsssf:Arsenal:1962, rsssf:J and J Construction:1989, Atomic, Liberta FC e Villa Lions FC. Os nomes das tabelas e da lista agora valem também para os clubes que jogaram, e a cidade entre parênteses sai do nome. A mudança está em gravar(), no importar.py.
- ATG1-016: Cidades preenchidas em clubes_atg.py: Swamp = Old Road, West Ham (Antígua) = Point, Aston Villa (Antígua) = St. John's.
- ATG1-017: Na parte da liga: pontos por vitória ficam vazios (desconhecido) nas edições só com o campeão, no edicoes.csv. O texto "Pontos" do relatório foi corrigido. Em 2019/20, a "Table at abandonment" passou a ser a tabela final (TABELAS_FINAIS): a classificação tem fonte "RSSSF (antig2020)" e a tabela conta como conferida (1). O que é da ficha (documentar.py) fica em nao_feitos e textos_para_docs.
- ATG1-019: 2000/01 continua sem a marca para Police e Lion Hill (D-140 A). A contradição entre a antig01 e a antig02 foi para a observação da edição (edicoes.py) e para o relatório.
- ATG1-020: Fica o 4-2 da RSSSF. O jogo SAP x Urlings (antig2015:120) ganhou a observação da divergência com o ogol e a en, que dão 3-2, e de que falta uma 3ª fonte. Para isso o CORRIGE agora aceita obs_extra.
- ATG1-010 (parte) (não feito): Empire em 1983/84 e Tryum em 1994/95 caíram, mas as fontes não dão a posição nem o número de clubes, e o banco exige posição (NOT NULL). Pôr os dois numa posição qualquer seria inventar; na posição 2, o Empire viraria vice. Ficaram só na observação da edição e no relatório.
- ATG1-017 (parte) (não feito): A ficha (coleta/comum-concacaf/documentacao/atg-1.md) é gerada pelo documentar.py, que é comum. Itens dela: "No banco: ainda não", o commit, "edições com menos jogos" listando edições com jogos a mais e "Fases e grupos só 1999/00". Precisa regerar a ficha e ajustar o documentar.py.
- ATG1-018 (não feito): Cabe ao banco-painel (quem_corrige): baixar a bandeira ag.png e carregar os escudos. Detalhe: com as junções, Celtics e Villa Lions somem do banco (o testar_carga apagou 2 clubes) e o escudo vai para Smitty e Aston Villa (Antígua).
- Números: atg-1: edições 53 -> 53; jogos 2328 -> 2433; clubes 48 -> 46. - Jogos, +105: +90 de 2011/12 (ogol, D-139) e +15 empates \"drw\" (ATG1-006). - Clubes, -2: Celtics entrou no Smitty (D-137) e Villa Lions no Aston Villa (Antígua) (D-138). - Artilheiros: 0 -> 7. - Conferência: 1999/00 passou a 3 tabelas ok e 0 divergentes (antes 1 e 2). 2002/03 passou a 1 e 0 (antes 0 e 1). 2019/20 passou a 1 tabela conferida.

**`vin-1`** (vin-1: 18 edições, 839 jogos, 1 clubes novos -> OK)

- VIN1-001: D-143 A aplicada. 2003/04 é agora a Guinness National Club Championship 2004, só com a final: Samba 1-0 Hope International, 30/04/2004, Victoria Park, gol de Bevan Burgin aos 15 min, fonte Searchlight (EXTRAS em explicacoes.py). Campeão Samba, vice Hope. 2004/05 é a 1ª National League: a tabela final da stvin06, a grade do 1º turno e os 9 jogos do System 3 da stvin03, com o ano corrigido (2º trecho em edicoes.py) e sem mando. Hope campeão, System 3 vice. Tirei os 7 jogos do System 3 repetidos na grade (CORRIGE com descartar), mas a grade herdou as datas deles (_DATAS_2004). O Samba 1-0 Buccament da grade ganhou a data 06/11/2004. O System 3 x sub-20 que a grade dá como 'F/F' deu lugar ao 1-1 de 05/02/2005 da stvin03. O 3-0 no Rose Place ficou sem data ('[Feb 5]' fora de ordem, CONSERTA_TEXTO). A 2005/06 saiu. Com isso o System 3 fecha exatamente com a tabela final: 16 jogos, 10-2-4, 27-17. Notas de cada edição explicam a troca. Mexi em edicoes.py, explicacoes.py, ler_rsssf.py (VICES_PAGINA) e importar.py (FONTE_CLASSIFICACAO e o rótulo RSSSF na conferência).
- VIN1-002: Conferido: o código comum (classificacao_comum.rebaixados_do_ano) já marca Jugglers e Prospect United como rebaixados em 2016. O pacote tem 19 rebaixados (o HEAD tinha 17). Na vin-1 não precisei mudar nada.
- VIN1-003: 2016: posições 5 a 10 na ordem final do Searchlight de 29/04/2016 (5 Jebelle, 6 Sion Hill, 7 Avenues, 8 BESCO Pastures, 9 Greggs, 10 SV United). Os números continuam os da tabela de abril, com nota em cada linha. Feito por ORDEM_MANUAL em explicacoes.py, aplicado em importar.classificacao.
- VIN1-004: 2013/14: o Jebelle x Avenues de 19/01/2014 tem agora o placar 0-3 do Searchlight (CORRIGE: deixou de ser W.O.). Entrou o Camdonia Chelsea 8-2 Layou FC de 17/01/2014 (EXTRAS, fonte Searchlight, Super 8, rodada 5). A ordem segue a D-02 (ORDEM_MANUAL): 3 System 3, 4 Camdonia, 5 Jebelle, 6 Layou, 7 Hope, 8 Prospect e, do 9º em diante, os eliminados nas zonas pelos pontos. Os números são os da fase de zonas, e a nota avisa que o Hope x Prospect de 17/01 não tem resultado conhecido.
- VIN1-005: D-144 A: 2014/15 com os 77 jogos do cache do ogol (78880.json), lidos pela nova outras_fontes.jogos_ogol. São 49 da Primeira fase (Grupos A e B, montados pelos clubes conforme o Searchlight de 12/09/2014) e 28 da Fase final (Super 8), com a rodada do ogol e a data com aviso ('data do ogol (a da rodada...)'). A classificação é calculada (conjunto CALCULADA) pela D-02. No Super 8 a ordem vai pelos pontos dos jogos do próprio Super 8 (ORDEM_PELA_FASE): Hope 21 (campeão, como a lista), Camdonia Chelsea 18 (vice), System 3 15... Depois vêm os eliminados nas zonas. O K&R Strikers ficou fora, porque o ogol não tem os jogos dele. num_clubes = 16 (NUM_CLUBES), com a nota. Clube novo: Richmond Hill, em clubes_vin.py.
- VIN1-006: Feito por POSICOES_OUTRAS_FONTES. 2012: vice BESCO Pastures (16 pts) e 3º Layou FC (8 J, 15 pts), pelo Searchlight de 21/12/2012. Carib Warriors aparece só na nota da edição. 2010/11: 1º Avenues (11 J, 29 pts), 4º System 3 (20 pts), 5º Jebelle e 8º BESCO Pastures (12 pts), com os buracos de posição (posicao_da_pagina). num_clubes = 12 (NUM_CLUBES), pelo Searchlight de 12/04/2011. Sem vice em 2010/11, porque o 2º não é conhecido.
- VIN1-007: importar.py: edição incompleta não grava artilheiro por contagem. Saíram as 2 linhas de 2010/11 e o artilheiros.csv ficou vazio.
- VIN1-008: ler_rsssf.py: 'A drw B' vira 0-0 com a nota [drw], e ler() troca por resultado especial 'emp' sem placar, como na civ-1. conferir.soma conta como empate sem gols, e o importar grava 'emp' com a observação 'empate sem placar conhecido'. Entrou o Camdonia Chelsea x Bequia United de 09/03/2019, e 2018/19 ficou com 128 jogos.
- VIN1-010: 2024/25: CONSERTA_TEXTO nas linhas 71 a 73 da stvin2025. O SV United x Avenues ficou com 'awarded 0-3; originally 4-2, SV United fielded ineligible player', e o Jebelle x Hope ficou sem observação. O comum não pegava esse caso: a nota continua à direita dos jogos de baixo, não em linha só recuada.
- VIN1-011: Os intervalos de 2009/10 ('[Nov 14,15]', 2 jogos) e de 2017 ('[Jul 22-23?]', 5 jogos) já saem sem data, com 'data entre ...', pelo código comum (conferido). No replay de 2013/14 ('[Jan 12?]') a data fica vazia pela regra comum, e a observação ganhou 'data provável 12/01/2014' (CORRIGE).
- VIN1-012: 1998/99: a fase 'Semifinals (?):' virou 'Semifinal' (Edicao.fases, mata-mata de jogo único). Os dois jogos levam a dúvida da página na observação.
- VIN1-013: importar.py: o clube que vem só da lista de campeões usa 'rsssf:<nome na lista>'. O clubes.csv tem agora Eagles com 'rsssf:Eagles:1961'.
- VIN1-014: Só a parte da pasta da liga: o docstring de outras_fontes.py dizia 'Antígua e Barbuda' e agora fala de São Vicente, do ogol e da 2014/15. Os textos da ficha (documentar.py) não são meus: estão em textos_para_docs.
- VIN1-009 (não feito): Depende do código novo de 'vitória sem placar' do agente 1 (o mesmo caso do LCA1-007), que ainda não existe. Os 9 jogos 'bt/lt' de 2018/19 continuam com resultado_especial=wo e a observação 'vitória do X sem placar conhecido'. O 10º, Jebelle x Avenues de 19/01/2014, já tem placar (0-3, pelo VIN1-004) e deixou de ser W.O. Os placares prováveis da página ('[2-1?]' e '[2-4?]') não entraram: têm interrogação.
- VIN1-014 (não feito): Ficou só a parte comum: os textos da ficha coleta/comum-concacaf/documentacao/vin-1.md são do documentar.py, que é código comum e não posso mexer. Vai em textos_para_docs.
- Números: vin-1: edições 19 -> 18 (a 2005/06 saiu pela D-143). Jogos 768 -> 839: 2003/04 16 -> 1 (só a final), 2004/05 1 -> 44 (grade da stvin06 + System 3 da stvin03), 2005/06 36 -> 0, 2014/15 0 -> 77 (ogol, D-144), 2013/14 26 -> 27 (Camdonia 8-2 Layou), 2018/19 127 -> 128 (o 'drw'). Clubes 34 -> 35: Richmond Hill, só no ogol de 2014/15. num_clubes de 2010/11 11 -> 12 e de 2014/15 0 -> 16, pelo Searchlight. Rebaixados 17 (HEAD) -> 19, os 2 de 2016 do VIN1-002 (código comum). Artilheiros 2 -> 0 (VIN1-007).

### 3. Para o agente 1 (banco e painel)

- Código de resultado "vitória sem placar" ("A bt B"/"lt"): hoje vai como "wo" com a observação "vitória do X sem placar conhecido" (LCA1-007, VIN1-009; o mesmo da África, CIV1-014/CGO1-021). Com o código, a coleta troca nas ligas.
- Rebaixado sem posição na classificação (o esquema exige posição): lca-1 2016 (Ciceron Seagulls e Rovers United, D-134) e atg-1 1983/84 (Empire) e 1994/95 (Tryum): hoje só na observação da edição.
- Recarregar as 41 ligas (datas e observações mudaram em todas) e regerar o painel; nomes que saem do banco nesta carga: Celtics e Villa Lions (atg-1), Pouderoyen e YSM Beacons (guy-1), Bancredicard (dom-1), San Juan FC, Interguayamés FC, Atlético Guayamés, Brujos de Guayama e Vaqueros de Bayamón (pur-1): religar escudos, se houver. Bandeiras e escudos (ATG1-018, VIN1-015, GUY1-014/015) seguem com o agente 1.

### 4. Para o revisor (sugestões que ficaram fora do comum)

- `_REL_NEGADO` lê uma linha por vez: a negação na linha seguinte de uma nota (gua-1 2008 Clausura Heredia) e o "readmitted" depois de uma repescagem (crc-1 1949 La Libertad, `_perdedor_playoff`) foram feitos na liga (NAO_REBAIXADOS).
- `_REL_FRASE` não pega o primeiro nome de "A, B and C relegated" nem "NB: eventually X were promoted and Y relegated" (sur-1 1975/76 Shanti Del segue sem a marca).
- Nota de várias linhas na coluna da direita, ao lado de outro jogo (cub-1, vin-1 2025): feita na liga (`_nota_em_coluna`, CONSERTA_TEXTO).
- "drw" como "emp" só nas ligas que pediram (atg-1, vin-1); guy-1 1992 e 1994/95 e outras ainda deixam o "drw" fora.
- `eh_mata()` dos conferir.py copiados toma "Finale"/"Finalización" por "Final" (consertado só na guy-1).

Ao terminar a reconferência, o revisor fecha os ids no `docs/revisao/achados.csv`.

## Pendências da revisão: Apertura 2026 e ogol de São Martinho — 23/12/2026

Para o agente 1 (banco e painel) e o revisor. Continuação das pendências da revisão (ordem do Guilherme de 23/12: só as
pendências, sem a fase 2); a parte anterior está no GitHub em 56be6d25.

1. **O que foi feito:** o Apertura 2026 da Nicarágua (`nca-1`) entrou como a 95ª edição (`2026 Apertura`), com a página
   `nica2027.html` da RSSSF (atualizada em 21/12) e a lista de campeões nova (`nicachamp.html`, 95 títulos, atualizada em
   20/12). Escolha do Guilherme (23/12): a Nicarágua agora e as outras ligas quando as páginas saírem.
2. **Dados:** 98 jogos (18 rodadas com 10 clubes, repescagem, semifinais e final), classificação de 10 clubes, campeão Real
   Estelí (1-2 e 2-1 na final com o Managua FC, 4-3 nos pênaltis, 19/12), vice Managua FC. Diriangén x San Marcos da 1ª
   rodada: W.O. 3-0 (`awd`; "originally 1-1").
3. **Identidade:** o San Marcos que subiu é o San Marcos FC de 1995-2013 (La Prensa, 16/06/2026: "regresó a la Liga
   Primera"); nenhum clube novo.
4. **Conferências:** `importar.py` com 0 divergência, `conferir.py` e `testar_carga.py` OK (95 edições, 4.776 jogos, 0 clubes
   novos); as 7 linhas de tabela não lidas são as antigas (2006, 2007 e 2013).
5. **Ogol de São Martinho (`sxm-1`):** o `baixar_ogol.py` parte agora da edição 2020/21 (`/edicao/sxmff-league-2020-21/163993`),
   porque a de 2022 cai às vezes na lista de competições; 13 clubes ganharam o nome do ogol no `clubes.csv` (escudos).
6. **Esperam página da RSSSF (404 em 23/12):** o Apertura 2026 de `mex-1` (mex2027), `hon-1` (hond2027), `gua-1` (guat2027),
   `slv-1` (elsal2027), `crc-1` (tablesc/cos2027) e `pan-1` (panama2027) e a MLS 2026 (usa2026). A `can-1` 2026 já entrou
   pelo ogol.
7. **Para o agente 1:** recarregar a `nca-1` e a `sxm-1` (junto com a recarga das 41 do recado anterior) e religar os escudos
   da `sxm-1` pelos nomes do ogol.
8. **Para o revisor:** conferir a edição `2026 Apertura` da `nca-1` (campeão, vice, W.O. e a ordem da fase final).

## Parecer da revisão de 24/12 (1ª revisão das 21 ligas e reconferência de 56be6d25) — 24/12/2026

Para o agente de revisão (reconferir) e para o agente 1 (banco e painel). Ordem do Guilherme (24/12): o parecer inteiro,
primeiro o código comum (os 7 itens), depois as decisões D-210 a D-226 e os altos por liga, depois os ids novos da
reconferência (RC5-153 a RC5-161). Parte B em multiagente (wf_6382805d-682, um agente por grupo de ligas, cada um só na
pasta das suas ligas). Sem fase 2. Commit: `Coleta CONCACAF: parecer da revisão de 24/12 (código comum, D-210 a D-226 e altos)`.

### 1. Código comum (`coleta/comum-concacaf/`)

- **Rebaixados** (`classificacao_comum.rebaixados_do_ano`, itens 1 e 2 do parecer): lê parágrafos de várias linhas ("NB:",
  "Relegated:" com um nome por linha), o sujeito antes do verbo ("X (ninth) relegated", "apparently X were relegated", "A, B
  and C relegated"; siglas com ponto, "N.A.K.S."), a repescagem perdida escrita em frase ou decidida por "bt/lt", e "bottom
  team relegated". Negação por oração e com o nome de quem ficou ("retained", "not relegated", "readmitted", "managed to
  stay", "changed after the season"); a frase com ano até o início da edição fala da anterior (brb-1 Haggatt Hall 2008).
  `TABELAS_FORA` não marca. Nome resolvido também pelo apelido entre parênteses e pela única linha da classificação com as
  mesmas palavras. Na classificação parcial, o rebaixado que a página dá e não está nela entra no fim, sem números e sem ser
  vice (`linha_sem_posicao`, D-38/D-134), em ordem fixa (alfabética; antes mudava a cada execução, lca-1 2016). Por liga, no
  `ler_rsssf.py`: `CORTE_REBAIXA = True` (abaixo da linha tracejada e fora da edição seguinte: mtq-1, ber-1, aru-1) e
  `FIM_REBAIXADOS` (título que fecha a divisão: ber-1, glp-1, mtq-1). As listas `REBAIXADOS_OUTRAS_FONTES` e
  `NAO_REBAIXADOS` aceitam vários clubes por edição, pelo novo `classificacao_comum.listas_rebaixados` (32 ligas); a nota da
  lista vai também quando a marca já existia, e a do "não rebaixado" substitui a nota genérica. Ajuste de pontos sem punição
  escrita: "os números da página não fecham com os pontos (a página não fala em punição)".
- **Jogos** (`rsssf_concacaf`, item 3): "A drw B" vira "emp" (empate sem placar conhecido; conta na tabela, sem gols) nas 41
  ligas; nome terminado em "'s" não é mais cortado como minuto; "awd" sem placar com "X dns" é W.O. do outro; "loss to both"
  é awd sem gols; a nota aberta junta a continuação da coluna da direita (alinhada com a nota) das linhas de baixo.
  `_vencedor` (D-02) conta o W.O. sem placar.
- **Datas** (item 4): `Jogo.intervalo` ("data entre ..." dos "bt"/"lt" vai para a observação); intervalo que atravessa o mês
  ("[Feb 28, Mar 1]"); "[Oct]" deixa o jogo sem data com "outubro de AAAA (a página dá só o mês)"; "ppd to"/"moved to" vale
  a data de depois; "not played"/"cancelled" fica sem data.
- **Artilheiros** (item 5, D-75): saiu a contagem dos gols com autor como artilheiro (era em 39 ligas); as listas TOPS das
  ligas ficam, e cada liga tirou as de uma fonte só.
- **Formato e textos** (item 6): `formato()` sem fases dá "pontos corridos (só a tabela)"; edição sem jogos e sem tabela, "só
  o campeão e o vice". A ficha (`documentar.py`) diz "lista de campeões da RSSSF" (VIN1-014, GRN1-022) e lista à parte as
  edições "jogos incompletos".
- **Teste de carga** (item 7, `testar_carga.py`): as travas do teste comum (jogo em dobro, com a exceção
  `explicacoes.DOBROS_OK`: tca-1 2012, smn-1 2015/16, usa-1 2000) e o nome único da D-35 (chave sem acento, caixa,
  pontuação e espaço, contra o banco e os outros pacotes); aviso da edição "sem jogos" com jogos no ogol do cache. Nomes que
  ganharam o país: Riverplate, Sportboys e Pan Am (Aruba), Panam (Saint-Martin), Hot Spurs (Sint Maarten), Honved e Hard Rock
  (Granada), Hercules (Curaçao), Industriales (Cuba). A crc-1 travava pelo "Orion" (LCA) antigo do banco (o pacote da lca-1
  já traz "Orion (Santa Lúcia)"); com a recarga do agente 1 a trava saiu (crc-1 OK, conferido de novo em 25/12).
- A D-02 nas edições incompletas ficou só na skn-1 (nas outras trocava vices: hon-1 2019 Apertura, smn-1 1999/00, gua-1
  1997/98).

### 2. Por liga (parte B; ids do parecer e da reconferência)

**`cay-1`** (cay-1: 55 edições, 3170 jogos, 75 clubes novos -> OK)

- CAY1-001: Resolvido pelo código comum: Soweto United 9º em 1989/90 agora sai como rebaixado (nota "Soweto (ninth) relegated"). Conferido no pacote. Nada mudou na liga, só o comentário em explicacoes.py.
- CAY1-002: Resolvido pelo código comum: Hadsphaltic Eagles (7º) e Ramoon's Rangers (8º) saem rebaixados em 1990/91 (lista "Relegated:" com um nome por linha). Conferido no pacote.
- CAY1-003: Resolvido pelo código comum: Academy SC 7º em 2013/14 sai rebaixado, com a observação "perdeu a repescagem (página da RSSSF)". Conferido no pacote.
- CAY1-004: Em explicacoes.py, NAO_REBAIXADOS tira a marca de Roma United 2008/09 (nota da cayman2010: "Roma FC enter instead of Latinos FC...") e de Cayman Athletic SC 2016/17 (cayman2017: "...relegated Cayman Athletic) as the top level was extended to 14 clubs"), com o motivo na observação. NOTAS_LINHA novo (o importar.py põe a nota na linha) dá observação a quem fica com a marca: Sunset 2000/01 ("liga ampliada: de 8 para 13 clubes"), Future 2023/24 ("liga ampliada: de 8 para 10 clubes") e East End 1991/92, este com outro texto (ver alertas).
- CAY1-005: 1989/90: Boca Juniors (Ilhas Cayman) 7º e Nissan United 8º pelo desempate do rebaixamento (Boca 3-2, 06/06/1990), com os números da tabela de 19/01. Feito com ORDEM_DESEMPATE novo em explicacoes.py, aplicado no importar.py; a nota vai nas duas linhas e na explicação da edição.
- CAY1-006: MEIO_TEMPORADA novo em explicacoes.py: o importar.py acrescenta "classificação: ..." na observação de 19 edições (1974/75 a 1996/97, 2006/07 e 2007/08). O texto diz de onde vêm a posição (topo da tabela final ou Final Standings) e os números (tabela de tal data, quantos jogos por clube). Em 1984/85: "só os 3 primeiros têm posição; os outros 10 clubes jogaram e ficam fora da classificação (D-38)". A 2002/03 não entrou: o aviso dela já dizia isso.
- CAY1-007: 2011/12: entraram os 84 jogos do ogol (data/cache/ogol-cay-1/35022.json). No pacote têm fonte "ogol", fonte_id ogol:<id>, a data e a rodada do ogol, e a nota "data do ogol". A tabela da RSSSF continua sendo a classificação; a diferença de gols em Elite, Bodden Town e Future está na observação da edição e no relatório. Mudanças: edicoes.py (campo jogos_ogol, obs, a edição deixa de ser incompleta) e importar.py (jogos_ogol(), modelo da atg-1).
- CAY1-008: Lista TOPS no importar.py com os artilheiros onde a RSSSF e a Wikipédia en se conferem (conferi a Wikipédia hoje): 2000/01, 2001/02, 2003/04, 2010/11, 2013/14, 2018/19, 2019/20 (Reeves e Finn empatados com 13), 2022/23, 2023/24, 2024/25 e 2025/26. O nome segue a grafia da Wikipédia; a da RSSSF vai na fonte quando difere. 2002/03 entra com Gary Whittaker, 11 gols, pelo FC International (o clube da página), e a fonte avisa que a Wikipédia dá Scholars. São 13 linhas em 12 temporadas.
- CAY1-009: clubes_cay.py: cidade George Town em Academy SC, Roma United e Sunset FC (Wikipédia en) e em 345 FC (Wikipédia es).
- 1970/71 drw (pedido da tarefa): Os dois "Scotia drw Police" ficavam em dobro: vinham do leitor comum como emp e das EXTRAS como 2-2. Tirei as EXTRAS e pus CORRIGE em cayman71:90 e cayman71:157 (esp vazio, 2-2, com obs_extra; o importar.py agora lê obs_extra). Fica uma linha por jogo, 2-2, e a tabela volta a fechar: 72 jogos, 1 tabela conferida, 0 divergências. Antes de hoje eram 72 jogos; nesta manhã eram 74, com 1 divergente.
- textos drw: Corrigi as explicações que diziam que o drw ficava de fora. 1970/71 agora diz "CORRIGE nos dois jogos lidos, uma linha por jogo". 1989/90: o Scholars x Strikers do quadrangular entra como empate sem placar conhecido (a tabela do quadrangular também não tem os gols: "missing goals match Apr 29"). Também acertei o comentário de ler_rsssf.py.
- Números: Edições: 55, igual. Clubes: 75, igual. Jogos: 3.074 no pacote antes de hoje e 3.170 agora (+96). A conta: +84 jogos do ogol em 2011/12; +12 drw que o leitor comum passou a ler como empate sem placar conhecido (1989/90 +1, 1991/92 +1, 1998/99 +4, 2007/08 +6); os dois Scotia x Police de 1970/71 voltaram a ser uma linha cada. Artilheiros: 0 antes, 13 linhas agora. A 2011/12 deixou de ser \"jogos incompletos\" e virou \"pontos corridos\", com fontes RSSSF + ogol.
- Campeões e vices: O campeão e o vice das 55 edições continuam iguais aos do pacote de antes de hoje e batem com a lista da RSSSF.

**`vir-1`, `bah-1`, `vgb-1`, `aia-1`, `msr-1`, `bon-1`** (vir-1: 19 edições, 150 jogos, 18 clubes novos -> OK; bah-1: 27 edições, 919 jogos, 29 clubes novos -> OK; vgb-1: 16 edições, 1035 jogos, 18 clubes novos -> OK; aia-1: 27 edições, 653 jogos, 22 clubes novos -> OK; msr-1: 9 edições, 3 jogos, 7 clubes novos -> OK; bon-1: 52 edições, 1259 jogos, 15 clubes novos -> OK)

- VIR1-001: Resolvido pelo código comum: as 4 linhas da contagem (2008/09, 2013/14 e as duas de 2015/16) já tinham saído. Tirei também o Amon Bascome de 2018/19 (TOPS e TOPS_FONTE vazios em coleta/vir-1/importar.py, com o motivo no comentário: só a RSSSF dá esse artilheiro, a Wikipédia en deixa em branco). O artilheiros.csv da vir-1 ficou vazio.
- VIR1-002: 1997/98 continua como está na lista. Na observação do edicoes.csv entrou 'temporada incerta: a lista marca a temporada com "?" ("1997/98?"); a Wikipédia en (USVISF Premier League) dá o título em 1998/99 e a 1997/98 como "not played"' (_SO_PODIO em coleta/vir-1/edicoes.py).
- BAH1-001: Resolvido pelo código comum: saíram as 3 linhas da contagem de 2000/01 (Monestone, Davies, Havven), e o artilheiros.csv da bah-1 ficou vazio. TOPS segue vazio (veja alertas sobre a Wikipédia en).
- BAH1-002: Nova regra em coleta/bah-1/clubes_bah.py: (r"caledonia celtic", "Caledonia FC", 2008, 2009). Vale só nesses anos, para não juntar o Caledonia Celtic da NPFL. Docstring atualizada. Conferi no data/cache/ogol-bah-1/6301.json que os 12 jogos têm as mesmas datas, adversários e placares. O clubes.csv ganhou 'ogol:Caledonia Celtic:2008'.
- VGB1-001: Wolues FC agora com cidade Road Town e região Tortola, em CLUBES de coleta/vgb-1/clubes_vgb.py. A docstring explica: o '[from Tortola]' das páginas mais a Wikipédia en ganham da lista, duas fontes contra uma. A ligação com o VP Wolves continua sem fonte.
- VGB1-002: Nova regra em coleta/vgb-1/clubes_vgb.py: (r"rhe vibe( ct ?105)?", "Positive FC", 2022, 2023). Conferi no 184127.json: os 19 jogos têm os mesmos adversários e placares, 17 nas mesmas datas e 2 com o ano trocado no ogol (2022-01-07 e 2022-04-16 no lugar de 2023). O clubes.csv ganhou 'ogol:Rhe Vibe CT105:2022'.
- AIA1-001: O edicoes.csv da aia-1 ganhou as colunas pontos_empate e pontos_derrota, como na smn-1 e na glp-1 (vazias valem 1 e 0). Valores: 2000/01 = 5-3-0 e 1998/99 = 3-2-0; o 0-0 de 1998/99, que valia 1, fica na observação. Campo col_pontos em coleta/aia-1/edicoes.py e colunas em coleta/aia-1/importar.py.
- AIA1-002: Saiu o Glenville Allen de 2010/11: TOPS vazio em coleta/aia-1/importar.py. A explicação de 2010/11 em explicacoes.py diz agora que a página dá o artilheiro, mas é uma fonte só e ele fica fora (D-75).
- MSR1-001: Saíram os dois artilheiros de 2001 e 2002/03 (Ottley Laborde): TOPS vazio em coleta/msr-1/importar.py. O comentário explica que a Wikipédia en cita as próprias páginas da RSSSF, então é a mesma fonte.
- drw (bah-1, vgb-1, bon-1): Corrigi as explicações que diziam que o 'drw' fica de fora, porque agora ele entra como empate sem placar. Na bah-1, 2009/10 passou a dizer '48 dos 72 jogos' e que United x Cavalier entra como empate sem gols conhecidos; em 2016/17 o COB x Baha Juniors entra, e o Dynamos x Bears da 2ª fase também. Na vgb-1, o Ballstarz x Sugar Boys de 2015/16 entra. Na bon-1, o Real Rincon x Juventus de 1977 entra sem data, porque a página dá '[Nov 20?]'. Também troquei o comentário 'ficam de fora' do ler_rsssf.py das 6 ligas.
- bon-1 1967/68 (rebaixados): Conferi na aruba67.html, linhas 113-115: 'the other 3 participants (Flamingo, Vespo, Uruguay) were relegated to the new B-Klasse'. A marca do comum está certa: os três entram no fim, sem números, como rebaixados. A explicação de 1967/68 em coleta/bon-1/explicacoes.py, que dizia 'ficam fora da classificação', foi corrigida.
- Números: Edições e clubes não mudaram em nenhuma das 6 ligas. Jogos (antes2 -> agora): - bah-1: 916 -> 919, pelos 3 'drw' que agora entram (2009/10 United x Cavalier; 2016/17 COB x Baha Juniors e Dynamos x Bears). Na classificação de 2016/17, Dynamos, Bears, Baha Juniors e Univ. of the Bahamas ganharam 1 jogo, 1 empate e 1 ponto cada. - vgb-1: 1034 -> 1035 (2015/16 Ballstarz drw Sugar Boys). - bon-1: 1258 -> 1259 (1977 Real Rincon drw Juventus). A classificação foi de 250 para 253 linhas, com os 3 rebaixados de 1967/68. - vir-1, aia-1 e msr-1: jogos iguais. Artilheiros: vir-1 5 -> 0, bah-1 3 -> 0, aia-1 1 -> 0, msr-1 2 -> 0. Também mudaram, pelo código comum, só o texto do 'formato' das edições sem jogos ('só o campeão' / 'só o campeão e o vice') e a observação do ajuste de pontos da bon-1 em 1973 (S.U.N.T.) e 2007/08 (Juventus).
- Campeões e vices: O campeão de toda edição continua o mesmo, nas 6 ligas. A comparação das linhas 'campeão' do importar antes e depois dos consertos não mostrou diferença. Nenhuma edição deixou de fechar. A única com divergências é a bah-1 2013/14 (11, a tabela por pontos por jogo), igual antes e depois.

**`guf-1`, `smn-1`, `sxm-1`** (guf-1: 63 edições, 3226 jogos, 45 clubes novos -> OK; smn-1: 54 edições, 310 jogos, 22 clubes novos -> OK; sxm-1: 15 edições, 345 jogos, 24 clubes novos -> OK)

- GUF1-001: 2001/02: US Macouria entra no fim, rebaixado, sem números. Fica com a nota "posição desconhecida; rebaixado: a página da temporada (frguy02: \"Relegated: US Macouria\")". O código comum não lia nada: a edição não tem trecho de página. Feito por REBAIXADOS_OUTRAS_FONTES["2001/02"] em coleta/guf-1/explicacoes.py.
- GUF1-003: Feita a D-219 A em coleta/guf-1/clubes_guf.py: AS Jahouvey, ASJ Mana, AOJ Mana, AO Javouhey de Mana (nome do ogol) e "Mana" (1990/91, 1992/93 e de 2005 em diante) viram um clube só, "AS Javouhey". A grafia Jahouvey fica nos nomes_fonte. O Mana SMA (1985/86) e o FC Charvein continuam à parte. Os títulos de 1994/95 e 1997/98 ficam no AS Javouhey. Docstring, EXPLICACOES de 1997/98 e o texto do relatório (importar.py) foram atualizados.
- GUF1-002: Feita a D-220 A na 2024/25: entram os 112 jogos das rodadas 1 a 16 do ogol (data/cache/ogol-guf-1/189053.json). Cada jogo tem fonte "ogol", fonte_id ogol:<id>, a data e a rodada do ogol e a observação "jogo do ogol (a RSSSF não tem os jogos de 2024/25; D-220), com o placar de campo...". A classificação continua a tabela da RSSSF (frguy2025). Ficam de fora as rodadas 17 a 26 (ANU), inclusive 3 jogos da 20ª rodada que o ogol traz com placar em 23/06/2025, depois do cancelamento. A 2020/21 não entra. O formato passa a "pontos corridos", as fontes a "RSSSF; ogol" e os esperados a 112. Arquivos: importar.py (jogos_ogol, modelo da atg-1) e edicoes.py (campo jogos_ogol="189053" e a obs), com a explicação em explicacoes.py.
- GUF1-004: coleta/guf-1/importar.py, num_clubes: 12 em 1985/86, 1990/91 e 2000/01 (a tabela completa da página). Fica vazio, e não 0, nas edições só com o campeão, nas só com campeão e vice e em 1988/89 (só os 6 de cima: SO_TOPO_DA_TABELA). O formato "só o campeão" / "só o campeão e o vice" já vinha do código comum.
- GUF1-005: coleta/guf-1/importar.py, TOPS: fica só o 1º de cada ano (2004/05 Saint-Ange Golitin 20, 2005/06 Guy Diagne 23, 2006/07 Anson Hudson 19), com TOPS_FONTE "RSSSF (frguyAA, Topscorers) + Wikipédia en (French Guiana Régional 1, Top goalscorers)". O "Anson Udson" da RSSSF fica escrito na fonte. Saíram as 6 linhas de uma fonte só (de 9 para 3).
- GUF1-006: coleta/guf-1/clubes_guf.py, cidades: ASC Agouado = Apatou, ASC Karib = Cayenne, ASC Ouest = Saint-Laurent-du-Maroni, Loyola OC = Remire-Montjoly, Dynamo de Soula = Macouria, Cosma Foot = Saint-Laurent-du-Maroni.
- GUF1 (Olympique 2010/11 e 2011/12): A marca de rebaixado fica, porque a tabela da página diz "Relegated". Ganhou a nota da página da temporada seguinte: "rebaixado pela tabela, mas jogou a 1ª divisão de 2011/12 (frguy2012: 'it is not clear why Olympique played DH instead of Sinnamary')". Em 2011/12 a nota cita a frguy2013 ("instead of ASCJ Originaires"). Feito pelo dicionário novo NOTAS_CLASSIFICACAO em coleta/guf-1/explicacoes.py, aplicado no importar.py.
- GUF1 (texto drw 2002/03): Reimportada, a 2002/03 já traz Kouroucien x Cosma Foot ("drw") como empate sem placar conhecido (código comum). Corrigi o texto das EXPLICACOES da 2002/03, que dizia "fica fora dos jogos".
- SMN1-001: Feita a D-225 A na 2018/19: Junior Stars campeão declarado (edicoes.py: campeao_rsssf, sai o sem_campeao). Não tem vice: 2018/19 entrou em SEM_VICE no importar.py. A obs diz "campeonato interrompido; campeão declarado (Le Pélican, 03/12/2019: 'Junior Stars (Champion 2018/2019)'; a página da RSSSF: 'according to some sources Junior were declared champions'; a lista da RSSSF: 'abandoned')". O formato passa a "pontos corridos (interrompido; campeão declarado)". EXPLICACOES e textos do relatório atualizados.
- SMN1-002: coleta/smn-1/clubes_smn.py: "Panam" vira "Panam (Saint-Martin)" (CLUBES, REGRAS e docstring). A trava da D-35 contra o "Pan Am" de Aruba saiu.
- SMN1-003: 2015/16: FC Concordia x Orléans Attackers aparece duas vezes em 19/03/2016 (frant2016:1084, 5ª rodada, e frant2016:1122, 10ª rodada). Os dois jogos ficam, com a observação "a página lista o jogo em duas rodadas (5ª, 3-0, e 10ª, W.O. de 3-0...); a tabela final conta os dois" (CORRIGE com obs_extra). Entrou também em DOBROS_OK (temporada, data, mandante, visitante, motivo) em coleta/smn-1/explicacoes.py, e a trava de jogo em dobro saiu.
- SMN1 (artilheiros 2010/11): Saíram os artilheiros de 2010/11 (John Addi "Cham" e Ryan Steward, 14 gols). O relatório da 1ª revisão (docs/revisao/smn-1.md, seção D) diz que são de uma fonte só e que a Wikipédia en não tem 2010-11, e o item 5 do código comum manda tirar. TOPS ficou vazio em importar.py, e a EXPLICACOES de 2010/11 explica a saída.
- SMN1 (texto drw 2010/11 e 2011/12): O código comum já traz os jogos "drw" de 2010/11 (Attackers x FC Marigot) e de 2011/12 (Saint-Louis Stars x Juventus) como empates sem placar conhecido. Corrigi as EXPLICACOES, que diziam "fica de fora".
- SXM1-001: coleta/sxm-1/clubes_sxm.py: "Hot Spurs" vira "Hot Spurs (Sint Maarten)" (CLUBES, as duas REGRAS e docstring). Também mudou o texto do relatório no importar.py. A trava da D-35 contra o "Hotspurs" de Gana saiu.
- SXM1-002: coleta/sxm-1/clubes_sxm.py: o Antillian Racing Club e o Shell (Sint Maarten) ficam com a cidade "Cul de Sac", como na smn-1 (stmaartenchamp: "hosting their matches in Cul de Sac"). Os dois clubes.csv agora estão iguais. Na smn-1 não precisou mudar nada.
- SXM1-003: Veendam (Sint Maarten) ganha "ogol:Veendam FC:2016" nos nomes_fonte, para o escudo. Foi à mão (NOMES_OGOL_A_MAO no coleta/sxm-1/importar.py) porque o calendário guardado do ogol não traz esse nome.
- SXM1 (texto drw 2018/19 e 2005/06): Na 2018/19 o código comum já traz Young Strikers x Soualiga ("drw") como empate sem placar conhecido: corrigi a EXPLICACOES, que dizia "ficam de fora". Na 2005/06 o texto agora diz que a edição fica só com o campeão e o vice, sem o jogo da final. Ela continua sem jogos de propósito.
- GUF1 (Olympique rebaixado em 2010/11 e 2011/12) (não é erro): frguy2011, linhas 40 e 256: "11.Olympique Cayenne ... [*] Relegated". frguy2012, linhas 41 e 280: "12.Olympique Cayenne ... [*] Relegated". As notas [*] das páginas seguintes dizem "it is not clear why Olympique played DH instead of Sinnamary" (frguy2012) e "... instead of ASCJ Originaires" (frguy2013). A página marca o rebaixamento e não o desfaz, só diz que não sabe por que o clube ficou. O revisor já tinha conferido isso (GUF1-008, nao-e-erro). A marca fica, agora com a nota.
- Números: guf-1: as edições continuam 63. Os jogos foram de 3113 para 3226: +1 do código comum (2002/03, o \"drw\" de Kouroucien x Cosma Foot) e +112 do ogol na 2024/25 (D-220). Os clubes foram de 46 para 45: o AOJ Mana juntou-se ao AS Javouhey (D-219). Os artilheiros foram de 9 para 3 (D-75). O num_clubes passou de 0 para 12 em 1985/86, 1990/91 e 2000/01, e ficou vazio nas edições sem tabela e em 1988/89. A 2001/02 ganhou a linha do US Macouria rebaixado.  smn-1: edições 54, clubes 22. Os jogos foram de 308 para 310, os dois \"drw\" de 2010/11 e 2011/12, pelo código comum. Os artilheiros foram de 2 para 0 (2010/11, uma fonte só).  sxm-1: edições 15, clubes 24. Os jogos foram de 344 para 345, o \"drw\" de 2018/19, pelo código comum.
- Campeões e vices: Comparei o edicoes.csv com o de antes (antes2). Fora o que as decisões do Guilherme mudaram, o campeão e o vice continuam iguais em todas as edições das três ligas. Mudou só isto: guf-1 1994/95 e 1997/98 têm o mesmo campeão, agora com o nome \"AS Javouhey\" (antes \"AS Jahouvey\"; D-219); smn-1 2018/19 passou de sem campeão para Junior Stars campeão, sem vice (D-225). Nenhuma edição que fechava deixou de fechar: a conferência das tabelas ficou igual em todas.

**`nca-1`, `blz-1`** (nca-1: 95 edições, 4776 jogos, 0 clubes novos -> OK; blz-1: 55 edições, 2909 jogos, 61 clubes novos -> OK)

- NCA1-001: Resolvido pelo código comum. Conferi no pacote: 1998/99 Matagalpa FC rebaixado ('último colocado; a página: "bottom team relegated"'), 2006/07 Scorpión, 2007/08 América de Managua e 2013/14 San Marcos FC, todos com situacao=rebaixado. O código novo também passou a marcar 1988 Xilotepelt ('Relegated: Xilotepelt', nica88 l.19), que entra no fim, sem números e sem posição.
- NCA1-002: Real Madriz rebaixado em 2026 Clausura (10º): REBAIXADOS_OUTRAS_FONTES['2026 Clausura'] em coleta/nca-1/explicacoes.py, com a La Prensa de 26/04/2026 e a Wikipédia es, mais uma linha em EXPLICACOES.
- NCA1-003: 2006/07: Bluefields passa a 9º e Scorpión a 10º, como na tabela acumulada (o '-.Scorpión' fica abaixo da linha). Fiz a lista nova ABAIXO_DA_LINHA em coleta/nca-1/explicacoes.py, aplicada em importar.py depois dos rebaixados. A nota vai para a observação do Scorpión.
- NCA1-004: 2026 Apertura, San Marcos x Matagalpa de 24/10 (nica2027:172): fica o W.O. 0-3 da RSSSF. A observação do jogo ganhou 'a Liga Primera (tabela de 03/12/2026, na Wikipédia es) conta 0-0, o placar de campo' (lista nova OBS_JOGO em explicacoes.py, lida pelo importar.py), e EXPLICACOES['2026 Apertura'] também registra a divergência.
- NCA1-005: Resolvido pelo código comum: os 4 artilheiros da contagem (2008/09, 2009/10, 2010/11 e 2013/14) saíram do artilheiros.csv, que agora está vazio. Nenhuma edição tem duas fontes que se conferem.
- NCA1-006: As edições 1951, 1956, 1961, 1965, 1977 e 1980 (coleta/nca-1/edicoes.py, _ROTULO_WIKI) ganharam na observação 'a Wikipédia es/en chama esta edição de 1951-52 (...) (mesmo campeão); fica o rótulo da lista da RSSSF'.
- NCA1-009: No clubes.csv, os 13 clubes que só aparecem na lista de campeões passam de 'wikipedia:' para 'rsssf-lista:' (coleta/nca-1/importar.py). Fiz o mesmo conserto na blz-1, que tinha o mesmo defeito.
- BLZ1-001: 2003: Jacintoville United rebaixado (7º). REBAIXADOS_OUTRAS_FONTES['2003'] em coleta/blz-1/explicacoes.py, pela página da temporada seguinte (belize04a l.32: 'Jacintoville United (Punta Gorda) Relegated 2003').
- BLZ1-002: 2001/02: Lazio (Belize) e Acros rebaixados, pela lista REBAIXADOS_OUTRAS_FONTES['2001/02'] com dois clubes. Pela página belize02: a liga foi reduzida a 8 clubes, o Lazio eliminou o Acros e perdeu a final do Relegation Tournament para o San Pedro, e 'San Pedro qualified for 1st level 2002/03'.
- BLZ1-003: D-222 A: La Victoria = Nizhee Corozal. Em coleta/blz-1/clubes_blz.py a regra do La Victoria/Corozal FC/Corozál Victory agora dá 'Nizhee Corozal', e o La Victoria sai de CLUBES. O 'La Victoria' de 1998/99 continua sendo o San Pedro Dolphins. O clube passa a ter 4 títulos (1991, 1991/92, 1993/94 e 2009 Clausura). A docstring traz as fontes.
- BLZ1-004: D-223 A: o 'Benque Viejo United' de 2005/06 e 2006 passa a ser o Benque Viejo DC United (o de 2008), por uma regra com anos até 2010. O Benque Viejo United de 2022 em diante fica à parte. A docstring traz a prova.
- BLZ1-005: D-224 A: Toledo Ambassadors = Freedom Fighters (regra em clubes_blz.py; o Toledo sai de CLUBES). O vice de 2010 Apertura agora é o Freedom Fighters. A nota 'possibly new name for Paradise Freedom Fighters' está em EXPLICACOES['2010 Apertura'] e na docstring.
- BLZ1-006: Resolvido pelo código comum: os 3 artilheiros da contagem (2003, 2007 e 2007/08) saíram, e o artilheiros.csv está vazio.
- BLZ1-007: 2016 Apertura (belize2017:116 e :212) e 2017 Clausura (:284 e :336): fica o mando da RSSSF, que dá a data e a rodada. Os 4 jogos ganharam na observação que a Wikipédia en dá o mando trocado (OBS_JOGO em explicacoes.py, lida pelo importar.py). Procurei uma 3ª fonte na web e não achei.
- BLZ1-008: D-221 B: a Super League of Belize fica fora. O texto do relatório (coleta/blz-1/importar.py) passa de 'a 2ª divisão (Super League)' para 'a Super League of Belize (liga não filiada à federação, de 2006 a 2011; D-221 B)', e a docstring de edicoes.py também.
- BLZ1-009: Ficam as duas edições da RSSSF (1991 e 1991/92). EXPLICACOES['1991'] e ['1991/92'] explicam que a Wikipédia en conta um título só ('1991–92') e que falta conferir no Amandala.
- BLZ1-010: coleta/blz-1/autores.py: '39 pk' e '[pen' viram pênalti. Os gols agora são 'Orlando Pinelo', minuto 39, pênalti (2004-0011) e 'Delwin Jones', pênalti sem minuto (2011-clausura-0003).
- BLZ1-011: O ano_fim de 2010 Apertura, 2013 Apertura e 2014 Apertura passa a ser o ano seguinte (2011, 2014 e 2015), pelo conjunto _APERTURA_ANO_SEGUINTE em coleta/blz-1/edicoes.py. O rótulo não muda e nenhuma data mudou.
- BLZ1-012: Ficam as identidades da coleta. A docstring de coleta/blz-1/clubes_blz.py registra as três divergências da lista de fundações da RSSSF (San Pedro Dolphins/Turquoise, Corozal Victory/Sagitun, Kulture Yabra 'dissolved 2004').
- drw 1998/99 (blz-1): EXPLICACOES['1998/99']: o 'Southern U. drw Juventud (0-0?)' agora entra como 'emp', e a tabela da página fecha com os jogos (conferência 1 ok / 0 divergentes; antes era 0/1).
- tabela 2005 (blz-1): O Kremandala x Calcutta Bulls de 17/04/2005 (belize05:141) virou awd com o 2-2 de campo, e a tabela belize05:15 passou a divergir: a página conta o jogo SEM gols (Bulls 13-10, Kremandala 9-20). Pus em CORRIGE como W.O. para o Bulls sem gols, e a nota inteira ('awarded win to Bulls, originally 2-2') fica na observação. A tabela volta a fechar (1 ok / 0 divergentes, como antes de hoje).
- 3º lugar 1999/00 (nca-1): O leitor comum agora lê 'San Marcos w/o Estelí [Estelí dns]' como W.O. para o San Marcos, só que a D-02 não vê vencedor em jogo sem placar. Em coleta/nca-1/importar.py, quem ganha por W.O. a disputa do 3º lugar fica em 3º: San Marcos 3º e Real Estelí 4º (antes era o contrário). A explicação está em EXPLICACOES['1999/00'].
- NCA1-007 (não feito): As tabelas da Wikipédia es de 2023 Apertura e 2025 Clausura divergem da RSSSF sem uma 3ª fonte, e a sugestão do revisor é não mexer por ora. Em 2025 Clausura, os 90 jogos da própria wiki batem com o pacote. Fica a RSSSF.
- NCA1-008 (não feito): É a recarga do banco e do painel (quem_corrige banco-painel), fora da minha pasta. O pacote da nca-1 está pronto para recarregar: testar_carga deu OK.
- NCA1-010 (não feito): Está no gerador do painel (mostrar '—' onde o pacote não tem gols, 1997/98), fora das minhas pastas. O pacote continua com os gols vazios.
- Números: nca-1: edições 95 -> 95, jogos 4776 -> 4776, clubes 48 -> 48 (sem mudança). Mudaram 14 observações de jogo (notas de várias linhas agora inteiras, código comum) e o 1999/00 San Marcos x Real Estelí (3º lugar), que passou de awd para wo. Rebaixados: +6 (1988 Xilotepelt, 1998/99 Matagalpa, 2006/07 Scorpión, 2007/08 América, 2013/14 San Marcos, 2026 Clausura Real Madriz). Artilheiros 4 -> 0. blz-1: edições 55 -> 55; jogos 2908 -> 2909, porque entrou o 'Southern U. drw Juventud' de 1998/99 como emp (código comum); clubes 63 -> 61 (La Victoria juntado ao Nizhee Corozal e Toledo Ambassadors ao Freedom Fighters; o Benque Viejo United de 2005/06 e 2006 agora é o Benque Viejo DC United, sem mudar a contagem). Rebaixados 4 -> 7 (2001/02 Lazio e Acros, 2003 Jacintoville). Artilheiros 3 -> 0. Também mudaram: o ano_fim de 3 Aperturas e 9 jogos de 2000/01 que ficaram sem data, com 'data entre ...' (código comum).
- Campeões e vices: nca-1: os 95 campeões e os vices iguais aos de antes de hoje (só mudou a ordem do 3º e 4º de 1999/00 e do 9º e 10º de 2006/07). blz-1: os campeões batem com a lista. Por decisão do Guilherme mudou só o nome de exibição: o La Victoria (campeão de 1991, 1991/92 e 1993/94) agora é 'Nizhee Corozal' (D-222 A), e o vice de 2010 Apertura, antes 'Toledo Ambassadors', agora é 'Freedom Fighters' (D-224 A). Nenhuma edição que fechava deixou de fechar: em 2005 a tabela volta a fechar com o CORRIGE, e em 1998/99 passou a fechar.

**`mtq-1`, `glp-1`** (mtq-1: 108 edições, 4461 jogos, 65 clubes novos -> OK; glp-1: 88 edições, 3991 jogos, 58 clubes novos -> OK)

- MTQ1-001: O código comum resolveu: com CORTE_REBAIXA ele marcou 65 clubes com a nota "abaixo da linha de corte da tabela da RSSSF; não joga a <seguinte>". São os 62 da lista do revisor e mais 3 que a página sustenta, todos conferidos na martinpre61: 1952/53 Olympique e Racing Club, abaixo da 2ª linha e fora da tabela de 1953/54; 1956/57 Club Franciscain, que não está nos resultados conhecidos de 1957/58, onde os 10 clubes são outros. Pus mais 6 em explicacoes.REBAIXADOS_OUTRAS_FONTES, casos que o comum não lê e a página sustenta: 1952/53 Intrépide (entre as duas linhas, perdeu a repescagem "Renouveau 1-0 Intrépide", fora de 1953/54); 1953/54 Renouveau (perdeu "US Robert 4-1 Renouveau"), Club Franciscain e Excelsior (abaixo da linha; a tabela começa com " .Club Colonial, Gauloise, Stade Spiritain", o que corta o bloco que o comum lê; fora de 1954/55); 1957/58 Gauloise e Excelsior (abaixo da linha nas "Final placings" com " ."; fora de 1958/59). Rebaixados da mtq-1: 89 -> 158.
- MTQ1-002: O código comum resolveu: na 2012/13, CS Bélimois e US Marinoise ficam sem a marca, com a nota "não rebaixado: a página diz que foi mantido na divisão" (a frase "not relegated" da 2ª versão da frant2013).
- MTQ1-003: 1947 sem vice. Em coleta/mtq-1/importar.py, PLAYOFF_SEM_JOGOS põe Assaut e Club Franciscain logo abaixo do campeão (posições 2 e 3, marca sem_vice, a nota diz "2º ou 3º, sem ordem conhecida"); depois vem o Groupe Centre, com o Good Luck em 4º. FASES_SEM_JOGOS cria a "Fase final" sem jogos. Em edicoes.py, a observação "vice não definido: o play-off do título teve Aigle Sportif, Assaut e Club Franciscain, sem os resultados".
- MTQ1-004: D-217 A: 1983 e 1986/87 ficam com o campeão desconhecido. A observação da edição (edicoes.py, sem_campeao) diz "a Wikipédia fr e o ogol dão o RC Rivière-Pilote" (1983) e "... o Excelsior" (1986/87), "que a RSSSF não confirma". As EXPLICACOES também foram atualizadas.
- MTQ1-005: explicacoes.MANDO_OGOL, aplicado em importar.montar: troquei o mando dos 7 jogos (2011/12 frant2012:725; 2012/13 frant2013:744, 803, 881; 2013/14 frant2014:738, 763, 910). O placar é o mesmo, com os lados trocados. A observação diz "mando pelo ogol; a RSSSF dá o inverso" e o fonte_id ganha " ogol:<id>".
- MTQ1-006: explicacoes.PLACAR_OGOL: nos 8 jogos fica o placar da RSSSF. A observação diz "o ogol dá X; fica o placar da RSSSF, com que a tabela da página fecha" e o fonte_id ganha " ogol:<id>".
- MTQ1-007: Tirei de importar.TOPS o artilheiro de 1991/92 (uma fonte só). Os outros 4 anos ficam com TOPS_FONTE "RSSSF (...) + Wikipédia fr (Championnat de la Martinique de football AAAA-AAAA, \"meilleur buteur\")". Artilheiros: 6 -> 5 linhas.
- MTQ1-008: conferir.py, GRUPOS_DA_PAGINA (1946 a 1949/50): o grupo de cada jogo é o do título da página (Nord, Sud, Centre). A "Primeira fase" passou a ser do tipo grupos, com 3 grupos (1946 com NUM_GRUPOS=3, porque o Centre só tem a ordem final), e 1947 ganhou a "Fase final" sem jogos. Formato: "jogos incompletos; 3 grupos + pontos corridos".
- MTQ1-009: coleta/mtq-1/ler_rsssf.py (_datas_martinica): o leitor da liga não troca mais dois dias ou intervalo por "[date unknown]". O "or" vira ",", o ", replay" sai e a linha passa para o leitor comum, que deixa o jogo sem data com "data entre ... (a página dá só o intervalo)". Só o intervalo com "?", "[Nov 22 (Oct 22?)]" e "[Dec/Jan]" continuam como data desconhecida. São 268 jogos com "data entre" e nenhuma data mudou. Também corrigi o comentário que dizia que o "drw" fica de fora.
- MTQ1-010: importar.py: pontuação vazia nas edições sem jogos e sem tabela (1919 a 1922, 1934, 1936 a 1938, 1980/81 a 1998/99 só com o campeão); NUM_CLUBES 1919=3; LINHA_NAO_FECHA: 1991/92 RC Arlésien sem ajuste (+2 saiu), com a nota "soma 24 jogos em 26", e 1992/93 Espoir com a nota "soma 26 jogos em 25" (o ajuste 0 fica). Em edicoes.py, 1986/87 fica só com "campeão desconhecido", sem o texto de "só o campeão".
- GLP1-001: O código comum resolveu, com FIM_REBAIXADOS: a Gauloise de Basse-Terre de 2012/13 está sem a marca. Também saiu a nota "rebaixado" errada da mesma Gauloise em 2014/15 (vice; vinha do "11.Gauloise (Trinité) ... Relegated" da 2ª divisão da Martinica na frant2015).
- GLP1-002: coleta/glp-1/importar.py: TOPS e TOPS_FONTE vazios. As 18 linhas de uma fonte só saíram, com o motivo no comentário. Artilheiros: 18 -> 0.
- GLP1-003: D-218 (a B, b A), em coleta/glp-1/importar.py: no montar, a 1996/97 fica só com os 83 jogos com clube de Guadalupe (107 -> 83; a mtq-1 fica com os 107). A nota da classificação diz "Nº clube de Guadalupe; Nº na tabela conjunta das Antilhas": o vice Red Star tem "2º clube de Guadalupe; 4º na tabela conjunta das Antilhas". num_clubes 12 -> 6. EXPLICACOES de 1996/97 atualizada. Os 83 jogos são iguais, um a um, aos da mtq-1 (data, mando, placar, rodada, observação).
- GLP1-004: O código comum resolveu: a continuação da nota na coluna da direita já vai para o jogo de cima, e os 4 jogos (AJCS x Etoile, AJCS x AS Gosier, Amical x Juventus, Red Star x CS Moulien) estão com a observação limpa. A nota de cima agora está inteira, por exemplo "originally reported 0-0: possibly Frégate dns". O leitor próprio só chama o comum, então não precisou de conserto.
- GLP1-005: coleta/glp-1/ler_rsssf.py: o intervalo ("[Apr 4-6]", "[Mar 8,9]", "[Jan 8.9]" e "[Feb 28-Mar 2]" ou "or" também) vai para o leitor comum, com "." e "or" trocados por ",". Só o intervalo com "?", o "[Mmm/Mmm]" e o "played later" ficam como data desconhecida. São 135 jogos com "data entre ...".
- GLP1-006: Sem mexer no nomes_ogol.py do comum: em coleta/glp-1/clubes_glp.py, as regras de USR e AS Le Moule passaram a aceitar "USR Sainte-Rose" e "AS Moulienne" (o acrescentar do comum resolve pelo clube() da liga). Os nomes_fonte agora têm ogol:USR Sainte-Rose:2017-2021 e ogol:AS Moulienne:2024. Em edicoes.py, 2024/25 tem a observação "o US Cambrefort foi excluído (\"excluded\"; a página não dá os números) e fica fora da classificação".
- GLP1-007: Na observação da competição (importar.py), "Pontuação 4-2-1 de 1987/88 em diante (antes, as páginas só dão a de 1946/47, 2-1-0, e a de 1953/54, 3-2-1)" e "1944/45 em dois grupos e uma final". A 1945/46 tem só "campeão desconhecido (lista da RSSSF: \"unknown [CS Moulien finished 4th]\"); o CS Moulien foi o 4º" (edicoes.py), e o docstring do edicoes.py foi corrigido. Também atualizei o texto de 2002/03, que ainda dizia que os "drw" ficavam de fora.
- Números: mtq-1: 108 edições (igual); jogos 4454 -> 4461 (+7 empates \"drw\" que o comum passou a ler como emp: 1959/60 +1, 1960/61 +5, 2000/01 +1); 65 clubes (igual); rebaixados 89 -> 158; artilheiros 6 -> 5; num_clubes de 1919: 1 -> 3. glp-1: 88 edições (igual); jogos 4012 -> 3991 (+3 \"drw\" de 2002/03 pelo comum e -24 jogos Martinica x Martinica de 1996/97 pela D-218); 58 clubes (igual); artilheiros 18 -> 0; num_clubes de 1996/97: 12 -> 6.
- Campeões e vices: O campeão de todas as edições continua batendo com a lista nas duas ligas (comparado com antes2: nenhum campeão mudou). Vices: mtq-1 1947 Good Luck -> vazio (MTQ1-003, D-02/D-31). Na glp-1 nenhum vice mudou (o Red Star de 1996/97 continua vice, agora com a nota da D-218). Nenhuma edição que fechava deixou de fechar: as divergências de tabela são as mesmas de antes (mtq-1 2005/06 7 e 2006/07 1; glp-1 2003/04 1 e 2006/07 2, todas da própria página e explicadas).

**`dma-1`, `aru-1`, `tca-1`** (dma-1: 62 edições, 1346 jogos, 50 clubes novos -> OK; aru-1: 89 edições, 2485 jogos, 49 clubes novos -> OK; tca-1: 27 edições, 886 jogos, 45 clubes novos -> OK)

- DMA1-001: 1986 Celtic United: o código comum já põe a linha no fim, sem números (conferido). 2006/07: a classificação agora é o topo da tabela final com as posições da página: 1 South East, 2 Portsmouth Bombers (14 jogos, 29 pontos), 7 Pointe Michel FC (14 jogos), 8 ACS Zebians (14 jogos, rebaixado, nota "1 ponto atrás do 7º"). Feito com TOPO_FINAL e TOPO_FINAL_MAO em coleta/dma-1/importar.py. 2007/08: Kensborough United entra no fim, sem números, como rebaixado (REBAIXADOS_OUTRAS_FONTES em explicacoes.py, a página domi08 diz "Relegated: RIC Kensbro"). Agora são 21 rebaixados.
- D-215 (DMA1-005): Opção A. O Kubuli All Stars continua junto. Em 1987 e 1988 a linha dele na classificação leva a nota "ligado ao Kubuli All Stars pelo nome da vila (Saint Joseph) e do patrocinador (D-215)" (NOTA_KUBULI em importar.py). A mesma nota vai na observação das edições 1987, 1988 e 2009/10, nas EXPLICACOES e no texto do clubes_dma.py.
- D-216 (DMA1-004): Opção A. 2010/11 continua fora; nada mudou no pacote, que já estava assim.
- DMA1-006: 2005/06: Harlem United 14 9-2-3 29 e Portsmouth Bombers 14 8-4-2 28, do topo da tabela final (domi06:87). Os outros 6 ficam com os números da 2ª tabela do meio do campeonato e a nota NOTA_MEIO. 2006/07: o vice tem agora 14 jogos e 29 pontos. 2009/10: só o campeão e o vice, sem números; a tabela de outubro saiu (SO_CAMPEAO_E_VICE). Tudo em importar.py.
- DMA1-009: 2026: o jogo abandonado de 18/06 (domi2026:123) é descartado pelo CORRIGE. Fica um registro só, o awd 3-0 de 01/07, com a observação "abandonado em 18/06/2026 por falta de luz; dado ao Harlem United em 01/07" (OBS_JOGO novo em explicacoes.py). 2026 tem agora 90 jogos, o número esperado.
- DMA1-002: Resolvido pelo código comum: os 4 "drw" (1965, 2016/17 e dois em 2018/19) entram como emp, com a observação. A tabela de 2016/17 agora fecha. Corrigi as EXPLICACOES de 1965, 2016/17 e 2018/19, que diziam que o drw ficava de fora.
- DMA1-003: Resolvido pelo código comum: o artilheiros.csv ficou vazio, porque a contagem dos gols com autor saiu. A lista TOPS fica vazia, com comentário: os artilheiros da RSSSF (1986, 2001/02) e da Wikipédia (2023 a 2025) têm uma fonte só (D-75).
- DMA1-007: 2006/07 Bath Estate x Bombers: resolvido pelo código comum; a observação agora tem o bt/lt e o intervalo de datas. 2018/19: os 4 jogos com data com interrogação ([Sep 2?], [Sep 16?], [Sep 22?], [Sep 29?]) continuam sem data (regra RC5-059). Eles ganham a observação "data provável DD/MM/AAAA (a página: ...)" (data_provavel em importar.py, que vale para toda a liga: também 1969, 1971, 1972, 1978, 1988, 2005/06 e 2009). O ogol dá as mesmas datas, o que está dito nas EXPLICACOES.
- DMA1-008: 2006/07: os 6 jogos de fevereiro e março (domi07 linhas 34, 35, 38, 43, 45 e 46) ficam sem a rodada 7 que herdavam (SEM_RODADA em explicacoes.py).
- DMA1-010: 1968: classificação pelo único jogo (PELOS_JOGOS). Cedar United 1º (1 jogo, 1-0-0, 4-2, 2 pontos) e Combermere SC 2º (1 jogo, 0-0-1, 2-4, 0 pontos). O Combermere é o vice, com a nota "a página não chama de vice: só dois clubes jogaram a Division I (D-02)".
- DMA1-011: 2012/13: o mando vem do ogol do cache (data/cache/ogol-dma-1/65759.json). 22 jogos trocaram de mando, cada um com a observação e o link do ogol (_mando_ogol e NOMES_OGOL_MANDO em importar.py). Um 23º ficou como estava porque a data do ogol está 21 dias diferente. Nas outras edições com jogos, a observação da edição diz "mando nominal: a ordem da página ...".
- DMA1-012: 1987 tem agora num_clubes = 8 (contados pela tabela, nas edições sem jogos). A fonte do vice que vem da página saiu de "lista de campeões" e de "o vice da final": agora é "RSSSF (domiAA, topo da tabela final)" em 1999, 2006/07 etc., "RSSSF (domi98, texto da página)" em 1998 e "RSSSF (domi2010, texto da página: Runners-up)" em 2009/10 (FONTE_VICE).
- ARU1-001: 2009/10 Brazil Juniors e Sportboys: lista com dois clubes em REBAIXADOS_OUTRAS_FONTES, pelo texto aruba2010 "were both relegated". 2013/14 Caiquetio: pela mesma lista (aruba2014). 2011/12 Independiente Caravel: já vinha marcado pelo comum (conferido). 2022/23 SC United e Independiente Porto Caravel: liguei CORTE_REBAIXA = True em coleta/aru-1/ler_rsssf.py; os dois estão abaixo da linha de corte e não jogam 2023/24. 2003/04 Riverplate: conferido na página, é o 10º abaixo da linha "------" e não joga 2004/05, então fica rebaixado pelo corte. A mesma regra marcou mais dois casos: 1949 La Fama (abaixo do corte, repescagem não jogada, A-Klasse reduzido) e 2006/07 Juventud Tanki Leendert (10º abaixo da linha, fora de 2007/08). Duas marcas erradas que o corte daria foram tiradas com NAO_REBAIXADOS, citando o texto da página: 2023/24 Atletico Santa Fe ("Santa Fe remain at first level", depois desistiu) e 2024/25 SC United (desistiu depois da temporada).
- ARU1-002: 2002: as linhas da tabela da fase semifinal (aruba02:117) ficam com os pontos pela conta V-E-D. Estrella 11, Caravel 10 e Dakota 10, ajuste 0, com a nota "a página repete na fase semifinal os pontos da fase regular" (PONTOS_REPETIDOS em importar.py).
- ARU1-003: D-35: os clubes passaram a se chamar "Riverplate (Aruba)", "Sportboys (Aruba)" e "Pan Am (Aruba)" em coleta/aru-1/clubes_aru.py (CLUBES, REGRAS e texto do arquivo). O testar_carga dá OK.
- ARU1-004: 1953/54 San Nicolas Juniors: ajuste -10, como a página, com o motivo dela (desistiu depois de faltar a quatro jogos). 1951 Hollandia e Volharding, 1963/64 Tropical, 1970/71 San Nicolas Juniors, 2009/10 Bubali, 2015/16 Bubali e 2016/17 Caravel: cada um com o motivo que a página escreve (MOTIVO_AJUSTE). Os outros "[-N]" sem motivo na página levam "a página tira N ponto(s) sem dizer o motivo" no lugar da nota genérica de punição.
- ARU1-005: 2000: ano_fim passou a 2001 em coleta/aru-1/edicoes.py, porque a final foi em março de 2001. O rótulo "2000" fica. As datas dos jogos não mudaram.
- TCA1-001 (D-226 B): Opção B. O "ogol:Academy Eagles" sai do Academy Eagles (2018) e fica só no Academy Eagles (NOMES_OGOL_FORA em coleta/tca-1/importar.py). O texto do clubes_tca.py fala da D-226.
- TCA1-002: 2012: os dois HAB x SWA Sharks de 07/04 ficam, com a observação da página (OBS_JOGO novo em explicacoes.py e importar.py), mais a entrada DOBROS_OK e a explicação da edição.
- TCA1-003: Entraram no clubes.csv os nomes do ogol "ogol:Hab:2012" (HAB FC), "ogol:Pedagogue:2012" (Teachers FC) e "ogol:Small World:2017" (Small World United FC) (NOMES_OGOL_MAIS). O calendário do cache não os traz com escudo, e por isso o nomes_ogol não os pegava.
- ARU1-001 (2005/06 Sportboys e Estudiantes) (não feito): Conferi na página aruba06: ela não tem texto de rebaixamento nem linha de corte em cima do 9º e do 10º. Os dois não jogam 2006/07, e o Estudiantes aparece na repescagem da Division Uno 2006/07 como promovido, o que indica que ele caiu. Mesmo assim, nenhuma fonte diz isso, e não marquei para não inventar dado. Precisa de uma 2ª fonte (Wikipédia ou jornal).
- DMA1-011 (um dos 23) (não feito): Aicons x Wacky Rollers de 23/09/2012: o ogol põe o jogo em 02/09, 21 dias antes. Não casa com segurança e fica a ordem da página.
- DMA1-013 a DMA1-018, ARU1-006, TCA1-004, TCA1-005 (não é erro): O revisor já os marcou como nao-e-erro no achados.csv. Conferi depois dos consertos: os campeões das 3 ligas continuam iguais aos do pacote de antes (antes2), e nenhum jogo do ogol mudou placar.
- Números: dma-1: edições 62 -> 62; jogos 1343 -> 1346 (+4 drw que agora entram como emp, pelo código comum; -1 do jogo de 2026 que estava em dobro, DMA1-009); clubes 50 -> 50. aru-1: edições 89 -> 89; jogos 2481 -> 2485 (+4 pelo código comum: 1998 passou de 10 para 13 jogos e 2001 de 48 para 49); clubes 49 -> 49, com 3 nomes trocados pela D-35. tca-1: edições 27 -> 27; jogos 885 -> 886 (+1 pelo código comum em 2001, cuja tabela agora fecha); clubes 45 -> 45.
- Campeões e vices: Batem com a lista nas 3 ligas: o campeão de toda edição é o mesmo do pacote de antes (antes2). Na aru-1 a única diferença é o sufixo novo \"(Aruba)\". Os vices são os mesmos, com uma exceção: dma-1 1968 passou a ter vice (Combermere SC), pela sugestão do DMA1-010 e pela D-02. Nenhuma edição que fechava deixou de fechar. Na dma-1, 2016/17 passou a fechar; na tca-1, 2001 passou a fechar.

**`skn-1`, `ber-1`** (skn-1: 50 edições, 2329 jogos, 1 clubes novos -> OK; ber-1: 63 edições, 2337 jogos, 32 clubes novos -> OK)

- SKN1-001: coleta/skn-1/ler_rsssf.py: a tabela que vem depois de um título de fase final (Final Four, Super Four/Six, Championship Playoff) agora fica com a fase "Fase final" (pela fase do último título; antes era sempre ""). A D-02 passa a ordenar do 3º para baixo por ela. Conferido contra a lista do revisor: 2002/03 3 Garden 4 Cayon; 2004/05 3 Garden 4 Newtown; 2005/06 1 Village, 2 St. Paul's, 3 Garden, 4 Newtown, 5 Conaree, 6 St. Peter's, 7 Cayon; 2010/11 3 Conaree 4 Newtown; 2012/13 3 Village 4 Garden; 2015/16 3 St. Paul's 4 Newtown; 2019/20 3 Cayon, 4 Garden, 5 St. Peter's, 6 Conaree; 2021/22 3 Garden, 4 Village, 5 St. Peter's, 6 Cayon; 2023 3 UORJ, 4 Cayon, 5 Conaree, 6 Newtown. A D-02 nas edições incompletas já vinha do comum
- SKN1-002: resolvido pelo código comum: 2011/12 Cayon Rockets e Mantab sem a marca, com a nota "não rebaixado: a página diz que foi mantido na divisão" (eventually retained). Conferido no pacote
- SKN1-003: explicacoes.py da skn-1: REBAIXADOS_OUTRAS_FONTES['1999'] = St. Peter's (frase de stkitts00); ele entra no fim da classificação, sem posição. Em 2001/02 o comum já põe St. Peter's e Blackburns. Para o Blackburns, NAO_REBAIXADOS['2001/02'] com a nota "a página dá rebaixado, mas jogou 2002/03 na 1ª divisão"
- SKN1-004: REBAIXADOS_OUTRAS_FONTES da skn-1, com a prova em cada um: 2002/03 Blackburns (Division I de 2003/04, stkitts04), 2003/04 Cayon Rockets (Division I de 2004/05, "Cayon promoted"), 2006/07 Cayon Rockets (Wikipédia en, e fora da tabela de 2007/08), 2008/09 St. Thomas Trinity Strikers (abaixo da linha de corte; "St. Thomas Strikers promoted" em stkitts2010) e 2009/10 [CFBC, WAHS] (Division One de 2010/11)
- SKN1-005: 2001/02: TABELAS_FORA tira a tabela " 1.Garden Hotspurs 3 3 0 0" (é da 3ª rodada). Campeão e vice ficam sem números, pela lista. NUM_CLUBES['2001/02'] = 7 (o Blackburns não tem jogo), aplicado em importar.py. Newtown, St. Paul's e Village ficam para a lista D-38; a explicação está no relatório
- SKN1-006: CORRIGE da skn-1 tira o jogo de pré-temporada (2001/02, stkitts02:21, Cayon 1-1 Garden Hotspurs)
- SKN1-007: resolvido pelo código comum: datas 16/05/2009 nos dois jogos e 26/11/2019 no Cayon x St. Peter's, e observações sem o texto da data. Na liga, CORRIGE põe o Challengers United 3-0 Parsons como "awd" e OBS_JOGO acrescenta "não disputado; aparentemente dado ao Challengers United"
- SKN1-008: o comum resolveu 2008/09, 2010/11, 2013/14 e 2025. Na liga, CONSERTA_TEXTO junta as notas de três linhas de 1996 (stkitts96 l.14-16: a nota vazia passa a ser a observação inteira) e de 1997 (stkitts97 l.15-17: "...later points awarded to Cayon anyway")
- SKN1-009: 2001/02: CONSERTA_TEXTO stkitts02:60 ("Cayon  Rockets": acabou a observação "Rockets"). Novo dicionário RODADAS em explicacoes.py, aplicado no ler_rsssf.py: os jogos de fevereiro ficam sem rodada e os dois da Round 1 do Final Four ficam com a rodada 1
- SKN1-010: edicoes.py da skn-1, _nome por época e sem patrocinador: Campeonato São-Cristovense <ano> até 1998 (nome desconhecido); Premier Division de 1999 a 2006/07; SKNFA Premier League em 2007/08 (é o título da página stkitts08, "Bmobile SKNFA Premier League"); SKNFA Super League de 2008/09 a 2017/18; SKNFA Premier League de 2019/20 em diante
- SKN1-011: D-210 A em clubes_skn.py: "spd united" passa a ser Saddlers United (2010 em diante). SPD United sai de CLUBES e fica como nome da fonte (rsssf:SPD United:2012-2016). A fusão de 2010 e o "renamed" estão no docstring e no relatório. O Saddlers FC de 2000/01 continua à parte
- SKN1-012: OBS_JOGO da skn-1: os 7 jogos levam "a SKNFA (sknfa.com) dá X; fica o placar da RSSSF" (2015/16 stkitts2016:52; 2016/17 stkitts2017:59, onde o vencedor muda; 2017/18 stkitts2018:235 e 257; 2021/22 stkitts2021:72 e 109; 2024 stkitts2024:229)
- SKN1-017: edição 1978 a partir de stkitts78 (linhas 14 a 92), marcada incompleta. A classificação é a tabela de 9 clubes, com 2 pontos por vitória: vice Newtown United, Soho e Chelsea rebaixados pelo "[relegated]". Entram 33 jogos: 27 com placar e 6 "bt"; os 3 sem resultado ficam de fora. A data "dd- m-aa" no começo da linha é lida em ler_rsssf.py (PAGINAS_DATA_DMA). O autores.py aceita "/" e "x2". Clubes: Del Monte Rovers = Rovers FC, Sun Island Chelsea = Chelsea, e o clube novo "Soho" (Electrofab Soho, Sandy Point); o Blackburns vale desde 1970. Em 1963 o Rivals entra em 3º, sem números (TERCEIROS)
- SKN1-018: resolvido pelo código comum: os dois "drw" de 2004/05 (stkitts05:58 e :65) entraram como emp (agora 25 jogos). O comentário "drw ficam de fora" do ler_rsssf.py foi corrigido
- SKN1-019: autores.py da skn-1 tira as aspas soltas (o nome vira "Orlando Mitchum") e o "(also credited to X)": o jogo de 16/07/2009 fica com os 3 autores (Blanchette 2', Hodge 25', Isaac 66'). OBS_JOGO avisa "também creditado ao Rasheed Hodge"
- BER1-001: resolvido pelo código comum (FIM_REBAIXADOS): 2006/07 PHC Zebras sem a marca. Conferido; explicação no relatório
- BER1-002: o comum (CORTE_REBAIXA) já marca Somerset Trojans e Somerset Eagles em 1995/96 e Hamilton Parish em 1998/99 (conferido). Na liga: REBAIXADOS_OUTRAS_FONTES['1998/99'] = Devonshire Cougars (berm00, First Division 1999/00), e a observação da edição 1998/99 diz que a tabela é parcial (16 e 17 jogos) e que a ordem do 8º ao 10º não é conhecida
- BER1-003: 1997/98: o comum já punha Hotels International e PHC Zebras. Na liga: TERCEIROS põe o Boulevard Blazers em 3º pela nota de berm98. JOGARAM_SEM_POSICAO (importar.py) põe os outros 5 que jogaram (Devonshire Colts, Devonshire Cougars, North Village, Somerset Trojans, Southampton Rangers) no fim, sem posição, sem números e com nota, antes dos rebaixados. A varredura não acusa mais "jogou e não está na classificação"
- BER1-004: NAO_REBAIXADOS['1999/00'] = Southampton Rangers, com a frase de berm00 e berm01 (ficou com a vaga do Vasco)
- BER1-005: resolvido pelo código comum: entraram os 9 jogos do "Saint David's" em casa em 2010/11 (90 jogos). Na liga, o edicoes.py tira 2010/11 da lista de incompletas: o formato volta a "pontos corridos" e a tabela passa a ser conferida (1 ok)
- BER1-006: clubes_ber.py: a regra do St. George's Colts aceita "cricket club" e "cc". O vice de 1969/70 agora é St. George's Colts
- BER1-007: TOPS e TOPS_FONTE no importar.py da ber-1, fonte "RSSSF (bermAA, Topscorer[s]) + Wikipédia en (Bermudian Premier Division, Top scorers)": 11 artilheiros em 8 edições (1974/75 Darrell e Horton 10; 1976/77 Ralph Bean e Michael Williams 14; 2002/03 Beach 20; 2003/04 Beach 17; 2005/06 Zuill 11; 2007/08 Steede 15; 2008/09 Beach 16; 2010/11 Beach e Steede 13). Ficam de fora 1999/00, 2004/05, 2006/07 e 2024/25 (as fontes não conferem, D-75)
- BER1-008: novo CLASSIF_CORRIGE em explicacoes.py, aplicado no importar.py: 2007/08 PHC 9-3-2 e North Village 8-5-1 (pelos jogos), ajuste 0, com a nota "a tabela da página dá 10-2-2 / 7-6-1, que não fecha...". Nas outras edições o comum já dá "os números da página não fecham com os pontos" (conferido em 1966/67, 1970/71, 1973/74 e 1995/96)
- BER1-009: 1974/75: CORRIGE descarta a linha berm75:46 ("YMSC 1-1 1-1 PHC", os 2 jogos repetidos; ficam 34 jogos). Os dois pares YMSC x Cougars (l.42 e l.47) levam a observação de que um deles é provavelmente contra o Devonshire Colts
- BER1-010: 1974/75: a classificação recebe por CLASSIF_CORRIGE os números que a página dá: gols do Hotels (39-25) e do Trojans (43-30), YMSC 8-3-7 30-28, PHC 5-8-5 32-22 e BAA 0-0-18 11-67. O CONSERTA_TEXTO continua só para a tabela de pontos ler a ordem inteira, com o comentário novo
- BER1-011: resolvido pelo código comum: os 7 drw entraram como emp. Na liga foram corrigidos a explicação de 2000/01 e o comentário do ler_rsssf.py, que diziam que o drw ficava de fora
- BER1-012: D-211 A em clubes_ber.py: "west end rovers" passa a ser Somerset Trojans (até 1964). NOTA_CLASSIF de 1963/64: "West End Rovers; fundiu-se com o Somerset Colts em 1964 (Somerset Cricket Club)"
- BER1-013: D-212 A em clubes_ber.py: Devonshire Recreation Club / Devonshire RC passam a ser Devonshire Cougars, com notas em 1964/65 e no vice de 1978/79. Antes eram dois clubes; agora o pacote tem 32 clubes
- BER1-014: resolvido pelo código comum: os 5 jogos da rodada 18 de 2019/20 ficaram sem data. Na liga, OBS_JOGO acrescenta "não jogado; 0-0 dado em 27/05/2020"
- BER1-015: resolvido pelo código comum: 1996/97 rodada 14 sem data, com "data entre 28/02/1997 e 02/03/1997". Conferido
- BER1-016: resolvido pelo código comum: o Dandy Town lt Cougars ficou com a nota do intervalo 24-25/11/2001. Conferido
- BER1-017: CONSERTA_TEXTO berm2014: l.146 "Round 31" vira "Round 13" e l.194 "Roud 18" vira "Round 18" (5 jogos na rodada 13 e 5 na 18)
- BER1-018: OBS_JOGO nos dois jogos de 1995/96 com o Eagles repetido na rodada 14 (berm96:124 e :125). Nenhum clube foi trocado
- BER1-019: resolvido pelo código comum: as 7 edições dão "pontos corridos (só a tabela)", as 22 dão "só o campeão e o vice" e 1969/70 já dá "só o campeão e o vice" com o vice novo. Conferido
- BER1-020: a observação de 1990/91 diz que o vice é duvidoso na lista da RSSSF ("Hamilton International (?)"). No importar.py, o clube que só vem da lista tem nomes_fonte 'rsssf:' em vez de 'wikipedia:'
- BER1-021: conferir.py da ber-1: na edição sem campeão, a "Table at abandonment/suspension" não é parcial. 2020/21 passa a usar a tabela da página (RSSSF berm2021) como classificação, conferida com os jogos (1 tabela ok); continua sem campeão, vice e pódio
- BER1-022: autores.py da ber-1: "?pen" passa a ser pênalti sem minuto, e o "?pen" sozinho conta como mais um gol do autor anterior. O gol do Shannon Burgess (2003-04, berm04:68) agora é tipo penalti, e uma observação no jogo explica
- BER1-030: resolvido pelo código comum: os dois jogos de 2001/02 ficaram sem data, com "outubro de 2001" e "fevereiro de 2002 (a página dá só o mês)". Conferido
- BER1-031: resolvido pelo código comum: as notas de 1996/97, 2003/04, 2013/14, 2014/15, 2016/17, 2019/20 e 2021/22 ficaram inteiras, e os pedaços saíram dos jogos de baixo. Conferido no diff
- SKN1-013 (não feito): quem_corrige = banco-painel (bandeira e escudos da SKN). Não é desta coleta
- BER1-023 (não feito): quem_corrige = banco-painel (país BER, bandeira e escudos). Não é desta coleta
- Números: skn-1, jogos: 2295 (antes de hoje) -> 2297 (com o código comum, +2 drw de 2004/05) -> 2329. Os 32 a mais são os 33 jogos da edição 1978 (SKN1-017) menos o jogo de pré-temporada de 2001/02 (SKN1-006). Edições continuam 50. Clubes continuam 34: sai SPD United (D-210, agora Saddlers United) e entra Soho (1978). O teste de carga diz \"1 clubes ... apagados\" (o SPD United). Na edição 2001/02 o num_clubes vai de 6 para 7; na 1978, de 0 para 9, e ela ganha o vice Newtown United. Artilheiros continuam 0.  ber-1, jogos: 2323 (antes de hoje) -> 2339 (com o comum, +7 drw e +9 do Saint David's em 2010/11) -> 2337 (-2, a linha repetida YMSC x PHC de 1974/75). Edições continuam 63. Clubes: 34 -> 32 (West End Rovers vai para Somerset Trojans, D-211; Devonshire Recreation Club vai para Devonshire Cougars, D-212). Artilheiros: 0 -> 11, em 8 edições. 1969/70 ganha o vice St. George's Colts.
- Campeões e vices: O campeão de toda edição continua batendo com a lista da RSSSF nas duas ligas: skn-1 50/50, ber-1 62/62, e 2020/21 de Bermudas segue sem campeão (D-31). Mudaram só vices, por ordem ou decisão: o vice de 1978 (Newtown United) entrou pela tabela da página, o de 1969/70 de Bermudas (St. George's Colts) entrou pela lista, e o de 1978/79 de Bermudas mudou de nome para Devonshire Cougars (D-212). Nenhuma edição que fechava deixou de fechar. A conferência só ganhou tabelas: ber 2010/11 e 2020/21 agora conferem 1 tabela ok cada; skn 1978 tem 33 jogos e 0 divergências no conferir.

**`atg-1`, `vin-1`, `lca-1`, `cub-1`, `dom-1`** (atg-1: 53 edições, 2433 jogos, 0 clubes novos -> OK; vin-1: 18 edições, 839 jogos, 1 clubes novos -> OK; lca-1: 26 edições, 537 jogos, 1 clubes novos -> OK; cub-1: 107 edições, 3758 jogos, 8 clubes novos -> OK; dom-1: 48 edições, 1625 jogos, 8 clubes novos -> OK)

- LCA1-001: Resolvido pelo código comum. Conferi em lca-1 2016: Ciceron Seagulls (4º) e Rovers United (5º) entram rebaixados no fim, sem números, com a nota 'posição desconhecida; a página dá como rebaixado'. O Rovers United já está no clubes.csv. A ordem dos dois mudava de uma importação para outra (o comum pega os nomes de um conjunto). Agora ela é fixa, em ordem alfabética, que é também a ordem da página (coleta/lca-1/importar.py). EXPLICACOES['2016'] corrigida (coleta/lca-1/explicacoes.py).
- ATG1-010: atg-1: Empire (1983/84) e Tryum (1994/95) entram na REBAIXADOS_OUTRAS_FONTES, com a frase da lista de campeões ([*5]) e da antig95. Os dois ficam no fim da classificação, sem posição nem números, marcados como rebaixados e sem virar vice. Tirei de EXPLICACOES e do comentário do edicoes.py o texto 'o banco pede a posição' (coleta/atg-1/explicacoes.py, edicoes.py).
- ATG1-003: atg-1 1974/75: a dúvida da D-138 b está agora em três lugares. Na observação da edição (edicoes.py), na linha do Aston Villa (Antígua) na classificação de 1974/75 (NOTAS_CLASSIFICACAO nova em explicacoes.py, aplicada no importar.py) e numa coluna nova 'observacao' do clubes.csv para o Aston Villa (Antígua) (OBS_CLUBE no importar.py).
- CUB1-013: cub-1: a lista TOPS (coleta/cub-1/importar.py) ganhou as temporadas da cubatops que batem com a Wikipédia es, como o revisor listou: 1941, 1944, 1975-1977, 1979 (4 com 7 gols), 1981, 1983-1987, 1992-1998, 2005/06, 2008/09, 2012, 2013, 2015 e 2016. A fonte é 'RSSSF (cubatops, lista de artilheiros) e Wikipédia es', com a grafia da cubatops quando é outra. 2007/08, 1980 e os anos sem gols ficaram de fora. Copiei a página do revisor para data/coleta/cub-1/rsssf/cubatops.html. Foram de 11 para 47 linhas. Incluí também 1978/79, 1988/89, 1989/90, 1990/91 e 1991/92, que não estão na nota (ver alertas).
- RC5-154: vin-1 2003/04: num_clubes 2 -> 28, por NUM_CLUBES['2003/04'] em coleta/vin-1/explicacoes.py (Searchlight de 30/04 e 07/05/2004, D-143). A observação da edição ganhou '28 clubes: ...; o pacote tem só a final'.
- RC5-155: dom-1: OGOL_FORA agora tira 'ogol:Don Bosco' também do Moca FC (coleta/dom-1/importar.py), e o nome não fica em nenhum clube. No pacote, o Moca FC fica com 'ogol:Moca FC:2015-2026|rsssf:Moca:2007-2014|rsssf:Moca FC:2015-2025'. Conferi data/escudos/ogol_auto.json: o escudo do Moca FC é o da página 36927 (a dele), não o da 237269 (Don Bosco).
- RC5-153: Resolvido pelo código comum. Conferi no pacote da atg-1 os 12 'bt/lt' de 2000/01 (rodadas 9, 10, 13, 17 e 22) e de 2002/03: todos com 'data entre ... (a página dá só o intervalo)' depois de 'vitória do X sem placar conhecido'. No Empire x Lion Hill Spliff (awd), a nota de intervalo foi para o fim. Também na lca-1 2003/04 (GSYO x VSADC) e na cub-1 2001/02 e 2003 (7 jogos).
- RC5-156: Resolvido pelo código comum. Conferi as semifinais da dom-1 2005 (Don Bosco Jarabacoa x Sporting, Bayaguana x La Romana): sem data, com 'data entre 10/12/2005 e 11/12/2005'. Nenhum jogo das 5 ligas que tinha data antes de 56be6d25 ficou sem data e sem nota, salvo o System 3 x Rose Place de 2004/05 da vin-1, que está explicado. EXPLICACOES['2005'] da dom-1 cita o intervalo.
- drw (explicações): dom-1 EXPLICACOES['2007']: o Moca x Jarabacoa 'drw' entra como empate sem placar conhecido e a tabela fecha (a edição passou de 1 tabela divergente para 0). A 2005 ganhou o Domingo Savio x Salcedo 'drw'. lca-1 2000: a ida 'drw' do Square United x Orion entra por EXTRAS como empate sem placar conhecido. A volta fica na mesma linha (CONSERTA_TEXTO), com o mando do Orion presumido, como nas outras voltas; EXPLICACOES['2000'] corrigida. Os comentários 'os empates sem placar (drw) ficam de fora' saíram de atg-1, lca-1, cub-1 e dom-1/ler_rsssf.py. atg-1 e vin-1 já tratavam o drw (ATG1-006, VIN1-008).
- D-35 Industriales: cub-1: 'Industriales', campeão de 1963, 1964, 1972 e 1973 (D-111), passa a 'Industriales (Cuba)' (coleta/cub-1/clubes_cub.py: CLUBES, REGRAS e docstring; texto do relatório no importar.py). A trava saiu: o testar_carga dava 'TRAVADO' com 'Industriales' (CUB) x 'Industrial-ES' (BRA), agora dá -> OK. A cub-1 não está em LIBERADAS (gerar_dashboard_v2.py), então o painel não mostrava o nome. O 'Industriales (1999)' fica como está.
- extra: formato atg-1: atg-1: o formato das edições sem jogos e sem tabela passou de 'sem jogos (só a tabela final)' para 'só o campeão' (24 edições) e 'só o campeão e o vice' (1983), como nas outras ligas (item 7 do comum). O importar.py da atg-1 não tinha recebido essa mudança.
- extra: lca-1 2005/06: O leitor comum agora lê '[Nov 19 (replay Aug 27?)]' como data: o GSYO x Roots Alley Ballers ganhou 19/11/2005, e o texto saiu da observação do Rovers United x Vieux Fort South. Pus o resto do texto na observação do jogo certo, por CORRIGE ('a página dá a data como "Nov 19 (replay Aug 27?)"').
- LCA1-007 (não feito): Os 8 'bt/lt' de 2000, 2003/04 e 2011 seguem com resultado_especial 'wo' e a observação 'vitória do X sem placar conhecido'. Falta o código próprio de 'vitória sem placar', que é do agente 1 (banco e painel).
- VIN1-009 (não feito): Mesma causa do LCA1-007: os 9 'bt/lt' de 2018/19 seguem 'wo' com a observação até o agente 1 criar o código de 'vitória sem placar'. O jogo de 19/01/2014 já tem placar (0-3).
- VIN1-014 (feito no comum, depois do grupo): a ficha, que sai do `coleta/comum-concacaf/documentar.py`, diz agora na seção 3 "lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na classificação)".
- Números: Comparado com antes2 (pacotes de antes de hoje). Edições e número de clubes não mudaram em nenhuma liga. - atg-1: jogos 2433 -> 2433; linhas de classificação 315 -> 317 (Empire 1983/84 e Tryum 1994/95, rebaixados sem posição). - vin-1: tudo igual, menos o num_clubes de 2003/04 (2 -> 28). - lca-1: jogos 536 -> 537 (a ida 'drw' de 2000 entra por EXTRAS); classificação 165 -> 167 (rebaixados de 2016, pelo código comum). - cub-1: jogos 3729 -> 3758 (+29 'drw' como emp, pelo código comum: 1998, 2000/01, 2001/02, 2002/03 e 2003); artilheiros 11 -> 47 (CUB1-013). Em 2002/03 os números da classificação subiram 1 a 3 empates em 8 clubes, por causa dos emp; a ordem e o campeão não mudaram. - dom-1: jogos 1623 -> 1625 (2 'drw' como emp, pelo código comum: 2005 e 2007).
- Campeões e vices: Batem com a lista em todas as edições das 5 ligas. A única mudança é o nome: na cub-1, os títulos de 1963, 1964, 1972 e 1973 (e o vice de 1966) passam de 'Industriales' para 'Industriales (Cuba)', pela trava da D-35. Nenhuma edição que fechava deixou de fechar. A dom-1 2007 passou de 1 tabela divergente para 0. As divergências da atg-1 em 2004/05 e 2005/06 já existiam e estão explicadas.

**`brb-1`, `grn-1`** (brb-1: 67 edições, 2251 jogos, 51 clubes novos -> OK; grn-1: 35 edições, 1642 jogos, 35 clubes novos -> OK)

- BRB1-001: 2001: a 'Final Table' com 'V E1/ E2 D' passa a ser lida, com os empates somados como na cuba00 (coleta/brb-1/ler_rsssf.py, linhas(), página barb01, nome com número 'Barbados U-21'). 2001 saiu das incompletas (edicoes.py), com pontos_fora explicando os 2/1 pontos dos pênaltis. Ficam 9 clubes, 72 de 72 jogos, a tabela fecha, vice Youth Milan. Pinelands rebaixado por REBAIXADOS_OUTRAS_FONTES['2001'] (explicacoes.py).
- BRB1-002: resolvido pelo código comum: o Clarke's Hill sai rebaixado em 1999, ao lado do Empire (conferido no pacote).
- BRB1-003: D-213 A: vice de 1999 Youth Milan (26) e 3º Paradise (24), pelo 'Top of table' de depois de 16/05. Do 4º para baixo fica a ordem da 'Table (mid-April)', com observação em cada linha. Feito com TOPO_RECENTE/topo_recente() em coleta/brb-1/importar.py e a explicação de 1999.
- BRB1-004: 1951: vice Notre Dame SC e 3º Carlton, na ordem da 'Final Table' (goal average). Em importar.py classificacao(), quando há uma tabela só, a ordem dela não é mais refeita por pontos e saldo. Isso também deixou 1966 (Combermere 8º, College 9º) e 1967 (Everton 3º, Empire 4º) na ordem da página.
- BRB1-005: 1964: a tabela só com posição, nome e pontos entra na classificação. Para isso, o título 'Barbados Division 1 AAAA, reportedly' foi acrescentado à regex do tabela_so_pontos em importar.py. São 10 clubes, vice Everton, Pickwick Rovers rebaixado ('[relegated]'); as escolas não caem.
- BRB1-006: resolvido pelo código comum: o Haggatt Hall de 2007 fica sem a marca ('não rebaixado: a página diz que foi mantido'). Conferido que o de 2008 continua rebaixado: 10º 'Relegated' em barb08 e fora de 2009.
- BRB1-007: 2019 com ano_inicio 2018 (_ANO_INICIO em coleta/brb-1/edicoes.py). Os 36 jogos de out-dez passaram para 2018, e o rótulo '2019' fica.
- BRB1-008: resolvido pelo código comum: 2011-03-15 Sonnets x Bagatelle, 2011-03-22 Notre Dame x Ellerton e 2011-03-29 Paradise x Brittons Hill (conferido).
- BRB1-009: 2018: os pontos negativos '-5 [-12]' passam a ser lidos em tabelas_texto() (ler_rsssf.py). O Rendezvous fica 12º com -5 e ajuste -12, fonte RSSSF (barb2018), e aparece em tabelas_publicadas.
- BRB1-010: 2016: Notre Dame SC 6º (21) e Brittons Hill 7º (20). As linhas foram trocadas por CONSERTA_TEXTO nas duas cópias da 'Final Table' (barb2016 29/30 e 222/223), com explicação.
- BRB1-011: resolvido pelo código comum: o artilheiros.csv perdeu as duas linhas de contagem (2002 Ryan Lucas e 2011 Armando Lashley). TOPS segue vazio, porque não há artilheiro com duas fontes.
- BRB1-012: Os 'bt/lt [on pen]' viram empate sem placar decidido nos pênaltis (_so_vencedor em ler_rsssf.py e reescrita da nota em ler()), com a observação 'empate sem placar conhecido; decidido nos pênaltis: venceu o X (5-4) (a página diz só quem venceu...)'. Casos: barb99:38 Britton's Hill x Paradise, barb00:70 Brittons Hill x Gall Hill, barb00:77 Notre Dame x Paradise. O Paradise drw Notre Dame de 2000 já entrava pelo comum e agora tem a nota 'venceu o Notre Dame'.
- BRB1-013: coleta/brb-1/autores.py passou a ler: gol contra sem nome ('own goal 49', 'og 23'; jogador vazio, tipo contra); '?', '? 10', '? 5og', '? 0-6' e 'one scorer not known' como gol sem autor; placar no lugar do minuto ('3-1', '4-0') como outro gol do jogador anterior; ':' no lugar do ';'; e o formato de 2001 'Nome N' (N = quantidade de gols, só quando a soma por minuto não fecha). A nota misturada de 2008-0096 já tinha sido separada pelo comum. gols.csv foi de 1.752 para 1.961 linhas; dos 51 jogos sobram 3 (ver nao_feitos).
- BRB1-014: Os 12 jogos com data com '?' (1999, 2000, 2003, 2004) ficam sem data, com 'data provável dd/mm/aaaa (a página põe "?")' na observação (_rodada_e_data em ler_rsssf.py; nos 'bt' vai em Jogo.intervalo). Os 2 de 2024 com 'data entre 22/02/2024 e 12/03/2024' já vinham resolvidos pelo comum.
- BRB1-015: resolvido pelo código comum: 2000 Paradise awd Spooners Hill virou W.O. para o Paradise ('Spooners Hill dns').
- BRB1-016: resolvido pelo código comum: os ajustes de 1966, 2003 e 2005 levam 'os números da página não fecham com os pontos (a página não fala em punição)'.
- BRB1-017: A rodada herdada sai: 2004 de '[Apr 15]' ao fim (57 jogos) e 2000 nos adiados de maio, pela lista SEM_RODADA em ler_rsssf.py. A disputa do 3º lugar de 2003 também fica sem rodada: o jogo de fase de mata-mata cujo título vem depois do último 'Round N' perde a rodada.
- BRB1-018: 1961, 1964, 1966 e 1967 já vinham do comum como 'jogos incompletos; pontos corridos (só a tabela)'. A final de 2019 (3 jogos) ficou com formato_serie 'melhor_de_3' (importar.py, gravar()).
- BRB1-019: EXPLICACOES['2019'] corrigida: a tabela do começo da página é anterior ao jogo de 07/05. As duas tabelas intermediárias (barb2019:29 e :41) foram para TABELAS_FORA, e 2019 passa a ter 3 tabelas conferidas e 0 divergentes.
- BRB1-020: 2018-05-20 virou Silver Sands 1-6 Weymouth Wales, com observação de mando trocado pelo ogol (CORRIGE ('2018','barb2018:155') em explicacoes.py). O importar.py agora grava o 'obs' do CORRIGE.
- BRB1-021: 2020: a 'Table at abandonment' passa a ser a classificação, fonte RSSSF (barb2020), e entra em tabelas_publicadas. No conferir.py, 'at abandonment' não marca mais parcial na edição abandonada.
- BRB1-023: Os 7 'Inferred Results' de 2004 levam observação: 'resultado deduzido pela página; data entre 10/04 e 02/05/2004 e mando desconhecidos'. Nos 2 com adversário em dúvida, também 'Ellerton ou Eden Stars'. Foi feito com um dicionário novo, NOTAS_JOGO, em explicacoes.py, aplicado no importar.py.
- GRN1-001: O comum já tinha marcado Hurricanes 1999, Hard Rock 2000 e 2007, Eagles 2002 (linha sem posição), Morne Jaloux 2006 e Chantimelle 2012 (conferido). Faltavam dois, postos em REBAIXADOS_OUTRAS_FONTES (coleta/grn-1/explicacoes.py): '2000' Paradise (grenada01 'Second Level': 3.Paradise) e '2023/24' Happy Hill (excluído; grenada2024 Division I '8.Happy Hill SC ... [R]'). O Sunsetters fica sem marca.
- GRN1-002: resolvido pelo código comum: o SAB Spartans de 2021/22 ficou sem a marca de rebaixado (conferido).
- GRN1-003: Os 40 jogos das rodadas 2-6, 8, 10 e 11 de 2021/22 voltaram para 2021: CONSERTA_TEXTO pôs ', 2021' nos 8 títulos 'Round N [Mmm d]' (grenada2021 61, 68, 75, 82, 89, 107, 140, 147).
- GRN1-004: resolvido pelo código comum: os 6 'drw' (1999: 2; 2003: 3; 2005: 1) entram como emp. EXPLICACOES['2005'] foi corrigida: dizia que o drw 'fica de fora'.
- GRN1-005: 2016 entra na D-02 sem título: D02_SEM_TITULO em coleta/grn-1/importar.py chama d02 com o Hard Rock no topo. Hard Rock fica 1º com 20 J, 14-3-3, 47-19 e 45 pts; St. John's Sports com 20 J, 9-6-5, 40-33; fonte 'RSSSF (grenada2016 + jogos da fase final)'. Não há campeão nem vice.
- GRN1-006: D-214 A: 2016 continua sem título. A observação da edição (edicoes.py, _SEM['2016']) leva a frase da Wikipédia en ('By default, Hard Rock won ...; St. John's was the default runner-up') e o 'not finished' da lista. A linha do Hard Rock tem a nota '1º pela fase alcançada ... (D-214)'.
- GRN1-007: Artilheiro de 2005: Nigel Bishop (GBSS), 15 gols, com TOPS_FONTE 'RSSSF (grenada05, Topscorers) + Wikipédia en (GFA Premier League, Top goalscorers)' (importar.py).
- GRN1-008: 'Honved' virou 'Honved (Granada)' em coleta/grn-1/clubes_grn.py, e a trava da D-35 saiu. No importar.py, o nome da fonte das linhas só de tabela não leva mais o país, porque a página não o escreve.
- GRN1-009: 'Hard Rock FC' virou 'Hard Rock (Granada)' em clubes_grn.py, e a trava pelo 'Hardrock FC' da zim-1 saiu. Os 3 títulos (2011-2013) batem com a lista.
- GRN1-010: 2019/20: a classificação é a 'Table at abandonment' com os 8 clubes, fonte RSSSF (grenada2020). TABELA_DA_PARADA em coleta/grn-1/conferir.py tira o 'parcial'.
- GRN1-011: 2010 com ano_fim 2011 (_ANO_FIM em edicoes.py); os jogos de 22 e 23/01/2011 ficam dentro da edição.
- GRN1-012: 1995: entra o jogo Queens Park Rangers 1-0 Eagles Super Strikers, sem data, com a nota 'pouco antes de 18/10/1995'. Foi feito com o trecho da página em edicoes.py (edição incompleta), um CONSERTA_TEXTO no título e NOTAS_JOGO.
- GRN1-018: 2014: CONSERTA_TEXTO ('grenada2014', 136) '[Apr 24]' -> '[Aug 24]'. Os dois jogos ficam em 2014-08-24, com observação.
- GRN1-019: resolvido pelo código comum: o awd de 2018/19 ficou sem gols. Além disso, o soma() de coleta/grn-1/conferir.py conta 'loss to both' como derrota para os dois, e 2018/19 passa a fechar com a tabela (1 conferida, 0 divergente). EXPLICACOES['2018/19'] foi corrigida.
- GRN1-020: resolvido pelo código comum: as notas quebradas em duas linhas de 2005, 2016, 2018/19 e 2023/24 estão inteiras no jogo certo (conferido no pacote).
- GRN1-021: 2016-08-17 para Mount Rich x Paradise e também para Chantimelle x St. John's: a página dá '[Aug 17?]' aos dois e o ogol dá 17/08 aos dois. 2013-08-04 para os 2 jogos da rodada 9 (ogol). Tudo por CONSERTA_TEXTO e com observação. O jogo de 2012 fica sem data, com nota de que as fontes divergem.
- GRN1-022: Os clubes só da lista de campeões passam a sair 'rsssf:...' em vez de 'wikipedia:...' (importar.py; o mesmo conserto na brb-1). As docstrings de outras_fontes.py dizem agora Granada e Barbados, não Antígua.
- BRB1-013 (parte) (não feito): Sobram 3 jogos com gols_texto. 2010-0008 'Karl Cole 51, Carlos Ward 90+2' (1-1): sem separador entre os lados. 2011-0086 'Armando Lashley 8; Curtis Odle 10, 18' (3-0): o ';' da página está fora do lugar. 2003-0009 é a nota do jogo abandonado, não autores. Não há como dividir os gols sem inventar.
- BRB1-022 (não feito): Como o revisor sugere: a página de 2003 não diz quem caiu da 1ª e não há 2ª fonte. Não se marca pela ausência.
- GRN1-023 (não feito): A bandeira de Granada e os escudos são da carga (futebol/carregar_pacotes.py, baixar_escudos.py, painel/bandeiras/), fora das minhas pastas. Na carga, o Honved (Granada) e o Hard Rock (Granada) não podem herdar escudo de outro país.
- GRN1-022 (parte) (feito no comum, depois do grupo): a seção 3 da ficha não diz mais "lista de campeões da Wikipédia"; o `documentar.py` dá o mesmo texto do VIN1-014.
- BRB1-024, BRB1-025, BRB1-026, BRB1-027, BRB1-028 (não é erro): O revisor já os deu como nao-e-erro. Conferi que os 66 campeões continuam batendo com barbchamp.html e que a D-02 de 2003, 2018 e 2019 não mudou (o 'pódio x final' da varredura é a disputa do 3º lugar).
- GRN1-013, GRN1-014, GRN1-015, GRN1-016, GRN1-024, GRN1-025, GRN1-026 (não é erro): Já estavam como nao-e-erro. Os 30 campeões batem com grenadachamp.html, as tabelas de 2014-2018/19 seguem iguais e a punição do Chantimelle 2021/22 continua com ajuste 0.
- GRN1-017 (não é erro): Revisto pelo GRN1-019 (feito): o awd 'loss to both' fica sem gols e conta derrota para os dois.
- Números: brb-1: edições 67 -> 67; jogos 2250 -> 2251 (o +1 é o Paradise drw Notre Dame de 2000, vindo do comum); clubes 51 -> 51; gols com autor 1752 -> 1961 (BRB1-013 e os 72 jogos de 2001); classificação 344 -> 361 linhas (1964 com 10 clubes, 2001 com 9). 2001 deixou de ser incompleta (72/72). A edição 2019 tem ano_inicio 2018. grn-1: edições 35 -> 35; jogos 1635 -> 1642 (+6 drw vindos do comum e +1 de 1995); clubes 35 -> 35, dois renomeados (Honved (Granada), Hard Rock (Granada)); classificação 239 -> 246 (+1 Eagles 2002 pelo comum, +6 de 2019/20); artilheiros 0 -> 1 (2005). A edição 2010 tem ano_fim 2011.
- Campeões e vices: O campeão de todas as edições continua igual à lista da RSSSF: 0 diferenças em 67 edições da brb-1 e em 35 da grn-1 (conferido com ler_rsssf.campeoes). Na grn-1 mudou só o nome do Hard Rock em 2011-2013. Vices que mudaram na brb-1: 1951 Carlton -> Notre Dame SC (BRB1-004), 1964 vazio -> Everton (BRB1-005), 1999 Pride of Gall Hill -> Youth Milan (D-213) e 2001 vazio -> Youth Milan (BRB1-001). Na grn-1 nenhum vice mudou; 2016 segue sem campeão e sem vice (D-214), com o Hard Rock em 1º.

**`sur-1`, `mex-1`, `hai-1`, `cuw-1`, `crc-1`, `usa-1`** (sur-1: 89 edições, 4870 jogos, 0 clubes novos -> OK; mex-1: 158 edições, 26598 jogos, 0 clubes novos -> OK; hai-1: 70 edições, 4241 jogos, 0 clubes novos -> OK; cuw-1: 96 edições, 2909 jogos, 1 clubes novos -> OK; crc-1: 1 travas -> TRAVADO (só a trava 'Orión' (CRC) x 'Orion' (LCA) do banco antigo; sem ela: crc-1: 123 edições, 7063 jogos, 0 clubes novos -> OK); usa-1: 63 edições, 8710 jogos, 0 clubes novos -> OK)

- RC5-157: sur-1: as linhas 'N.Clube' sem números da Top Final Table agora contam (_top_final e _ordem_da_top_final em coleta/sur-1/importar.py, só nas edições incompletas). Se o 1º da tabela não é o campeão ou se há linha de empate sem número (1967, 1970, 1977/78, 1988), nada muda. Resultado: 1971 fica Robinhood, Transvaal, Voorwaarts, Coronie Boys, Tuna (5º), M.V.V., P.V.V., Jai Hind e Leo Victor. Os cinco que a página não põe ocupam as posições 4 e 6 a 9, na ordem da tabela de 01/04, com a nota 'posição desconhecida'; Transvaal, Voorwaarts e Tuna levam a nota 'posição pela Top Final Table; os números são de uma tabela de antes do fim'. Em 3º, sem números e com a fonte 'RSSSF (suriAA, Top Final Table)': Leo Victor em 1964, 1965, 1968 e 1980/81, Voorwaarts em 1981/82. Os rebaixados sem posição continuam no fim.
- RC5-161: hai-1 2020/21 Ouverture: o CORRIGE de haiti2021:336 zera gm_of/gv_of. O jogo fica só como abandonado, sem 'decidido fora de campo'. O replay (haiti2021:340) leva a obs 'jogo repetido (o primeiro, de 10/01, foi abandonado com 1-1; o 0-3 dado ao Violette foi revogado)' (coleta/hai-1/explicacoes.py). sur-1 1926 Ajax x Transvaal: o CORRIGE suri26:54 também zera gm_of/gv_of e a obs agora é 'jogo anulado; annulled; awarded 5-0, Transvaal dns' (coleta/sur-1/explicacoes.py).
- RC5-158: mex-1 1919/20: entram em CORRIGE como 'anulado' a Round 1 (mex20:22) e os jogos do Tigres (mex20:26, :41, e os três W.O. anulados :59, :68, :77, estes sem o placar dado). A nova lista FIM_SEM_NUMEROS põe Tigres (1918) e España de Veracruz no fim, sem números, com o motivo (coleta/mex-1/explicacoes.py e importar.py). A classificação agora bate com a Final table: Pachuca 5 3-2-0 7-2 8, Germania 7, Club México 6, Asturias 5, América 3, Dep. Español 1. A conferência dá 0 divergências; campeão e vice não mudaram.
- RC5-159: Resolvido pelo código comum, conferido na crc-1. Os 6 jogos de cos98 'Round 6 [Feb 28, Mar 1]' (1997/98) estão sem data, com 'data entre 28/02/1998 e 01/03/1998 (a página dá só o intervalo)'. Também 'Round 1 [Aug 16,17,20]' agora dá 'entre 16/08/1997 e 20/08/1997'. Nada a mudar na liga.
- trava D-35 cuw-1: cuw-1: 'Hercules' virou 'Hercules (Curaçao)' em coleta/cuw-1/clubes_cuw.py (nome, regra e docstring). A trava saiu e o testar_carga deu -> OK. O vice de 1934/35 agora aparece como 'Hercules (Curaçao)'.
- trava jogo em dobro usa-1: usa-1 2000: é jogo de verdade. A página (usa00 l.448-452) traz 'Third Legs [Oct 6] Kansas City 1-0 Los Angeles' e logo abaixo 'Third Leg Minigame [Oct 6] Kansas City 1-0 Los Angeles'. Entrou em DOBROS_OK com o motivo, e o minijogo (usa00:455) ganhou a obs 'minijogo de desempate da série, no mesmo dia do 3º jogo' por CORRIGE (coleta/usa-1/explicacoes.py). testar_carga -> OK.
- rebaixados do comum na sur-1: Conferi na página uns 20 dos 23 rebaixados que o comum pôs no fim das edições só com campeão e vice, e o 2023. Batem: 1953 Xerxes, 1964 Hercules e Uruguay, 1965 Sonny Boys, 1966 Barcelona e Nautico, 1967 N.A.K.S., 1968 Paramount, 1979/80 Indramaju, 1980/81 Fortuna, 1981/82 Paloeloe, 1982/83 Boxel, 1983/84 Paraguay e Takdier Boys, 1984 Producers, 1985/86 Leo Victor e Jai Hind, 1986 Real Moengotapoe e Producers, 1987/88 Voorwaarts e Santos, 1988 Jai Hind e P.V.V., 1952 P.V.V. ('also P.V.V. were relegated') e 2023 Santos ('Santos were later relegated'). Dois consertos: 1960 M.V.V. saiu de rebaixado por NAO_REBAIXADOS (suri60 l.64-70: o campeonato foi anulado e 'no relegation took place, and M.V.V. were allowed to enter the Hoofdklasse in 1961'); em 2023, S.N.L. e Slee Junior entraram como rebaixados por REBAIXADOS_OUTRAS_FONTES ('SNL, Slee Junior, Santos and Sunny Point ... were effectively relegated') (coleta/sur-1/explicacoes.py).
- drw com sigla na sur-1: O leitor comum perdia os 'drw' quando o nome era uma sigla com pontos (M.V.V., P.V.V.). Na leitura das linhas da sur-1 (coleta/sur-1/ler_rsssf.py, _drw_sigla) a sigla dessas linhas agora vai sem os pontos. Entraram 6 empates sem placar: 1926 Blauw-Wit x M.V.V. (com ele 1926 passou de 2 divergências para 0), 1954/55 P.V.V. x Billiton, 1959 Voorwaarts x M.V.V. e 3 de 1974. Corrigi a EXPLICACOES de 1926, que dizia que o drw 'fica fora'.
- drw anulado na cuw-1: cuw-1 1925/26: o comum lia 'Sparta drw Stormvogels [annulled; probably 1-1]' (nedant26:62) como empate e o somava. Agora é 'anulado' por CORRIGE, porque o Sparta desistiu e teve todos os resultados anulados (coleta/cuw-1/explicacoes.py). O Stormvogels voltou a 3 J e 2 pts.
- ajuste e nota duplicada na crc-1: crc-1 1988/89: o comum trocou o motivo do ajuste do Saprissa para 'os números não fecham (a página não fala em punição)', mas a página dá o bônus ('[1,0]', 'bonus for winning 9-match stages'). A nova lista MOTIVO_AJUSTE traz o motivo certo. crc-1 1989/90 Palmares: a nota 'não rebaixado' saía duas vezes (a genérica do comum e a da lista da liga); fica só a da liga (coleta/crc-1/importar.py e explicacoes.py).
- trava D-35 crc-1 (Orión x Orion) (resolvido depois: com a recarga da lca-1 no banco, o `testar_carga.py` da crc-1 dá OK; conferido de novo em 25/12). O que o grupo escreveu: Pela ordem, a crc-1 é a mais antiga e fica com 'Orión'. O pacote da lca-1 já usa 'Orion (Santa Lúcia)', mas o db/futebol.db ainda tem o 'Orion' (LCA) antigo, e a trava compara também com o banco. Por isso o testar_carga da crc-1 continua '-> TRAVADO' até a lca-1 ser recarregada no banco. Sem essa trava a carga dá '123 edições, 7063 jogos, 0 clubes novos -> OK' (script (scratchpad), que primeiro confere que a lca-1 não tem mais a chave 'orion').
- ogol nas edições sem jogos (sur-1 2010/11 e 2011/12; usa-1 1997 e 1998) (não feito): O testar_carga avisa que essas edições têm jogos no ogol do cache (sur-1: 132 e 90; usa-1: 173 e 176). Nenhum achado nem decisão manda importar, então pela regra D-78/D-139 ficam só citados em alertas.
- usa-1 'jogo repetido' da varredura (2000-10-06 SKC x LA Galaxy) (não é erro): São dois jogos de verdade. usa00 l.448-452: 'Third Legs [Oct 6] ... Kansas City 1-0 Los Angeles / Third Leg Minigame [Oct 6] Kansas City 1-0 Los Angeles' (3º jogo e minijogo de desempate). Estão em DOBROS_OK.
- sur-1 1975/76 Leo Victor e 2001/02 DEGO (motivo do ajuste trocado pelo comum) (não é erro): suri75 l.194 '4.Leo Victor 15 6 4 5 32-33 14' e suri01 l.24 '12.DEGO 26 6 4 16 29-45 23'. A página não fala em punição nem em bônus para esses clubes, então 'os números da página não fecham' está certo. O mesmo vale para usa-1 1924/25 a 1932/33 e mex-1 1926/27 Aurrerá (12 3-4-5 = 10, a página dá 13 sem punição).
- Números: Antes de hoje (antes2) -> depois do comum -> depois dos meus consertos: - sur-1: jogos 4857 -> 4864 -> 4870 (+6 empates 'drw' de siglas: 1926, 1954/55, 1959 e 3 em 1974); edições 89 e clubes 102 iguais; divergências 3 -> 2. - mex-1: 26598 jogos, 158 edições e 92 clubes, tudo igual (1919/20: 7 jogos agora anulados, que continuam no pacote); artilheiros 185 -> 183 (o comum tirou 2025 Apertura e 2026 Clausura, que eram só a contagem dos gols com autor). - hai-1: 4241 jogos, 70 edições, 53 clubes, iguais; divergências 3 -> 2. - cuw-1: jogos 2906 -> 2909 (o comum leu 3 'drw'; o de 1925/26 continua no pacote, mas como anulado); 96 edições; 50 clubes ('Hercules' renomeado); divergências 8 -> 6. - crc-1: 7063 jogos, 123 edições, 57 clubes, iguais; artilheiros 2 -> 0 (o comum tirou a contagem só dos gols com autor). - usa-1: 8710 jogos, 63 edições, 135 clubes, iguais.
- Campeões e vices: Campeão e vice de todas as edições das seis ligas iguais aos de antes2 e à lista. A única diferença é de nome: o vice de 1934/35 da cuw-1 agora se chama 'Hercules (Curaçao)'. Nenhuma edição que fechava deixou de fechar: em nenhuma liga subiu o número de tabelas divergentes da conferência.
**`jam-1`** (fora dos grupos; jam-1: 52 edições, 5673 jogos, 0 clubes novos -> OK)

- RC5-160: o código comum resolveu a data ("ppd to Nov 13,14" vale a data de depois): os 5 jogos da rodada 5 de 2001/02
  ficam sem data, com "data entre 13/11/2001 e 14/11/2001 (a página dá só o intervalo)". Na liga, `explicacoes.CORRIGE`
  (jam02:64 a 68) põe a nota "rodada adiada de 04/11/2001 por causa do furacão Michelle", e o `importar.py` passou a levar o
  "obs" do CORRIGE para a observação. Só esses 5 jogos mudaram.

**Números das 41 (manhã de 24/12 -> agora):** edições 2.586 (iguais); jogos 137.918 -> 138.238; clubes 2.035 -> 2.030;
rebaixados 1.258 -> 1.408; artilheiros 328 -> 330. `testar_carga.py` OK nas 41 (sem trava; a do "Orion" da crc-1 também
saiu); carga conjunta das 41 com 1.602 achados de varredura (eram 1.619). Campeões: nenhum mudou (só nomes: D-35, D-219,
D-222). Vices novos ou trocados, todos por id: brb-1 1951, 1964, 1999 e 2001 (BRB1-004, BRB1-005, D-213, BRB1-001), ber-1
1969/70 (BER1-006), dma-1 1968 (DMA1-010), skn-1 1978 (SKN1-017), mtq-1 1947 sem vice (MTQ1-003), blz-1 2010 Apertura
(D-224, nome).

### 3. Para o agente 1 (banco e painel)

- Recarregar as 41 ligas (todas mudaram: drw, datas, rebaixados) e regerar o painel. Nomes que mudam ou saem do banco
  nesta carga (religar escudos): Riverplate, Sportboys e Pan Am -> "(Aruba)"; Panam -> "Panam (Saint-Martin)"; Hot Spurs ->
  "Hot Spurs (Sint Maarten)"; Honved e Hard Rock FC -> "(Granada)" (não podem herdar escudo do Honvéd da hun-1 nem do
  Hardrock da zim-1: GRN1-023); Hercules -> "Hercules (Curaçao)"; Industriales -> "Industriales (Cuba)"; Orion (LCA) ->
  "Orion (Santa Lúcia)"; SPD United -> Saddlers United (D-210); West End Rovers -> Somerset Trojans (D-211); Devonshire
  Recreation Club -> Devonshire Cougars (D-212); La Victoria -> Nizhee Corozal (D-222); Toledo Ambassadors -> Freedom
  Fighters (D-224); AS Jahouvey e AOJ Mana -> AS Javouhey (D-219).
- Rebaixado sem posição: agora entra na classificação, depois do último com posição, sem números (D-38/D-134; lca-1 2016,
  atg-1 1983/84 e 1994/95 e as outras). O item do recado de 23/12 sobre isso fecha.
- Seguem abertos: o código "vitória sem placar" (LCA1-007, VIN1-009); bandeiras e escudos (SKN1-013, BER1-023, GRN1-023);
  recarga da nca-1 (NCA1-008) e "—" no painel onde o pacote não tem os gols (NCA1-010, 1997/98).
- A blz-1 já tem os altos e as D-221 a D-224 feitos: pode entrar no site quando o Guilherme quiser.

### 4. Para o revisor

- Conferir: aru-1 1949 La Fama e 2006/07 Juventud Tanki Leendert (linha de corte, fora da lista do revisor); mtq-1 os 6
  rebaixados a mais (1952/53 Intrépide; 1953/54 Renouveau, Club Franciscain e Excelsior; 1957/58 Gauloise e Excelsior) e os
  3 do comum (1952/53 Olympique e Racing Club, 1956/57 Club Franciscain); cub-1 os 5 anos de artilheiros a mais com a
  cubatops (1978/79, 1988/89 a 1991/92); skn-1 o nome de 2007/08 ("SKNFA Premier League", da página); cay-1 a nota do East
  End 1991/92.
- Ficaram de fora, sem id (o agente viu e não mexeu): mtq-1 2021/22 um 8º mando trocado com o ogol (Club Franciscain x
  Golden Lion); lca-1 2016 com num_clubes 7 (a página fala em 8); dma-1 2016/17 Pointe Michel x Bombers com um n/p e o awd
  (86 jogos para 85); sur-1 os empates sem número da Top Final Table (1967 Voorwaarts, 1988 Leo Victor); crc-1 1988/89 sem o
  Guanacasteca (9º da página); bah-1 o artilheiro de 2010/11 (duas fontes que não se conferem por inteiro).
- Consertos que ficaram na liga e podem valer para o comum: "awarded" com "revoked"/"afterwards annulled" (hai-1 2020/21,
  mex-1 1919/20, sur-1 1926); "drw [annulled]" (cuw-1 1925/26); "drw" com sigla de pontos, "M.V.V." (sur-1); bônus "[1,0]"
  (crc-1 1988/89); "no relegation took place"/"were allowed to enter" como negação (sur-1 1960); "A, B, C ... were
  effectively relegated" só marca o último (sur-1 2023); "bt/lt [on pen]" (brb-1); rodada herdada depois de cabeçalho só
  com data (brb-1); "awarded ...; originally 2-2" conta os gols de campo na conferência (blz-1 2005); a fase "" das tabelas
  nos leitores copiados (SKN1-001, só a skn-1).
- Avisos do ogol (edição "sem jogos" com jogos no cache), sem ordem de importar (D-78/D-139): cay-1 2024/25 (mistura
  2023/24, CAY1-012), glp-1 e mtq-1 2024/25 e 2025/26, gua-1, hon-1 e pan-1 2011 e 2012 Clausura, guf-1 2020/21 (D-220),
  lca-1 2007/08, sur-1 2010/11 e 2011/12, sxm-1 2005, tri-1 2011/12, usa-1 1997 e 1998.

Ao terminar a reconferência, o revisor fecha os ids no `docs/revisao/achados.csv`.

## Reconferência da revisão de 25/12 (RC5-184 a RC5-208 e os abertos) — 25/12/2026

Para o agente de revisão (reconferir) e para o agente 1 (banco e painel). Ordem do Guilherme (25/12): primeiro o que impede
de subir ao site (RC5-184 e RC5-193 com o RC5-186), depois os médios e baixos. Só consertos: nada de campeonato novo.
Commit: `Coleta CONCACAF: reconferência de 25/12 (RC5-184 a RC5-208, posição vazia e vitória sem placar)`.

### 1. O que impede de subir ao site

- **RC5-184 (alto, aru-1 2005/06):** feito. Sportboys (9º) e Estudiantes (10º) rebaixados pela
  `REBAIXADOS_OUTRAS_FONTES` de `coleta/aru-1/explicacoes.py`, com a nota "a RSSSF põe o clube na Division Uno de 2006/07
  (aruba07: ...); a página de 2005/06 não fala em rebaixamento". Rebaixados da aru-1: +2.
- **RC5-193 (código comum + agente 1):** feito na coleta. Novo `classificacao_comum.posicao_csv(r)`: a linha sem posição
  (D-38/D-134) vai para o `classificacao_final.csv` com a posição VAZIA; os 41 `importar.py` gravam por ele. O número de
  dentro (última posição + 1) só serve para a ordem. São 46 linhas em 11 ligas: sur-1 23, ber-1 7, bon-1 3, atg-1 2,
  dma-1 2, lca-1 2, mex-1 2 (1919/20 Tigres e España de Veracruz, os FIM_SEM_NUMEROS), skn-1 2, grn-1 1, guf-1 1, nca-1 1.
  A crc-1 saiu da conta: o Ramonense agora tem a posição da página (10º, RC5-202). **Para o agente 1:** o esquema tem
  `classificacao_final.posicao INTEGER NOT NULL`; a carga dessas 11 ligas precisa aceitar a posição vazia (e o painel
  mostrar a linha no fim, sem número). O `testar_carga.py` da CONCACAF refaz a tabela só na CÓPIA do banco, sem o NOT NULL,
  até o esquema mudar.
- **RC5-186 (skn-1 2001/02):** feito, no comum: quando o `NAO_REBAIXADOS` desmarca uma linha sem posição, a linha sai
  (`classificacao_comum.listas_rebaixados`). O Blackburns saiu da classificação; a observação da edição diz agora "a página
  da RSSSF não tem alguns jogos da fase de liga e não tem a tabela final (a classificação fica com o campeão, o vice e o
  rebaixado); a página dá o Blackburns como rebaixado, mas ele jogou 2002/03 na 1ª divisão" (sem o "a classificação é a
  tabela publicada").

### 2. Médios e baixos

- **RC5-201 (sur-1 1991/92):** feito. O "Robinhood drw Santos [7-8 pen]" da Cup Tournament 1992 sai (`CORRIGE`
  descartando suri91:39); num_clubes 11 -> 10.
- **RC5-202 (crc-1 1988/89, no ar):** feito. Nova `ORDEM_FINAL` em `coleta/crc-1/explicacoes.py`: 1 Saprissa, 2 Herediano
  (vice da lista), 3 Alajuelense, 4 Municipal Puntarenas, 5 Cartaginés, 6 Limón Northern, 7 Uruguay de Coronado, 8 San
  Carlos, 9 Guanacasteca (novo, sem números) e 10 Ramonense (rebaixado, sem números, sem "posição desconhecida"); fonte
  "RSSSF (cos88, Final Standings da fase regular, sem números)". num_clubes 8 -> 10.
- **LCA1-007 e VIN1-009:** feitos, e a regra vale para todas: os "bt"/"lt" ("a página diz só quem venceu") saem como
  `vit_m`/`vit_v` no lugar do "wo", com a mesma observação. 430 jogos em 27 ligas (cub-1 81, atg-1 56, cay-1 44, sur-1 43,
  bah-1 19, sxm-1 19, smn-1 16, aru-1 14, ber-1 14, skn-1 14, dma-1 22, guy-1 11, brb-1 10, mtq-1 10, vin-1 9, lca-1 8,
  blz-1 7, grn-1 6, dom-1 5, tca-1 5, nca-1 4, vgb-1 4, glp-1 3, guf-1 2, pur-1 2, bon-1 1, vir-1 1). O W.O. de verdade
  ("W.O.: vitória do X", "dns", "awarded wp-lp") continua "wo".
- **RC5-159 (blz-1 2002/03):** feito, no comum: o intervalo aceita os dois-pontos depois do último dia ("[Nov 30, Dec 1:
  inferred]"; antes o "1:" parecia hora). Os 4 jogos da rodada 11 ficam sem data, com "data entre 30/11/2002 e 01/12/2002".
- **RC5-196 (guf-1) e RC5-197 (cay-1 1971/72), pela D-228:** feitos. Saiu a troca do intervalo por "[date unknown]" no
  `coleta/guf-1/ler_rsssf.py` e as 3 linhas do `CONSERTA_TEXTO` da cay-1 (cayman72 119, 129, 139). guf-1: 116 jogos
  ganharam "data entre ..."; cay-1: os 9.
- **RC5-185 (bah-1 2016/17):** feito, no comum: o "[until Feb 9]" (o leitor da bah-1 o deixa "[dates unknown; until Feb
  9]") deixa os jogos de baixo sem data, com "jogado até 09/02/2017 (a página: "[until Feb 9]")". Dynamos x Bears e os 2
  "bt" de baixo.
- **RC5-187 (skn-1):** feito. De 2019/20 em diante o nome volta ao da RSSSF, "SKNFA Super League" (6 edições), com a fonte
  na docstring de `edicoes._nome`.
- **RC5-188 (grn-1 1999) e RC5-189 (dma-1 1972):** feitos. Tabela única (ou cortada em partes seguidas) fica na ordem da
  página, como o BRB1-004: 7 Happy Hill SC, 8 Hurricanes FC; 5 Halcyon, 6 Paragons.
- **RC5-190 (dma-1 2016/17):** feito. Sai o n/p de 07/01 (domi2017:197); o awd 3-0 de 12/02 leva "adiado em 07/01/2017
  (choque de uniformes); dado ao Pointe Michel em 12/02". 86 -> 85 jogos (fecha com o esperado).
- **RC5-191 (dma-1 2012/13):** feito. A obs da edição ganhou "mesmo assim nominal (o ogol repete o mando em 23 pares;
  jogos em campo neutro)". O 25/11/2012 vira Pointe Michel FC 1-5 Bath Estate FC (`CONSERTA_TEXTO` domi2013:79 e
  `MANDO_FIXO`, para o mando do ogol não desfazer), com a obs "jogado no Poree, em Pointe Michel (Dominica News Online,
  26/11/2012 ...)".
- **RC5-192 (grn-1 2019/20) e RC5-194 (brb-1 1964):** feitos. num_clubes pela classificação quando ela tem mais clubes com
  números que os jogos (como o DMA1-012): 2 -> 8 e 0 -> 10.
- **RC5-195 (ber-1 2020/21):** feito, no comum: colchete de nota sozinho, sem número ("[not played]", "[tba]"), em cima de
  jogos sem placar ("A  -  B") é cabeçalho deles, não nota nem autores do jogo de cima. Saiu também de aia-1 2021 (3 jogos)
  e lca-1 2020 (1 jogo), e 13 "tba" deixaram de ser gols_texto (grn-1, guy-1, hai-1, hon-1, jam-1, tca-1, tri-1).
- **RC5-203 (pan-1 2007 Apertura):** feito. A regra "abd seguido do mesmo jogo com remaining" não tira o abd quando a
  continuação foi anulada (`coleta/pan-1/ler_rsssf.py`): o abd de 02/03 volta (4518 -> 4519).
- **RC5-204 (usa-1 2001):** feito, no comum: no título da rodada, a data antes de "cancelled"/"not played"/"abandoned"
  fica ("Round 27 [Sep 12 - cancelled after terrorist attacks Sep 11]": os 4 n/p com 12/09/2001); a de depois não
  ("[not played on Mar 22]", BER1-014).
- **RC5-205 (pur-1 2005):** feito, pela PUR1-010 (sem data): os 2 jogos levam "data provável 23/10/2005 (a página: "[Oct
  23; inferred]")" (`CORRIGE`).
- **RC5-206:** feito. A edição sem campeão sem jogos tem o formato "sem campeão (só a nota)". 14 edições (as 7 do revisor e
  mais aru-1 1944, glp-1 1945/46 e 1958/59, mtq-1 1934, 1983 e 1986/87, sxm-1 2001).
- **RC5-207 (sur-1 1955/56):** feito. A nota da lista vai também quando a marca já existia, nas três linhas (Billiton,
  N.A.K.S. e P.V.V.).
- **RC5-208:** feito, no comum (`rsssf_concacaf.oficial` e o `_vitoria_dada` dos 41 leitores, pela mesma `_DESFEITA`):
  sem "decidido fora de campo" quando a nota desfaz a decisão ("awarded 3-0 but annulled", "award later annulled", "had
  been / earlier / initially awarded", "awarded ...; annulled") ou o jogo é anulado. Não vale para a decisão que troca outra
  ("awarded 0-4 after earlier 4-0 award was revoked", cay-1 1970/71) nem para o gol anulado (mex-1 2001). Mudaram: hai-1
  2003 Ouverture 05/04 e 2025 Spécial (2), tca-1 2014/15 e 2022/23 (4), cay-1 1970/71 George Town Wanderers x The Braves.
  Nos n/p da hai-1 saiu também o "a ESPN registra 3-0": os jogos são só da RSSSF, e o 3-0 era a decisão revogada.
  atg-1 2000/01: com "award apparently later revoked", volta o placar de campo (Empire 5-2 Bassa e 9-1 Lion Hill Spliff),
  e é o que a tabela da página conta: Empire 19-1-2, 58 pontos (com os dois 0-3 seriam 16-1-4, 49). hai-1 2020/21: o
  `CORRIGE` do RC5-161 ficou só no replay (o comum já tira o rótulo).
- **BRB1-013:** feito em parte. 2010-0008: os autores separados pela própria página (Karl Cole pelo Paradise, Carlos Ward
  pelo Silver Sands, `CONSERTA_TEXTO` barb2010:65); 2003-0009: a nota do abandono vai para a observação (o comum lê "abd"
  como nota). Aberto: 2011-0086 ("Armando Lashley 8; Curtis Odle 10, 18" para 3-0 dado, 1-2 em campo: o ";" da página
  está fora do lugar e não há outra fonte).

### 3. Não feitos (com o motivo)

- BRB1-022, BLZ1-007 e BLZ1-009: sem 3ª fonte (o revisor concorda).
- BRB1-013, o 2011-0086: acima.
- Do agente 1 (banco e painel): SKN1-013, BER1-023 e GRN1-023 (bandeiras e escudos), NCA1-008 (recarga) e NCA1-010 ("—"
  no painel), e a parte dele do RC5-193 (aceitar a posição vazia).
- Avisos do ogol nas edições "sem jogos" (D-78/D-139): seguem sem ordem de importar.

### 4. Números e testes

- As 41 reimportadas, sem erro. `testar_carga.py` OK nas 41 (sem trava, nenhum clube fora da classificação; os 18 avisos
  do ogol de sempre, sem ordem de importar).
- Números das 41 (cfdf9236 -> agora): edições 2.586 (iguais); jogos 138.238 -> 138.237 (sai o jogo da copa da sur-1 e o
  adiado repetido da dma-1, volta o abd da pan-1); clubes 2.030 (iguais); rebaixados 1.408 -> 1.410 (os 2 da aru-1);
  artilheiros 330 (iguais); linhas sem posição 0 -> 46; vit_m/vit_v 0 -> 430; "data entre" 2.798 -> 2.927.
- Campeões: nenhum mudou. Vices: nenhum mudou. Pódio que muda: crc-1 1988/89 (3º Alajuelense no lugar do Uruguay de
  Coronado, RC5-202) e as linhas sem posição que deixam de ocupar 2º ou 3º (RC5-193).
- Ligas com o pacote mudado: 37 (todas menos can-1, gua-1, msr-1 e slv-1, que ficaram iguais).

### 5. Para o agente 1

- Recarregar as 37 que mudaram depois da reconferência, com o esquema aceitando a posição vazia (RC5-193). Sem isso, a
  carga das 11 ligas com linha sem posição para no NOT NULL.
- O `vit_m`/`vit_v` entra em 27 ligas (430 jogos).

### 6. Para o revisor

- Conferir a atg-1 2000/01 (o placar de campo de volta, pela tabela) e a dma-1 2012/13 (o mando trocado pela imprensa).
- Ligas prontas para a 1ª revisão: nenhuma nova (as 41 já tiveram a 1ª revisão).

Ao terminar a reconferência, o revisor fecha os ids no `docs/revisao/achados.csv`.

## Parecer da revisão de 26/12 (RC5-227, RC5-228, RC5-231 e as regras D-245 a D-247) — 26/12/2026

Ordem: o parecer de 26/12 sobre o e0e2d069 (25 corrigidos, 3 abertos sem 3ª fonte, nenhuma regressão). Só ajustes do
que já existe; nenhum campeonato novo.

### 1. Ids feitos

- **RC5-227** (nota da página perdida nos "bt"/"lt"): o leitor de cada liga passa a nota junto (`rsssf_concacaf.linha_so_vencedor`,
  nos 29 leitores com "bt"/"lt"); o leitor comum a guarda em `Jogo.nota_bt` e a observação fica "vitória do X sem placar
  conhecido (a página diz só quem venceu, com a nota "[0-1?]")" (`so_vencedor_obs`). Os 26 do parecer e mais 49 da mesma
  regra (cay-1 2007/08 "[0-4?]", bah-1 2009/10 "[5-0 or 6-1]", smn-1 e sxm-1 "[by 3 goals]", "[inferred]" etc.): 75 jogos.
  Sem gols e sem mudar o vit_m/vit_v (o cub-1 2002/03 "[awarded 3-0?]" segue vit_m). Nota que continua na linha de baixo
  fica inteira (dma-1 2011/12: "[reported 3-1 in Oct 2011 but apparently not valid for league]").
- **RC5-228** (vin-1 2017): "[before Apr 18]" vira "jogado antes de 18/04/2017"; "until/till/by" seguem "jogado até".
- **RC5-231** (blz-1 1998/99, 3 jogos; glp-1 2002/03, 1): o placar provável entre parênteses ("(4-1?)", "(1-0 or 2-0)")
  sai do nome do visitante e vai para a nota; os 4 viram vit_m/vit_v com a nota (W.O. 98 -> 94; vit 430 -> 434).
- **BRB1-013** (2011-0086): fica como está, como o revisor aceitou.

### 2. Regras comuns novas

- **D-246** (dia com "?"): o dia fica, com "data incerta (a página: 28/10?)" (`data_interrogada` no leitor comum: na
  linha do jogo, no título "Round 18 [Oct 28?]" e na linha só de data "[Aug 18?]"). Se o dia põe um clube em 2 jogos no
  mesmo dia, o jogo fica sem data, com "data provável 18/08/1999 (a página põe "?"; sem data: o X teria 2 jogos no dia)"
  (`_incerta_dois_no_dia`). 455 jogos ganham o dia, em 35 ligas (cay-1 74, mtq-1 54, cub-1 35, jam-1 34, cuw-1 26...);
  18 ficam sem data (aru-1 1999, onde o "[Aug 18?]" e o "[Sep 18?]" valem para várias rodadas). Saíram as regras de liga
  que davam "data provável" sem data (vin-1 2013/14 replay; dma-1 e brb-1 ficam só para o que o comum não lê). pan-1
  1997/98 Nacional x Ejecutivo "[Oct 8?]", na rodada "[Oct 3-5]": fica 08/10/1997 com a nota (era sem data, com o intervalo).
- **D-245** (dia de fonte independente no intervalo): `dia_de_fonte` nos 41 importar.py. O dia do ogol ou da ESPN só
  entra num jogo com "data entre ...", "jogado até/antes de ..." ou "<mês> de <ano>" se cair dentro, com "; dia do ogol"
  na nota; fora, sem data. Hoje não pega nenhum jogo da CONCACAF (nenhum jogo com intervalo tem dia no ogol ou na ESPN).
- **D-247** (D-02 por pontos por jogo): no `classificacao_comum.d02`, quem parou na mesma fase vai por pontos por jogo,
  depois saldo e gols pró por jogo. 131 posições em 55 edições de 11 ligas (mex-1 17 edições, usa-1 9, gua-1 5, hai-1 4,
  pan-1 4, hon-1 3, nca-1 3, crc-1 2, tca-1 2, cub-1 1, jam-1 1). Nenhum campeão nem vice muda. Atenção do revisor: a
  regra vale para todo eliminado na mesma fase, não só para grupos de tamanhos diferentes; no mex-1 e no usa-1 a diferença
  de jogos vem do mata-mata (ex.: mex-1 2023 Apertura, Pumas 21 j 32 pts passa o Atlético de San Luis 22 j 33 pts; usa-1
  2020, temporada com jogos diferentes por clube). Na cub-1 2005/06 o Cienfuegos passaria o Santiago de Cuba, que a lista
  de campeões põe em 3º: o Santiago volta ao 3º com a nota "3º lugar pela lista de campeões".

### 3. Achado meu, consertado

- A linha de jogo "Academy  n/p  Cayman Athletics" (cay-1 2007/08) virava o nome do grupo das duas tabelas da edição
  (o "[bt]" curto de antes zerava o grupo por acaso). O filtro de nome de grupo das tabelas agora recusa linha com "n/p",
  "w-l" e "l-w" (21 leitores). As tabelas ficam como no e0e2d069.

### 4. Abertos

- BRB1-022, BLZ1-007 e BLZ1-009: sem 3ª fonte.
- Do agente 1: SKN1-013, BER1-023, GRN1-023, NCA1-008, NCA1-010.
- Avisos do ogol nas edições "sem jogos" (D-78/D-139): seguem sem ordem de importar.

### 5. Números e testes

- As 41 reimportadas, sem erro. `testar_carga.py` OK nas 41 (sem trava, nenhum clube fora da classificação; os 18 avisos
  do ogol de sempre).
- Jogos 138.237 (iguais); com data 129.841 -> 130.296; vit_m/vit_v 430 -> 434; W.O. 98 -> 94; "data incerta" 0 -> 455;
  "data entre" 2.927 -> 2.926 (o pan-1 acima); observação com a nota da página no "bt" 0 -> 79.
- Ligas com o pacote mudado: 38 (todas menos can-1, msr-1 e vir-1).

### 6. Para o agente 1

- Recarregar as 38 depois da reconferência, pelo commit deste recado.

### 7. Para o revisor

- Conferir o D-247 no mex-1 e no usa-1 (a diferença de jogos vem do mata-mata) e os 18 sem data da aru-1 1999.
