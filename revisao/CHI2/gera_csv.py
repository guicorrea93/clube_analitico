"""Grava os achados da 1ª revisão da chi-2 (23/12/2026) em <SCRATCH>/RC6/achados_CHI2.csv.
Uso (na raiz): python -I revisao/CHI2/gera_csv.py <pasta RC6 do scratchpad>"""
import csv, sys
from pathlib import Path

CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]
R = "https://www.rsssf.org/tablesc/"
EN = "https://en.wikipedia.org/wiki/Campeonato_Nacional_Primera_B#List_of_champions"
PT = "https://pt.wikipedia.org/wiki/Campeonato_Chileno_de_Futebol_-_Segunda_Divis%C3%A3o#Campe%C3%B5es"
ES = "https://es.wikipedia.org/wiki/Liga_de_Ascenso_de_Chile#Historial"
TM = "https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/CL2B/saison_id/<ano-1>"
A = []


def a(item, edicao, clube, painel, fonte_diz, fonte, grav, quem="coleta-sulamerica", sit="aberto"):
    A.append([item, edicao, clube, painel, fonte_diz, fonte, grav, quem, sit])


# 1
a("A campeão (identidade)", "1954", "O'Higgins / O'Higgins Braden",
  "Campeão de 1954: O'Higgins (o clube de Rancagua fundado em 07/04/1955); clubes_chi2.py liga 'O'Higgins Braden' ao O'Higgins "
  "('a lista da RSSSF soma os títulos'), sem registro de decisão do Guilherme",
  "As três listas dão O'Higgins Braden (en, pt, es), com artigo próprio; o O'Higgins nasceu da fusão do América com o "
  "O'Higgins Braden e conta 1 título da 2ª divisão (1964) e 10 temporadas na 1ªB, sem 1954 (es, Palmarés e 'Temporadas en "
  "1.ªB'). D-29 a 4: fusão sem assumir a história de um dos dois = clube novo | SUGESTÃO: decisão CHI2-D1 (rec. A: clube "
  "novo 'O'Higgins Braden' (Rancagua), campeão de 1954; o América de Rancagua já está à parte); mexer em: "
  "coleta/chi-2/clubes_chi2.py (regra r'o ?higgins braden' e CIDADES)",
  f"{EN} ; {PT} ; {ES} ; https://es.wikipedia.org/wiki/Club_Deportivo_O%27Higgins (Historia e Palmarés) ; {R}chile2champ.html", "alta")
# 2
a("A vice", "1984; 1985; 1986; 1988", "Unión Santa Cruz; Lota Schwager; Cobreandino; Cobreandino",
  "Vices: 1984 Unión Santa Cruz, 1985 Lota Schwager, 1986 Cobreandino, 1988 Cobreandino (o 2º da tabela da Zona Norte ou da "
  "liguilla lida, não o vice)",
  "1984 Deportes Concepción (perdeu a final para o La Calera: 3-0 e 2-2); 1985 Fernández Vial (perdeu a final de 3 jogos "
  "para o Trasandino); 1986 O'Higgins (o clube também conta o vice de 1986; na Liguilla Final da RSSSF empata com o Coquimbo "
  "em 11 pontos); 1988 Unión San Felipe (perdeu o 'Championship Playoff' para o Rangers pelo gol fora) | SUGESTÃO: esses "
  "quatro vices (en, pt e es iguais), num dicionário de vices fora da lista da RSSSF (que não tem vice nesses anos); mexer "
  "em: coleta/chi-2/importar.py (VICES / VICE_DECIDIDO) e a classificação dos mesmos anos (CHI2-003, CHI2-004)",
  f"{EN} ; {PT} ; {ES} ; {R}chilecup84.html ; {R}chilecup85.html ; {R}chilecup86.html ; {R}chile88.html", "alta")
# 3
a("B classificação", "1984; 1985; 1986", "-",
  "Classificação = só a tabela da Zona Norte (9, 10 e 12 clubes; edicoes.py lê as linhas 112-160/117-200/117-164 das páginas "
  "chilecup8x). 1985: campeão Trasandino fora da classificação e o Fernández Vial em 1º sem marca; 1986: campeão Lota "
  "Schwager fora e o O'Higgins em 1º; 1984: o La Calera (19 pts) em 1º acima do Unión Santa Cruz (20). Zona Sur, liguillas e "
  "finais ignoradas; 'sem jogos', mas a RSSSF tem as finais",
  "RSSSF: Zona Norte e Zona Sur (9+9, 10+10, 12+12 clubes), as liguillas de ascenso/descenso e os jogos da final (1984 La "
  "Calera 3-0 e 2-2 Concepción; 1985 Fernández Vial 0-2, Trasandino 0-1, Trasandino 1-0 [Nov 17/24/26]; final do "
  "rebaixamento 1985 Super Lo Miranda 3-0 e 2-2 Victoria) | SUGESTÃO: ler as duas zonas e as liguillas (ordem pela D-02: "
  "finalistas, depois a liguilla de ascenso, depois o resto pela campanha), importar os jogos das finais (fase 'Final' e "
  "'Desempate do rebaixamento') e os vices de CHI2-002; mexer em: coleta/chi-2/edicoes.py (tabelas=[('chilecup8x', ini, fim)] "
  "de 1984-1986) e importar.py (classificacao, ramo sem_jogos)",
  f"{R}chilecup84.html ; {R}chilecup85.html ; {R}chilecup86.html (seção Segunda División)", "alta")
