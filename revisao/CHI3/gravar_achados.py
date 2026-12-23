"""Revisão CHI3 (23/12/2026): grava os achados da 1ª revisão da chi-3 em <SCRATCH>/RC6/achados_CHI3.csv.
Uso (na raiz): python -I revisao/CHI3/gravar_achados.py <SCRATCH>"""
import csv, sys
from pathlib import Path
CAB = "id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(",")
W = "data/coleta/chi-3/wikipedia/"
ES = "https://es.wikipedia.org/wiki/"
SW = "https://int.soccerway.com/chile/"
RS = "https://www.rsssf.org/tablesc/"
A = []


def a(item, ed, clube, painel, fonte_diz, fonte, grav, quem="coleta-sulamerica", sit="aberto"):
    A.append([f"CHI3-{len(A) + 1:03d}", "chi-3", item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit])


a("C placares (leitor da Wikipédia)", "2013/14", "todos",
  "pacote (fora do banco e do site): 89 jogos de 132; 10 com placar tirado do endereço do link (58-2 em 9 jogos, 17-0 em 1): "
  "29/09 Trasandino 58-2 Deportes Linares, 01/10 Audax B 58-2 Melipilla, 05/10 Linares 17-0 Ñublense B, 05/10 Valdivia 58-2 "
  "Iberia, 30/11 San Antonio 58-2 Ñublense B, 01/12 Valdivia 58-2 Malleco, 01/12 Iberia 58-2 Puerto Montt, 02/12 Unión "
  "Española B 58-2 Melipilla, 03/12 Colo Colo B 58-2 Linares, 03/12 Audax B 58-2 Trasandino; classificação com 816 gols "
  "(Audax B 142 GP, Valdivia 138, Linares 130 GC) e 13 a 16 jogos por clube",
  "es_2013-14.txt: 22 fechas x 6 = 132 jogos; o placar vem depois do endereço ('[http://.../58-2da-division-20132014/5626-"
  "trasandino-_dep-linares.html 3 – 2]': 3-2) e 43 jogos estão dentro de {{Enlace roto|1=[url 1 - 1]|2=...}}, que o leitor "
  "descarta. Placares certos dos 10: 3-2, 1-1, 0-0, 2-1, 3-0, 3-1, 1-1, 0-2, 4-2, 2-2 (lista em revisao/CHI3/ e no relatório). "
  "| SUGESTÃO: ler o placar só do texto do link (depois do último espaço do [url texto]) e abrir {{Enlace roto|1=...}}; "
  "esperar 132 jogos (os 'esperados' vêm do próprio leitor e não pegam a falta) e conferir de novo com as tabelas; fonte: "
  + ES + "Segunda_Divisi%C3%B3n_Profesional_de_Chile_2013-14 ; mexer em: coleta/chi-3/wikipedia_jogos.py (_celulas/_limpa do "
  "placar) e conferir.py (jogos esperados = n*(n-1) por fase de pontos corridos)",
  W + "es_2013-14.txt (linhas 638, 647, 671, 681, 1125, 1136, 1147, 1158, 1169, 1180; 43 'Enlace roto')", "alta")
a("C jogos que faltam (Enlace roto)", "2013 Transición", "Colo Colo (reservas); San Antonio Unido; Ñublense (reservas); "
  "Unión Española (reservas); Audax Italiano (reservas)",
  "129 de 132 jogos; o relatório da coleta explica as 5 tabelas divergentes como 'a tabela da página dá um ou dois jogos a "
  "mais que a página traz'",
  "Os 3 jogos estão na página, dentro de {{Enlace roto}}: 27/02 Colo-Colo B 5-3 San Antonio Unido, 04/03 Ñublense B 3-0 "
  "Unión Española B, 18/03 Ñublense B 4-3 Audax Italiano B; a RSSSF (chile2013, seção Segunda División, fonte que a coleta não "
  "usou aqui) tem os 3 com o mesmo placar e com eles as 5 tabelas fecham. | SUGESTÃO: o mesmo conserto do CHI3-001 (Enlace "
  "roto) e tirar a EXPLICACOES de 2013 Transición; fonte: " + RS + "chile2013.html#segunda ; mexer em: "
  "coleta/chi-3/wikipedia_jogos.py e coleta/chi-3/explicacoes.py",
  W + "es_2013-T.txt (3 'Enlace roto'); RSSSF chile2013", "media")
