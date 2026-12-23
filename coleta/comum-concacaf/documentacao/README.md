# Coleta CONCACAF — documentação

Gerado por `python coleta/comum-concacaf/documentar.py`. Uma ficha por competição, com tudo o que o pacote tem, como as edições foram definidas, fontes e regras, a conferência, a cobertura de cada campo década a década, o formato ao longo do tempo, campeões e vices, ajustes de pontos, todas as correções e decisões com o motivo, o que não deu para coletar e as pendências.

Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum-concacaf/COMECE-AQUI.md`. Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-concacaf.md`. Achados da revisão: `docs/revisao/achados.csv` (`quem_corrige` = `coleta-concacaf`).

| Competição | Edições | Sem jogos | Jogos | Gols c/ autor | Cartões | Clubes | Edições ok / div. | No banco | Commit | Achados abertos | Ficha |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Campeonato Mexicano | 158 (1902/03–2026 Clausura) | 2 | 26598 | 72145 | 42825 | 92 | 119 / 30 | sim | 48550716 | 1 | [mex-1](mex-1.md) |
| Campeonato Norte-Americano | 63 (1921/22–2025) | 35 | 8710 | 22417 | 30214 | 135 | 28 / 0 | sim | 48550716 | 0 | [usa-1](usa-1.md) |
| Campeonato Costarriquenho | 123 (1921–2026 Clausura) | 74 | 7063 | 2995 | 0 | 57 | 40 / 4 | sim | e3514d61 | 1 | [crc-1](crc-1.md) |
| Campeonato Hondurenho | 89 (1965/66–2026 Clausura) | 35 | 5389 | 2585 | 0 | 54 | 47 / 5 | sim | e3514d61 | 0 | [hon-1](hon-1.md) |
| Campeonato Guatemalteco | 101 (1942/43–2026 Clausura) | 48 | 6836 | 3003 | 0 | 72 | 48 / 3 | sim | e3514d61 | 2 | [gua-1](gua-1.md) |
| Campeonato Salvadorenho | 111 (1926–2026 Clausura) | 52 | 6026 | 2796 | 0 | 73 | 51 / 1 | sim | e3514d61 | 2 | [slv-1](slv-1.md) |
| Campeonato Panamenho | 66 (1988–2026 Clausura) | 15 | 4519 | 1665 | 0 | 34 | 44 / 3 | sim | e3514d61 | 0 | [pan-1](pan-1.md) |
| Campeonato Canadense | 15 (1983–2026) | 0 | 922 | 3 | 0 | 28 | 7 / 0 | sim | 48550716 | 0 | [can-1](can-1.md) |
| Campeonato Jamaicano | 52 (1973/74–2025/26) | 17 | 5672 | 2503 | 0 | 55 | 19 / 8 | sim | e3514d61 | 0 | [jam-1](jam-1.md) |
| Campeonato de Curaçao | 96 (1921–2025/26) | 60 | 2906 | 964 | 0 | 50 | 21 / 6 | sim | e3514d61 | 1 | [cuw-1](cuw-1.md) |
| Campeonato Haitiano | 70 (1932/33–2025/26 Clôture) | 29 | 4241 | 992 | 0 | 53 | 31 / 3 | sim | 48550716 | 1 | [hai-1](hai-1.md) |
| Campeonato de Trinidad e Tobago | 113 (1908–2025/26) | 90 | 2577 | 265 | 0 | 60 | 18 / 3 | sim | e3514d61 | 0 | [tri-1](tri-1.md) |
| Campeonato Surinamês | 89 (1923/24–2025/26) | 8 | 4857 | 1472 | 0 | 102 | 28 / 3 | sim | 48550716 | 7 | [sur-1](sur-1.md) |
| Campeonato Nicaraguense | 94 (1933–2026 Clausura) | 46 | 4678 | 3389 | 0 | 48 | 37 / 0 | sim | e3514d61 | 0 | [nca-1](nca-1.md) |
| Campeonato Dominicano | 48 (1970–2025/26) | 29 | 1623 | 397 | 0 | 45 | 16 / 1 | sim | e3514d61 | 18 | [dom-1](dom-1.md) |
| Campeonato Guianense | 22 (1977/78–2025) | 4 | 1036 | 469 | 0 | 45 | 11 / 0 | sim | e3514d61 | 13 | [guy-1](guy-1.md) |
| Campeonato São-Cristovense | 50 (1951/52–2025/26) | 23 | 2295 | 906 | 0 | 34 | 17 / 0 | sim | c9c0d3b4 | 0 | [skn-1](skn-1.md) |
| Campeonato Porto-Riquenho | 88 (1911–2026 Apertura) | 64 | 1197 | 223 | 0 | 80 | 20 / 1 | sim | 2fd710ea | 19 | [pur-1](pur-1.md) |
| Campeonato Cubano | 107 (1912–2025) | 69 | 3724 | 3459 | 0 | 48 | 26 / 0 | sim | 1c8d53b2 | 20 | [cub-1](cub-1.md) |
| Campeonato Santa-Lucense | 26 (1997–2023) | 5 | 538 | 155 | 0 | 52 | 5 / 0 | sim | d131a004 | 15 | [lca-1](lca-1.md) |
| Campeonato Antiguano | 53 (1961–2025/26) | 27 | 2328 | 1360 | 0 | 48 | 17 / 4 | sim | a73b43a4 | 19 | [atg-1](atg-1.md) |
| Campeonato Vicentino | 19 (1961–2026) | 3 | 768 | 228 | 0 | 34 | 7 / 0 | sim | b4f244c8 | 14 | [vin-1](vin-1.md) |
| Campeonato Granadino | 35 (1962–2025) | 10 | 1635 | 0 | 0 | 35 | 14 / 2 | não | cce1f03a | 0 | [grn-1](grn-1.md) |
| Campeonato Bermudense | 63 (1963/64–2025/26) | 29 | 2323 | 1008 | 0 | 34 | 21 / 5 | não | ef539371 | 0 | [ber-1](ber-1.md) |
| Campeonato Barbadiano | 67 (1937/38–2026) | 38 | 2250 | 1752 | 0 | 51 | 19 / 1 | não | 8f665af3 | 0 | [brb-1](brb-1.md) |
| Campeonato Montserratense | 9 (1974–2016) | 7 | 3 | 0 | 0 | 7 | 0 / 0 | não | d7f51b4d | 0 | [msr-1](msr-1.md) |
| Campeonato Belizenho | 55 (1991–2026 Apertura) | 4 | 2908 | 2098 | 0 | 63 | 41 / 4 | não | 52c66471 | 0 | [blz-1](blz-1.md) |
| Campeonato Arubano | 89 (1930/31–2025/26) | 45 | 2481 | 802 | 0 | 49 | 25 / 0 | não | — | 0 | [aru-1](aru-1.md) |
| Campeonato Dominiquense | 62 (1958–2026) | 21 | 1343 | 1 | 0 | 50 | 11 / 2 | não | — | 0 | [dma-1](dma-1.md) |
| Campeonato Caimanês | 55 (1970/71–2025/26) | 2 | 3074 | 409 | 0 | 75 | 19 / 1 | não | — | 0 | [cay-1](cay-1.md) |
| Campeonato Turco-Caicense | 27 (1999–2025/26) | 1 | 885 | 21 | 0 | 45 | 22 / 2 | não | — | 0 | [tca-1](tca-1.md) |
| Campeonato Virginense Americano | 19 (1997/98–2025) | 1 | 150 | 74 | 0 | 18 | 3 / 0 | não | — | 0 | [vir-1](vir-1.md) |
| Campeonato Bahamense | 27 (1991/92–2025/26) | 6 | 916 | 122 | 0 | 29 | 11 / 1 | não | — | 0 | [bah-1](bah-1.md) |
| Campeonato das Ilhas Virgens Britânicas | 16 (2009/10–2025/26) | 0 | 1034 | 618 | 0 | 18 | 11 / 0 | não | — | 0 | [vgb-1](vgb-1.md) |
| Campeonato Anguilano | 27 (1997/98–2026) | 9 | 653 | 12 | 0 | 22 | 11 / 0 | não | — | 0 | [aia-1](aia-1.md) |