# 4
a("B classificação", "1987; 1988", "Lota Schwager (1987); O'Higgins, Rangers de Talca (1988)",
  "1987: classificação com 5 clubes (La Serena, Valdivia e o triangular de promoção O'Higgins, Lota Schwager, Regional "
  "Atacama), o Lota (clube da 1ª divisão) em 4º e 'rebaixado'; 1988: 9 clubes (a Liguilla Descenso Norte e o triangular de "
  "promoção), com o O'Higgins (1ª divisão) em 7º, o campeão Rangers fora e o Antofagasta em 1º. Os rebaixados de verdade "
  "(1987 Iván Mayo, Quintero Unido, Laja, Unión Santa Cruz) fora",
  "RSSSF chile87: Zona Norte e Zona Sur com 14 clubes cada ('Final', 'Promotion Playoff', 'Relegation Playoff', 'Relegated'); "
  "chile88 ('Segunda División 1988/89'): 2 zonas de 12, Liguilla Ascenso Norte e Sur, Descenso Norte, 'Championship "
  "Playoff' (Rangers x San Felipe) | SUGESTÃO: ler as tabelas da fase regular e das liguillas (classificação pela D-02 com "
  "os números das tabelas), tirar da classificação os clubes da 1ª divisão do triangular (fase 'Desempate da promoção'); "
  "mexer em: coleta/chi-2/edicoes.py (intervalos de linhas de chile87 e chile88) e ler_rsssf.py (FASES: 'Promotion/"
  "Relegation Playoff', 'Championship Playoff')",
  f"{R}chile87.html ; {R}chile88.html (seção Segunda División)", "alta")
# 5
a("B classificação (D-02)", "1976-1982", "Huachipato, Rangers de Talca (1976); Santiago Morning, Santiago Wanderers (1977); "
  "Coquimbo Unido, Ñublense (1978); Audax Italiano, Santiago Wanderers (1979); Deportes Aviación, Deportes Iquique (1980); "
  "Deportes Iquique, Palestino (1981); Palestino, Unión Española (1982)",
  "A 'Promotion/Relegation Liguilla' (2 clubes da 1ª e 2 da 2ª) está dentro da 'Fase única': os 14 clubes da 1ª divisão "
  "entram na classificação da 2ª (3 jogos, nos últimos lugares; Rangers 1976, Wanderers 1977 e Aviación 1980 marcados "
  "'rebaixado'), e os clubes da 2ª da liguilla ficam com 3 jogos a mais. Em 1976 a First Stage (2 grupos), a Promotion "
  "Stage e a Relegation Stage também viram uma fase só: a ordem é pelos pontos somados (San Luis, da Relegation Stage, em "
  "5º; San Antonio, da Promotion Stage, em 15º)",
  "RSSSF chile76-82: 'Promotion/Relegation Liguilla' à parte (ex. 1976: Huachipato fica, Audax sobe, Trasandino fica, Rangers "
  "cai; 'Relegated: None' na 2ª); 1976 'First Stage', 'Promotion Stage', 'Relegation Stage' | SUGESTÃO: incluir "
  "'Promotion/Relegation Liguilla' no padrão do PROMOCAO (hoje só 'Play-off', 'Liguilla de Promoción', 'Promotion "
  "Liguilla') e as fases de 1976 em FASES ('Promotion Stage' = Fase final; 'Relegation Stage' = Grupo do rebaixamento); "
  "mexer em: coleta/chi-2/ler_rsssf.py (FASES)",
  f"{R}chile76.html ; {R}chile77.html ; {R}chile78.html ; {R}chile79.html ; {R}chile80.html ; {R}chile81.html ; {R}chile82.html", "alta")