a("B classificação e vice (tabelas não lidas)", "2026", "Trasandino; Colchagua; General Velásquez; os 14 clubes",
  "edição com 2 clubes e 2 jogos (a 'Promoción' entre os 4ºs das zonas, General Velásquez x Trasandino, como 'Fase única'); "
  "vice General Velásquez (2º de 2); a observação da própria edição diz 'vice Colchagua'",
  "A página tem as 4 tabelas (zonas Norte e Sur, Liguilla de Ascenso, Liguilla de Descenso) em {{#invoke:Football table}}; o "
  "historial e a ficha (es) e a Wikipédia en dão vice Colchagua; o Soccerway 2026 tem 101 jogos das zonas e das liguillas que "
  "o pacote não tem; ficha: descem Santiago Morning e Real San Joaquín (Santiago City desafiliado); ajustes -3 Linares, -3 "
  "Santiago Morning, -3 Rengo. | SUGESTÃO: vice Colchagua; classificação pelas tabelas das liguillas (ordem: Liguilla de "
  "Ascenso, depois a de Descenso; D-02/D-74), a 'Promoción' como 'Desempate' fora da campanha, os jogos das zonas e liguillas "
  "pelo Soccerway ou pela ANFP (campeonatochileno.cl) quando a Wikipédia não tiver; fonte: " + ES + "Liga_de_Segunda_2026 ; "
  + SW + "segunda-division/results/ ; mexer em: coleta/chi-3/importar.py (edição com jogos só do desempate: usar as tabelas "
  "de wiki_tabelas.tabelas) e edicoes.py (2026)",
  W + "es_2026.txt (linhas 12-13, 331-540); en Segunda División Profesional de Chile; Soccerway", "alta")
a("B classificação e vice (tabelas não lidas)", "1985 Apertura", "Deportes Laja; Soinca Bata; Deportivo Peumo; Campos de Batalla",
  "classificação com 2 clubes (Campos de Batalla 1º sem marca, Deportivo Peumo 2º 'vice'); o campeão Deportes Laja não está "
  "na classificação (varredura: 'campeão não é 1º')",
  "Página es: 23 equipes, dois grupos e liguilla em {{#invoke:Football table}} (27 linhas); ficha: campeón Deportes Laja, "
  "subcampeón Soinca Bata, descendidos Deportivo Peumo (os 2 jogos Campos de Batalla x Peumo são o desempate do rebaixamento). "
  "| SUGESTÃO: vice Soinca Bata; classificação pelas tabelas do módulo (fase alcançada: liguilla, depois os grupos), os 2 jogos "
  "como 'Desempate do rebaixamento' fora da campanha e Peumo rebaixado; fonte: " + ES +
  "Torneo_Apertura_de_la_Tercera_Divisi%C3%B3n_de_Chile_1985 ; mexer em: coleta/chi-3/importar.py (edição com poucos jogos e "
  "tabelas do módulo) e edicoes.py",
  W + "es_1985-A.txt (linhas 10-13, 206, 264-275)", "alta")
a("B classificação incompleta (tabelas do módulo não entram)", "1984; 1985 Clausura; 1986; 1997; 1998",
  "", "1984: 4 clubes (de 22); 1985 Clausura: 4 (de 20); 1986: 4 (de 22); 1997: 4 (de 28); 1998: 2 (de 29). Em 1984 e 1985 "
  "Clausura a classificação mistura a final com o desempate do rebaixamento (1984: Campos de Batalla 3º e Deportes Maipo 4º, "
  "que jogaram o desempate; 1985 Clausura: Deportes Maipo 3º e San Antonio Atlético 4º, este rebaixado pela ficha)",
  "As páginas es dessas edições têm as tabelas de todas as fases em {{#invoke:Football table}} (1984: 26 linhas, 1985 "
  "Clausura 20, 1986 26, 1997 63, 1998 37: revisao/CHI3/modulo_es_saida.txt); o leitor da coleta (wiki_tabelas.py) lê esse "
  "formato, mas a edição que tem algum jogo fica só com os jogos (em 1983, sem jogo, as tabelas entram). Em 1997 e 1998 a "
  "coleta usou a RSSSF ('as tabelas da página só dão jogos e pontos') e não a Wikipédia. | SUGESTÃO: juntar as tabelas do "
  "módulo como 'fases só com a tabela publicada' também quando a edição tem jogos (sem somar a fase que tem jogos, BOL2-001); "
  "os jogos de desempate como 'Desempate'; fonte: " + ES + "Tercera_Divisi%C3%B3n_de_Chile_1984 (e 1985, 1986, 1997, 1998); "
  "mexer em: coleta/chi-3/importar.py (montagem das fases; wiki_fases das edições com trechos da RSSSF em edicoes.py)",
  W + "es_1984.txt (linhas 154-248), es_1985-C.txt, es_1986.txt, es_1997.txt (241-299), es_1998.txt", "media")
