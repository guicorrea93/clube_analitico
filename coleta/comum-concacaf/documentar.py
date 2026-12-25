"""Gera a documentação completa da coleta CONCACAF em coleta/comum-concacaf/documentacao/.

Uma ficha por competição (<slug>.md) e o índice (README.md). Tudo sai do que existe de fato:
- do pacote (data/coleta/<slug>/pacote/): o que cada campo cobre, década a década; formato do campeonato ao longo do
  tempo; campeões, vices, rebaixados e ajustes de pontos; artilheiros; conferência com as tabelas publicadas;
- do código (coleta/<slug>/): como as edições foram definidas (docstring de edicoes.py), identidade dos clubes (docstring
  de clubes_<pais>.py) e todas as correções e decisões com o motivo (explicacoes.py: EXTRAS, CONSERTA_TEXTO, CORRIGE,
  TABELAS_FORA, EXPLICACOES);
- do relatório da importação (docs/coleta/<slug>.md): fontes, regras e o que ficou de fora;
- dos achados da revisão (docs/revisao/achados.csv, quem_corrige = coleta-concacaf) ainda abertos;
- de PENDENCIAS, abaixo: o que falta, mantido à mão.

Rode depois de cada importação ou correção: python coleta/comum-concacaf/documentar.py
"""
from __future__ import annotations

import ast
import csv
import importlib.util
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
SAIDA = AQUI / "documentacao"
LIGAS: list[str] = ["mex-1", "usa-1", "crc-1", "hon-1", "gua-1", "slv-1", "pan-1", "can-1", "jam-1", "cuw-1", "hai-1", "tri-1", "sur-1", "nca-1", "dom-1", "guy-1", "skn-1", "pur-1", "cub-1", "lca-1", "atg-1", "vin-1", "grn-1", "ber-1", "brb-1", "msr-1", "blz-1", "aru-1", "dma-1", "cay-1", "tca-1", "vir-1", "bah-1", "vgb-1", "aia-1", "guf-1", "glp-1", "mtq-1", "sxm-1", "smn-1", "bon-1"]   # slugs prontos, na ordem da coleta (mex-1, usa-1, ...)
PAIS: dict[str, str] = {"mex-1": "mex", "usa-1": "usa", "crc-1": "crc", "hon-1": "hon", "gua-1": "gua", "slv-1": "slv", "pan-1": "pan", "can-1": "can", "jam-1": "jam", "cuw-1": "cuw", "hai-1": "hai", "tri-1": "tri", "sur-1": "sur", "nca-1": "nca", "dom-1": "dom", "guy-1": "guy", "skn-1": "skn", "pur-1": "pur", "cub-1": "cub", "lca-1": "lca", "atg-1": "atg", "vin-1": "vin", "grn-1": "grn", "ber-1": "ber", "brb-1": "brb", "msr-1": "msr", "blz-1": "blz", "aru-1": "aru", "dma-1": "dma", "cay-1": "cay", "tca-1": "tca", "vir-1": "vir", "bah-1": "bah", "vgb-1": "vgb", "aia-1": "aia", "guf-1": "guf", "glp-1": "glp", "mtq-1": "mtq", "sxm-1": "sxm", "smn-1": "smn", "bon-1": "bon"}   # slug -> sufixo do clubes_<pais>.py