# 6
a("B classificação (promoção)", "1989; 1990; 1991; 2017 Transición; 2021",
  "Unión San Felipe (1989); Everton, Naval (1990); Everton, Universidad de Chile (1991); Santiago Wanderers (2017 T); Huachipato (2021)",
  "Jogos de promoção contra clubes da 1ª divisão na fase 'Primeira fase' (1989-1991, 2021) ou como 'Semifinal'/'Final' do "
  "título (2017 Transición): esses clubes entram na classificação da 2ª (1989 San Felipe 21º; 1990 Everton 23º, Naval 24º; "
  "1991 Everton 20º, U. de Chile 21º; 2017 T Wanderers 3º; 2021 Huachipato 17º) e os da 2ª somam os jogos. 1989: o jogo "
  "extra Wanderers 4-1 San Felipe é 'Desempate do título'",
  "RSSSF chile89-91: 'Promotion/Relegation Playoff' (1989: 'Santiago Wanderers promoted, Unión San Felipe relegated'); es "
  "2017 Transición: 'Liguilla de Promoción' (semifinal San Marcos x La Calera, final La Calera x Wanderers, último da "
  "Primera); es 2021: promoção Copiapó x Huachipato (22 e 26/01/2022) | SUGESTÃO: fase 'Desempate da promoção (contra a "
  "1ª divisão)' nesses jogos (os clubes da 1ª saem da tabela); mexer em: coleta/chi-2/ler_rsssf.py (FASES) e "
  "wikipedia_jogos.py (FASES: 'Liguilla de Promoción', 'Partido de definición')",
  f"{R}chile89.html ; {R}chile90.html ; {R}chile91.html ; https://es.wikipedia.org/wiki/Torneo_Transici%C3%B3n_de_la_Primera_B_de_Chile_2017 ; "
  "https://es.wikipedia.org/wiki/Primera_B_de_Chile_2021", "media")
# 7
a("B fases (D-02)", "2019; 2023; 2024; 2025", "-",
  "Jogos só entre clubes da 2ª divisão gravados como 'Desempate da promoção (contra a 1ª divisão)': 2019 a final da "
  "promoção La Serena x Temuco (o vice contra o ganhador da liguilla); 2023, 2024 e 2025 a 1ª rodada da liguilla (6 jogos "
  "por ano, ex. 2024 Santa Cruz x Rangers, Santiago Morning x Recoleta, Limache x Antofagasta). Ficam fora da campanha e da "
  "fase alcançada (os eliminados nessa rodada ficam pela fase regular)",
  "es (seções 'Liguilla de Promoción') e o transfermarkt ('Liguilla de Promoción Primera B', CL2P) dão uma liguilla interna "
  "da 2ª divisão | SUGESTÃO: fase 'Liguilla: primeira fase' (2023-2025, nível 2 ou 3) e 'Final da promoção' (2019, nível da "
  "Final) e contar na campanha (D-02); mexer em: coleta/chi-2/wikipedia_jogos.py (FASES) e importar.py (NIVEL_FASE)",
  "https://es.wikipedia.org/wiki/Primera_B_de_Chile_2024 ; https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/CL2P/saison_id/2023", "media")
# 8
a("B rebaixados (faltam)", "1970; 1974; 1984; 1985; 1987; 1988; 1989; 1990; 1991; 1993; 1994; 1995; 1997 Clausura; 2005; 2010; "
  "2013/14; 2014/15; 2015/16; 2017 Transición; 2018; 2020; 2022; 2026", "(ver lista)",
  "Só 41 'rebaixado' em 33 edições; faltam 39: 1970 Municipal de Santiago; 1974 Coquimbo Unido; 1984 Deportes Laja, General "
  "Velásquez, Iván Mayo; 1985 Deportes Victoria; 1987 Iván Mayo, Quintero Unido, Deportes Laja, Unión Santa Cruz, Soinca "
  "Bata; 1988 Malleco Unido; 1989 Unión La Calera; 1990 Curicó Unido, Deportes Valdivia, General Velásquez, San Luis de "
  "Quillota; 1991 Cobreandino, Deportes Linares, Deportes Ovalle, Lozapenco, Ñublense; 1993 Magallanes; 1994 Lota Schwager; "
  "1995 Unión La Calera; 1997 Clausura Unión Santa Cruz; 2005 Deportes Ovalle, Naval de Talcahuano, San Marcos de Arica; "
  "2010 Provincial Osorno; 2013/14 Naval de Talcahuano; 2014/15 Lota Schwager; 2015/16 Deportes Concepción (desafiliado); "
  "2017 Transición Iberia; 2018 San Marcos de Arica; 2020 Deportes Valdivia; 2022 Deportes Melipilla, Fernández Vial; 2026 "
  "Rangers de Talca",
  "Campo 'descendidos' das fichas da Wikipédia es de cada temporada (a coleta leu só campeão, vice e goleador), as linhas "
  "'Relegated: ...' do fim da seção da RSSSF (1970 'Relegated: Municipal', 1974 'Relegated: Coquimbo Unido') e as notas "
  "'Relegated'/'Relegation Playoff' (1985, 1987-1989); todos somem da 2ª e da 1ª no ano seguinte e quase todos aparecem na "
  "chi-3 seguinte (revisao/CHI2/descensos_es_saida.txt e sobe_desce_saida.txt). 1985: a es dá também o Super Lo Miranda e "
  "o Santiago Morning, mas a RSSSF dá o Super Lo Miranda vencedor da final do rebaixamento (a conferir) | SUGESTÃO: "
  "dicionário REBAIXADOS {temporada: [clubes]} com a lista (o REBAIXADOS de importar.py está vazio) e ler as linhas "
  "'Relegated:' do resumo; mexer em: coleta/chi-2/importar.py (REBAIXADOS, situacao) e explicacoes.py",
  "https://es.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_de_Chile_1990 (ficha) e as outras páginas de temporada ; "
  f"{R}chile70.html ; {R}chile74.html ; {R}chilecup85.html ; {R}chile87.html", "alta")