a("B rebaixados que faltam", "1985 Apertura a 2026 (36 edições)", "vários",
  "2 rebaixados marcados em 48 edições (2009: Deportes Valdivia e Peñalolén)",
  "A ficha ('descendidos') das páginas es dá os rebaixados de quase todas as edições: 1985 A Deportivo Peumo; 1985 C San Antonio "
  "Atlético; 1987 Ferroviarios; 1989 Juventud Puente Alto e Estudiantes de Quilpué; 1991 Comercio de Llay-Llay, Juventud "
  "Chépica, Concón National; 1992 Juventud Ferro, Chiprodal; 1993 Deportes Gasco, Lozapenco, Tricolor de Paine; 1994 Defensor "
  "Casablanca, Juventud O'Higgins; 1995 Unión Veterana, Deportes Maipo (RSSSF chile95: 'RELEGATED TO DIVISION 4'); 1996 Iván "
  "Mayo, Deportes Laja, Juventud Puente Alto, Deportes La Unión; 1998 Luis Matte Larraín, Arturo Prat de Hualañé; 2000 "
  "Ferroviarios, Deportes La Ligua; 2008 Deportes Santa Cruz, General Velásquez, Universidad Iberoamericana, Luis Matte "
  "Larraín, Pudahuel; 2010 Linares Unido; 2011 Pudahuel Barrancas; 2014/15 Deportivo Maipo Quilicura; 2015/16 Deportes Ovalle, "
  "Municipal Mejillones, Deportes Linares; 2016/17 Trasandino, Lota Schwager; 2017 Transición Provincial Osorno; 2018 Malleco "
  "Unido; 2020 Deportes Vallenar, Deportes Linares; 2021 Deportes Colina, Colchagua; 2022 Rodelindo Román, Independiente de "
  "Cauquenes; 2023 Iberia, Deportes Valdivia; 2024 Lautaro de Buin, Fernández Vial; 2025 Deportes Melipilla, San Antonio "
  "Unido; 2026 Santiago Morning, Real San Joaquín (Santiago City desafiliado). A situacao() só marca a nota 'Relegated' da "
  "tabela da RSSSF ou a lista REBAIXADOS, que está vazia. | SUGESTÃO: preencher REBAIXADOS pela ficha de cada página "
  "(conferindo com a RSSSF onde ela tem 'Relegated'), sem marcar time B nem clube que desistiu antes; fonte: as páginas es "
  "de cada edição (ex.: " + ES + "Segunda_Divisi%C3%B3n_Profesional_de_Chile_2024 ); mexer em: coleta/chi-3/importar.py "
  "(REBAIXADOS / situacao)",
  "revisao/CHI3/acesso_saida.txt (parte 4); RSSSF chile95", "alta")
a("B ajustes de pontos que faltam", "2020; 2021; 2022; 2024; 2025", "Deportes Melipilla; San Antonio Unido; Fernández Vial; "
  "Deportes Concepción; Deportes Valdivia; Lautaro de Buin; Deportes Limache; Provincial Osorno",
  "ajuste_pontos 0 em todas as linhas dessas edições; 2025: Melipilla 3º com 40 pts e San Antonio Unido 9º com 31 (sem marca "
  "de rebaixado); 2024: Fernández Vial 17 pts",
  "Tabelas do módulo da Wikipédia es (ajustar_puntos_X): 2020 Deportes Concepción -3, Deportes Valdivia -3, Lautaro -6; 2021 "
  "Valdivia -3; 2022 Limache -1; 2024 Fernández Vial -11 (e -3 do Melipilla na desafiliação de 23/01/2025, nota da final); "
  "2025 Melipilla -54, San Antonio Unido -52, Osorno -3 (os dois primeiros caem: ficha 'descendidos'). O leitor guarda o ajuste "
  "na tabela publicada, mas a classificação calculada pelos jogos não o usa (2023, que tem ajuste, entrou pela nota). "
  "| SUGESTÃO: levar o ajustar_puntos da tabela publicada para a classificação calculada (pontos e ordem), com a nota; 2025 "
  "Melipilla e San Antonio no fim e rebaixados; fonte: " + ES + "Segunda_Divisi%C3%B3n_Profesional_de_Chile_2025 (e 2020, "
  "2021, 2022, 2024); mexer em: coleta/chi-3/importar.py (ajuste da classificação calculada) e wiki_tabelas.py",
  "revisao/CHI3/modulo_es_saida.txt; " + W + "es_2025.txt (366-369), es_2024.txt (358, 2280)", "alta")