# o que falta em cada competição (manter à mão; os achados abertos da revisão entram sozinhos; a ordem geral está em
# COMECE-AQUI.md)
PENDENCIAS: dict[str, list[str]] = {
    "mex-1": [
        "Decidido em 24/11 (pesquisa aprovada pelo Guilherme): o Pachuca AC da era amadora (1902-1922) é o Pachuca de hoje, como o clube conta a "
        "própria história; a RSSSF diz que o Pachuca AC se dissolveu em 1920. Se forem clubes diferentes, separar em "
        "clubes_mex.py (regra 'pachuca').",
        "Decidido em 24/11 (pesquisa aprovada pelo Guilherme): Atlético Español (1971-1982) = Necaxa (o clube vendido e renomeado, que voltou "
        "a se chamar Necaxa); a temporada 1930/31, cancelada, entra sem campeão, com a tabela do cancelamento.",
        "Edições sem jogos: 1911/12 e 1916/17 (a RSSSF não tem página; só a tabela final de mexhist.html). Jogos incompletos: "
        "1915/16, 1924/25, 1920/21 e 1921/22 (as duas ligas). Fonte que resolveria: jornais da época (Hemeroteca Nacional "
        "Digital da UNAM, a fonte dos autores das páginas da RSSSF).",
        "1995/96: falta o Guadalajara x Pumas do 1º turno (não está na página); pela tabela, o Guadalajara venceu por 3-0.",
        "Estádio só de 2002 em diante (ESPN) e nos jogos com \"at X\": as linhas de estádio das páginas da RSSSF (\"Estadio "
        "Jalisco, Guadalajara\", acima do jogo) ainda não são lidas.",
        "Divergências de um gol ou de um resultado entre a página e a tabela dela em cerca de 30 edições: ficam como erro da "
        "página (o relatório diz qual clube e qual tabela).",
        "1919/20: a 1ª rodada e todos os jogos do Tigres (excluído) ficam como anulados (RC5-158); a classificação é a da "
        "tabela final (5 jogos por clube), com Tigres e España de Veracruz no fim, sem números (FIM_SEM_NUMEROS).",
    ],
    "usa-1": [
        "ASL I (1921/22-1932/33), 1967 e NASL (1968-1984) só com as tabelas: a RSSSF não tem os jogos (os playoffs só em "
        "texto). Fonte que resolveria: os livros de Colin Jose (\"NASL: A Complete Record\", \"The American Soccer League "
        "1921-1931\") ou jornais da época.",
        "MLS 1997 e 1998 só com as tabelas: a RSSSF não tem os jogos e a ESPN começa em 2002. O ogol do cache tem 173 jogos "
        "de 1997 e 176 de 1998, sem ordem de importar (D-78/D-139). Fonte que resolveria: os arquivos de jogos da MLS "
        "(mlssoccer.com), a Wikipédia de cada temporada ou o ogol, se o Guilherme mandar.",
        "2000: o minijogo de desempate da semifinal (Kansas City 1-0 Los Angeles, no mesmo dia do 3º jogo, 06/10) é jogo de "
        "verdade (DOBROS_OK).",
        "2004: falta um DC United x New York Red Bulls (a ESPN não tem; a RSSSF só tem as tabelas).",
        "Temporada 2026 da MLS: entra depois da final (18/12/2026).",
        "Identidades a conferir pela revisão: Philadelphia Field Club de 1921/22 = Bethlehem Steel; os dois New York Giants da "
        "ASL (New York Soccer Club e New York Giants); os clubes da NASL separados dos da MLS com o mesmo nome.",
    ],
    "crc-1": [
        "1921 a 1995/96 só com as tabelas (a RSSSF não tem os jogos; os poucos jogos de final ficaram de fora); 1991/92 e 1993/94 "
        "sem página (só campeão e vice). Fonte que resolveria: jornais da época (La Nación, Diario de Costa Rica) ou a UNAFUT.",
        "Apertura 2010 a Clausura 2012: fase regular só com a tabela; a ESPN desses anos tem jogos adiados "
        "repetidos e jogos faltando.",
        "Autores dos gols e cartões: a RSSSF quase não traz autores e a ESPN (crc.1) só traz gols, e em poucos anos; não há "
        "cartões. Fonte que resolveria: o site da UNAFUT ou o ogol.",
        "Erros de um resultado na própria página em 1998/99 e 2000/01; derrota para os dois clubes em 2002/03 (San Carlos x "
        "Herediano); um jogo faltando em 2003/04: explicados no relatório.",
        "Teste de carga travado pela D-35 (Orión x Orion): fica \"Orión\" aqui (a liga mais antiga), e o pacote da lca-1 já "
        "usa \"Orion (Santa Lúcia)\"; mas o banco ainda tem o \"Orion\" antigo da lca-1. A trava some com a recarga da lca-1 "
        "(sem ela, a carga da crc-1 dá OK).",
        "1988/89: o bônus do Saprissa (\"[1,0]\", \"bonus for winning 9-match stages\") leva o motivo da página "
        "(MOTIVO_AJUSTE).",
    ],
    "hon-1": [
        "1965/66 a 1995/96 só com as tabelas finais (hondhist.html): a RSSSF não tem os jogos. Fonte que resolveria: jornais "
        "da época (La Prensa, El Heraldo) ou a Liga Nacional.",
        "Apertura 2010 a Clausura 2012 só com as tabelas (a página da RSSSF não tem a fase regular).",
        "Erros de um resultado na própria página em 1997 Apertura, 2002 Apertura, 2002 Clausura, 2005 Apertura e 2007 "
        "Clausura: explicados no relatório.",
        "Liga Amateur de Honduras (1947-1964) fora do hon-1 (decisão de 24/11); se o Guilherme quiser, entra como "
        "competição própria.",
    ],
    "gua-1": [
        "1942/43 a 1995/96 só com as tabelas (a RSSSF quase não tem os jogos). Fonte que resolveria: jornais da época (Prensa "
        "Libre, El Imparcial) ou a Liga Nacional.",
        "Apertura 2010 a Clausura 2012 só com as tabelas (a página da RSSSF não tem a fase regular).",
        "A lista de campeões não traz o vice: o vice é o 2º da classificação (conferir com outra fonte).",
        "1998/99: parte dos jogos do grupo do rebaixamento só com o resultado (sem placar).",
    ],
    "slv-1": [
        "1942, 1943, 1946 e 1948/49 a 1995/96 só com as tabelas (e o campeão e o vice da lista); as finais desses anos que a "
        "RSSSF traz não entram. Fonte que resolveria: jornais da época (La Prensa Gráfica, El Diario de Hoy) ou a FESFUT.",
        "Apertura 2010 a Clausura 2012 só com as tabelas (a página da RSSSF não tem a fase regular). A ESPN tem os "
        "Aperturas de 2010 e 2011 quase inteiros, mas não fecha com as tabelas (placares diferentes, um jogo faltando, "
        "um repetido): não foi usada; os Clausuras ela quase não tem.",
        "2002 Clausura: um gol de diferença entre os jogos e a tabela do Atlético Balboa (explicado no relatório).",
        "Títulos só da Zona Central (1931-36, 1939-41, 1944-45) fora do slv-1 (decisão de 24/11); a tradição às vezes os "
        "conta como nacionais.",
        "2020/21 (pandemia, duas fases de grupos): a classificação junta os dois grupos da segunda fase (10 jogos por clube).",
    ],
    "pan-1": [
        "1988 a 1995/96 e 2001 sem jogos: a RSSSF não tem página de 1989 a 1993, da ANAPROF de 1994/95 e 1995/96 nem dos dois "
        "torneios de 2001 (só o campeão e o vice da lista). Fonte que resolveria: La Prensa / Crítica da época ou a LPF.",
        "1999/00 e Apertura 2010 a Clausura 2012 só com as tabelas; 1996/97 incompleta (faltam as rodadas 5 a 7).",
        "A ESPN não cobre o Panamá: sem hora, estádio nem cartões.",
        "Antes de 1988 fora (ligas da capital e de Colón; campeões nacionais de 1952 a 1987 desconhecidos).",
        "Divergências de um jogo ou um gol da própria página em 1997/98, 2004 Apertura e 2008 Apertura (explicadas no relatório).",
    ],
    "can-1": [
        "CSL 1987-1992 sem os jogos da fase regular (a página de Dave Litterer só tem as tabelas e os playoffs). Fonte que "
        "resolveria: jornais da época (Toronto Star, Vancouver Sun) ou o canadiansoccerhistory.com.",
        "Quase sem autores de gol: as páginas da CPL trazem só a lista de artilheiros da temporada, não os autores por jogo.",
        "CPL 2026 só do ogol: conferir com a página da RSSSF quando ela sair.",
        "Fora do can-1 (decisão de 25/11): a National Soccer League (1922-1997) e as ligas que a seguiram (1998-2025), "
        "regionais (Toronto); podem entrar na fase 4.",
    ],
    "jam-1": [
        "1973/74 a 1996/97: só as finais (6 anos) ou só o campeão e o vice; a RSSSF não tem a fase de liga (e não tem página de "
        "1985/86 a 1995/96). Fonte que resolveria: Gleaner / Jamaica Observer da época ou a JFF.",
        "1998/99 a 2002/03: jogos só com o resultado (sem placar) na página, fora dos jogos (menos o \"drw\" de 2002/03, que "
        "o código comum lê como empate sem placar conhecido); 2011/12 só com a tabela.",
        "Hazard United de May Pen separado do Portmore United (regra do plano); a RSSSF conta os 8 títulos juntos.",
        "A ESPN não cobre a liga; o ogol tem a liga (`/competicao/liga-jamaicana`) e pode completar hora e data num passo futuro.",
    ],
    "cuw-1": [
        "60 edições sem jogos: anos sem página da RSSSF (só o campeão e o vice) e anos em que a página só tem as tabelas. "
        "Fonte que resolveria: Amigoe di Curaçao (Delpher) e a F.F.K.",
        "1980, 1993, 1994, 1997 e 2000 com jogos incompletos (só a fase final, ou boa parte dos jogos sem placar).",
        "A Kopa Antiano (Antilhas Holandesas, 1960-2010) fora do cuw-1: torneio regional, fase 4.",
        "Homônimo com o país: \"Hercules (Curaçao)\" (anos 1920 a 1940; D-35, pelo Hércules da Espanha). 1925/26: o Sparta x "
        "Stormvogels \"drw\" fica anulado (o Sparta desistiu e teve todos os resultados anulados).",
        "A ESPN não cobre a liga de Curaçao.",
    ],
    "hai-1": [
        "Coupe Vincent (1932/33-1971) só com o campeão (e o vice em 1944 e 1955/56): a RSSSF não tem os jogos.",
        "1987/88 a 1997 só com o campeão ou com parte dos jogos (1992/93: só os do grupo do FICA); 1999 a 2001, 2011 e 2012 só "
        "com as tabelas. Fonte que resolveria: Le Nouvelliste da época ou a FHF.",
        "O Championnat de Port-au-Prince (1912-1989) fora do hai-1: liga da capital (regional), fase 4.",
        "2020/21 Ouverture: na final, a 2ª partida (10/01) foi abandonada com 1-1 e o 0-3 dado ao Violette foi revogado; vale "
        "o replay de 24/02 (Arcahaie 0-1 Violette).",
        "A ESPN não cobre a liga do Haiti.",
    ],
    "tri-1": [
        "90 edições sem jogos: quase toda a Port of Spain Football League (1908-1973) e a National League (1974-1995) só com o "
        "campeão (a RSSSF tem a tabela em 1908-1911, 1931 e 1948). Fonte que resolveria: Trinidad Guardian / Express ou a TTFA.",
        "A lista de campeões não traz o vice: o vice é o 2º da classificação (e falta nas edições só com o campeão).",
        "North East Stars e AC Port of Spain separados (regra do plano: mudança de cidade); a RSSSF os soma.",
        "A ESPN não cobre a liga.",
    ],
    "sur-1": [
        "46 edições com parte dos jogos: até os anos 1990 a RSSSF quase sempre só tem os resultados conhecidos (\"Known "
        "results\") e a tabela final, às vezes só com os primeiros; de 1999/00 a 2005/06 faltam rodadas. Fonte que resolveria: "
        "De West / De Ware Tijd da época ou a S.V.B.",
        "8 edições sem jogos (1939/40, 1940/41, 1941/42, 1946, 1955, 1994/95, 2010/11, 2011/12): só o campeão ou a tabela. "
        "O ogol do cache tem 132 jogos de 2010/11 e 90 de 2011/12, sem ordem de importar (D-78/D-139).",
        "Vitórias sem placar (\"bt\", \"lt\") entram como vitória sem placar conhecido; os empates sem placar (\"drw\") entram "
        "como empate sem placar conhecido (código comum, 24/12; os de siglas com pontos, como M.V.V. e P.V.V., pelo leitor "
        "da liga).",
        "Nas edições com parte dos jogos, a Top Final Table dá também as posições das linhas sem números (1964, 1965, 1968, "
        "1971, 1980/81, 1981/82; RC5-157). Rebaixados: 1960 sem o M.V.V. (campeonato anulado, \"no relegation took "
        "place\"); 2023 com S.N.L., Slee Junior e Santos (\"effectively relegated\").",
        "Ficam fora os torneios entre os primeiros depois da liga (Sterrentoernooi, Vierhoekstoernooi): fase 4.",
        "A ESPN não cobre a liga.",
    ],
    "nca-1": [
        "41 edições só com o campeão (1933 a 1984): a RSSSF não tem tabelas nem jogos; os anos \"not played\" da lista não "
        "têm edição. Fonte que resolveria: La Prensa / El Nuevo Diario da época ou a FENIFUT.",
        "De 1985 a 1996/97, só o campeão, o vice e as finais ou semifinais que as páginas trazem; 1997/98 e 2011/12 com a "
        "tabela publicada e parte dos jogos.",
        "Vitórias sem placar (\"bt\") entram como vitória sem placar conhecido; as que a página marca como W.O. "
        "(\"forfeit\", \"dns\") entram como W.O.",
        "1989: a final da página é a de 1990 repetida; vale o campeão da lista (Diriangén) e a linha sai.",
        "Identidades pela lista de fundações da RSSSF (nicafound.html): Indígenas de Matagalpa = Matagalpa FC; San Francisco "
        "FC = Masachapa FC; Deportivo Jalapa e ART Jalapa, Deportivo Masachapa e San Francisco Masachapa separados. Club de "
        "Sébaco (2001/02) e Deportivo Sébaco (2014-2018) separados sem fonte que diga se são o mesmo clube.",
        "A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-nca-1/).",
        "O Apertura 2026 (nica2027.html) entrou em 23/12, depois da final de 19/12 (Real Estelí nos pênaltis), nas pendências da revisão.",
        "Abertos da revisão de 24/12: NCA1-007 (as tabelas da Wikipédia es de 2023 Apertura e 2025 Clausura divergem da "
        "RSSSF; falta uma 3ª fonte, e fica a RSSSF); NCA1-008 (recarga do banco e do painel: o pacote está pronto, o "
        "testar_carga dá OK); NCA1-010 (no painel, mostrar \"–\" onde o pacote não tem gols, 1997/98).",
        "1999/00: quem ganhou por W.O. a disputa do 3º lugar fica em 3º (San Marcos 3º, Real Estelí 4º). 2006/07: Scorpión "
        "em 10º, abaixo da linha (ABAIXO_DA_LINHA). 2026 Clausura: Real Madriz rebaixado pela La Prensa.",
    ],
    "dom-1": [
        "29 edições só com o campeão (o Campeonato Nacional de 1970 a 2000/01 e a Liga Mayor de 2001/02, 2002/03 e 2004/05): "
        "a RSSSF não tem páginas; os anos \"not known\" (1979-80, 1982-83) e o \"no competition\" de 1996 não têm edição. "
        "Fonte que resolveria: Listín Diario / Hoy da época ou a Fedofútbol.",
        "2005 e 2006 (Campeonato Nacional, o mais alto nos anos sem Liga Mayor): parte dos jogos da 1ª fase e o mata-mata.",
        "Identidades pelas notas da RSSSF: Don Bosco (Moca) = Moca FC (os 13 títulos da nota de 2015); Don Bosco (Jarabacoa) "
        "= SDB Jarabacoa = Jarabacoa FC; Romana FC = Delfines del Este; Escuela Jorge Bauger = Bauger FC. Separados sem fonte "
        "de continuidade: San Cristóbal FC e Atlético San Cristóbal, Domingo Savio e Atlético Vega Real, Puerto Plata e "
        "Atlántico FC, Baninter e Jarabacoa FC.",
        "A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-dom-1/).",
        "A 2026/27 (domrep2027.html) entra depois da final.",
    ],
    "guy-1": [
        "4 edições só com o campeão (1977/78, 1990, 1996, 1997); 1996 e 1997: as páginas da Carib Brewery League são das "
        "seleções regionais, e os campeões da lista (Omai Gold Seekers, Topp XX) não estão nelas. Fonte que resolveria: "
        "Stabroek News / Kaieteur News da época ou a GFF.",
        "1991/92, 1994/95 e 1995/96 com parte dos jogos; 2000/01 e 2012 com a tabela publicada e parte dos jogos.",
        "2013/14: empates decididos nos pênaltis (ponto extra ao vencedor), no ajuste de pontos.",
        "Dois Beacons: Beacons (Bartica) e Beacon FC (Georgetown; o \"YSM Beacons\" até 1992), pela D-100 (23/12; o YSM Beacons do NBIC de 1998 fica com o de Bartica, com a dúvida na observação). Pouderoyen = Seawall United (D-99).",
        "A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-guy-1/).",
        "A 2026/27 (guyana2027.html) entra depois da final.",
    ],
    "skn-1": [
        "21 edições só com o campeão (4 delas com o vice: 1963, 1990, 1991 e 1994), de 1951/52 a 1998, menos 1976 (só a "
        "tabela), 1978, 1996 e 1997 (os anos \"unknown\" sem edição), e 11 com parte dos jogos (1978, 1996, 1997, 1999, "
        "2000/01, 2001/02, 2002/03, 2004/05, 2005/06, 2007/08, 2011/12: a classificação é a tabela publicada). A 1978 entrou "
        "em 24/12 (SKN1-017): a tabela de 9 clubes e 33 jogos, vice Newtown United. Fonte que resolveria: SKNFA, The "
        "Democrat / SKN Observer da época.",
        "2 pontos por vitória até 2000/01.",
        "Identidades pelas tabelas: Superstars = Village Superstars; Cayon FC = Cayon Rockets; Strikers / Trinity Strikers = "
        "St. Thomas Trinity Strikers; SPD United = Saddlers United, um clube só (D-210 A, \"SPD United were renamed Saddlers "
        "United\"); em 1978, Del Monte Rovers = Rovers FC, Sun Island Chelsea = Chelsea e o clube novo Soho (Electrofab "
        "Soho, de Sandy Point). Separados sem fonte: Old Road United e United Old Road Jets; o Saddlers FC de 2000/01 e o "
        "Saddlers United.",
        "Aberto: SKN1-013 (banco e painel: bandeira e escudos da SKN). Na próxima carga, o SPD United sai do banco (o teste "
        "de carga avisa \"1 clubes ... apagados\").",
        "A ESPN e o ogol não cobrem a liga (sem escudos pelo ogol).",
        "A 2026/27 (stkitts2027.html) entra depois da final.",
    ],
    "pur-1": [
        "Até 1997/98 só o campeão (os resultados de 1911 a 1949 da RSSSF são de status incerto e não entram; a tabela de "
        "1957/58 só tem jogos e pontos); PRSL 2010 só o campeão; 1999/00, 2000/01 e 2012 só a tabela; 1998/99, 2011 e 2016 "
        "com parte dos jogos. Fonte que resolveria: El Nuevo Día / El Vocero da época ou a FPF.",
        "2 pontos por vitória até 1999/00.",
        "A Liga Mayor de Fútbol (1997 a 2005, dissidente) fica de fora (escopo A); pode virar competição própria.",
        "Identidades pelas tabelas: Atléticos Fraigcomar = Fraigcomar, separado dos Atléticos de Río Piedras; dois Leones "
        "(Ponce e Maunabo); Roosevelt, Guayama e Don Bosco dos títulos antigos = os clubes de mesmo nome de 1998 em diante.",
        "A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-pur-1/).",
    ],
    "cub-1": [
        "Até 1977 quase só o campeão (os jogos de 1917, 1927, 1930, 1932, 1956 e 1966 a 1970/71); de 1978/79 a 1995 o "
        "campeão e o vice da lista (1980 com a página; 1982 só a tabela; 1992 e 1996 só a final). Fonte que resolveria: "
        "Granma / Juventud Rebelde da época ou a AFC (Asociación de Fútbol de Cuba).",
        "1999/00 a 2004/05: as páginas não têm todos os jogos; as tabelas que não fecham ficam fora da conferência.",
        "1999/00 a 2002/03: empates decididos nos pênaltis com ponto extra (ajuste de pontos). 2 pontos por vitória até 1998.",
        "Identidades: Ciudad de La Habana = La Habana (a capital) e a antiga província de La Habana (até 2010) = Provincia "
        "de La Habana, como a RSSSF conta. O Campeonato Cubano Profesional (1948 a 1956) fica de fora. O \"Industriales\" "
        "dos anos 1960 e 1970 (D-111) se chama \"Industriales (Cuba)\" (D-35, pelo Industrial-ES do Brasil); o "
        "\"Industriales (1999)\" fica à parte.",
        "Artilheiros (CUB1-013): 47 linhas em 40 temporadas, onde a lista da RSSSF (cubatops, em "
        "data/coleta/cub-1/rsssf/cubatops.html) e a Wikipédia es se conferem. 1978/79, 1988/89, 1989/90, 1990/91 e 1991/92 "
        "entraram além da nota do revisor (as duas fontes batem): a revisão deve conferir.",
        "A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-cub-1/).",
    ],
    "lca-1": [
        "1998, 2004/05, 2007/08, 2008 e 2009 só com o campeão; até 2017 as páginas têm só parte dos jogos (1997, 2001, 2006/07 e "
        "2010 quase só o mata-mata; 2003/04, 2011, 2012 e 2016 sem a tabela final completa). Fonte que resolveria: a SLFA "
        "(St. Lucia Football Association) ou a imprensa local (The Voice, St. Lucia Star).",
        "2000, 2003/04 e 2005/06: empate com gols vale 2 pontos e 0-0 vale 1 (ajuste de pontos). 2020: abandonado, sem campeão.",
        "Identidades: Northern United = Northern United All Stars; Elite Challengers (2005/06) = Challengers; Platinum FC "
        "(Vieux Fort North, pela RSSSF; o ogol diz \"FC Platinum Babonneau\") separado do FC Platinum de 2005/06 (Babonneau).",
        "Ficam de fora os campeões de 1980 a 1988 (a lista não sabe se eram nacionais) e a Semi-Professional League de 2024 "
        "em diante (seleções dos distritos). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-lca-1/).",
        "Os 8 \"bt\"/\"lt\" de 2000, 2003/04 e 2011 entram com o código de vitória sem placar (\"vit_m\"/\"vit_v\", do painel "
        "desde 24/12; LCA1-007), com a observação \"vitória do X sem placar conhecido\". O ogol do cache tem 1 jogo de 2007/08 "
        "(temporada 2007, 92717.json), sem ordem de importar.",
        "O \"Orion (Santa Lúcia)\" do pacote só chega ao banco com a recarga da lca-1; até lá, o \"Orion\" antigo trava o "
        "teste de carga da crc-1 (D-35). 2016: Ciceron Seagulls e Rovers United entram rebaixados no fim, sem posição. "
        "2000: a ida \"drw\" do Square United x Orion entra como empate sem placar conhecido (EXTRAS).",
    ],
    "atg-1": [
        "1961 a 1996/97 só o campeão (1974/75 só a tabela final); 1997/98, 1998/99, 2000/01 e 2001/02 com parte dos jogos; "
        "2011/12 só a tabela. Fonte que resolveria: a ABFA (Antigua and Barbuda Football Association) ou o Antigua Sun / "
        "Antigua Observer da época.",
        "2004/05 e 2005/06: tabelas que divergem dos jogos nos gols (placares que a página não fecha), explicadas. Em 1999/00 "
        "e 2002/03 os \"drw\" entram como empate sem placar conhecido, e as tabelas fecham. 2019/20: abandonado, sem campeão.",
        "Empire (1983/84) e Tryum (1994/95) entram rebaixados no fim da classificação, sem posição nem números (ATG1-010).",
        "Identidades (como a RSSSF): Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC dos anos 1980 separado "
        "do Liberta Black Hawks (1991); Goldsmitty = Smitty = Celtics, um clube só, \"Smitty\" (D-137, 23/12); Villa Lions = Aston Villa, \"Aston Villa (Antígua)\" (D-138). Os \"drw\" entram como empate sem placar (\"emp\", ATG1-006).",
        "Fora 1968 (\"not awarded\", sem dados) e 2026/27 (em andamento). A ESPN não cobre a liga; o ogol só para os escudos "
        "(data/cache/ogol-atg-1/).",
    ],
    "vin-1": [
        "1961, 2012 e 2014/15 só com o campeão; 1998/99, 2003/04, 2004/05, 2005/06, 2009/10, 2010/11, 2013/14, 2016 e 2018/19 "
        "com parte dos jogos. Fonte que resolveria: a SVGFF (St. Vincent and the Grenadines Football Federation) ou o Searchlight "
        "/ The Vincentian da época.",
        "2003/04: a \"System 3 National League\" (só os jogos do System 3); 2005/06: o 1º turno pela grade de resultados "
        "(EXTRAS). 2007/08 e 2020/21: abandonados, sem campeão.",
        "Identidades: sem os nomes de patrocinador; BESCO Pastures = Pastures United (o ogol também); North Leeward Predators = "
        "Predators of Fitz Hughes = North Leeward; a seleção sub-20 do país (\"SVG Under-20\") jogou o campeonato.",
        "Os campeonatos regionais da lista ficam de fora. A ESPN não cobre a liga; o ogol só para os escudos "
        "(data/cache/ogol-vin-1/).",
        "Os 9 \"bt\"/\"lt\" de 2018/19 entram com o código de vitória sem placar (\"vit_m\"/\"vit_v\"; VIN1-009). O jogo de "
        "19/01/2014 já tem placar (0-3).",
    ],
    "grn-1": [
        "1962 a 1997 só o campeão (1986 só a tabela final; 1995 com o único jogo conhecido, QPR 1-0 Eagles, sem data); 1998 a "
        "2006 e 2009 com parte dos jogos (2001 só a tabela). Fonte que resolveria: a GFA (Grenada Football Association) ou a "
        "The Grenadian Voice / Grenada Informer da época.",
        "2004, 2009, 2010, 2016 e 2019/20 sem campeão (abandonados ou sem final; 2016 sem título, com a dúvida na observação, "
        "D-214 A). 2005: a tabela diverge dos jogos nos gols do Hurricanes e do Springs (o \"lt\" sem placar; o \"drw\" entra "
        "como empate sem placar conhecido), explicada. 2018/19: o \"loss to both\" conta derrota para os dois, e a tabela "
        "fecha. 2019/20: a classificação é a tabela da parada. 2021/22: vale a tabela de depois da punição ao Chantimelle.",
        "Identidades: sem os nomes de patrocinador; SAFL = St. Andrew's Football League (o campeão de 1999 da lista); GBSS = "
        "Grenada Boys Secondary School. Homônimos com o país (D-35): \"Honved (Granada)\" (pelo Honvéd da hun-1) e \"Hard "
        "Rock (Granada)\" (pelo Hardrock FC da zim-1).",
        "Aberto: GRN1-023 (banco e painel: a bandeira de Granada e os escudos; na carga, o Honved (Granada) e o Hard Rock "
        "(Granada) não podem herdar escudo de outro país).",
        "Fora a GFA Club Championship de 2020 e 2026 (em andamento). A ESPN não cobre a liga; o ogol só para os escudos "
        "(data/cache/ogol-grn-1/).",
    ],
    "ber-1": [
        "1977/78 a 1994/95 só o campeão e o vice; 1963/64 a 1976/77 e 1997/98 a 1999/00 com parte dos jogos (ou só a tabela). "
        "A 2010/11 está completa desde 24/12 (os 9 jogos do Saint David's em casa; 90 jogos). Fonte que resolveria: a Royal "
        "Gazette e o Bermuda Sun da época (a RSSSF já usa o Royal Gazette pela Bermuda National Library).",
        "1995/96, 1996/97, 2000/01, 2001/02 e 2007/08: tabelas que divergem dos jogos (placares da página que não fecham; em "
        "2000/01, os gols dos jogos sem placar; os \"drw\" entram como empate sem placar conhecido), explicadas. 2007/08: na "
        "classificação, V-E-D dos jogos (CLASSIF_CORRIGE). 2020/21: abandonado, sem campeão; a classificação é a tabela da "
        "parada.",
        "Identidades pela lista: PHC Zebras = Pembroke Hamilton Club; Somerset Trojans = Somerset Cricket Club = West End "
        "Rovers de 1963/64 (D-211 A); North Village Community Club = Red Devils = Rams; Boulevard Blazers = Boulevard "
        "Community Club; Devonshire Cougars = Devonshire Recreation Club / Devonshire RC (D-212 A); St. George's Colts = o "
        "\"St George's Cricket Club\" vice de 1969/70; Devonshire Colts e Cougars separados.",
        "Artilheiros em 8 edições (11 linhas), onde a RSSSF e a Wikipédia en se conferem (D-75). Aberto: BER1-023 (banco e "
        "painel: país BER, bandeira e escudos). Na próxima carga, o West End Rovers e o Devonshire Recreation Club saem do "
        "banco.",
        "As ligas separadas de antes de 1963 (B.F.A., B.F.C., B.F.L.) ficam para depois, como competições próprias (as páginas "
        "já estão em data/coleta/ber-1/rsssf/). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-ber-1/).",
    ],
    "brb-1": [
        "Até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela da página); 1998, 1999, "
        "2000, 2002 e 2004 com parte dos jogos. A 2001 está completa desde 24/12 (72 jogos e a tabela, BRB1-001). Fonte que "
        "resolveria: a BFA (Barbados Football Association) ou o Barbados Advocate / Nation da época (a RSSSF usa o Advocate).",
        "1999: vice Youth Milan e 3º Paradise, pelo topo da tabela mais recente (D-213 A). 2019: a tabela do começo da página "
        "é anterior ao último jogo (07/05); a \"Final Tables\" fecha com os jogos (BRB1-019). 2020: abandonado, sem campeão; "
        "a classificação é a tabela da parada.",
        "BRB1-013: o 2010-0008 tem os autores separados pela própria página (Karl Cole pelo Paradise, Carlos Ward pelo "
        "Silver Sands) e a nota do abandono do 2003-0009 vai para a observação; aberto o 2011-0086 (o \";\" da página fora "
        "do lugar). Aberto: BRB1-022 (2003: a página não diz quem caiu da 1ª e não há 2ª fonte).",
        "Identidades: Weymouth Wales = New South Wales = Pan-Am Wales (como a RSSSF conta); BDF = Barbados Defence Force; a "
        "seleção sub-21 jogou em 2001 e 2002 (\"Barbados U-21\").",
        "Fora a liga da Challenge Cup de antes de 1937. A ESPN não cobre a liga; o ogol só para os escudos "
        "(data/cache/ogol-brb-1/).",
    ],
    "msr-1": [
        "Só 8 títulos conhecidos (1974 a 2016) e 1996/97 abandonado; 2000 e 2001 com a tabela final, 2002/03 com um jogo e o "
        "topo da tabela, o resto só com o campeão. Fonte que resolveria: a MFA (Montserrat Football Association) ou o "
        "Montserrat Reporter da época.",
        "Identidades como a RSSSF: o Police de 1974 separado do Royal Montserrat Police Force; Ideal SC = Ideal Boys = Ideal "
        "Printers.",
        "A ESPN não cobre a liga; o ogol não tem a liga (sem escudos pelo ogol).",
    ],
    "blz-1": [
        "1991/92 a 1994/95 só o campeão (e o vice); 1991 e 1995/96 a 1997/98 com parte dos jogos; 2012 Clausura só com as "
        "tabelas das zonas e os playoffs. Fonte que resolveria: a FFB (Football Federation of Belize) ou o Amandala / The "
        "Reporter da época (a RSSSF usa o Amandala e o Belize Times).",
        "Tabelas da página que não fecham com os jogos, explicadas no relatório: 2000/01 e 2005/06 (uma linha com o número "
        "de jogos errado) e 2003 (um gol para três clubes). A 1998/99 fecha desde 24/12: o \"drw\" Southern U. x Juventud "
        "entra como empate sem placar conhecido. 2005: o Kremandala x Calcutta Bulls vai como W.O. sem gols (CORRIGE), "
        "como a tabela conta, com o 2-2 de campo na observação.",
        "Identidades das notas da RSSSF: Verdes = Real Verdes = Hankook Verdes; Belmopan Bandits = Internacional FC = Belmopan "
        "FC; Griga United = Dangriga Jaguars = Grigamandala; San Pedro Sea Hawks = Ambergris Turquoise = San Pedro FC (de "
        "2001/02); La Victoria Dolphins (1998/99) = San Pedro Dolphins. Decididas em 24/12: Nizhee Corozal = o La Victoria de "
        "1991 a 2002/03 (também Corozal FC / Corozál Victory; 4 títulos; D-222 A); Benque Viejo DC United = o Benque Viejo "
        "United de 2005/06 e 2006 (o de 2022 Apertura em diante fica à parte; D-223 A); Freedom Fighters = Toledo "
        "Ambassadors, o vice de 2010 Apertura (a RSSSF diz \"possibly\"; D-224 A). Separados por falta de fonte: Placencia "
        "Pirates e Placencia Assassins.",
        "Fora: a liga de Belize City (1919/20 a 1978/79) e a Inter-District (1952 a 1979/80), que podem virar competições "
        "próprias (só os campeões na lista); o torneio \"A\" da federação (2002/03 e 2003/04); a Super League of Belize (2006 "
        "a 2011), liga não filiada à federação (D-221 B); o Clausura 2026/27, em andamento. A ESPN não cobre a liga; o ogol "
        "só para os escudos (data/cache/ogol-blz-1/, só o Opening).",
        "Abertos, à espera do Amandala: BLZ1-007 (o mando de 4 jogos de 2016 Apertura e 2017 Clausura: fica o da RSSSF, e a "
        "observação diz que a Wikipédia en dá o inverso) e BLZ1-009 (1991 e 1991/92: a Wikipédia en conta um título só).",
    ],
    "aru-1": [
        "Sem página da RSSSF, 22 anos ficam só com o campeão (e o vice, quando a lista dá): 1938 a 1948 (menos 1942 e 1947), 1952/53, 1957, 1971/72, 1979, 1980, 1982, 1986 a 1988, 1992 e 1995 a 1997. Em 1930/31 e 1989 a página não tem resultados, e em 1944 o campeão é desconhecido (Aruba Juniors ou Hollandia). Fonte que resolveria: os jornais que a RSSSF usa (Amigoe di Curaçao, no Delpher; El Despertador e Arubaanse Courant, na Biblioteca Nacional de Aruba).",
        "21 edições têm só a tabela final: 1942, 1949, 1951, 1953/54, 1955/56, 1956, 1958, 1959 a 1970/71, 1973, 1974 e 1976. Outras 18 têm só parte dos jogos: 1933/34, 1975, 1977, 1978, 1981, 1983, 1984, 1990, 1991, 1993, 1994, 1998 a 2002, 2004/05 (só o 1º turno) e 2011/12. Nelas a classificação é a tabela da fase final, completada pela da fase regular (COMPLETA_COM no importar.py).",
        "Identidades decididas sem fonte que as ligue: Lasalle = La Salle (1964/65); o Arsenal de 1947-1953/54 (entrou no R.C.A.) separado do SV Arsenal de 1990-91; Jong San Nicolas e FC San Nicolas separados do San Nicolas Juniors; o Independiente Porto Caravel (fusão de 2018/19) separado do Independiente Caravel; \"Estrellas\" (2008/09) = Estrella. Homônimos renomeados pela D-35 (ARU1-003): \"Riverplate (Aruba)\", \"Sportboys (Aruba)\" e \"Pan Am (Aruba)\".",
        "Rebaixados pela linha de corte (CORTE_REBAIXA) e pelas páginas (REBAIXADOS_OUTRAS_FONTES, NAO_REBAIXADOS). O corte marcou também 1949 La Fama e 2006/07 Juventud Tanki Leendert, que o revisor não listou: vale ele confirmar. 2005/06: Sportboys e Estudiantes, 9º e 10º, rebaixados pela página da temporada seguinte (aruba07, \"Second Level 2006/07, Division Uno\", tem os dois; RC5-184); a de 2005/06 não fala em rebaixamento. A edição 2000 acaba em 2001 (final em março de 2001).",
        "Ficam fora a LIPROF de 1990 (liga dissidente; jogos parciais em aruba90.html#liprof), o Torneo AVB 2021, o futebol da refinaria de Lago e a repescagem com a 2ª divisão. O ogol tem só a Division di Honor 2026/27 (/edicao/aruban-division-di-honor-2026-27/227247), em andamento: sem escudos pelo ogol (a página dessa edição traz o menu de temporadas da liga alemã).",
    ],
    "dma-1": [
        "11 títulos só com o campeão, sem página da RSSSF (1961, 1981, 1983, 1985, 1989 e 1991 a 1996). Mais 6 páginas só com o campeão (1958, 1959, 1976, 1998, 2003/04 e 2007/08) e 4 só com a tabela (1987, 1997, 2001 e 2001/02). Fonte que resolveria: a DFA (Dominica Football Association) ou os jornais da época (The Chronicle, Dominica Star, The Sun).",
        "27 edições com parte dos jogos: os 'Known results' de 1963 a 1979, os jogos soltos de 1962, 1968, 1975, 1986, 1999, 2000, 2002/03 e 2004/05, e 2005/06, 2006/07, 2009, 2009/10, 2011/12 e 2013/14. Os empates sem placar ('drw') entram como empate sem placar conhecido (DMA1-002), e a 2016/17 fecha com a tabela; a 2018/19 ainda diverge, nos gols dos 'bt'/'lt' sem placar. Só 1 gol com autor; hora, estádio e cartões não existem na fonte.",
        "Identidades decididas em 24/12: Bottlers Saint Joseph (1987-88) e Starrin and Sons St. Joseph (2009/10) = Kubuli All Stars, com a observação (D-215 A). A confirmar: Guinness Stars x Blue Stars (a Mackeson de 1986 tem um 'Guinness Blue Stars'); Superwoods United (Dublanc, vice de 1999) x Dublanc FC; JD Rocks x Black Rocks; o 'Portsmouth' de 1978 x Portsmouth Bombers. Ficaram fora a 2022 ('not held', só a Patrick John's Cup), 1980 (fora da lista), a 2010/11 (até haver 2ª fonte do título do Bombers; D-216 A), as copas e as divisões de baixo.",
        "2012/13: o mando vem do ogol (22 jogos trocados, com a observação). Aberto (parte do DMA1-011): Aicons x Wacky Rollers de 23/09/2012, que o ogol põe em 02/09: não casa com segurança e fica a ordem da página. Nas outras edições com jogos, o mando é nominal (a ordem da página).",
        "ogol: a liga está em /competicao/liga-dominica/2630 (a edição de 2026 é /edicao/liga-dominica-2026/212927), com rótulos de ano deslocados ('1964-65', '1980-81') e edições soltas ('premier-league-2014-2015', 'premier-league-2020', 'dominica-premier-league-2012'): só para os escudos, baixado pelo baixar_ogol.py (46 temporadas, 1964/65 a 2025, em data/cache/ogol-dma-1/).",
    ],
    "cay-1": [
        "Ilhas Cayman (cay-1): 34 das 55 edições têm só parte dos jogos. A fonte da RSSSF até 2007/08 é o jornal (Caymanian Weekly, Cayman Compass), com jogos sem placar e tabelas do meio do campeonato (a observação \"classificação: ...\" diz de onde vêm a posição e os números, em 19 edições); 2000/01 (um jogo) e 2024/25 têm só a tabela final, e 2002/03 só 14 jogos. A 2011/12 tem os 84 jogos do ogol desde 24/12 (CAY1-007, D-78/D-139); a classificação é a tabela da RSSSF, e os gols de Elite, Bodden Town e Future diferem dos jogos.",
        "Fonte que resolveria: o arquivo do Cayman Compass (Cayman Compass Archives, que a RSSSF já usa) e a CIFA. Para 2022 e 2022/23, o site da CIFA ou o ogol (1970/71 a 2025/26, em data/cache/ogol-cay-1/). A 2024/25 do ogol (77 jogos, 193332.json) não serve: a página mistura jogos de 2023/24 (CAY1-012), e fica fora.",
        "Identidades presumidas ou separadas por falta de fonte: Bodden Town Nissan = Nissan United; PC East End = East End United; o Commodity Strikers (1978/79) separado do Strikers FC; o Cable & Wireless (1971/72) separado do Cable & Wireless Exiles (1978/79); o Barclays, o Barclays Eagles e o West Bay Eagles à parte.",
        "Ficaram fora: as copas, a 2ª divisão, as ligas de Cayman Brac e das comunidades, a CIFA Master League 2006 e a 2026/27 (entra depois do fim da temporada). Não há hora, estádio nem cartões; os gols com autor são só de 2007/08 a 2009/10. Artilheiros em 12 temporadas, de 2000/01 a 2025/26 (13 linhas), onde a RSSSF e a Wikipédia en se conferem (CAY1-008, D-75); o de 2002/03 vai com o clube da página (FC International).",
        "Rebaixados: Roma United 2008/09 e Cayman Athletic SC 2016/17 sem a marca (NAO_REBAIXADOS); East End 1991/92, Sunset 2000/01 e Future 2023/24 ficam rebaixados, com a nota de que jogaram a edição seguinte. 1989/90: Boca Juniors 7º e Nissan United 8º pelo desempate.",
    ],
    "tca-1": [
        "2000 com 9 dos 12 jogos (os outros 3 só com um placar provável) e uma tabela que a própria página diz que não fecha; 2005/06 só até a 9ª rodada; 2007/08 só a tabela final; em 2001, 5 jogos só com o vencedor e um empate sem placar. Fonte que resolveria: a TCIFA (Turks and Caicos Islands Football Association) ou os jornais da época (Turks and Caicos Weekly News, Turks and Caicos Sun).",
        "Identidades: a lista da RSSSF soma AFC Academy, Academy e Academy Jaguars no Academy Eagles de hoje; o Academy Eagles júnior de 2018 a 2019/20 fica à parte (\"Academy Eagles (2018)\"), e o nome do ogol \"Academy Eagles\" fica só no Academy Eagles (D-226 B, 24/12: como está). Tropic All Stars, Caribbean All Stars e Provo Haitian Stars ficaram separados, e também Masters e RMC Master Hammer.",
        "Tabela da página que não fecha com os jogos, explicada no relatório: 2002/03 (o 9-0 do Master Hammer tirado da tabela de um lado só). A 2001 fecha desde 24/12: o \"drw\" Allegro x Atlas entra como empate sem placar conhecido. 2012: os dois HAB x SWA Sharks de 07/04 ficam, com a observação da página (DOBROS_OK).",
        "A ESPN não cobre a liga; o ogol tem 1998/99 a 2025/26 (pelo menu da edição 2026/27), baixado só para os escudos (data/cache/ogol-tca-1/): sem 2ª fonte dos jogos.",
    ],
    "vir-1": [
        "Só a fase nacional: 4 jogos por edição na maioria (semifinais, 3º lugar e final). A 1997/98 tem só o campeão e o vice da lista (temporada incerta: a lista põe \"1997/98?\", e a Wikipédia en dá o título em 1998/99), e na 2001/02 a disputa do 3º lugar está sem clubes e sem placar. Fonte que resolveria: a USVISA (U.S. Virgin Islands Soccer Association) ou o Virgin Islands Daily News / St. Croix Avis da época.",
        "Dúvidas da própria página, explicadas no relatório: em 2004/05 o Rovers 4-1 Positive Vibes vem com \"[1-4?]\" (fica o 4-1, e os autores seguem a ordem da página); em 2006/07 o 3º lugar é \"bt\", sem placar; na 2019/20, abandonada, entram 26 jogos disputados e 15 \"n/p\".",
        "Identidades: United We Stand = UWS Upsetters (como a lista conta); Helenites = Hellenites; Unique = Unique and Tropical; Laraza = LRVI. Ficam separados por falta de fonte: Positive Vibes, Haitian Victory e Positive Vibes Victory (2016/17), e também Haitian Stars.",
        "Fora: as ligas de Saint Croix (1968/69 a 2025) e de Saint Thomas/Saint John (1971 a 2025), que podem virar competições regionais próprias (as páginas já estão em data/coleta/vir-1/rsssf/), e as copas. A ESPN não cobre a liga e o ogol não tem a liga (sem escudos pelo ogol).",
    ],
    "bah-1": [
        "Quatro edições da era da final nacional têm só o campeão, sem página da RSSSF: 1993/94, 1994/95, 1996/97 e 1997/98; nas de 1992/93 e 1998/99 a página não traz a final, e a de 1995/96 vem sem data. Também falta parte dos jogos de 2009/10 (48 de 72, com o \"drw\" United x Cavalier como empate sem placar conhecido), 2015/16 (6 jogos) e 2016/17 (a 2ª fase quase toda), além dos playoffs de 2014/15. Fonte que resolveria: a BFA (Bahamas Football Association), os jornais The Tribune e The Nassau Guardian, e o ogol para 1991/92 a 2002/03.",
        "A tabela final de 2013/14 não fecha com os jogos: depois de 23/03/2014 faltam uns 4 jogos, há 2 sem resultado ('unk') e o abandonado COB x Lyford Cay FC não tem destino. A classificação é a tabela final da página, ordenada por pontos por jogo.",
        "Identidades das notas da RSSSF: Bears FC = IM Bears = Beck's Bears = Tropigas; United FC = JS Johnson United = Britam United ('apparently'); University of the Bahamas FC = College of the Bahamas = UB Mingoes; Lyford Cay FC = Westside SC-Renegades; Western Warriors SC = Western Warriors Titans. Ficam separados por falta de fonte: Future Titans FC (2020) e Future Stars, IM Cubs e Bears, Caledonia FC e os Caledonia da NPFL.",
        "Ficam de fora: as 5 temporadas sem final nacional (2001/02, 2003/04, 2005, 2005/06 e 2007), que têm a tabela e os jogos da NPFL (escopo B); a Grand Bahama FL; a NPFL antiga; a liga de Abaco; e 2026/27, em andamento. A ESPN não cobre a liga. O ogol tem 1991/92 a 2023 (/competicao/liga-bahamas/589), baixado só para os escudos (data/cache/ogol-bah-1/); o Caledonia Celtic do ogol (2008/09) é o Caledonia FC (BAH1-002: os 12 jogos têm as mesmas datas, adversários e placares; a regra vale só em 2008 e 2009, e os Caledonia da NPFL continuam separados).",
    ],
    "vgb-1": [
        "2009/10, 2011/12 (só da 8ª rodada em diante, tabela final sem gols) e 2013/14 (tabelas 'based on known results') têm parte dos jogos. Os dois torneios de 9 por lado (2014/15 e 2015/16) têm só parte dos grupos e o mata-mata. A fonte que resolveria é a BVIFA (bvifa.com) ou os jornais BVI Beacon / Island Sun da época.",
        "Autores dos gols só onde a página dá (618 gols com autor de 4.555): faltam quase todos de 2024/25 e 2025/26. Também faltam hora, estádio e cartões.",
        "Identidades: Wolues FC em Road Town, Tortola (o \"[from Tortola]\" das páginas e a Wikipédia en contra a lista, VGB1-001); a ligação com o antigo VP Wolves de Tortola continua sem fonte. A confirmar: Panthers FC = HBA Panthers = Police Panthers (a lista junta, as páginas não dizem). 2015/16: o \"drw\" Ballstarz x Sugar Boys entra como empate sem placar conhecido.",
        "Ficam fora do escopo A: a liga de Tortola (1968-2005, 27 títulos conhecidos e 2 abandonados) e a de Virgin Gorda (1996-2008). O ogol tem 2009/10 a 2025/26 (pelo menu da /edicao/bvifa-national-league-2026-27/228095), baixado só para os escudos (data/cache/ogol-vgb-1/), não para os jogos; o Rhe Vibe CT105 do ogol (2022/23) é o Positive FC (VGB1-002: os 19 jogos têm os mesmos adversários e placares).",
    ],
    "aia-1": [
        "1997/98, 2002/03, 2011/12 e 2013/14 só com o campeão; 1998/99, 2000/01 e 2001/02 só com a tabela (1998/99 só a ordem final); 2010/11 só o topo da tabela; 2004, 2005/06, 2006/07 a 2009/10 e 2016/17 com parte dos jogos; 2019 abandonada sem nenhum placar. Fonte que resolveria: a AFA (Anguilla Football Association), o anguillasports.com ou The Anguillian da época.",
        "Identidade a confirmar: o ALHCS Spartans Int'l (2017/18 em diante) ficou como continuação do ALHCS Spartans (o time da escola Albena Lake-Hodge), separado do Spartans International campeão de 1997/98 e 2004. Se houve fusão, ligar os dois em clubes_aia.py (regras 'spartan').",
        "Consertos e escolhas explicados no relatório: a linha do Attackers em 2026 (13-4-3 em 18 jogos, corrigida para 13-2-3); os 7 pontos do Caribbean All Stars em 2000/01 (a página duvida, \"[8 points?]\"); a tabela da parada de 2021 como final; 2016/17 sem vice (a tabela é de 4 rodadas).",
        "Fora: as copas (Knock-Out, President's Cup, Soccerama, Commissioner's Cup), a Digicel Champions League 2020, a AFL Champions League e a Development League 2022, a Super Four 2026, o Preseason Tournament 2021 e o torneio Orlando Johnson. A ESPN não cobre a liga e o ogol não a tem (sem escudos pelo ogol).",
    ],
    "guf-1": [
        "Sem página da RSSSF, 26 títulos ficam só com o campeão: 1962/63, 1963/64, 1965/66 a 1980/81, 1982/83, 1983/84, 1986/87, 1987/88, 1989/90, 1991/92, 1993/94 e 1995/96. Mais 2 têm página só com o campeão (1964/65 e 2001/02) e 2 só com os dois primeiros da tabela (1984/85 e 1994/95). Fonte que resolveria: a Ligue de Football de la Guyane, o France-Guyane da época ou a France Football, que a página de 1999/00 cita.",
        "7 edições têm só a tabela: 1985/86 (só pontos, e a página não sabe se é a final), 1988/89 (os seis primeiros), 1990/91 e 2000/01 (só pontos), 1992/93, 2019/20 e 2020/21 (na parada). A 2020/21 fica só com a tabela: os 60 jogos do ogol do cache (150135.json) ficam fora (D-220). A 2024/25 tem os 112 jogos das rodadas 1 a 16 do ogol (D-220 A, 189053.json), e a classificação é a tabela da RSSSF. Outras 4 têm só parte dos jogos: 1981/82 (as rodadas 21 e 22), 1996/97, 1997/98 e 1998/99. Nos anos antigos a pontuação fica vazia (só 1992/93, com 3-2-1, deixa conferir); 0 gols com autor; artilheiros só o 1º de cada ano, de 2004/05 a 2006/07 (RSSSF + Wikipédia en, D-75).",
        "Identidades: AS Javouhey = ASJ Mana = AOJ Mana = \"AO Javouhey de Mana\" (ogol) = \"Mana\" (D-219 A; o \"AOJ Mana\" deixou de ser clube à parte, e a grafia \"Jahouvey\" fica nos nomes da fonte); US Saint-Élie = AS Saint-Elie. Ficam separados: AS Sinnamary (1985/86) do US Sinnamary, AS Oyapock do FC Oyapock, KC Kourou do SC Kouroucien e do Kourou FC, Mana SMA, FC Charvein, AS Matoury, AC Macouria e FC Montsinery.",
        "Rebaixados: US Macouria em 2001/02, no fim, sem posição (frguy02); o Olympique de Cayenne de 2010/11 e 2011/12 fica rebaixado, com a nota de que jogou a seguinte. 2002/03: o \"drw\" Kouroucien x Cosma Foot entra como empate sem placar conhecido.",
        "Ficam fora os 5 títulos de antes de 1962, as copas, a Promotion d'Honneur/Régional 2 e 3, a repescagem e a 2025/26, que não está na RSSSF. Escudos: o ogol tem a liga (competição 1738, edição /edicao/liga-da-guiana-francesa-2026-27/222067), mas às vezes devolve a página de outra competição no mesmo endereço; conferir o <title> antes de usar. 67 temporadas baixadas (data/cache/ogol-guf-1/), 28 clubes com nome no ogol.",
    ],
    "glp-1": [
        "56 edições ficam só com o campeão (e o vice, quando a lista ou a página dá). 21 delas têm algumas posições que as páginas dão sem tabela: a página do Etoile de 1966/67 a 1980/81, os anos 1940 e 1950 e as notas da lista. 1945/46 e 1958/59 ficam com o campeão desconhecido. 6 edições têm só a tabela final: 1987/88 e 1988/89, só com jogos e pontos; 2019/20 e 2020/21, a tabela da parada; 2024/25 e 2025/26. Fonte que resolveria: a Ligue Guadeloupéenne de Football (liguefoot-guadeloupe.fff.fr) ou os jornais da época (France-Antilles). O ogol do cache tem 156 jogos de 2024/25 e 181 de 2025/26, sem ordem de importar.",
        "Têm só parte dos jogos: 1944/45 (só a final), 1953/54 (só os jogos do Arsenal), 1996/97 (só os 83 jogos com clube de Guadalupe, D-218; faltam as rodadas 1, 7 e 13 da liga conjunta), 2000/01, 2002/03 (greve; a tabela só tem o saldo de gols; os 3 \"drw\" entram como empate sem placar conhecido) e 2021/22 (só as tabelas dos grupos e o playoff). Não há autores dos gols, hora, estádio nem cartões. Não há artilheiros: as listas das páginas de 2002/03, 2003/04 e 2005/06 são uma fonte só (D-75).",
        "Identidades presumidas ou separadas por falta de fonte (clubes_glp.py): US Rosienne = USR; US Gosier = AS Gosier; Siroco (Gosier, 2000/01) = Siroco (Abymes); Arsenal (Grand-Bois, 1999/00) = Arsenal (Petit-Bourg). O AJCS (Terre-de-Haut) fica separado do AJSS (Les Saintes), e o Sporting de 1987/88 do SC Baie-Mahault. Em 1996/97, os 6 clubes da Martinica entram com país MTQ e o nome da página; os 12 clubes de 1996/97 têm o mesmo nome, país e cidade na glp-1 e na mtq-1, e os 83 jogos são iguais aos da mtq-1. O vice é o Red Star, \"2º clube de Guadalupe; 4º na tabela conjunta das Antilhas\" (D-218).",
        "Ficam fora 1938 (não disputado), os campeões alternativos da Coupe D.O.M. (nota [*1]: Etoile em 1990 e 1992, Red Star em 1996), a Ligue des Antilles, as copas, as divisões de baixo e a 2ª divisão da liga conjunta de 1996/97. A ESPN não cobre a liga. O ogol tem a liga: 81 temporadas baixadas para os escudos (data/cache/ogol-glp-1/; o endereço /edicao/division-d-honneur-2026-27/223631 às vezes devolve a lista geral: conferir o título), 26 clubes com nome no ogol; o \"USR Sainte-Rose\" do ogol é o USR e o \"AS Moulienne\" é o AS Le Moule (outro clube que o CS Moulien), pelas regras de clubes_glp.py (GLP1-006); o CS Moulien tem 2 ids no ogol, 265390 e 265391.",
    ],
    "mtq-1": [
        "Sem jogos: 22 edições só com o campeão (1919 a 1922, 1936 a 1938, 1980/81 a 1986/87, 1989/90, 1990/91, 1993/94 a 1995/96, 1997/98 e 1998/99; 1934 anulado; 1983 e 1986/87 com o campeão desconhecido, e a alternativa da Wikipédia fr e do ogol na observação, D-217 A) e 20 só com a tabela final, quase todas só com os jogos e os pontos (1961/62 a 1975/76 menos 1970/71, 1987/88, 1988/89, 1992/93, 2019/20, 2024/25 e 2025/26). O ogol do cache tem 182 jogos de 2024/25 e 177 de 2025/26, sem ordem de importar. Fonte que resolveria: a Ligue de Football de la Martinique, o France-Antilles da época (Archives de Martinique) ou a France Football, que a página de 1999/00 já cita.",
        "Com parte dos jogos (46 edições): as 15 finais Ville x Commune (1923 a 1945, sem os campeonatos regionais), os resultados conhecidos de 1935 a 1960/61, as finais e os playoffs de 1970/71 e 1976/77 a 1979/80, 1991/92 (só a última rodada), 1996/97 (sem as rodadas 1, 7 e 13), 1999/00, 2000/01 e as fases finais de 2020/21 e 2021/22. As tabelas só com pontos são lidas por tabelas_ordem (ler_rsssf.py) e _tabela_pagina (importar.py). Não há gols com autor, hora, estádio nem cartões; os artilheiros vêm das linhas 'Topscorer' de 2005/06, 2007/08, 2008/09 e 2021/22, conferidas com a Wikipédia fr (o de 1991/92 saiu: uma fonte só, D-75). 1946 a 1949/50: os jogos levam o grupo da página (Nord, Sud, Centre). 1947: sem vice (o play-off do título não tem os jogos). Os \"drw\" entram como empate sem placar conhecido, e as datas com intervalo ficam com \"data entre ...\".",
        "Rebaixados (158): de 1951/52 a 1978/79 pela linha de corte da tabela (CORTE_REBAIXA) e mais 6 da página (1952/53, 1953/54 e 1957/58: tabelas cortadas por \" .\" e perdedores da repescagem); 2012/13 sem rebaixar Bélimois e Marinoise. Mando de 7 jogos (2011/12 a 2013/14) pelo ogol; em 8 jogos fica o placar da RSSSF, com o do ogol na observação.",
        "Identidades a confirmar: o Essor (Le Robert) dos anos 1920 e 1930 contra o Essor-Préchotain; JA Trénelle (anos 1980 e 1990) contra CO Trénelle (2019/20 em diante); FR Durivage (1992/93) contra US Ducos; o Rapid Club de 1949 e 1949/50 como o Rapid Club Lorrain; Excelsior de Fort-de-France e de Schoelcher como um clube só. Os 6 clubes de Guadalupe de 1996/97 usam os nomes da glp-1, e a glp-1 usa os nomes daqui para os 6 da Martinica (Aiglon du Lamentin, RC Rivière-Pilote e Rapid Club Lorrain, acertados na integração de 23/12).",
        "Ficam fora: a Ligue des Antilles (2004-2024, martinguadchamp.html), as copas, a 2ª divisão (e a liga local de 1996/97, que foi a 2ª divisão das Antilhas) e as repescagens. A ESPN não cobre a liga. O ogol tem a Liga Martinica de 1996/97 a 2026/27 (/competicao/liga-martinica; a edição 2025/26 é /edicao/liga-martinica-2025-26/206445, sem os clubes no HTML estático, e a 2026/27 redireciona com 301), só para os escudos, a baixar pelo agente principal.",
    ],
    "sxm-1": [
        "2001 sem campeão (\"not known\"; a página tem só os 7 participantes); 2002, 2005, 2005/06, 2006/07 e 2015 só com o campeão (2005/06 também com o vice NAGICO, da final sem placar); 2025/26 só com as tabelas; 1975/76 (3 jogos e tabelas só com os pontos), 2018/19 (parte da fase regular, muitos jogos só com o vencedor) e 2022/23 (rodadas 1 a 9) com parte dos jogos. Fonte que resolveria: a SXMFF (Sint Maarten Football Federation, página no Facebook), The Daily Herald e, para 1975/76, o Amigoe di Curaçao no Delpher.",
        "Título a confirmar: 2005 (C&D, com \"(?)\") e 2005/06 (C&D) podem ser o mesmo título contado duas vezes; 2002 (Victory Boys) também tem \"(?)\". Decidir com o Guilherme ou com uma 3ª fonte; as duas edições ficam como na lista.",
        "Identidades: o Flamingo de 1975/76 é de Saint-Martin (país SMN) e ficou como \"Flamingo (Saint-Martin)\", separado de um Flamingo da smn-1; o Hot Spurs se chama \"Hot Spurs (Sint Maarten)\" (D-35, pelo Hotspurs de Gana); Hot Spurs = \"Veendam/Hot Spurs A\" e Veendam = \"Veendam/Hot Spurs B\" em 2018/19, como a página diz (\"aka\"); A.R.C. e Shell com a cidade Cul de Sac, como na smn-1; o Jah Rebels de 2006/07 (participante) pode ser o campeão de Saint-Martin de 1997/98. 2018/19: o \"drw\" Young Strikers x Soualiga entra como empate sem placar conhecido.",
        "Fora: as copas (Firgos-beker, SXMFF Cup, League Cup, Super Cup), o torneio de empresas de 2014, o torneio misto de 2001 e os torneios da ilha inteira (Division Excellence 2011/12 e 2012/13, SXM Elite 2022/23). A ESPN não cobre a liga; o ogol (/competicao/campeonato-de-sao-martinho-paises-baixos/2998, 10 edições de 2001/02 a 2022/23) só para os escudos; o endereço da edição de 2022 (181761) às vezes cai na lista de competições, e o baixar_ogol.py parte da 2020/21 (163993); nomes do ogol em 14 clubes (o \"Veendam FC\" posto à mão em 24/12). O ogol tem 1 jogo da 2005 (na 2005/06, 82947.json), sem ordem de importar.",
    ],
    "smn-1": [
        "1970/71 a 1998/99, 2001/02, 2003/04 a 2007/08, 2021/22 e 2023/24 só com o campeão; 1970 só com as tabelas dos grupos (campeão desconhecido); 2000/01 e 2024/25 só com a tabela; 1999/00, 2002/03, 2008/09 a 2012/13, 2014/15 e 2023 com parte dos jogos; 2020/21 sem uma semifinal (Phoenicks x Attackers) e com a final sem placar. Fonte que resolveria: a Ligue de Football de Saint-Martin (saintmartinfootball.com, a fonte da página de 2020/21) ou os jornais locais da época.",
        "Identidades a confirmar: o Juniors de 1970 (grupo B, desistiu) ficou como Junior Stars e o Concordia de 1970 como FC Concordia (presumidos; a página não diz); Attackers e Orleans Attackers da lista ficaram como um clube só (Orléans Attackers); o FC Marigot B de 2016/17 fica à parte do FC Marigot. Se não forem, separar em clubes_smn.py. O \"Panam\" de 1970 se chama \"Panam (Saint-Martin)\" (D-35, pelo Pan Am de Aruba).",
        "2018/19: o Junior Stars é o campeão declarado, sem vice (D-225 A; Le Pélican, 03/12/2019), e a liga tem 53 títulos no pacote. 2015/16: o FC Concordia x Orléans Attackers que a página põe em duas rodadas fica duas vezes (DOBROS_OK). Os \"drw\" de 2010/11 e 2011/12 entram como empate sem placar conhecido. Os artilheiros de 2010/11 saíram (uma fonte só, D-75).",
        "Consertos e escolhas explicados no relatório: a tabela de confrontos simétrica do quadrangular de 1999/00 (só a metade de cima, sem mando; o W.O. duplo de Jah Rebels x Orléans Attackers como não disputado); os dois \"annulled?\" de 2011/12 anulados (o FC Concordia terminou invicto); o \"possibly annulled\" de 2020/21 valendo (a tabela conta o jogo); 2009/10 e 2012/13 sem vice (tabelas da 6ª e da 3ª rodada); a linha do United Stars em 2018/19, que não fecha com os jogos.",
        "Fora: a liga de Saint-Barthélemy, a Division d'Excellence (com Sint Maarten e Saint-Barthélemy), a Ligue du Nord 2008/09, as copas e a Rencontre des Champions 2023. A ESPN não cobre a liga; no ogol a liga é /competicao/liga-sao-martinho-franca/2869 (48 edições, as antigas só com o campeão, quase sem escudos), só para os escudos.",
    ],
    "bon-1": [
        "Sem jogos na RSSSF, 24 anos ficam só com o campeão (17 deles com o vice): 1960/61 a 1965/66, 1969/70 a 1971/72, 1978 a 1980/81, 1984 a 1987, 1989 a 1996, 1998/99 e 2012. Para 1996 e 2012 a lista dá o placar da final, mas sem data nem mando. Fonte que resolveria: os jornais que a RSSSF usa (Amigoe di Curaçao, no Delpher) ou a F.F.B.",
        "Quatro edições têm só as tabelas: 1967/68 (só a ordem dos quatro primeiros), 1973, 1974/75 e 1999/00. Outras sete têm só parte dos jogos: 1976, 1977, 1983, 1988 (a final sem placar, 'lt'), 1997, 2001/02 e 2004/05. Nelas a classificação é a tabela da fase final, completada pela da fase regular (COMPLETA_COM no importar.py). As tabelas trazem ajustes de pontos sem nota: -2 para o S.U.N.T. em 1973 e +3 para o Juventus em 2007/08.",
        "Identidade decidida sem fonte que a ligue: o Flamingo (Nikiboko) dos anos 60 a 80 fica separado do Atlétiko Flamingo, que a nedant08 trata como clube novo em 2008. ATC = Atlétiko Tera Corá = SV Atlético (Tera Kòrá). Também ficam de fora os torneios de transição de 2000/01, 2002/03 e 2005/06, a liga dissidente da FDF de 2008 e a 2025/26, suspensa em junho de 2026 sem campeão.",
        "ogol: a liga é /competicao/liga-bonaire/2861 (edições de 1962 a 2013, 2014, 2016, 2017-18, 2018-19, 2021 e 2022; a /edicao/kampionato-2021/165052 é de Bonaire); só para os escudos, com poucos (na de 2021, só o Real Rincon tem escudo). 57 temporadas baixadas para os escudos (data/cache/ogol-bon-1/), 10 clubes com nome no ogol.",
    ],
}