# 9
a("B rebaixados (a mais)", "1968; 1976; 1977; 1980; 1987", "Iberia; Rangers de Talca; Santiago Wanderers; Deportes Aviación; Lota Schwager",
  "1968 Iberia 'rebaixado' (joga a 2ª de 1969); 1976 Rangers, 1977 Wanderers, 1980 Aviación e 1987 Lota Schwager "
  "'rebaixado' na classificação da 2ª: são clubes da 1ª divisão que caíram pela liguilla/triangular de promoção",
  "RSSSF chile68: 'Iberia-Puente Alto were relegated but later readmitted'; os outros caem DA 1ª (a marca é da chi-1) | "
  "SUGESTÃO: tirar a marca de 1968 (readmitido, observação) e sair com os clubes da 1ª pelos CHI2-004/005; mexer em: "
  "coleta/chi-2/importar.py (situacao: 'readmitted' não é queda) e ler_rsssf.py",
  f"{R}chile68.html ; {R}chile76.html ; {R}chile77.html ; {R}chile80.html ; {R}chile87.html", "media")
# 10
a("B punições (ajuste de pontos)", "2009; 2021; 2024; 2025; 2026; 2002; 2004; 2006; 2007; 1991; 1996",
  "Deportes Melipilla, Deportes Concepción, Lota Schwager (2009); San Marcos de Arica, Cobreloa (2021); Deportes Barnechea, Curicó Unido (2024); Santiago Morning (2025) e outros",
  "ajuste_pontos 0 em todas as classificações calculadas (só 6 ajustes no pacote). A ordem fica errada onde a punição "
  "decide: 2024 Barnechea 6º com 50 pts e 'rebaixado' (tabela: 16º com 5, -45); 2025 Santiago Morning 10º 'rebaixado' (16º, "
  "-9); 2009 Melipilla 4º 'rebaixado' (-21); 2021 San Marcos 10º com 9V 9E 11D 32-35 36 pts (tabela: 16º, 3V 7E 20D 16-55 16 "
  "pts: -23 e os jogos com o Zederick Vega dados 0-3); também 2024 Curicó -9, 2026 Curicó -3, 2009 Concepción -6 e Lota -3, "
  "2002 O'Higgins -9, Everton -1, Antofagasta -3, F. Vial -3, 2004 Ovalle -3/-6, Antofagasta -3, San Luis -6, Lota -6, 2006 "
  "Temuco -3, 2007 Rangers -3, Copiapó -5, F. Vial -3, 1991 Ñublense -3, 1996 Cobresal -3",
  "Tabelas da RSSSF no próprio pacote (tabelas_publicadas.csv: pontos abaixo de pv*V+E; lista em revisao/CHI2/ajustes_saida.txt) "
  "e notas das tabelas da es ('Se le descontaron ... puntos'; 2021: 'San Marcos de Arica fue sancionado con la resta de 23 "
  "unidades') | SUGESTÃO: na classificação calculada, ajuste = pontos da tabela publicada - (pv*V+E) da mesma fase, com a "
  "nota da punição na observação, e a ordem com os pontos ajustados; 2021 San Marcos: aplicar os 0-3 do tribunal; mexer "
  "em: coleta/chi-2/importar.py (classificacao, ramo calculado com 'ajuste': 0) e explicacoes.py",
  f"{R}chile2024.html ; {R}chile2021.html ; {R}chile09.html ; https://es.wikipedia.org/wiki/Primera_B_de_Chile_2021 ; "
  "https://es.wikipedia.org/wiki/Primera_B_de_Chile_2024", "alta")
# 11
a("B bônus de pontos", "1979-1983", "San Marcos, San Luis, Huachipato, Ovalle (1979); San Luis, La Serena, Huachipato, Rangers (1980); "
  "San Marcos, Santiago Morning, Linares, Trasandino (1981); Everton, Trasandino, Cobresal, Colchagua (1982); Cobresal, San Luis, Coquimbo (1983)",
  "Os pontos de bônus do Campeonato de Apertura (+1/+2) estão nas tabelas da RSSSF do pacote, mas a classificação calculada "
  "tem ajuste 0 (o relatório da coleta diz que 'o ajuste vai para a classificação')",
  "RSSSF chile79-83 (tabelas do Campeonato Oficial com o bônus; 1983 'Coquimbo Unido 1 bonus point') | SUGESTÃO: ajuste = "
  "bônus da tabela, como no CH-005 da chi-1; mexer em: coleta/chi-2/importar.py (classificacao) e ler_rsssf.py (_bonus)",
  f"{R}chile79.html ; {R}chile83.html", "media")