## Pendências de todas as competições

- **mex-1:** Decidido em 24/11 (pesquisa aprovada pelo Guilherme): o Pachuca AC da era amadora (1902-1922) é o Pachuca de hoje, como o clube conta a própria história; a RSSSF diz que o Pachuca AC se dissolveu em 1920. Se forem clubes diferentes, separar em clubes_mex.py (regra 'pachuca').
- **mex-1:** Decidido em 24/11 (pesquisa aprovada pelo Guilherme): Atlético Español (1971-1982) = Necaxa (o clube vendido e renomeado, que voltou a se chamar Necaxa); a temporada 1930/31, cancelada, entra sem campeão, com a tabela do cancelamento.
- **mex-1:** Edições sem jogos: 1911/12 e 1916/17 (a RSSSF não tem página; só a tabela final de mexhist.html). Jogos incompletos: 1915/16, 1924/25, 1920/21 e 1921/22 (as duas ligas). Fonte que resolveria: jornais da época (Hemeroteca Nacional Digital da UNAM, a fonte dos autores das páginas da RSSSF).
- **mex-1:** 1995/96: falta o Guadalajara x Pumas do 1º turno (não está na página); pela tabela, o Guadalajara venceu por 3-0.
- **mex-1:** Estádio só de 2002 em diante (ESPN) e nos jogos com "at X": as linhas de estádio das páginas da RSSSF ("Estadio Jalisco, Guadalajara", acima do jogo) ainda não são lidas.
- **mex-1:** Divergências de um gol ou de um resultado entre a página e a tabela dela em cerca de 30 edições: ficam como erro da página (o relatório diz qual clube e qual tabela).
- **usa-1:** ASL I (1921/22-1932/33), 1967 e NASL (1968-1984) só com as tabelas: a RSSSF não tem os jogos (os playoffs só em texto). Fonte que resolveria: os livros de Colin Jose ("NASL: A Complete Record", "The American Soccer League 1921-1931") ou jornais da época.
- **usa-1:** MLS 1997 e 1998 só com as tabelas: a RSSSF não tem os jogos e a ESPN começa em 2002. Fonte que resolveria: os arquivos de jogos da MLS (mlssoccer.com) ou a Wikipédia de cada temporada.
- **usa-1:** 2004: falta um DC United x New York Red Bulls (a ESPN não tem; a RSSSF só tem as tabelas).
- **usa-1:** Temporada 2026 da MLS: entra depois da final (18/12/2026).
- **usa-1:** Identidades a conferir pela revisão: Philadelphia Field Club de 1921/22 = Bethlehem Steel; os dois New York Giants da ASL (New York Soccer Club e New York Giants); os clubes da NASL separados dos da MLS com o mesmo nome.
- **crc-1:** 1921 a 1995/96 só com as tabelas (a RSSSF não tem os jogos; os poucos jogos de final ficaram de fora); 1991/92 e 1993/94 sem página (só campeão e vice). Fonte que resolveria: jornais da época (La Nación, Diario de Costa Rica) ou a UNAFUT.
- **crc-1:** Apertura 2010 a Clausura 2012: fase regular só com a tabela; a ESPN desses anos tem jogos adiados repetidos e jogos faltando.
- **crc-1:** Autores dos gols e cartões: a RSSSF quase não traz autores e a ESPN (crc.1) só traz gols, e em poucos anos; não há cartões. Fonte que resolveria: o site da UNAFUT ou o ogol.
- **crc-1:** Erros de um resultado na própria página em 1998/99 e 2000/01; derrota para os dois clubes em 2002/03 (San Carlos x Herediano); um jogo faltando em 2003/04: explicados no relatório.
- **hon-1:** 1965/66 a 1995/96 só com as tabelas finais (hondhist.html): a RSSSF não tem os jogos. Fonte que resolveria: jornais da época (La Prensa, El Heraldo) ou a Liga Nacional.
- **hon-1:** Apertura 2010 a Clausura 2012 só com as tabelas (a página da RSSSF não tem a fase regular).
- **hon-1:** Erros de um resultado na própria página em 1997 Apertura, 2002 Apertura, 2002 Clausura, 2005 Apertura e 2007 Clausura: explicados no relatório.
- **hon-1:** Liga Amateur de Honduras (1947-1964) fora do hon-1 (decisão de 24/11); se o Guilherme quiser, entra como competição própria.
- **gua-1:** 1942/43 a 1995/96 só com as tabelas (a RSSSF quase não tem os jogos). Fonte que resolveria: jornais da época (Prensa Libre, El Imparcial) ou a Liga Nacional.
- **gua-1:** Apertura 2010 a Clausura 2012 só com as tabelas (a página da RSSSF não tem a fase regular).
- **gua-1:** A lista de campeões não traz o vice: o vice é o 2º da classificação (conferir com outra fonte).
- **gua-1:** 1998/99: parte dos jogos do grupo do rebaixamento só com o resultado (sem placar).
- **slv-1:** 1942, 1943, 1946 e 1948/49 a 1995/96 só com as tabelas (e o campeão e o vice da lista); as finais desses anos que a RSSSF traz não entram. Fonte que resolveria: jornais da época (La Prensa Gráfica, El Diario de Hoy) ou a FESFUT.
- **slv-1:** Apertura 2010 a Clausura 2012 só com as tabelas (a página da RSSSF não tem a fase regular). A ESPN tem os Aperturas de 2010 e 2011 quase inteiros, mas não fecha com as tabelas (placares diferentes, um jogo faltando, um repetido): não foi usada; os Clausuras ela quase não tem.
- **slv-1:** 2002 Clausura: um gol de diferença entre os jogos e a tabela do Atlético Balboa (explicado no relatório).
- **slv-1:** Títulos só da Zona Central (1931-36, 1939-41, 1944-45) fora do slv-1 (decisão de 24/11); a tradição às vezes os conta como nacionais.
- **slv-1:** 2020/21 (pandemia, duas fases de grupos): a classificação junta os dois grupos da segunda fase (10 jogos por clube).
- **pan-1:** 1988 a 1995/96 e 2001 sem jogos: a RSSSF não tem página de 1989 a 1993, da ANAPROF de 1994/95 e 1995/96 nem dos dois torneios de 2001 (só o campeão e o vice da lista). Fonte que resolveria: La Prensa / Crítica da época ou a LPF.
- **pan-1:** 1999/00 e Apertura 2010 a Clausura 2012 só com as tabelas; 1996/97 incompleta (faltam as rodadas 5 a 7).
- **pan-1:** A ESPN não cobre o Panamá: sem hora, estádio nem cartões.
- **pan-1:** Antes de 1988 fora (ligas da capital e de Colón; campeões nacionais de 1952 a 1987 desconhecidos).
- **pan-1:** Divergências de um jogo ou um gol da própria página em 1997/98, 2004 Apertura e 2008 Apertura (explicadas no relatório).
- **can-1:** CSL 1987-1992 sem os jogos da fase regular (a página de Dave Litterer só tem as tabelas e os playoffs). Fonte que resolveria: jornais da época (Toronto Star, Vancouver Sun) ou o canadiansoccerhistory.com.
- **can-1:** Quase sem autores de gol: as páginas da CPL trazem só a lista de artilheiros da temporada, não os autores por jogo.
- **can-1:** CPL 2026 só do ogol: conferir com a página da RSSSF quando ela sair.
- **can-1:** Fora do can-1 (decisão de 25/11): a National Soccer League (1922-1997) e as ligas que a seguiram (1998-2025), regionais (Toronto); podem entrar na fase 4.
- **jam-1:** 1973/74 a 1996/97: só as finais (6 anos) ou só o campeão e o vice; a RSSSF não tem a fase de liga (e não tem página de 1985/86 a 1995/96). Fonte que resolveria: Gleaner / Jamaica Observer da época ou a JFF.
- **jam-1:** 1998/99 a 2002/03: jogos só com o resultado (sem placar) na página, fora dos jogos; 2011/12 só com a tabela.
- **jam-1:** Hazard United de May Pen separado do Portmore United (regra do plano); a RSSSF conta os 8 títulos juntos.
- **jam-1:** A ESPN não cobre a liga; o ogol tem a liga (`/competicao/liga-jamaicana`) e pode completar hora e data num passo futuro.
- **cuw-1:** 60 edições sem jogos: anos sem página da RSSSF (só o campeão e o vice) e anos em que a página só tem as tabelas. Fonte que resolveria: Amigoe di Curaçao (Delpher) e a F.F.K.
- **cuw-1:** 1980, 1993, 1994, 1997 e 2000 com jogos incompletos (só a fase final, ou boa parte dos jogos sem placar).
- **cuw-1:** A Kopa Antiano (Antilhas Holandesas, 1960-2010) fora do cuw-1: torneio regional, fase 4.
- **cuw-1:** A ESPN não cobre a liga de Curaçao.
- **hai-1:** Coupe Vincent (1932/33-1971) só com o campeão (e o vice em 1944 e 1955/56): a RSSSF não tem os jogos.
- **hai-1:** 1987/88 a 1997 só com o campeão ou com parte dos jogos (1992/93: só os do grupo do FICA); 1999 a 2001, 2011 e 2012 só com as tabelas. Fonte que resolveria: Le Nouvelliste da época ou a FHF.
- **hai-1:** O Championnat de Port-au-Prince (1912-1989) fora do hai-1: liga da capital (regional), fase 4.
- **hai-1:** A ESPN não cobre a liga do Haiti.
- **tri-1:** 90 edições sem jogos: quase toda a Port of Spain Football League (1908-1973) e a National League (1974-1995) só com o campeão (a RSSSF tem a tabela em 1908-1911, 1931 e 1948). Fonte que resolveria: Trinidad Guardian / Express ou a TTFA.
- **tri-1:** A lista de campeões não traz o vice: o vice é o 2º da classificação (e falta nas edições só com o campeão).
- **tri-1:** North East Stars e AC Port of Spain separados (regra do plano: mudança de cidade); a RSSSF os soma.
- **tri-1:** A ESPN não cobre a liga.
- **sur-1:** 46 edições com parte dos jogos: até os anos 1990 a RSSSF quase sempre só tem os resultados conhecidos ("Known results") e a tabela final, às vezes só com os primeiros; de 1999/00 a 2005/06 faltam rodadas. Fonte que resolveria: De West / De Ware Tijd da época ou a S.V.B.
- **sur-1:** 8 edições sem jogos (1939/40, 1940/41, 1941/42, 1946, 1955, 1994/95, 2010/11, 2011/12): só o campeão ou a tabela.
- **sur-1:** Vitórias sem placar ("bt", "lt") entram como vitória sem placar conhecido; os empates sem placar ("drw") ficam de fora.
- **sur-1:** Ficam fora os torneios entre os primeiros depois da liga (Sterrentoernooi, Vierhoekstoernooi): fase 4.
- **sur-1:** A ESPN não cobre a liga.
- **nca-1:** 41 edições só com o campeão (1933 a 1984): a RSSSF não tem tabelas nem jogos; os anos "not played" da lista não têm edição. Fonte que resolveria: La Prensa / El Nuevo Diario da época ou a FENIFUT.
- **nca-1:** De 1985 a 1996/97, só o campeão, o vice e as finais ou semifinais que as páginas trazem; 1997/98 e 2011/12 com a tabela publicada e parte dos jogos.
- **nca-1:** Vitórias sem placar ("bt") entram como vitória sem placar conhecido; as que a página marca como W.O. ("forfeit", "dns") entram como W.O.
- **nca-1:** 1989: a final da página é a de 1990 repetida; vale o campeão da lista (Diriangén) e a linha sai.
- **nca-1:** Identidades pela lista de fundações da RSSSF (nicafound.html): Indígenas de Matagalpa = Matagalpa FC; San Francisco FC = Masachapa FC; Deportivo Jalapa e ART Jalapa, Deportivo Masachapa e San Francisco Masachapa separados. Club de Sébaco (2001/02) e Deportivo Sébaco (2014-2018) separados sem fonte que diga se são o mesmo clube.
- **nca-1:** A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-nca-1/).
- **nca-1:** O Apertura 2026 (nica2027.html) entra depois da final.
- **dom-1:** 29 edições só com o campeão (o Campeonato Nacional de 1970 a 2000/01 e a Liga Mayor de 2001/02, 2002/03 e 2004/05): a RSSSF não tem páginas; os anos "not known" (1979-80, 1982-83) e o "no competition" de 1996 não têm edição. Fonte que resolveria: Listín Diario / Hoy da época ou a Fedofútbol.
- **dom-1:** 2005 e 2006 (Campeonato Nacional, o mais alto nos anos sem Liga Mayor): parte dos jogos da 1ª fase e o mata-mata.
- **dom-1:** Identidades pelas notas da RSSSF: Don Bosco (Moca) = Moca FC (os 13 títulos da nota de 2015); Don Bosco (Jarabacoa) = SDB Jarabacoa = Jarabacoa FC; Romana FC = Delfines del Este; Escuela Jorge Bauger = Bauger FC. Separados sem fonte de continuidade: San Cristóbal FC e Atlético San Cristóbal, Domingo Savio e Atlético Vega Real, Puerto Plata e Atlántico FC, Baninter e Jarabacoa FC.
- **dom-1:** A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-dom-1/).
- **dom-1:** A 2026/27 (domrep2027.html) entra depois da final.
- **guy-1:** 4 edições só com o campeão (1977/78, 1990, 1996, 1997); 1996 e 1997: as páginas da Carib Brewery League são das seleções regionais, e os campeões da lista (Omai Gold Seekers, Topp XX) não estão nelas. Fonte que resolveria: Stabroek News / Kaieteur News da época ou a GFF.
- **guy-1:** 1991/92, 1994/95 e 1995/96 com parte dos jogos; 2000/01 e 2012 com a tabela publicada e parte dos jogos.
- **guy-1:** 2013/14: empates decididos nos pênaltis (ponto extra ao vencedor), no ajuste de pontos.
- **guy-1:** Dois Beacons: YSM Beacons (Bartica) e Beacon FC (Georgetown), separados pelo que as páginas dizem de cada ano.
- **guy-1:** A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-guy-1/).
- **guy-1:** A 2026/27 (guyana2027.html) entra depois da final.
- **skn-1:** 24 edições só com o campeão (1951/52 a 1998, menos 1976, 1996 e 1997; os anos "unknown" sem edição) e 10 com parte dos jogos (1996, 1997, 1999, 2000/01, 2001/02, 2002/03, 2004/05, 2005/06, 2007/08, 2011/12: a classificação é a tabela publicada). Fonte que resolveria: SKNFA, The Democrat / SKN Observer da época.
- **skn-1:** 2 pontos por vitória até 2000/01.
- **skn-1:** Identidades pelas tabelas: Superstars = Village Superstars; Cayon FC = Cayon Rockets; Strikers / Trinity Strikers = St. Thomas Trinity Strikers. Separados sem fonte: Old Road United e United Old Road Jets; Saddlers FC, SPD United e Saddlers United.
- **skn-1:** A ESPN e o ogol não cobrem a liga (sem escudos pelo ogol).
- **skn-1:** A 2026/27 (stkitts2027.html) entra depois da final.
- **pur-1:** Até 1997/98 só o campeão (os resultados de 1911 a 1949 da RSSSF são de status incerto e não entram; a tabela de 1957/58 só tem jogos e pontos); PRSL 2010 só o campeão; 1999/00, 2000/01 e 2012 só a tabela; 1998/99, 2011 e 2016 com parte dos jogos. Fonte que resolveria: El Nuevo Día / El Vocero da época ou a FPF.
- **pur-1:** 2 pontos por vitória até 1999/00.
- **pur-1:** A Liga Mayor de Fútbol (1997 a 2005, dissidente) fica de fora (escopo A); pode virar competição própria.
- **pur-1:** Identidades pelas tabelas: Atléticos Fraigcomar = Fraigcomar, separado dos Atléticos de Río Piedras; dois Leones (Ponce e Maunabo); Roosevelt, Guayama e Don Bosco dos títulos antigos = os clubes de mesmo nome de 1998 em diante.
- **pur-1:** A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-pur-1/).
- **cub-1:** Até 1977 quase só o campeão (os jogos de 1917, 1927, 1930, 1932, 1956 e 1966 a 1970/71); de 1978/79 a 1995 o campeão e o vice da lista (1980 com a página; 1982 só a tabela; 1992 e 1996 só a final). Fonte que resolveria: Granma / Juventud Rebelde da época ou a AFC (Asociación de Fútbol de Cuba).
- **cub-1:** 1999/00 a 2004/05: as páginas não têm todos os jogos; as tabelas que não fecham ficam fora da conferência.
- **cub-1:** 1999/00 a 2002/03: empates decididos nos pênaltis com ponto extra (ajuste de pontos). 2 pontos por vitória até 1998.
- **cub-1:** Identidades: Ciudad de La Habana = La Habana (a capital) e a antiga província de La Habana (até 2010) = Provincia de La Habana, como a RSSSF conta. O Campeonato Cubano Profesional (1948 a 1956) fica de fora.
- **cub-1:** A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-cub-1/).
- **lca-1:** 1998, 2004/05, 2007/08, 2008 e 2009 só com o campeão; até 2017 as páginas têm só parte dos jogos (1997, 2001, 2006/07 e 2010 quase só o mata-mata; 2003/04, 2011, 2012 e 2016 sem a tabela final completa). Fonte que resolveria: a SLFA (St. Lucia Football Association) ou a imprensa local (The Voice, St. Lucia Star).
- **lca-1:** 2000, 2003/04 e 2005/06: empate com gols vale 2 pontos e 0-0 vale 1 (ajuste de pontos). 2020: abandonado, sem campeão.
- **lca-1:** Identidades: Northern United = Northern United All Stars; Elite Challengers (2005/06) = Challengers; Platinum FC (Vieux Fort North, pela RSSSF; o ogol diz "FC Platinum Babonneau") separado do FC Platinum de 2005/06 (Babonneau).
- **lca-1:** Ficam de fora os campeões de 1980 a 1988 (a lista não sabe se eram nacionais) e a Semi-Professional League de 2024 em diante (seleções dos distritos). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-lca-1/).
- **atg-1:** 1961 a 1996/97 só o campeão (1974/75 só a tabela final); 1997/98, 1998/99, 2000/01 e 2001/02 com parte dos jogos; 2011/12 só a tabela. Fonte que resolveria: a ABFA (Antigua and Barbuda Football Association) ou o Antigua Sun / Antigua Observer da época.
- **atg-1:** 1999/00, 2002/03, 2004/05 e 2005/06: tabelas que divergem dos jogos (empates sem placar, "drw", fora; gols que a página não fecha), explicadas. 2019/20: abandonado, sem campeão.
- **atg-1:** Identidades (como a RSSSF): Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC dos anos 1980 separado do Liberta Black Hawks (1991); Goldsmitty = Smitty (o ogol junta também o Celtics de 2012/13: "Goldsmitty Celtic").
- **atg-1:** Fora 1968 ("not awarded", sem dados) e 2026/27 (em andamento). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-atg-1/).
- **vin-1:** 1961, 2012 e 2014/15 só com o campeão; 1998/99, 2003/04, 2004/05, 2005/06, 2009/10, 2010/11, 2013/14, 2016 e 2018/19 com parte dos jogos. Fonte que resolveria: a SVGFF (St. Vincent and the Grenadines Football Federation) ou o Searchlight / The Vincentian da época.
- **vin-1:** 2003/04: a "System 3 National League" (só os jogos do System 3); 2005/06: o 1º turno pela grade de resultados (EXTRAS). 2007/08 e 2020/21: abandonados, sem campeão.
- **vin-1:** Identidades: sem os nomes de patrocinador; BESCO Pastures = Pastures United (o ogol também); North Leeward Predators = Predators of Fitz Hughes = North Leeward; a seleção sub-20 do país ("SVG Under-20") jogou o campeonato.
- **vin-1:** Os campeonatos regionais da lista ficam de fora. A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-vin-1/).
- **grn-1:** 1962 a 1997 só o campeão (1986 só a tabela final); 1998 a 2006 e 2009 com parte dos jogos (2001 só a tabela). Fonte que resolveria: a GFA (Grenada Football Association) ou a The Grenadian Voice / Grenada Informer da época.
- **grn-1:** 2004, 2009, 2010, 2016 e 2019/20 sem campeão (abandonados ou sem final). 2005 e 2018/19: tabelas que divergem dos jogos (empate sem placar; derrota 0-0 para os dois), explicadas. 2021/22: vale a tabela de depois da punição ao Chantimelle.
- **grn-1:** Identidades: sem os nomes de patrocinador; SAFL = St. Andrew's Football League (o campeão de 1999 da lista); GBSS = Grenada Boys Secondary School.
- **grn-1:** Fora a GFA Club Championship de 2020 e 2026 (em andamento). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-grn-1/).
- **ber-1:** 1977/78 a 1994/95 só o campeão e o vice; 1963/64 a 1976/77 e 1997/98 a 1999/00 com parte dos jogos (ou só a tabela); 2010/11 com parte dos jogos. Fonte que resolveria: a Royal Gazette e o Bermuda Sun da época (a RSSSF já usa o Royal Gazette pela Bermuda National Library).
- **ber-1:** 1995/96, 2000/01, 2001/02 e 2007/08: tabelas que divergem dos jogos (placares da página que não fecham; empates sem placar), explicadas. 2020/21: abandonado, sem campeão.
- **ber-1:** Identidades pela lista: PHC Zebras = Pembroke Hamilton Club; Somerset Trojans = Somerset Cricket Club; North Village Community Club = Red Devils = Rams; Boulevard Blazers = Boulevard Community Club; Devonshire Colts e Cougars separados.
- **ber-1:** As ligas separadas de antes de 1963 (B.F.A., B.F.C., B.F.L.) ficam para depois, como competições próprias (as páginas já estão em data/coleta/ber-1/rsssf/). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-ber-1/).
- **brb-1:** Até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela da página); 1998 a 2002 e 2004 com parte dos jogos. Fonte que resolveria: a BFA (Barbados Football Association) ou o Barbados Advocate / Nation da época (a RSSSF usa o Advocate).
- **brb-1:** 2019: um jogo a mais na página (Weymouth Wales x Empire, 07/05), explicado. 2020: abandonado, sem campeão.
- **brb-1:** Identidades: Weymouth Wales = New South Wales = Pan-Am Wales (como a RSSSF conta); BDF = Barbados Defence Force; a seleção sub-21 jogou em 2001 e 2002 ("Barbados U-21").
- **brb-1:** Fora a liga da Challenge Cup de antes de 1937. A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-brb-1/).
- **msr-1:** Só 8 títulos conhecidos (1974 a 2016) e 1996/97 abandonado; 2000 e 2001 com a tabela final, 2002/03 com um jogo e o topo da tabela, o resto só com o campeão. Fonte que resolveria: a MFA (Montserrat Football Association) ou o Montserrat Reporter da época.
- **msr-1:** Identidades como a RSSSF: o Police de 1974 separado do Royal Montserrat Police Force; Ideal SC = Ideal Boys = Ideal Printers.
- **msr-1:** A ESPN não cobre a liga; o ogol não tem a liga (sem escudos pelo ogol).
- **blz-1:** 1991/92 a 1994/95 só o campeão (e o vice); 1991 e 1995/96 a 1997/98 com parte dos jogos; 2012 Clausura só com as tabelas das zonas e os playoffs. Fonte que resolveria: a FFB (Football Federation of Belize) ou o Amandala / The Reporter da época (a RSSSF usa o Amandala e o Belize Times).
- **blz-1:** Tabelas da página que não fecham com os jogos, explicadas no relatório: 1998/99 (um "drw" sem placar e os gols, como a própria página avisa), 2000/01 e 2005/06 (uma linha com o número de jogos errado) e 2003 (um gol para três clubes).
- **blz-1:** Identidades das notas da RSSSF: Verdes = Real Verdes = Hankook Verdes; Belmopan Bandits = Internacional FC = Belmopan FC; Griga United = Dangriga Jaguars = Grigamandala; San Pedro Sea Hawks = Ambergris Turquoise = San Pedro FC (de 2001/02); La Victoria Dolphins (1998/99) = San Pedro Dolphins. Separados por falta de fonte: Placencia Pirates e Placencia Assassins, Toledo Ambassadors e Freedom Fighters, Benque Viejo United e Benque Viejo DC United.
- **blz-1:** Fora: a liga de Belize City (1919/20 a 1978/79) e a Inter-District (1952 a 1979/80), que podem virar competições próprias (só os campeões na lista); o torneio "A" da federação (2002/03 e 2003/04); o Clausura 2026/27, em andamento. A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-blz-1/, só o Opening).
- **aru-1:** Sem página da RSSSF, 22 anos ficam só com o campeão (e o vice, quando a lista dá): 1938 a 1948 (menos 1942 e 1947), 1952/53, 1957, 1971/72, 1979, 1980, 1982, 1986 a 1988, 1992 e 1995 a 1997. Em 1930/31 e 1989 a página não tem resultados, e em 1944 o campeão é desconhecido (Aruba Juniors ou Hollandia). Fonte que resolveria: os jornais que a RSSSF usa (Amigoe di Curaçao, no Delpher; El Despertador e Arubaanse Courant, na Biblioteca Nacional de Aruba).
- **aru-1:** 21 edições têm só a tabela final: 1942, 1949, 1951, 1953/54, 1955/56, 1956, 1958, 1959 a 1970/71, 1973, 1974 e 1976. Outras 18 têm só parte dos jogos: 1933/34, 1975, 1977, 1978, 1981, 1983, 1984, 1990, 1991, 1993, 1994, 1998 a 2002, 2004/05 (só o 1º turno) e 2011/12. Nelas a classificação é a tabela da fase final, completada pela da fase regular (COMPLETA_COM no importar.py).
- **aru-1:** Identidades decididas sem fonte que as ligue: Lasalle = La Salle (1964/65); o Arsenal de 1947-1953/54 (entrou no R.C.A.) separado do SV Arsenal de 1990-91; Jong San Nicolas e FC San Nicolas separados do San Nicolas Juniors; o Independiente Porto Caravel (fusão de 2018/19) separado do Independiente Caravel; "Estrellas" (2008/09) = Estrella.
- **aru-1:** Ficam fora a LIPROF de 1990 (liga dissidente; jogos parciais em aruba90.html#liprof), o Torneo AVB 2021, o futebol da refinaria de Lago e a repescagem com a 2ª divisão. O ogol tem só a Division di Honor 2026/27 (/edicao/aruban-division-di-honor-2026-27/227247), em andamento: sem escudos pelo ogol (a página dessa edição traz o menu de temporadas da liga alemã).
- **dma-1:** 11 títulos só com o campeão, sem página da RSSSF (1961, 1981, 1983, 1985, 1989 e 1991 a 1996). Mais 6 páginas só com o campeão (1958, 1959, 1976, 1998, 2003/04 e 2007/08) e 4 só com a tabela (1987, 1997, 2001 e 2001/02). Fonte que resolveria: a DFA (Dominica Football Association) ou os jornais da época (The Chronicle, Dominica Star, The Sun).
- **dma-1:** 27 edições com parte dos jogos: os 'Known results' de 1963 a 1979, os jogos soltos de 1962, 1968, 1975, 1986, 1999, 2000, 2002/03 e 2004/05, e 2005/06, 2006/07, 2009, 2009/10, 2011/12 e 2013/14. Os empates sem placar ('drw') e os 'bt'/'lt' sem gols deixam 2016/17 e 2018/19 sem fechar com a tabela. Só 1 gol com autor; hora, estádio e cartões não existem na fonte.
- **dma-1:** Identidades a confirmar: Bottlers Saint Joseph (1987-88) = Kubuli All Stars (ligado pelo padrão de nome); Guinness Stars x Blue Stars (a Mackeson de 1986 tem um 'Guinness Blue Stars'); Superwoods United (Dublanc, vice de 1999) x Dublanc FC; JD Rocks x Black Rocks; o 'Portsmouth' de 1978 x Portsmouth Bombers. Ficaram fora a 2022 ('not held', só a Patrick John's Cup), 1980 e 2010/11 (fora da lista), as copas e as divisões de baixo.
- **dma-1:** ogol: a liga está em /competicao/liga-dominica/2630 (a edição de 2026 é /edicao/liga-dominica-2026/212927), com rótulos de ano deslocados ('1964-65', '1980-81') e edições soltas ('premier-league-2014-2015', 'premier-league-2020', 'dominica-premier-league-2012'): só para os escudos, baixado pelo baixar_ogol.py (46 temporadas, 1964/65 a 2025, em data/cache/ogol-dma-1/).
- **cay-1:** Ilhas Cayman (cay-1): 35 das 55 edições têm só parte dos jogos. A fonte da RSSSF até 2007/08 é o jornal (Caymanian Weekly, Cayman Compass), com jogos sem placar e tabelas do meio do campeonato; 2000/01, 2011/12 e 2024/25 têm só a tabela final, e 2002/03 só 14 jogos.
- **cay-1:** Fonte que resolveria: o arquivo do Cayman Compass (Cayman Compass Archives, que a RSSSF já usa) e a CIFA. Para 2022, 2022/23 e 2024/25, o site da CIFA ou o ogol (1970/71 a 2025/26, baixado só para os escudos, em data/cache/ogol-cay-1/).
- **cay-1:** Identidades presumidas ou separadas por falta de fonte: Bodden Town Nissan = Nissan United; PC East End = East End United; o Commodity Strikers (1978/79) separado do Strikers FC; o Cable & Wireless (1971/72) separado do Cable & Wireless Exiles (1978/79); o Barclays, o Barclays Eagles e o West Bay Eagles à parte.
- **cay-1:** Ficaram fora: as copas, a 2ª divisão, as ligas de Cayman Brac e das comunidades, a CIFA Master League 2006 e a 2026/27 (entra depois do fim da temporada). Não há hora, estádio nem cartões; os artilheiros das páginas ("Topscorers") não foram lidos; os gols com autor são só de 2007/08 a 2009/10.
- **tca-1:** 2000 com 9 dos 12 jogos (os outros 3 só com um placar provável) e uma tabela que a própria página diz que não fecha; 2005/06 só até a 9ª rodada; 2007/08 só a tabela final; em 2001, 5 jogos só com o vencedor e um empate sem placar. Fonte que resolveria: a TCIFA (Turks and Caicos Islands Football Association) ou os jornais da época (Turks and Caicos Weekly News, Turks and Caicos Sun).
- **tca-1:** Identidades a confirmar com uma 2ª fonte: a lista da RSSSF soma AFC Academy, Academy e Academy Jaguars no Academy Eagles de hoje; o Academy Eagles júnior de 2018 a 2019/20 ficou à parte ("Academy Eagles (2018)"), mas pode ter sido ele quem seguiu de 2021/22 em diante. Tropic All Stars, Caribbean All Stars e Provo Haitian Stars ficaram separados, e também Masters e RMC Master Hammer.
- **tca-1:** Tabelas da página que não fecham com os jogos, explicadas no relatório: 2001 (o "drw" sem placar Allegro x Atlas; a tabela sem os gols sofridos ficou com os gols dos resultados conhecidos) e 2002/03 (o 9-0 do Master Hammer tirado da tabela de um lado só).
- **tca-1:** A ESPN não cobre a liga; o ogol tem 1998/99 a 2025/26 (pelo menu da edição 2026/27), baixado só para os escudos (data/cache/ogol-tca-1/): sem 2ª fonte dos jogos.
- **vir-1:** Só a fase nacional: 4 jogos por edição na maioria (semifinais, 3º lugar e final). A 1997/98 tem só o campeão e o vice da lista, e na 2001/02 a disputa do 3º lugar está sem clubes e sem placar. Fonte que resolveria: a USVISA (U.S. Virgin Islands Soccer Association) ou o Virgin Islands Daily News / St. Croix Avis da época.
- **vir-1:** Dúvidas da própria página, explicadas no relatório: em 2004/05 o Rovers 4-1 Positive Vibes vem com "[1-4?]" (fica o 4-1, e os autores seguem a ordem da página); em 2006/07 o 3º lugar é "bt", sem placar; na 2019/20, abandonada, entram 26 jogos disputados e 15 "n/p".
- **vir-1:** Identidades: United We Stand = UWS Upsetters (como a lista conta); Helenites = Hellenites; Unique = Unique and Tropical; Laraza = LRVI. Ficam separados por falta de fonte: Positive Vibes, Haitian Victory e Positive Vibes Victory (2016/17), e também Haitian Stars.
- **vir-1:** Fora: as ligas de Saint Croix (1968/69 a 2025) e de Saint Thomas/Saint John (1971 a 2025), que podem virar competições regionais próprias (as páginas já estão em data/coleta/vir-1/rsssf/), e as copas. A ESPN não cobre a liga e o ogol não tem a liga (sem escudos pelo ogol).
- **bah-1:** Quatro edições da era da final nacional têm só o campeão, sem página da RSSSF: 1993/94, 1994/95, 1996/97 e 1997/98; nas de 1992/93 e 1998/99 a página não traz a final, e a de 1995/96 vem sem data. Também falta parte dos jogos de 2009/10 (47 de 72), 2015/16 (6 jogos) e 2016/17 (a 2ª fase quase toda), além dos playoffs de 2014/15. Fonte que resolveria: a BFA (Bahamas Football Association), os jornais The Tribune e The Nassau Guardian, e o ogol para 1991/92 a 2002/03.
- **bah-1:** A tabela final de 2013/14 não fecha com os jogos: depois de 23/03/2014 faltam uns 4 jogos, há 2 sem resultado ('unk') e o abandonado COB x Lyford Cay FC não tem destino. A classificação é a tabela final da página, ordenada por pontos por jogo.
- **bah-1:** Identidades das notas da RSSSF: Bears FC = IM Bears = Beck's Bears = Tropigas; United FC = JS Johnson United = Britam United ('apparently'); University of the Bahamas FC = College of the Bahamas = UB Mingoes; Lyford Cay FC = Westside SC-Renegades; Western Warriors SC = Western Warriors Titans. Ficam separados por falta de fonte: Future Titans FC (2020) e Future Stars, IM Cubs e Bears, Caledonia FC e os Caledonia da NPFL.
- **bah-1:** Ficam de fora: as 5 temporadas sem final nacional (2001/02, 2003/04, 2005, 2005/06 e 2007), que têm a tabela e os jogos da NPFL (escopo B); a Grand Bahama FL; a NPFL antiga; a liga de Abaco; e 2026/27, em andamento. A ESPN não cobre a liga. O ogol tem 1991/92 a 2023 (/competicao/liga-bahamas/589), baixado só para os escudos (data/cache/ogol-bah-1/); o Caledonia Celtic do ogol (2008) ficou sem clube: nada o liga ao Caledonia FC de 2008/09.
- **vgb-1:** 2009/10, 2011/12 (só da 8ª rodada em diante, tabela final sem gols) e 2013/14 (tabelas 'based on known results') têm parte dos jogos. Os dois torneios de 9 por lado (2014/15 e 2015/16) têm só parte dos grupos e o mata-mata. A fonte que resolveria é a BVIFA (bvifa.com) ou os jornais BVI Beacon / Island Sun da época.
- **vgb-1:** Autores dos gols só onde a página dá (618 gols com autor de 4.555): faltam quase todos de 2024/25 e 2025/26. Também faltam hora, estádio e cartões.
- **vgb-1:** Identidades a confirmar: Wolues FC (Tortola, pelas páginas de 2009/10 e 2010/11, ou Virgin Gorda, pela lista? É o antigo VP Wolves de Tortola?); Panthers FC = HBA Panthers = Police Panthers (a lista junta, as páginas não dizem).
- **vgb-1:** Ficam fora do escopo A: a liga de Tortola (1968-2005, 27 títulos conhecidos e 2 abandonados) e a de Virgin Gorda (1996-2008). O ogol tem 2009/10 a 2025/26 (pelo menu da /edicao/bvifa-national-league-2026-27/228095), baixado só para os escudos (data/cache/ogol-vgb-1/), não para os jogos; o Rhe Vibe CT105 do ogol (2022/23) ficou sem clube (seria o Positive FC só por eliminação).
- **aia-1:** 1997/98, 2002/03, 2011/12 e 2013/14 só com o campeão; 1998/99, 2000/01 e 2001/02 só com a tabela (1998/99 só a ordem final); 2010/11 só o topo da tabela; 2004, 2005/06, 2006/07 a 2009/10 e 2016/17 com parte dos jogos; 2019 abandonada sem nenhum placar. Fonte que resolveria: a AFA (Anguilla Football Association), o anguillasports.com ou The Anguillian da época.
- **aia-1:** Identidade a confirmar: o ALHCS Spartans Int'l (2017/18 em diante) ficou como continuação do ALHCS Spartans (o time da escola Albena Lake-Hodge), separado do Spartans International campeão de 1997/98 e 2004. Se houve fusão, ligar os dois em clubes_aia.py (regras 'spartan').
- **aia-1:** Consertos e escolhas explicados no relatório: a linha do Attackers em 2026 (13-4-3 em 18 jogos, corrigida para 13-2-3); os 7 pontos do Caribbean All Stars em 2000/01 (a página duvida, "[8 points?]"); a tabela da parada de 2021 como final; 2016/17 sem vice (a tabela é de 4 rodadas).
- **aia-1:** Fora: as copas (Knock-Out, President's Cup, Soccerama, Commissioner's Cup), a Digicel Champions League 2020, a AFL Champions League e a Development League 2022, a Super Four 2026, o Preseason Tournament 2021 e o torneio Orlando Johnson. A ESPN não cobre a liga e o ogol não a tem (sem escudos pelo ogol).

## Próximas competições

- Pelo plano único (`docs/coleta/plano-de-coleta.md`, 25/11/2026): fase 1, a 1ª divisão de todas as federações da CONCACAF pelo ranking FIFA (foto de 25/11, lista no `COMECE-AQUI.md`, seção 3.1). As 35 do ranking estão feitas (as 8 últimas em paralelo, 22/12); depois os 6 territórios fora do ranking, se houver fonte... Antes de cada uma, o escopo ao Guilherme.
- Depois, a fase 2 (copas nacionais), a fase 3 (2ªs divisões) e a fase 4 (o resto), pelo mesmo ranking.
- A MLS 2026 entra na `usa-1` depois da final (18/12/2026).