# rótulo de cada dicionário de explicacoes.py
DICIONARIOS = {
    "CONSERTA_TEXTO": "Erros de digitação da página da RSSSF corrigidos antes da leitura",
    "CORRIGE": "Jogos lidos e corrigidos (placar dado, descartados, anulados, não jogados)",
    "EXTRAS": "Jogos acrescentados à mão (a página traz em texto corrido)",
    "TABELAS_FORA": "Tabelas da página que não são da edição",
    "EXPLICACOES": "Divergências entre fontes já explicadas",
}

CAMPOS_COBERTURA = [("data", "data"), ("hora", "hora"), ("rodada", "rodada"), ("estadio", "estádio"), ("cidade", "cidade"),
                    ("publico", "público")]


def ler(slug: str, nome: str) -> list[dict]:
    arq = RAIZ / "data" / "coleta" / slug / "pacote" / f"{nome}.csv"
    if not arq.exists():
        return []
    with arq.open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def modulo(slug: str, nome: str):
    """Carrega coleta/<slug>/<nome>.py com nome único (os módulos das ligas têm o mesmo nome)."""
    caminho = RAIZ / "coleta" / slug / f"{nome}.py"
    if not caminho.exists():
        return None
    sys.path.insert(0, str(AQUI))
    spec = importlib.util.spec_from_file_location(f"{slug.replace('-', '_')}_{nome}", caminho)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def docstring(slug: str, nome: str) -> str:
    caminho = RAIZ / "coleta" / slug / f"{nome}.py"
    return (ast.get_docstring(ast.parse(caminho.read_text(encoding="utf-8"))) or "") if caminho.exists() else ""