# 12
a("B classificação (soma em dobro)", "2008; 2009; 2011; 2012; 2015/16", "(todos os clubes)",
  "Números da classificação com a tabela somada aos jogos: 2008 J=88-90 (44-48 jogos), 2009 J=75-78 (37-40), 2011 J=76-78 "
  "(19-21 jogos do Apertura no pacote; o Clausura só tem tabela), 2012 J=76 (2 jogos no pacote), 2015/16 J=82-87 (30 + "
  "liguilla); pontos e gols também dobrados (2008 Curicó 156 pts)",
  "As tabelas 'Apertura', 'Clausura' e 'Primeira fase' (anual) da RSSSF entram como 'fase só com tabela' e somam com os "
  "jogos das mesmas fases (o defeito do BOL2-001) | SUGESTÃO: não somar tabela de fase que já tem jogos; 2011 e 2012 (sem "
  "os jogos do Clausura) com a 'Tabla Anual' publicada como classificação; mexer em: coleta/comum-sulamerica/ordem_final.py "
  "(tabela_da_edicao) ou coleta/chi-2/importar.py (classificacao) e conferir.py",
  f"{R}chile08.html ; {R}chile09.html ; {R}chile2011.html ; {R}chile2012.html ; {R}chile2016.html", "alta")
# 13
a("B classificação (D-02)", "1989; 1990; 1991", "(todos os clubes)",
  "Números só da segunda fase (J=10 na liguilla de 1990, 18-19 em 1991), sem a fase regular (22 jogos), que só tem tabela",
  "RSSSF chile89-91: tabelas da fase regular (2 zonas de 12) e das liguillas, com os pontos da 1ª fase levados ('points "
  "regular phase carried over') | SUGESTÃO: números = tabela da fase regular + liguilla (D-02: a campanha toda), com a "
  "ordem da liguilla; mexer em: coleta/chi-2/importar.py (classificacao) e edicoes.py",
  f"{R}chile89.html ; {R}chile90.html ; {R}chile91.html", "media")
# 14
a("C jogos (faltam)", "2015/16; 2016/17; 2018", "-",
  "109 jogos da Wikipédia es fora do pacote: 13 em 2015/16 (inclui a ida da final da promoção, Everton 3-1 Puerto Montt, "
  "18/05/2016), 17 em 2016/17 e 79 em 2018 (o '143 dos 240 jogos' do relatório não é só limite da fonte: a es tem 180). A "
  "classificação calculada desses anos sai dos jogos incompletos",
  "Os placares estão dentro de {{Enlace roto|1=[url N - N]|...}} e o leitor não os lê (lista em "
  "revisao/CHI2/es_linhas_placar_saida.txt) | SUGESTÃO: aceitar o placar dentro de {{Enlace roto}} (e de link) na célula do "
  "resultado; mexer em: coleta/chi-2/wikipedia_jogos.py (_celulas/_SCORE)",
  "https://es.wikipedia.org/wiki/Primera_B_de_Chile_2018 ; https://es.wikipedia.org/wiki/Primera_B_de_Chile_2016-17 ; "
  "https://es.wikipedia.org/wiki/Primera_B_de_Chile_2015-16", "alta")
# 15
a("C datas (ano) e temporada que cruza o ano", "1987; 1988; 1989; 1990; 2019; 2020; 2021", "-",
  "Datas um ano antes: 1987 (triangular de promoção em 02/1987), 1988 (01/1988), 1989 (01-02/1989), 1990 (01/1990), 2019 "
  "(liguilla de 11 a 23/01/2019) e 2020 (liguilla de 20/01 a 07/02/2020, depois de jogos de 01/2021): 'fase fora de ordem' "
  "na varredura. ano_fim igual ao ano_inicio em 1987-1990, 2019, 2020 e 2021 (jogos em 01/2022)",
  "RSSSF: 'Segunda División 1988/89', '1989/90', '1990/91' (playoffs em jan/fev do ano seguinte); es 2019 (foto 'Deportes La "
  "Serena v Deportes Temuco 20200124'), transfermarkt CL2P (2019: 11-13/01/2020; 2020: 20-21/01/2021); a chi-1 já tem 2020 "
  "com ano_fim 2021 | SUGESTÃO: ano seguinte nas datas dos playoffs de 1987-1990 e das liguillas de 2019 e 2020; ano_fim "
  "1988-1991 e 2020-2022 nessas edições; mexer em: coleta/chi-2/edicoes.py (ano_fim) e o ano das datas (ler_rsssf.py; "
  "wikipedia_jogos._data com ano_fim)",
  f"{R}chile88.html ; {R}chile89.html ; https://es.wikipedia.org/wiki/Primera_B_de_Chile_2019 ; "
  "https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/CL2P/saison_id/2018", "media")
