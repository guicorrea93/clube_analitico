# Coleta CONCACAF — documentação

Gerado por `python coleta/comum-concacaf/documentar.py`. Uma ficha por competição, com tudo o que o pacote tem, como as edições foram definidas, fontes e regras, a conferência, a cobertura de cada campo década a década, o formato ao longo do tempo, campeões e vices, ajustes de pontos, todas as correções e decisões com o motivo, o que não deu para coletar e as pendências.

Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum-concacaf/COMECE-AQUI.md`. Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-concacaf.md`. Achados da revisão: `docs/revisao/achados.csv` (`quem_corrige` = `coleta-concacaf`).

| Competição | Edições | Sem jogos | Jogos | Gols c/ autor | Cartões | Clubes | Edições ok / div. | No banco | Commit | Achados abertos | Ficha |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Campeonato Mexicano | 158 (1902/03–2026 Clausura) | 2 | 26598 | 72142 | 42825 | 92 | 116 / 33 | não | 85c4da52 | 10 | [mex-1](mex-1.md) |
| Campeonato Norte-Americano | 63 (1921/22–2025) | 35 | 8708 | 22417 | 30214 | 135 | 25 / 1 | não | 85c4da52 | 15 | [usa-1](usa-1.md) |
| Campeonato Costarriquenho | 123 (1921–2026 Clausura) | 74 | 7063 | 2995 | 0 | 56 | 40 / 4 | não | 85c4da52 | 14 | [crc-1](crc-1.md) |
| Campeonato Hondurenho | 89 (1965/66–2026 Clausura) | 35 | 5389 | 2584 | 0 | 55 | 47 / 5 | não | 85c4da52 | 6 | [hon-1](hon-1.md) |
| Campeonato Guatemalteco | 101 (1942/43–2026 Clausura) | 48 | 6836 | 3004 | 0 | 72 | 48 / 3 | não | 85c4da52 | 9 | [gua-1](gua-1.md) |
| Campeonato Salvadorenho | 111 (1926–2026 Clausura) | 52 | 6026 | 2791 | 0 | 72 | 51 / 1 | não | 85c4da52 | 10 | [slv-1](slv-1.md) |
| Campeonato Panamenho | 66 (1988–2026 Clausura) | 15 | 4519 | 1667 | 0 | 34 | 44 / 3 | não | 85c4da52 | 8 | [pan-1](pan-1.md) |
| Campeonato Canadense | 15 (1983–2026) | 0 | 922 | 3 | 0 | 28 | 7 / 0 | não | 164164dc | 7 | [can-1](can-1.md) |
| Campeonato Jamaicano | 52 (1973/74–2025/26) | 18 | 5450 | 2461 | 0 | 55 | 16 / 10 | não | ce2affd5 | 10 | [jam-1](jam-1.md) |
| Campeonato de Curaçao | 96 (1921–2025/26) | 60 | 2906 | 974 | 0 | 50 | 21 / 6 | não | ba98149c | 5 | [cuw-1](cuw-1.md) |
| Campeonato Haitiano | 70 (1932/33–2025/26 Clôture) | 29 | 4241 | 995 | 0 | 53 | 31 / 3 | não | aa0d5c7c | 5 | [hai-1](hai-1.md) |
| Campeonato de Trinidad e Tobago | 113 (1908–2025/26) | 90 | 2577 | 267 | 0 | 53 | 18 / 3 | não | 7c84c702 | 11 | [tri-1](tri-1.md) |
| Campeonato Surinamês | 89 (1923/24–2025/26) | 8 | 4874 | 1477 | 0 | 103 | 27 / 4 | não | bad78986 | 6 | [sur-1](sur-1.md) |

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

## Próximas competições

- Pelo plano único (`docs/coleta/plano-de-coleta.md`, 25/11/2026): fase 1, a 1ª divisão de todas as federações da CONCACAF pelo ranking FIFA (foto de 25/11, lista no `COMECE-AQUI.md`, seção 3.1). A próxima é a Nicarágua (`nca-1`); depois República Dominicana, Guiana... Antes de cada uma, o escopo ao Guilherme.
- Depois, a fase 2 (copas nacionais), a fase 3 (2ªs divisões) e a fase 4 (o resto), pelo mesmo ranking.
- A MLS 2026 entra na `usa-1` depois da final (18/12/2026).