def pct(a: int, b: int) -> str:
    return "—" if not b else f"{100 * a / b:.0f}%"


def num(x: str) -> int:
    return int(x) if x not in ("", None) else 0


def texto_chave(k) -> str:
    return " · ".join(str(x) for x in k) if isinstance(k, tuple) else str(k)


def texto_correcao(v) -> str:
    """Valor de CONSERTA_TEXTO ((antes, depois, motivo)) ou de CORRIGE ({esp, gm_of, descartar, motivo})."""
    if isinstance(v, tuple) and len(v) == 3:
        return f"«{v[0].strip()}» → «{v[1].strip()}»: {v[2]}"
    if isinstance(v, dict):
        o_que = []
        if v.get("descartar"):
            o_que.append("descartado")
        if "esp" in v:
            o_que.append({"": "vale o placar de campo", "awd": "decidido fora de campo", "n/p": "não jogado",
                          "anulado": "anulado", "abd": "abandonado"}.get(v["esp"], v["esp"]))
        if "gm_of" in v:
            o_que.append(f"placar oficial {v['gm_of']}-{v['gv_of']}")
        outros = {k: x for k, x in v.items() if k not in ("descartar", "esp", "gm_of", "gv_of", "motivo")}
        o_que += [f"{k} = {x}" for k, x in outros.items()]
        return (f"[{', '.join(o_que)}] " if o_que else "") + str(v.get("motivo", ""))
    return str(v)