# 16
a("C jogos de mesa (W.O./tribunal)", "2021; 2023; 2024", "San Marcos de Arica, Cobreloa, Deportes La Serena, Deportes Barnechea, Santiago Wanderers",
  "Resultados do tribunal gravados como placar de campo, sem resultado_especial: 2021 San Marcos 0-3 Barnechea (25/07; em "
  "campo 2-1) e Cobreloa x San Marcos (0-3); 2023 La Serena 0-3 Iquique (23/09; em campo 0-0); 2024 Barnechea 0-3 Recoleta, "
  "Rangers 3-0 Barnechea, Barnechea 0-3 La Serena (cancelados, sem data) e Wanderers 0-3 U. de Concepción (não disputado)",
  "Notas da es ('El encuentro originalmente terminó con un empate 0-0...', 'Cancelado... Barnechea es perdedor por 3 - 0', "
  "'sancionado con un marcador de 0-3'); transfermarkt 2021 San Marcos 2:1 Barnechea | SUGESTÃO: D-59: sem gols, "
  "resultado_especial 'awd' com o vencedor e o placar de campo na observação; mexer em: coleta/chi-2/wikipedia_jogos.py "
  "(nota {{refn}} com 'marcador'/'Cancelado')",
  "https://es.wikipedia.org/wiki/Primera_B_de_Chile_2021 ; https://es.wikipedia.org/wiki/Primera_B_de_Chile_2023 ; "
  "https://es.wikipedia.org/wiki/Primera_B_de_Chile_2024 ; " + TM, "media")
# 17
a("C placares (a conferir)", "2023; 2024", "-",
  "2023 Puerto Montt 0-0 Cobreloa (06/03); 2023 San Luis 1-0 Temuco (06/03); 2024 La Serena 2-1 Santiago Morning (31/07)",
  "transfermarkt: Puerto Montt 1:2 Cobreloa e San Luis 0:3 Temuco (07/03/2023); La Serena 1:0 Santiago Morning (01/08/2024). "
  "Fora isso, 1.918 de 1.923 placares de 2019 a 2026 iguais | SUGESTÃO: 3ª fonte (ANFP, campeonatochileno.cl) antes de "
  "trocar; mexer em: coleta/chi-2/explicacoes.py (CORRIGE)", TM.replace("<ano-1>", "2022") + " ; https://es.wikipedia.org/wiki/Primera_B_de_Chile_2023", "baixa")
# 18
a("D artilheiros (D-75)", "1975; 2002-2010", "-",
  "11 artilheiros: 1975 Jaime Fonseca sem clube e de fonte única (ficha es); 2002-2010 'contagem dos gols com autor' (fonte "
  "única): 2005 Esteban Paredes 24, 2008 Joel Estay 26, 2009 Ángel Vildozo e Miguel Orellana com 17, 2010 Joel Estay "
  "(San Marcos) 16",
  "Lista 'Goleadores por torneo' da es e 'Topscorers' da RSSSF: 1975 Fonseca (Trasandino) 24; 2005 Paredes 25 (RSSSF 25); "
  "2008 Estay 27; 2009 Vildozo 27 (RSSSF 26, ano todo); 2010 Ariel Pereyra (La Calera) 19 (RSSSF: Pereyra 17, Estay 16); 2002 "
  "'Garrido' é Rodrigo Garrido | SUGESTÃO: D-75: artilheiro só onde a lista es e a RSSSF se conferem (as duas cobrem quase "
  "todos os anos de 1952 a 2026); mexer em: coleta/chi-2/importar.py (TOPS, TOPS_ES) e campeoes_wiki.py",
  "https://es.wikipedia.org/wiki/Liga_de_Ascenso_de_Chile#Goleadores_por_torneo ; " + f"{R}chile05.html ; {R}chile09.html ; {R}chile2010.html", "media")
# 19
a("A edições antes de 1952", "1942; 1943; 1946; 1949; 1950; 1951", "Green Cross (reservas); Colo-Colo (reservas); Fortín Mapocho; Copal; Flecha; Maestranza Central; Soinca Bata",
  "Serie B 1935-1941 e 'División de Honor Amateur' 1943-1949 sem 1946 (lista da RSSSF: '1946 not held', '1950-51 not held'); "
  "1943-1948 com o nome 'División de Honor Amateur'",
  "es e en: Serie B até 1943 (1942 Green Cross 'B', 1943 Colo-Colo 'B'); de 1943 a 1951 a 'División de Ascenso' (1946 "
  "Fortín Mapocho; 1949 Copal y Flecha; 1950-51 Cuarta Zona), e a DIVHA só de 1949 a 1953 (1949 Ferroviarios, 1950 Maestranza "
  "Central, 1951 Thomas Bata), com notas de La Nación | SUGESTÃO: decisão CHI2-D2; mexer em: coleta/chi-2/edicoes.py "
  "(EDICOES antes de 1952) e campeoes_wiki.py",
  "https://es.wikipedia.org/wiki/Serie_B_Profesional_de_Chile ; https://es.wikipedia.org/wiki/Divisi%C3%B3n_de_Ascenso_de_Chile ; "
  "https://es.wikipedia.org/wiki/Divisi%C3%B3n_de_Honor_Amateur ; https://en.wikipedia.org/wiki/Serie_B_Profesional_(Chile) ; "
  f"https://en.wikipedia.org/wiki/Divisi%C3%B3n_de_Honor_Amateur_(Chile) ; {R}chile2champ.html", "media")