a("C desempate do título que falta", "2024", "Deportes Melipilla; Deportes Concepción",
  "sem o jogo de 31/10/2024; campeão Deportes Concepción e vice Deportes Melipilla, empatados em 57 pts (17V 6E 3D os dois)",
  "es_2024 'Final' (partido de desempate): 31/10 Deportes Melipilla 0-0 Deportes Concepción, pênaltis 4-2 Melipilla (estádio El "
  "Teniente); o Soccerway tem o jogo (Melipilla 1-0 no feed, que soma o gol dos pênaltis); a ANFP tirou o título e 3 pts do "
  "Melipilla (desafiliação, 23/01/2025) e o Concepción subiu. A tabela publicada dá Melipilla 16V 6E 4D (um jogo dado de "
  "mesa sem nota lida). | SUGESTÃO: incluir o jogo como 'Desempate do título' (fora da campanha) com os pênaltis, Melipilla -3 "
  "com a nota e o motivo do título na observação da edição; fonte: " + ES + "Segunda_Divisi%C3%B3n_Profesional_de_Chile_2024 ; "
  + SW + "segunda-division-2024/results/ ; mexer em: coleta/chi-3/wikipedia_jogos.py (placar '0 - 0 {{smaller|(4 - 2)}}' "
  "na seção 'Final') e explicacoes.py",
  W + "es_2024.txt (linhas 2262-2283); Soccerway 2024", "media")
a("C placares (Soccerway confirma a tabela)", "2021; 2022", "Lautaro de Buin; General Velásquez; Deportes Limache",
  "2021-11-02 Lautaro de Buin 1-1 General Velásquez; 2022-05-15 General Velásquez 3-0 Deportes Limache (relatório: 'a tabela "
  "não bate por 1 ou 2 gols, sem outra fonte')",
  "Soccerway: 3-3 (2021) e 0-3 (2022); com eles as tabelas publicadas da Wikipédia (2021 Lautaro 32-30 e GV 33-33; 2022 GV "
  "10V 25-20 e Limache 7V 26-28) fecham: são duas fontes contra o placar da página. | SUGESTÃO: 3-3 e 0-3 em CORRIGE, com o "
  "motivo; fonte: " + SW + "segunda-division-2021/results/ ; " + SW + "segunda-division-2022/results/ ; mexer em: "
  "coleta/chi-3/explicacoes.py (CORRIGE) e tirar as duas EXPLICACOES",
  "Soccerway (feed da página de resultados); revisao/CHI3/sw_saida.txt", "media")
a("C datas (ano da temporada que cruza o ano)", "2020", "Deportes Colina; Deportes Linares; Deportes Concepción; Deportes "
  "Vallenar; Independiente de Cauquenes; General Velásquez; San Antonio Unido; Deportes Recoleta; Colchagua; Fernández Vial; "
  "Lautaro de Buin; Iberia",
  "6 jogos da última rodada em 12 e 13/02/2020 (o campeonato começou em setembro de 2020)",
  "Soccerway: 12 e 13/02/2021 (a página es escreve '12 de febrero' sem ano). | SUGESTÃO: ano 2021 nos jogos de janeiro a junho "
  "da temporada 2020 (a temporada vai de 09/2020 a 02/2021); fonte: " + SW + "segunda-division-2020/results/ ; mexer em: "
  "coleta/chi-3/wikipedia_jogos.py (_data com ano_fim para a temporada 2020)",
  "revisao/CHI3/sw_saida.txt", "media")