def decada(ano: str) -> str:
    return f"{ano[:3]}0s"


def paragrafos(rel: str) -> dict[str, str]:
    """Parágrafos "**Rótulo:** texto" do cabeçalho do relatório (antes da tabela de edições)."""
    cab = rel.split("\n| Temporada")[0]
    saida = {}
    for p in re.split(r"\n\s*\n", cab):
        if m := re.match(r"\*\*(.+?):?\*\*:?\s*(.*)", p.strip(), re.S):
            saida[m.group(1).rstrip(":")] = re.sub(r"\s*\n\s*", " ", m.group(2)).strip()
    return saida


def faixas(ed: list[dict], chave_fn) -> list[list]:
    res, atual = [], None
    for e in ed:
        v = chave_fn(e)
        if atual and atual[0] == v:
            atual[2] = e["temporada"]
        else:
            atual = [v, e["temporada"], e["temporada"]]
            res.append(atual)
    return res


def achados_abertos(slug: str) -> list[dict]:
    arq = RAIZ / "docs" / "revisao" / "achados.csv"
    if not arq.exists():
        return []
    with arq.open(encoding="utf-8") as f:
        return [x for x in csv.DictReader(f) if x["competicao"] == slug and x["quem_corrige"] == "coleta-concacaf"
                and x["situacao"] == "aberto"]


