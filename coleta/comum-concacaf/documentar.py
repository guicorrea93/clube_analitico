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
LIGAS: list[str] = ["mex-1", "usa-1", "crc-1", "hon-1", "gua-1", "slv-1", "pan-1", "can-1", "jam-1", "cuw-1", "hai-1", "tri-1", "sur-1", "nca-1", "dom-1", "guy-1", "skn-1", "pur-1", "cub-1", "lca-1", "atg-1", "vin-1", "grn-1", "ber-1", "brb-1", "msr-1", "blz-1"]   # slugs prontos, na ordem da coleta (mex-1, usa-1, ...)
PAIS: dict[str, str] = {"mex-1": "mex", "usa-1": "usa", "crc-1": "crc", "hon-1": "hon", "gua-1": "gua", "slv-1": "slv", "pan-1": "pan", "can-1": "can", "jam-1": "jam", "cuw-1": "cuw", "hai-1": "hai", "tri-1": "tri", "sur-1": "sur", "nca-1": "nca", "dom-1": "dom", "guy-1": "guy", "skn-1": "skn", "pur-1": "pur", "cub-1": "cub", "lca-1": "lca", "atg-1": "atg", "vin-1": "vin", "grn-1": "grn", "ber-1": "ber", "brb-1": "brb", "msr-1": "msr", "blz-1": "blz"}   # slug -> sufixo do clubes_<pais>.py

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
    ],
    "usa-1": [
        "ASL I (1921/22-1932/33), 1967 e NASL (1968-1984) só com as tabelas: a RSSSF não tem os jogos (os playoffs só em "
        "texto). Fonte que resolveria: os livros de Colin Jose (\"NASL: A Complete Record\", \"The American Soccer League "
        "1921-1931\") ou jornais da época.",
        "MLS 1997 e 1998 só com as tabelas: a RSSSF não tem os jogos e a ESPN começa em 2002. Fonte que resolveria: os "
        "arquivos de jogos da MLS (mlssoccer.com) ou a Wikipédia de cada temporada.",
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
        "1998/99 a 2002/03: jogos só com o resultado (sem placar) na página, fora dos jogos; 2011/12 só com a tabela.",
        "Hazard United de May Pen separado do Portmore United (regra do plano); a RSSSF conta os 8 títulos juntos.",
        "A ESPN não cobre a liga; o ogol tem a liga (`/competicao/liga-jamaicana`) e pode completar hora e data num passo futuro.",
    ],
    "cuw-1": [
        "60 edições sem jogos: anos sem página da RSSSF (só o campeão e o vice) e anos em que a página só tem as tabelas. "
        "Fonte que resolveria: Amigoe di Curaçao (Delpher) e a F.F.K.",
        "1980, 1993, 1994, 1997 e 2000 com jogos incompletos (só a fase final, ou boa parte dos jogos sem placar).",
        "A Kopa Antiano (Antilhas Holandesas, 1960-2010) fora do cuw-1: torneio regional, fase 4.",
        "A ESPN não cobre a liga de Curaçao.",
    ],
    "hai-1": [
        "Coupe Vincent (1932/33-1971) só com o campeão (e o vice em 1944 e 1955/56): a RSSSF não tem os jogos.",
        "1987/88 a 1997 só com o campeão ou com parte dos jogos (1992/93: só os do grupo do FICA); 1999 a 2001, 2011 e 2012 só "
        "com as tabelas. Fonte que resolveria: Le Nouvelliste da época ou a FHF.",
        "O Championnat de Port-au-Prince (1912-1989) fora do hai-1: liga da capital (regional), fase 4.",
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
        "8 edições sem jogos (1939/40, 1940/41, 1941/42, 1946, 1955, 1994/95, 2010/11, 2011/12): só o campeão ou a tabela.",
        "Vitórias sem placar (\"bt\", \"lt\") entram como vitória sem placar conhecido; os empates sem placar (\"drw\") ficam "
        "de fora.",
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
        "O Apertura 2026 (nica2027.html) entra depois da final.",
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
        "Dois Beacons: YSM Beacons (Bartica) e Beacon FC (Georgetown), separados pelo que as páginas dizem de cada ano.",
        "A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-guy-1/).",
        "A 2026/27 (guyana2027.html) entra depois da final.",
    ],
    "skn-1": [
        "24 edições só com o campeão (1951/52 a 1998, menos 1976, 1996 e 1997; os anos \"unknown\" sem edição) e 10 com "
        "parte dos jogos (1996, 1997, 1999, 2000/01, 2001/02, 2002/03, 2004/05, 2005/06, 2007/08, 2011/12: a classificação é a "
        "tabela publicada). Fonte que resolveria: SKNFA, The Democrat / SKN Observer da época.",
        "2 pontos por vitória até 2000/01.",
        "Identidades pelas tabelas: Superstars = Village Superstars; Cayon FC = Cayon Rockets; Strikers / Trinity Strikers = "
        "St. Thomas Trinity Strikers. Separados sem fonte: Old Road United e United Old Road Jets; Saddlers FC, SPD United e "
        "Saddlers United.",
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
        "de La Habana, como a RSSSF conta. O Campeonato Cubano Profesional (1948 a 1956) fica de fora.",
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
    ],
    "atg-1": [
        "1961 a 1996/97 só o campeão (1974/75 só a tabela final); 1997/98, 1998/99, 2000/01 e 2001/02 com parte dos jogos; "
        "2011/12 só a tabela. Fonte que resolveria: a ABFA (Antigua and Barbuda Football Association) ou o Antigua Sun / "
        "Antigua Observer da época.",
        "1999/00, 2002/03, 2004/05 e 2005/06: tabelas que divergem dos jogos (empates sem placar, \"drw\", fora; gols que a "
        "página não fecha), explicadas. 2019/20: abandonado, sem campeão.",
        "Identidades (como a RSSSF): Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC dos anos 1980 separado "
        "do Liberta Black Hawks (1991); Goldsmitty = Smitty (o ogol junta também o Celtics de 2012/13: \"Goldsmitty Celtic\").",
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
    ],
    "grn-1": [
        "1962 a 1997 só o campeão (1986 só a tabela final); 1998 a 2006 e 2009 com parte dos jogos (2001 só a tabela). Fonte "
        "que resolveria: a GFA (Grenada Football Association) ou a The Grenadian Voice / Grenada Informer da época.",
        "2004, 2009, 2010, 2016 e 2019/20 sem campeão (abandonados ou sem final). 2005 e 2018/19: tabelas que divergem dos "
        "jogos (empate sem placar; derrota 0-0 para os dois), explicadas. 2021/22: vale a tabela de depois da punição ao "
        "Chantimelle.",
        "Identidades: sem os nomes de patrocinador; SAFL = St. Andrew's Football League (o campeão de 1999 da lista); GBSS = "
        "Grenada Boys Secondary School.",
        "Fora a GFA Club Championship de 2020 e 2026 (em andamento). A ESPN não cobre a liga; o ogol só para os escudos "
        "(data/cache/ogol-grn-1/).",
    ],
    "ber-1": [
        "1977/78 a 1994/95 só o campeão e o vice; 1963/64 a 1976/77 e 1997/98 a 1999/00 com parte dos jogos (ou só a tabela); "
        "2010/11 com parte dos jogos. Fonte que resolveria: a Royal Gazette e o Bermuda Sun da época (a RSSSF já usa o Royal "
        "Gazette pela Bermuda National Library).",
        "1995/96, 2000/01, 2001/02 e 2007/08: tabelas que divergem dos jogos (placares da página que não fecham; empates sem "
        "placar), explicadas. 2020/21: abandonado, sem campeão.",
        "Identidades pela lista: PHC Zebras = Pembroke Hamilton Club; Somerset Trojans = Somerset Cricket Club; North Village "
        "Community Club = Red Devils = Rams; Boulevard Blazers = Boulevard Community Club; Devonshire Colts e Cougars separados.",
        "As ligas separadas de antes de 1963 (B.F.A., B.F.C., B.F.L.) ficam para depois, como competições próprias (as páginas "
        "já estão em data/coleta/ber-1/rsssf/). A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-ber-1/).",
    ],
    "brb-1": [
        "Até 1997 quase só o campeão (1950, 1951, 1952, 1961, 1964, 1966 e 1967 com jogos ou a tabela da página); 1998 a 2002 e "
        "2004 com parte dos jogos. Fonte que resolveria: a BFA (Barbados Football Association) ou o Barbados Advocate / Nation "
        "da época (a RSSSF usa o Advocate).",
        "2019: um jogo a mais na página (Weymouth Wales x Empire, 07/05), explicado. 2020: abandonado, sem campeão.",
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
        "Tabelas da página que não fecham com os jogos, explicadas no relatório: 1998/99 (um \"drw\" sem placar e os gols, "
        "como a própria página avisa), 2000/01 e 2005/06 (uma linha com o número de jogos errado) e 2003 (um gol para três "
        "clubes).",
        "Identidades das notas da RSSSF: Verdes = Real Verdes = Hankook Verdes; Belmopan Bandits = Internacional FC = Belmopan "
        "FC; Griga United = Dangriga Jaguars = Grigamandala; San Pedro Sea Hawks = Ambergris Turquoise = San Pedro FC (de "
        "2001/02); La Victoria Dolphins (1998/99) = San Pedro Dolphins. Separados por falta de fonte: Placencia Pirates e "
        "Placencia Assassins, Toledo Ambassadors e Freedom Fighters, Benque Viejo United e Benque Viejo DC United.",
        "Fora: a liga de Belize City (1919/20 a 1978/79) e a Inter-District (1952 a 1979/80), que podem virar competições "
        "próprias (só os campeões na lista); o torneio \"A\" da federação (2002/03 e 2003/04); o Clausura 2026/27, em "
        "andamento. A ESPN não cobre a liga; o ogol só para os escudos (data/cache/ogol-blz-1/, só o Opening).",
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
    incompletas = [f"{c['temporada']} ({c['jogos']} de {c['jogos_esperados']})" for c in conf
                   if num(c["jogos"]) and c["jogos_esperados"] and c["jogos"] != c["jogos_esperados"]]
    out += ["## 3. Conferência", "",
            "Cada edição é comparada com as tabelas publicadas da RSSSF (e da Wikipédia, quando há); campeão e vice, com a "
            "lista de campeões da Wikipédia.", "",
            f"- **Edições em que todas as tabelas fecham com os jogos:** {len(ok)}.",
            f"- **Edições com alguma tabela divergente** ({len(div)}; motivo no relatório, na edição): {', '.join(div) or 'nenhuma'}.",
            f"- **Edições sem tabela para conferir** ({len(sem_conf)}): {', '.join(sem_conf) or 'nenhuma'}.",
            f"- **Edições com menos jogos que o esperado:** {', '.join(incompletas) or 'nenhuma'}.", ""]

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
            "CONCACAF pelo ranking FIFA (foto de 25/11, lista no `COMECE-AQUI.md`, seção 3.1). A próxima é Aruba "
            "(`aru-1`); depois Dominica... Antes de cada uma, o escopo ao Guilherme.",
            "- Depois, a fase 2 (copas nacionais), a fase 3 (2ªs divisões) e a fase 4 (o resto), pelo mesmo ranking.",
            "- A MLS 2026 entra na `usa-1` depois da final (18/12/2026).", ""]
    (SAIDA / "README.md").write_text("\n".join(idx), encoding="utf-8")


if __name__ == "__main__":
    main()