# 20
a("A vices antes de 1952", "1935-1949", "-",
  "Vice só em 1945 (Bernardo O'Higgins) e 1947 (Walter Müller, só a RSSSF)",
  "es e en: 1935 Carlos Walker, 1936 Ferroviarios, 1937 Santiago National, 1938 Santiago National, 1940 Colo-Colo 'B', 1941 "
  "Maestranza Central, 1943 Metropolitano, 1944 Iberia, 1949 Maestranza Central; 1947 sem vice nas duas | SUGESTÃO: vices "
  "das duas Wikipédias (duas línguas, iguais); 1947 com a fonte única na observação; mexer em: coleta/chi-2/importar.py (VICES)",
  "https://es.wikipedia.org/wiki/Serie_B_Profesional_de_Chile ; https://es.wikipedia.org/wiki/Divisi%C3%B3n_de_Ascenso_de_Chile ; "
  "https://en.wikipedia.org/wiki/Serie_B_Profesional_(Chile)", "baixa")
# 21
a("E clube (identidade)", "1983-1987; 1992-1997; 2019-2026", "Unión Santa Cruz / Deportes Santa Cruz",
  "Dois cadastros: 'Unión Santa Cruz' (1983-1997) e 'Deportes Santa Cruz' (2019-2026); a chi-copa também separa ('Deportes "
  "Santa Cruz das edições de 2008 em diante fica à parte') e a chi-3 liga o Unión Comercio (1981-1982) ao Deportes Santa Cruz",
  "es 'Club de Deportes Santa Cruz': fundado em 1913 como Unión Comercio, 'se cambia el nombre a Club Unión Santa Cruz (2 de "
  "marzo de 1983)', 'En el año 1998 regresa a la Tercera División con el nombre de Deportes Santa Cruz'; 'Temporadas en 1ªB: "
  "16 (1983-1987, 1992-1997, 2019-)'; as páginas es de 1983-1997 ligam 'Unión Santa Cruz' ao mesmo artigo | SUGESTÃO: "
  "decisão CHI2-D3 (rec.: um clube só, D-29 a 3); mexer em: coleta/chi-2/clubes_chi2.py, coleta/chi-copa/clubes_copa.py, "
  "coleta/chi-1/clubes_chi.py (regras 'union santa cruz')",
  "https://es.wikipedia.org/wiki/Club_de_Deportes_Santa_Cruz", "media")
# 22
a("E clubes (cadastro)", "-", "Iván Mayo; Bernardo O'Higgins; Deportivo Flecha; Maestranza Central; Walter Müller; Badminton; Iberia",
  "Iván Mayo sem cidade (aviso do teste de carga); região 'Metropolitana' (sem 'de Santiago') nos 4 clubes novos de "
  "Santiago/San Bernardo; Badminton (1970-1972) e Iberia (Puente Alto nos anos 1960, Los Ángeles depois) só com a cidade "
  "de Santiago",
  "RSSSF chile83 (Tercera): 'Iván Mayo (Villa Alemana) - Promoted'; PN4-016 ('Metropolitana de Santiago' em todos); es 1970-"
  "1972: 'Bádminton de Curicó' (mesmo artigo do Badminton), RSSSF chile68 'Iberia-Puente Alto (Puente Alto)', chilecup85 "
  "'Iberia Biobío' | SUGESTÃO: Iván Mayo em Villa Alemana (Valparaíso); 'Metropolitana de Santiago'; cidade de época na "
  "observação (D-29 a 1); mexer em: coleta/chi-2/clubes_chi2.py (CIDADES)",
  f"{R}chile83.html ; {R}chile68.html ; https://es.wikipedia.org/wiki/Segunda_Divisi%C3%B3n_de_Chile_1971", "baixa")
# 23
a("D autores (lixo)", "2002-2010", "-",
  "12 autores com texto da página no nome: 'Quintanilla 78-pen', 'Jirón 39pe', 'Sergio Núñez 53] result stood', 'David "
  "Bascuñant 82pe', 'Leonardo Bascur 33)9', 'Cristián Vera 90] stood', 'Héctor Pericás 26', 'Carlos Galdames 20', 'Marco "
  "González 86}', 'Carlos Escudero 34] ´', 'Pablo López [38', 'Marcelo Corrales 1 (40\"' (todos com minuto vazio; pênaltis "
  "como 'normal')",
  "Linhas de autores da RSSSF com erro de digitação ('pe', ']', '}') que o leitor não limpa | SUGESTÃO: nome sem o resto, "
  "minuto e tipo (pênalti) lidos; 'result stood' vai para a observação do jogo; mexer em: coleta/chi-2/autores.py",
  f"{R}chile02.html ; {R}chile05.html ; {R}chile09.html", "baixa")