a("B classificação 1983-1996 sem fases (D-02)", "1983; 1987-1996; 2012", "",
  "fases.csv sem nenhuma linha dessas 12 edições; as tabelas de todas as fases entram como 'Fase única' (com o grupo) e a "
  "classificação é a soma de pontos; em 1995 o resultado mistura os grupos de acesso e de rebaixamento: Universidad de "
  "Concepción (grupo de rebaixamento) 6º, acima de 10 clubes do grupo de acesso; os 'Promotion play-off' viram 'Desempate da "
  "promoção (contra a 1ª divisão)' e o 'Final relegation play-off' vira 'Final'; falta a final do título (Magallanes 3-2 "
  "General Velásquez)",
  "RSSSF chile95 (Second Stage: Promotion play-off Central-North e South-Colchagua, Relegation play-off; Third Stage: Final "
  "promotion play-off e Final relegation play-off; 'FINAL CHAMPIONSHIP PLAY-OFF: Magallanes 3 - General Velasquez 2'). As "
  "páginas es de 1983-1993 também têm seções por fase (Primera fase, liguillas de ascenso e de descenso). | SUGESTÃO: nomear "
  "as fases pela seção da página (Primeira fase, Liguilla de acesso, Liguilla de rebaixamento, Final) e gravá-las no fases.csv; "
  "ordem pela D-02 (fase alcançada; os grupos de rebaixamento abaixo de todos os de acesso); em 1995 a final do título como "
  "jogo; fonte: " + RS + "chile95.html ; mexer em: coleta/chi-3/importar.py (fases só com tabela) e ler_rsssf.py (títulos "
  "'Promotion play-off' / 'Relegation play-off' / 'Final relagation play-off')",
  "RSSSF chile95 (linhas 420-520); revisao/CHI3/d02_saida.txt", "media")
a("B desempates na campanha (plano 2.2)", "1981; 2002; 2005; 2017 Transición", "Fernández Vial; Deportes Laja; Deportes "
  "Copiapó; Malleco Unido; Constitución Unido; Rengo Unido; Santa Fe (Recoleta); Deportivo Arellano; Deportes Melipilla; "
  "Deportes Vallenar",
  "1981 e 2002 'Desempate do título' e 2005 'Desempate do rebaixamento' somados à campanha (1981 Fernández Vial 29 J; 2002 "
  "Copiapó 47 e Malleco 44); 2017 Transición: a 'Final de Promoción' (Melipilla, vice da 2016/17, x Vallenar, campeão) é fase "
  "'Final' e soma: Melipilla 3º com 29 pts acima de Santa Cruz (31) e San Antonio (30), e falta a repetição dos pênaltis; em "
  "2004, 2009 e 2010 os desempates ficam fora (coerente com o plano)",
  "Plano de coleta 2.2: desempate, repescagem e promoção contra outra divisão ficam fora da tabela final; es_2017-T: 'Final por "
  "el ascenso' 1-0 e 1-2 (2-2), pênaltis repetidos por erro do árbitro, Melipilla sobe ('Ascendidos'). | SUGESTÃO: todas as "
  "fases que começam por 'Desempate' (e a Final de Promoción de 2017, como 'Desempate do acesso') fora da campanha, com os "
  "pênaltis; fonte: " + ES + "Torneo_Transici%C3%B3n_de_la_Segunda_Divisi%C3%B3n_Profesional_de_Chile_2017 ; mexer em: "
  "coleta/chi-3/importar.py (NIVEL_FASE e a soma da campanha, linha 130) e explicacoes.py",
  "docs/coleta/plano-de-coleta.md 2.2; " + W + "es_2017-T.txt (1893-2005)", "media")
a("B ordem do 3º/4º e acima da fase (D-02)", "2003", "Universidad Católica (reservas); Universidad UNIACC; Constitución Unido; "
  "Municipal Limache", "U. Católica (reservas) 5º sem jogar a fase final do Clausura, acima de UNIACC e Constitución (que "
  "jogaram) e de Municipal Limache", "D-02: ordem pela fase alcançada (varredura e revisao/CHI3/d02.py). | SUGESTÃO: ordem "
  "pela fase alcançada do torneio que decide o título; fonte: " + RS + "chile03.html ; mexer em: coleta/chi-3/importar.py "
  "(ordem_f das edições com Apertura e Clausura)", "revisao/CHI3/d02_saida.txt", "baixa")