def ficha(slug: str, no_banco: set[str], commits: dict[str, str]) -> tuple[str, dict]:
    comp = json.loads((RAIZ / "data" / "coleta" / slug / "pacote" / "competicao.json").read_text(encoding="utf-8"))
    ed, part, gols, cart = ler(slug, "edicoes"), ler(slug, "partidas"), ler(slug, "gols"), ler(slug, "cartoes")
    clf, fases, art, conf = ler(slug, "classificacao_final"), ler(slug, "fases"), ler(slug, "artilheiros"), ler(slug, "conferencia")
    clubes, pub = ler(slug, "clubes"), ler(slug, "tabelas_publicadas")
    ano_de = {e["temporada"]: e["ano_inicio"] for e in ed}
    temporada_de = {p["id"]: p["temporada"] for p in part}
    com_placar = [p for p in part if p["gols_mandante"] != ""]
    total_gols = sum(num(p["gols_mandante"]) + num(p["gols_visitante"]) for p in com_placar)
    sem_jogos = [c["temporada"] for c in conf if num(c["jogos"]) == 0]
    rel = (RAIZ / "docs" / "coleta" / f"{slug}.md").read_text(encoding="utf-8")
    par = paragrafos(rel)

    out = [f"# {comp['nome']} (`{slug}`) — documentação", "",
           f"Gerado por `python coleta/comum-concacaf/documentar.py` a partir do pacote `data/coleta/{slug}/pacote/`, do "
           f"código `coleta/{slug}/` e do relatório `docs/coleta/{slug}.md` (que tem o detalhe edição a edição).", ""]

    # ---- 1. visão geral
    out += ["## 1. O que temos", "",
            f"- **Edições:** {len(ed)}, de {ed[0]['temporada']} a {ed[-1]['temporada']}; {len(sem_jogos)} sem jogos.",
            f"- **Jogos:** {len(part)} ({len(com_placar)} com placar); **gols:** {total_gols}; **gols com autor:** {len(gols)} "
            f"({pct(len(gols), total_gols)}); **cartões:** {len(cart)}.",
            f"- **Clubes:** {len(clubes)}; **artilheiros:** {len({a['temporada'] for a in art})} edições com artilheiro "
            f"({len(art)} linhas, com empates).",
            f"- **Classificação final:** {len({c['temporada'] for c in clf})} edições; **tabelas publicadas guardadas para "
            f"conferência:** {len(pub)} linhas.",
            f"- **No banco:** {'sim' if slug in no_banco else 'ainda não'}; **último commit do pacote:** "
            f"{commits.get(slug) or 'nenhum (pacote ainda não commitado)'}.",
            f"- **Observação da competição:** {comp.get('observacao') or '—'}", ""]

    # ---- 2. definição das edições, fontes e regras
    out += ["## 2. Edições, fontes e regras", "", "**Como as edições foram definidas** (docstring de `edicoes.py`):", "",
            "```", docstring(slug, "edicoes"), "```", ""]
    for rot in par:
        if rot in ("Fontes", "Regras", "Clubes", "Edições") or rot.startswith(("Até", "Tabela anual", "1912")):
            out += [f"**{rot}:** {par[rot]}", ""]

    # ---- 3. conferência
    ok = [c["temporada"] for c in conf if num(c["tabelas_conferidas"]) > 0 and num(c["tabelas_divergentes"]) == 0]
    div = [c["temporada"] for c in conf if num(c["tabelas_divergentes"]) > 0]
    sem_conf = [c["temporada"] for c in conf if c["temporada"] not in ok and c["temporada"] not in div]
    # jogos a menos e jogos a mais (desempates, repescagens, jogos refeitos) em listas separadas (DOM1-015, PUR1-013, CUB1-020,
    # ATG1-017, GUY1-013, VIN1-014)
    incompletas = [f"{c['temporada']} ({c['jogos']} de {c['jogos_esperados']})" for c in conf
                   if num(c["jogos"]) and c["jogos_esperados"] and num(c["jogos"]) < num(c["jogos_esperados"])]
    a_mais = [f"{c['temporada']} ({c['jogos']} de {c['jogos_esperados']})" for c in conf
              if num(c["jogos"]) and c["jogos_esperados"] and num(c["jogos"]) > num(c["jogos_esperados"])]
    # (as edições "jogos incompletos" têm jogos_esperados = jogos lidos: vão numa lista à parte, VIN1-014)
    parte_jogos = [e["temporada"] for e in ed if str(e.get("formato") or "").startswith("jogos incompletos")]
    out += ["## 3. Conferência", "",
            "Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a "
            "lista de campeões da RSSSF (e a imprensa ou a Wikipédia onde a edição diz; a fonte de cada linha está na "
            "classificação) (VIN1-014, GRN1-022).", "",
            f"- **Edições em que todas as tabelas fecham com os jogos:** {len(ok)}.",
            f"- **Edições com alguma tabela divergente** ({len(div)}; motivo no relatório, na edição): {', '.join(div) or 'nenhuma'}.",
            f"- **Edições sem tabela para conferir** ({len(sem_conf)}): {', '.join(sem_conf) or 'nenhuma'}.",
            f"- **Edições com menos jogos que o esperado:** {', '.join(incompletas) or 'nenhuma'}.",
            f"- **Edições só com parte dos jogos** (a página não traz todos; {len(parte_jogos)}): "
            f"{', '.join(parte_jogos) or 'nenhuma'}.",
            f"- **Edições com mais jogos que o esperado** (desempates, repescagens, jogos refeitos ou fases a mais): "
            f"{', '.join(a_mais) or 'nenhuma'}.", ""]

    # ---- 4. cobertura por década
    por_dec = defaultdict(list)
    for p in part:
        por_dec[decada(ano_de[p["temporada"]])].append(p)
    gols_dec, golsaut_dec, cart_dec = Counter(), Counter(), Counter()
    for p in com_placar:
        gols_dec[decada(ano_de[p["temporada"]])] += num(p["gols_mandante"]) + num(p["gols_visitante"])
    for g in gols:
        golsaut_dec[decada(ano_de[temporada_de[g["partida_id"]]])] += 1
    for c in cart:
        cart_dec[decada(ano_de[temporada_de[c["partida_id"]]])] += 1
    ed_dec = Counter(decada(e["ano_inicio"]) for e in ed)
    out += ["## 4. Cobertura de cada campo, por década", "",
            "Porcentagem dos jogos com o campo preenchido (gols com autor: porcentagem dos gols). Década pelo ano de início "
            "da edição.", "",
            "| Década | Edições | Jogos | " + " | ".join(r for _, r in CAMPOS_COBERTURA) + " | gols c/ autor | cartões/jogo |",
            "|" + "---|" * (len(CAMPOS_COBERTURA) + 5)]
    for d in sorted(ed_dec):
        ps = por_dec.get(d, [])
        cel = [pct(sum(1 for p in ps if p[c]), len(ps)) for c, _ in CAMPOS_COBERTURA]
        out.append(f"| {d} | {ed_dec[d]} | {len(ps)} | " + " | ".join(cel) + f" | {pct(golsaut_dec[d], gols_dec[d])} | "
                   + (f"{cart_dec[d] / len(ps):.1f}" if ps else "—") + " |")
    out += ["", "Árbitro e estatísticas (chutes, faltas, escanteios) não são coletados na CONCACAF: nenhuma fonte em "
            "lote tem.", ""]

    # ---- 5. formato
    out += ["## 5. Formato do campeonato ao longo do tempo", "", "**Número de clubes:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v} clubes" for v, a, b in faixas(ed, lambda e: e["num_clubes"])]
    out += ["", "**Pontos por vitória:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(ed, lambda e: e["pontos_vitoria"])]
    out += ["", "**Nome oficial:**", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(ed, lambda e: re.sub(r"\d{4}(/\d{2,4})?", "<ano>", e["nome_oficial"]))]
    out += ["", "**Formato** (fases na ordem, do edicoes.csv):", ""]
    out += [f"- {a if a == b else a + ' a ' + b}: {v}" for v, a, b in faixas(ed, lambda e: e["formato"])]
    por_t = defaultdict(list)
    for f in fases:
        por_t[f["temporada"]].append(f)
    out += ["", "**Fases e grupos de cada edição com mais de uma fase:**", ""]
    out += [f"- {t}: " + "; ".join(f"{f['fase']} ({f['tipo']}" + (f", {f['num_grupos']} grupos" if f["num_grupos"] else "")
                                   + (f", {f['formato_serie']}" if f["tipo"] == "mata_mata" else "") + ")" for f in fs)
            for t, fs in por_t.items() if len(fs) > 1] or ["- nenhuma"]
    out += ["", "**Critério de desempate:** a classificação final é a tabela publicada (ordem oficial) quando ela traz todos "
            "os clubes e fecha com os jogos; senão é calculada por fase alcançada, pontos, saldo e gols pró (coluna `fonte` "
            "do classificacao_final.csv). O campeão e o vice da lista oficial ficam em 1º e 2º.", ""]
    fonte_clf = Counter(re.sub(r"\(.*", "", c["fonte"]).strip() for c in clf if c["posicao"] == "1")
    out += [f"- {f}: {n} edições" for f, n in fonte_clf.most_common()]
    obs = [(e["temporada"], e["observacao"]) for e in ed if e["observacao"]]
    out += ["", "**Observações das edições:**", ""]
    out += [f"- {t}: {o}" for t, o in obs] or ["- nenhuma"]
    out.append("")

    # ---- 6. campeões, rebaixados e ajustes
    camp = Counter(e["campeao"] for e in ed if e["campeao"])
    sem_campeao = [e["temporada"] for e in ed if not e["campeao"]]
    reb = [(c["temporada"], c["clube"]) for c in clf if c["situacao"] == "rebaixado"]
    ajuste = [(c["temporada"], c["clube"], c["ajuste_pontos"]) for c in clf if c["ajuste_pontos"] not in ("", "0")]
    out += ["## 6. Campeões, rebaixados e ajustes de pontos", "", "**Títulos:**", ""]
    out += [f"- {c}: {n}" for c, n in camp.most_common()]
    if sem_campeao:
        out += [f"- Sem campeão: {', '.join(sem_campeao)}"]
    out += ["", "**Campeão e vice de cada edição:**", "", "| Edição | Campeão | Vice |", "|---|---|---|"]
    out += [f"| {e['temporada']} | {e['campeao'] or '—'} | {e['vice'] or '—'} |" for e in ed]
    rb = Counter(c for _, c in reb)
    out += ["", f"**Rebaixados marcados na classificação:** {len(reb)} em {len({t for t, _ in reb})} edições (só onde a "
            "tabela publicada marca a queda)" + (("; quem mais caiu: " + ", ".join(f"{c} ({n})" for c, n in rb.most_common(5)))
                                                if rb else "") + ".", "",
            "**Ajustes de pontos** (pontos publicados menos os da conta V/E/D: punições, bônus de fase anterior, pontos de "
            "pênaltis):", ""]
    out += [f"- {t}: {c} {'+' if not a.startswith('-') else ''}{a}" for t, c, a in ajuste] or ["- nenhum"]
    out.append("")

    # ---- 7. correções e decisões
    exp = modulo(slug, "explicacoes")
    out += ["## 7. Correções e decisões (com o motivo)", "",
            f"Registradas em `coleta/{slug}/explicacoes.py`; cada uma também aparece no relatório, na edição.", ""]
    for nome, rotulo in DICIONARIOS.items():
        v = getattr(exp, nome, None)
        if not v:
            continue
        out += [f"### {rotulo} (`{nome}`, {sum(len(x) if isinstance(x, list) else 1 for x in v.values())})", ""]
        for k, x in v.items():
            if isinstance(x, list):
                for i in x:
                    out.append(f"- **{texto_chave(k)}:** " + (f"{i['mandante']} {i['gm']}-{i['gv']} {i['visitante']} "
                                                              f"({i.get('fase', '')}, {i.get('fonte_id', '')}) {i.get('obs', '')}"
                                                              if isinstance(i, dict) else str(i)))
            else:
                out.append(f"- **{texto_chave(k)}:** {texto_correcao(x)}")
        out.append("")
    clu = docstring(slug, f"clubes_{PAIS[slug]}")
    out += ["### Identidade dos clubes", "", f"Regras em `coleta/{slug}/clubes_{PAIS[slug]}.py` (docstring abaixo; os nomes de "
            "cada fonte estão na coluna `nomes_fonte` do clubes.csv).", "", "```", clu, "```", ""]

    # ---- 8. o que não deu para coletar
    out += ["## 8. O que não deu para coletar", ""]
    for rot in par:
        if rot.startswith(("Edições sem jogos", "Edições com jogos incompletos", "Fora do pacote")):
            out += [f"- **{rot}:** {par[rot]}"]
    sem_aut = [d for d in sorted(ed_dec) if gols_dec[d] and golsaut_dec[d] < 0.5 * gols_dec[d]]
    sem_cart = [d for d in sorted(ed_dec) if por_dec.get(d) and cart_dec[d] == 0]
    out += [f"- **Edições sem jogos** ({len(sem_jogos)}): {', '.join(sem_jogos) or 'nenhuma'}.",
            f"- **Décadas com menos da metade dos gols com autor:** {', '.join(sem_aut) or 'nenhuma'}.",
            f"- **Décadas sem cartões** (a ESPN só cobre do meio dos anos 2000 em diante): {', '.join(sem_cart) or 'nenhuma'}.",
            "- Árbitro e estatísticas de jogo: nenhuma fonte em lote.", ""]

    # ---- 9. pendências
    ach = achados_abertos(slug)
    out += ["## 9. Pendências e próximos passos", ""]
    out += [f"- {p}" for p in PENDENCIAS.get(slug, [])] or ["- nenhuma"]
    if ach:
        out += ["", f"**Achados da revisão em aberto** (`docs/revisao/achados.csv`, provas em `docs/revisao/{slug}.md`):", ""]
        out += [f"- {x['id']} ({x['gravidade']}) {x['item']} — {x['edicao']}: {x['o_que_a_fonte_diz'][:220]}" for x in ach]
    out.append("")

    # ---- 10. arquivos e comandos
    arquivos = sorted(p.name for p in (RAIZ / "coleta" / slug).glob("*.py"))
    baixar = [a for a in arquivos if a.startswith("baixar")]
    out += ["## 10. Arquivos e comandos", "", f"Código em `coleta/{slug}/`:", "", "| Arquivo | O que faz |", "|---|---|"]
    for a in arquivos:
        d = docstring(slug, a[:-3]).split("\n")[0]
        out.append(f"| `{a}` | {d} |")
    out += ["", f"- Fontes baixadas: `data/coleta/{slug}/` (uma pasta por fonte: `rsssf/`, `espn/`, `ogol/`, `wikipedia/`); "
            "cache da ESPN em `data/cache/espn-concacaf/`" + (f", do ogol em `data/cache/ogol-{slug}/`" if (RAIZ / "data" / "cache" / f"ogol-{slug}").exists() else "") + ".",
            f"- Pacote: `data/coleta/{slug}/pacote/`; relatório: `docs/coleta/{slug}.md`.",
            "- Refazer do zero (da raiz do clube_analitico, logs no scratchpad):", "", "```"]
    out += [f"python coleta/{slug}/{a}" for a in baixar]
    out += [f"python coleta/{slug}/importar.py", f"python coleta/{slug}/conferir.py [-v temporada]   # divergências",
            f"python coleta/comum-concacaf/testar_carga.py {slug} <scratchpad>", "python coleta/comum-concacaf/documentar.py",
            "```", ""]
    resumo = {"slug": slug, "nome": comp["nome"], "edicoes": len(ed), "de": ed[0]["temporada"], "ate": ed[-1]["temporada"],
              "sem_jogos": len(sem_jogos), "jogos": len(part), "gols_autor": len(gols), "cartoes": len(cart),
              "clubes": len(clubes), "ok": len(ok), "div": len(div), "pendencias": len(PENDENCIAS.get(slug, [])),
              "achados": len(ach), "banco": slug in no_banco, "commit": commits.get(slug, "")}
    return "\n".join(out) + "\n", resumo


def main() -> None:
    import sqlite3
    import subprocess
    sys.stdout.reconfigure(encoding="utf-8")
    SAIDA.mkdir(exist_ok=True)
    con = sqlite3.connect(f"file:{RAIZ / 'db' / 'futebol.db'}?mode=ro", uri=True)
    no_banco = {r[0] for r in con.execute("select slug from competicao")}
    commits = {}
    for slug in LIGAS:
        r = subprocess.run(["git", "log", "-1", "--format=%h", "--", f"data/coleta/{slug}/pacote"], cwd=RAIZ,
                           capture_output=True, text=True)
        commits[slug] = r.stdout.strip()
    resumos = []
    for slug in LIGAS:
        txt, r = ficha(slug, no_banco, commits)
        (SAIDA / f"{slug}.md").write_text(txt, encoding="utf-8")
        resumos.append(r)
        print(f"{slug}: {r['edicoes']} edições, {r['jogos']} jogos", flush=True)
    idx = ["# Coleta CONCACAF — documentação", "",
           "Gerado por `python coleta/comum-concacaf/documentar.py`. Uma ficha por competição, com tudo o que o pacote "
           "tem, como as edições foram definidas, fontes e regras, a conferência, a cobertura de cada campo década a década, "
           "o formato ao longo do tempo, campeões e vices, ajustes de pontos, todas as correções e decisões com o motivo, o "
           "que não deu para coletar e as pendências.", "",
           "Regras de trabalho, ordem das pendências e como fazer uma competição nova: `coleta/comum-concacaf/COMECE-AQUI.md`. "
           "Recados ao agente do banco e respostas dele: `docs/coleta/pedidos-concacaf.md`. Achados da revisão: "
           "`docs/revisao/achados.csv` (`quem_corrige` = `coleta-concacaf`).", "",
           "| Competição | Edições | Sem jogos | Jogos | Gols c/ autor | Cartões | Clubes | Edições ok / div. | No banco | "
           "Commit | Achados abertos | Ficha |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in resumos:
        idx.append(f"| {r['nome']} | {r['edicoes']} ({r['de']}–{r['ate']}) | {r['sem_jogos']} | {r['jogos']} | {r['gols_autor']} | "
                   f"{r['cartoes']} | {r['clubes']} | {r['ok']} / {r['div']} | {'sim' if r['banco'] else 'não'} | "
                   f"{r['commit'] or '—'} | {r['achados']} | [{r['slug']}]({r['slug']}.md) |")
    idx += ["", "## Pendências de todas as competições", ""]
    for slug in LIGAS:
        for p in PENDENCIAS.get(slug, []):
            idx.append(f"- **{slug}:** {p}")
    idx += ["", "## Próximas competições", "",
            "- Pelo plano único (`docs/coleta/plano-de-coleta.md`, 25/11/2026): fase 1, a 1ª divisão de todas as federações da "
            "CONCACAF pelo ranking FIFA (foto de 25/11, lista no `COMECE-AQUI.md`, seção 3.1). As 35 do ranking e os "
            "6 territórios fora dele estão feitos (as 8 últimas do ranking em paralelo em 22/12, os territórios em 23/12): a 1ª divisão da CONCACAF está completa.",
            "- Depois, a fase 2 (copas nacionais), a fase 3 (2ªs divisões) e a fase 4 (o resto), pelo mesmo ranking.",
            "- A MLS 2026 entra na `usa-1` depois da final (18/12/2026).", ""]
    (SAIDA / "README.md").write_text("\n".join(idx), encoding="utf-8")


if __name__ == "__main__":
    main()