# 24
a("C datas e fases (2002)", "2002", "Fernández Vial x La Serena; Ovalle x San Marcos; Melipilla x La Serena",
  "Liguilla do rebaixamento, rodada 1: Fernández Vial 4-1 La Serena e Ovalle 2-1 San Marcos em 15/09/2002 (La Serena com 2 "
  "jogos no dia, varredura); o 'Sixth Place Playoff' Melipilla 2-1 La Serena (15/09) é o jogo 14 do grupo A",
  "RSSSF chile02: '[Oct 16 - with professional teams]' e '[Oct 23 - with professional teams]' (cabeçalho de data com texto, "
  "não lido); 'Sixth Place Playoff [Sep 15 in Viña del Mar; played with youth teams]' | SUGESTÃO: datas 16/10 e 23/10/2002; o "
  "playoff do 6º lugar como 'Desempate' (fora da tabela do grupo); mexer em: coleta/comum-sulamerica/rsssf_sul.py (data no "
  "cabeçalho com texto) e coleta/chi-2/ler_rsssf.py (FASES)", f"{R}chile02.html", "baixa")
# 25
a("C datas e pênaltis", "2014/15; 2017 Transición", "-",
  "2014/15: os 266 jogos sem data; 2017 Transición: a volta da final de promoção Wanderers 0-1 La Calera (21/12) sem os "
  "pênaltis",
  "es 2014-15 remete ao 'Anexo: ... Resultados' com as datas; es 2017 Transición: '0 - 1 {{small|(4:5 [[Tiros desde el punto "
  "penal|p.]])}}' | SUGESTÃO: datas do anexo da es; pênaltis 4-5; mexer em: coleta/chi-2/wikipedia_jogos.py (pênaltis em "
  "{{small}}) e baixar_wikipedia.py (anexo de 2014-15)",
  "https://es.wikipedia.org/wiki/Primera_B_de_Chile_2014-15 ; https://es.wikipedia.org/wiki/Torneo_Transici%C3%B3n_de_la_Primera_B_de_Chile_2017", "baixa")
# 26
a("C fases (nomes)", "2015/16", "-",
  "As liguillas do Apertura (11-12/2015) e do Clausura (04-05/2016) e a final da promoção (05/2016) gravadas como uma "
  "'Semifinal' (8 jogos) e uma 'Final' (5 jogos, 4 clubes; varredura 'Final com jogos demais' e 'pódio x final')",
  "es 2015-16: 'Liguilla Postemporada de la Primera Rueda' (Everton), da Segunda Rueda (Puerto Montt) e a 'Final de la "
  "Liguilla por el 2º Ascenso' | SUGESTÃO: 'Apertura: Semifinal/Final', 'Clausura: Semifinal/Final' e 'Final da promoção'; "
  "mexer em: coleta/chi-2/wikipedia_jogos.py (prefixo do torneio)", "https://es.wikipedia.org/wiki/Primera_B_de_Chile_2015-16", "baixa")
# nao-e-erro
a("E clube (identidade)", "1983-1989", "General Velásquez",
  "Um só General Velásquez na chi-2, de San Vicente de Tagua Tagua (O'Higgins), como a chi-copa e a chi-3 de 2c8553c8 (a "
  "chi-copa tem à parte o 'General Velásquez de Puchuncaví', 2010). O banco ainda tem o clube em Puchuncaví (falta a "
  "recarga da chi-copa, pedida em 23/12)",
  "RSSSF chile83: 'General Velásquez ... (San Vicente de Tagua Tagua)' | certo no pacote", f"{R}chile83.html", "baixa", sit="nao-e-erro")
a("A campeão", "1974", "Santiago Morning", "Campeão Santiago Morning, vice Everton (a lista da RSSSF dá o Everton)",
  "en, pt e es: Santiago Morning campeão, Everton vice | certo", f"{EN} ; {PT} ; {ES}", "baixa", sit="nao-e-erro")
a("E clube (identidade)", "1960; 1963; 1981-1982; 1996-2005", "Green Cross de Santiago; Deportes Temuco; Naval de Talcahuano",
  "1960 e 1963 com o Green Cross de Santiago (a RSSSF e a es contam esses títulos no Deportes Temuco: '5 títulos'); Green Cross "
  "1981-1982 no Deportes Temuco; 'Deportes Talcahuano' (1996-2003) no Naval",
  "D-25 a (Green Cross de Santiago à parte até 1964, como na chi-1); es 'Deportes Talcahuano' e 'Deportes Naval' redirecionam "
  "para o artigo do Naval | certo", "https://es.wikipedia.org/wiki/Deportes_Talcahuano ; https://es.wikipedia.org/wiki/Club_de_Deportes_Green_Cross",
  "baixa", sit="nao-e-erro")
a("B rebaixados", "1983", "Colchagua; San Antonio Unido; Santiago Morning; Ñublense",
  "4 rebaixados em 1983 (a ficha es dá só Colchagua e Santiago Morning)",
  "RSSSF chile83: 'Relegated: Ñuble Unido, San Antonio Unido, Colchagua' e Santiago Morning 'Relegated' na tabela; Ñublense "
  "e Santiago Morning na chi-3 de 1984 | certo", f"{R}chile83.html", "baixa", sit="nao-e-erro")

out = Path(sys.argv[1]) / "achados_CHI2.csv"
with open(out, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for k, x in enumerate(A, 1):
        w.writerow([f"CHI2-{k:03d}", "chi-2"] + x)
print(out, len(A))