a("E clubes (dois clubes num só)", "2000; 2001", "Ferroviarios",
  "um clube 'Ferroviarios' (Santiago) com os jogos do Ferroviarios de Santiago e do U.D. Ferroviarios de Victoria; 8 datas de "
  "2000 com 2 jogos do mesmo clube no dia (22/04, 06/05, 20/05, 27/05, 01/06, 03/06, 10/06, 17/06)",
  "RSSSF chile00 l.1327 'Ferroviarios - Santiago' e l.1348 'U.D. Ferroviarios - Victoria' (grupos diferentes); chile01: "
  "'Ferroviarios (V.)' no grupo Sul (tabela l.1628). | SUGESTÃO: clube novo 'Ferroviarios de Victoria' (Victoria, Araucanía) "
  "para 'U.D. Ferroviarios', 'Ferroviarios (V)', 'Ferroviarios V', 'Ferrovarios (V)' (2000-2001); fonte: " + RS +
  "chile00.html ; mexer em: coleta/chi-3/clubes_chi3.py (regras por faixa de anos)",
  "RSSSF chile00 e chile01; varredura (clube 2 jogos no mesmo dia)", "media")
a("E clubes (o mesmo clube em dois cadastros)", "1988-1991; 2001-2002 x 1981-1982; 1999-2018", "Unión Santa Cruz; Deportes Santa Cruz",
  "dois clubes de Santa Cruz (O'Higgins): 'Unión Santa Cruz' (campeão de 1991, vice de 1989 e 1990; 2001-2002) e 'Deportes "
  "Santa Cruz' (com o 'Unión Comercio' de 1981-1982; campeão de 2018); nunca jogam a mesma temporada; o mesmo corte na chi-2 e "
  "no banco (chi-copa 1992-1994 x 2008/09-2025)",
  "Wikipédia es 'Club de Deportes Santa Cruz': fundado em 1913 como Unión Comercio, 'se cambia el nombre a Club Unión Santa Cruz "
  "(2 de marzo de 1983)' e hoje Deportes Santa Cruz; as páginas es de 1989-1991 ligam 'Unión Santa Cruz' ao artigo do Deportes "
  "Santa Cruz e a ficha de 1991 diz 'Ascendidos: Deportes Santa Cruz'. D-29 a (3): troca só de nome na mesma cidade = mesmo "
  "clube. | SUGESTÃO: um clube só, 'Deportes Santa Cruz', com os nomes de época na observação (chi-3, chi-2 e chi-copa); "
  "fonte: " + ES + "Club_de_Deportes_Santa_Cruz ; mexer em: coleta/chi-copa/clubes_copa.py, coleta/chi-2/clubes_chi2.py e "
  "coleta/chi-3/clubes_chi3.py",
  ES + "Club_de_Deportes_Santa_Cruz; " + W + "es_1991.txt (20, 37, 47)", "media")
a("A vice divergente (sem 3ª fonte)", "1992", "Deportes Ovalle; Curicó Unido",
  "vice Deportes Ovalle (historial es; na classificação Ovalle 50 pts e Curicó 49)",
  "Wikipédia en (Tercera A (Chile)) e pt (Quarta Divisão, citando o Almanaque del fútbol chileno) dão vice Curicó Unido; a "
  "ficha da página es 1992 dá 'segundo Deportes Ovalle, tercero Curicó Unido'. Pt também diverge em 1988 (Cultural Doñihue), "
  "1990 (Deportes Peumo) e 1991 (Unión Veterana), sem apoio das outras. | SUGESTÃO: manter Ovalle (es e a tabela da "
  "liguilla) até uma 3ª fonte (imprensa da época); fonte: https://en.wikipedia.org/wiki/Tercera_A_(Chile) ; "
  "https://pt.wikipedia.org/wiki/Campeonato_Chileno_de_Futebol_-_Quarta_Divis%C3%A3o ; mexer em: nada por ora",
  "revisao/CHI3/campeoes_saida.txt", "baixa", sit="nao-e-erro")
a("C fase e rótulo do desempate", "2010", "Deportes Quilicura; Deportes Rengo",
  "fase 'Desempate da promoção (contra a 1ª divisão)' para Rengo x Quilicura (0-0 e 6-5)",
  "RSSSF chile2010 l.2725: 'Promotion/Relegation Playoff' entre o Deportes Quilicura (Tercera A) e o Deportes Rengo (Tercera "
  "B); 'both clubs remain at former level'. | SUGESTÃO: 'Desempate do acesso/rebaixamento (contra a Tercera B)' (o rótulo "
  "'contra a 1ª divisão' veio da chi-2); fonte: " + RS + "chile2010.html ; mexer em: coleta/chi-3/importar.py (PROMOCAO)",
  "RSSSF chile2010", "baixa")
a("C local na observação", "1999-2011", "vários",
  "o local da RSSSF vai para a observação do jogo ('in Lautaro' 22, 'in Melipilla' 20, 'at Ferroviarios' 14, 'in Vilcún' 14...)",
  "Como na arg-3 (ARG3, estádio de 2014-2025): o painel tem coluna de cidade/estádio. | SUGESTÃO: '[in X]' na coluna cidade e "
  "'[at X]' no estádio; fonte: " + RS + "chile06.html ; mexer em: coleta/chi-3/ler_rsssf.py (nota de local)",
  "pacote partidas.csv (observacao)", "baixa")
a("E clubes (banco desatualizado)", "todas", "General Velásquez",
  "banco local: General Velásquez em Puchuncaví (Valparaíso); pacotes chi-3, chi-2 e chi-copa (2c8553c8): San Vicente de Tagua "
  "Tagua (O'Higgins), decisão do Guilherme de 23/12",
  "Wikipédia en (Segunda División Profesional de Chile, 'Current teams': General Velásquez, San Vicente de Tagua Tagua) e es "
  "(historial: 'General Velásquez de San Vicente de Tagua Tagua en 1986'). Certo nos pacotes; o banco espera a recarga da "
  "chi-copa pedida em 23/12. | SUGESTÃO: nada na coleta; recarregar a chi-copa; fonte: "
  "https://en.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_Profesional_de_Chile ; mexer em: carga (agente 1)",
  "revisao/CHI3/clubes_x_banco_saida.txt", "baixa", quem="banco-painel", sit="nao-e-erro")
a("A 1985 Apertura e Clausura (pergunta)", "1985 Apertura; 1985 Clausura", "Deportes Laja; Ñublense",
  "duas edições com campeão (Apertura: Deportes Laja; Clausura: Ñublense), como a lista da RSSSF",
  "Wikipédia en e pt (Almanaque) contam 1985 como um título só (Ñublense, vice Soinca Bata); a es e a RSSSF têm os dois "
  "torneios, e o Laja subiu à Segunda de 1986 pelo Apertura (ficha es). Decisão do Guilherme: CHI3-D1. | SUGESTÃO: manter as "
  "duas edições (recomendação da CHI3-D1); fonte: https://en.wikipedia.org/wiki/Tercera_A_(Chile) ; " + RS +
  "chile3champ.html ; mexer em: coleta/chi-3/edicoes.py (só se a decisão for B)",
  "revisao/CHI3/campeoes_saida.txt", "baixa")
a("A campeões e vices (2ª fonte)", "1981-2026", "", "48 campeões e 48 vices",
  "Wikipédia en: 44 de 45 campeões e 43 de 45 vices iguais (2024 en dá Melipilla campeão: errado, a ANFP tirou o título; 1985 "
  "como um título; 1992); pt 31/32 e 27/32 (1985, 1988, 1990, 1991, 1992); historial es 48/48 e 46/48 (1985 Apertura e 2026: "
  "CHI3-004 e 003). O campeão de 1992 a 2025 está na chi-2 seguinte (pacote), menos onde o campeão não subia (2012, 2013 Transición, 2017 Transición: subiram Copiapó, Iberia na 2013/14 e Melipilla); de 1981 a 1991 a chi-2 do pacote está incompleta (1985: 10 clubes, 1987: 7, 1992: 0) e não serve de prova. | SUGESTÃO: nada além dos ids "
  "citados; fonte: https://en.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_Profesional_de_Chile ; mexer em: nada",
  "revisao/CHI3/campeoes_saida.txt; revisao/CHI3/acesso_saida.txt", "baixa", sit="nao-e-erro")

saida = Path(sys.argv[1]) / "RC6" / "achados_CHI3.csv"
with saida.open("w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(CAB); w.writerows(A)
print(saida, len(A))
