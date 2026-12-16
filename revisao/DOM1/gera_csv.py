"""Revisão DOM1: grava os achados da 1ª revisão da dom-1 (16/12/2026) em <SCRATCH>/RC6/achados_DOM1.csv.
Uso (raiz): python -I revisao/DOM1/gera_csv.py <SCRATCH>"""
import csv, os, sys

S = sys.argv[1]
RS = 'https://www.rsssf.org/tablesd/'
TM = 'https://www.transfermarkt.com/liga-dominicana-de-futbol/gesamtspielplan/wettbewerb/DOM1/saison_id/<ano-1>'
ESW = 'https://es.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol_<ano>'
PDIV = 'https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Rep%C3%BAblica_Dominicana'
A = []


def a(item, edicao, clube, painel, fonte_diz, fonte, grav, sit='aberto'):
    A.append([item, edicao, clube, painel, fonte_diz, fonte, grav, 'coleta-concacaf', sit])


a('E clubes / A títulos', '2005; 2007; 2009; 2010; 2012/13; 2014', 'Jarabacoa FC',
  'um cadastro só "Jarabacoa FC" junta o Don Bosco/SDB Jarabacoa da Liga Mayor (2005 campeão do Nacional; 2007 4º, 2009 5º, '
  '2010 3º; vice em 2012/13 e 2014) com o Jarabacoa FC da LDF (2018 em diante). A coleta diz que "a Wikipédia (en) tem um artigo só"',
  'a Wikipédia en "Don Bosco Jarabacoa FC" abre com "Not to be confused with Jarabacoa FC": fundado em 1986, hoje nas ligas '
  'amadoras, e jogou contra o Jarabacoa FC sub-23 em 30/09/2026 (LDF 2da Expansión); a Wikipédia es: Jarabacoa FC "fundado en el año '
  '2017"; a RSSSF 2017 (Serie B) tem o Jarabacoa FC estreando no 2º nível; a Wikipédia es (Primera División) dá os vices de 2012-13 e '
  '2014 ao "SDB Jarabacoa". Pela D-29 a (2), clube novo = outro clube. Não há registro dessa identidade em decisoes-guilherme.md | '
  'SUGESTÃO: dois cadastros: "Don Bosco Jarabacoa" (Jarabacoa, Don Bosco, SDB Jarabacoa: 2005-2014; campeão 2005, vices 2012/13 e '
  '2014) e "Jarabacoa FC" (2018 em diante, sem título nem vice); escudo do Jarabacoa FC só da página dele no ogol (não da do Don Bosco); '
  'fonte: https://en.wikipedia.org/wiki/Don_Bosco_Jarabacoa_FC e https://es.wikipedia.org/wiki/Jarabacoa_FC; mexer em: '
  'coleta/dom-1/clubes_dom.py (REGRAS: Jarabacoa/Don Bosco/SDB Jarabacoa até 2014 -> Don Bosco Jarabacoa) e '
  'coleta/comum-concacaf/nomes_ogol.py ("dom-1": "Don Bosco" -> conferir a página). Pergunta ao Guilherme (DOM1-D1)',
  'https://en.wikipedia.org/wiki/Don_Bosco_Jarabacoa_FC ; https://es.wikipedia.org/wiki/Jarabacoa_FC ; ' + PDIV + ' ; ' + RS + 'domrep2017.html (Serie B 2017)',
  'alta')
a('B classificação (D-02)', '2019', 'Atlético San Cristóbal (República Dominicana); Jarabacoa FC; Atlántico FC; Universidad O&M',
  'a ordem do 3º ao 11º é só por pontos (3 Jarabacoa 35, 4 Vega Real 33, 5 Moca 31, 6 Atlético San Cristóbal 31, 7 Universidad O&M 24, '
  '8 Atlántico 24): as fases "Semifinal do Apertura/Clausura" e "Final do Apertura/Clausura" não estão em NIVEL_FASE e valem 0',
  'a D-02 manda a fase alcançada: o Atlético San Cristóbal foi finalista do Clausura (perdeu para o Cibao), Jarabacoa e Moca '
  'semifinalistas do Apertura, Vega Real e Atlántico do Clausura; a Universidad O&M não passou da fase de liga (RSSSF domrep2019, '
  'Apertura Playoff e Clausura Playoff) | SUGESTÃO: 3 Atlético San Cristóbal, 4 Jarabacoa FC, 5 Atlético Vega Real, 6 Moca FC (30, ver '
  'DOM1-003), 7 Atlántico FC, 8 Universidad O&M, 9 Delfines, 10 San Francisco, 11 Barcelona (o 3º do Pódio muda); fonte: '
  + RS + 'domrep2019.html; mexer em: coleta/dom-1/importar.py (NIVEL_FASE: "Semifinal do Apertura"/"Semifinal do Clausura": 4, '
  '"Final do Apertura"/"Final do Clausura": 5)', RS + 'domrep2019.html', 'alta')
a('B punição', '2019', 'Moca FC',
  'Moca FC 22 J 7-10-5 31 pts, ajuste 0; a ficha diz "Ajustes de pontos: nenhum"',
  'RSSSF: Clausura "8.Moca FC 10 3 5 2 9-10 13 [-1]" e "NB: Moca 1 point deducted for incidents at semifinal Apertura" (Tabla Anual 29 '
  '[-1]); a Wikipédia es 2019 também dá 13 no Clausura | SUGESTÃO: Moca FC 30 pts, ajuste_pontos -1, observação "1 ponto a menos por '
  'incidentes na semifinal do Apertura"; fonte: ' + RS + 'domrep2019.html ; mexer em: coleta/dom-1/importar.py (o ajuste da tabela '
  'publicada do Clausura se perde na soma da D-02: levar o [-1] para a classificação final)', RS + 'domrep2019.html ; ' + ESW.replace('<ano>', '2019'),
  'media')
a('B rebaixados', '2025/26', 'Atlético San Cristóbal (República Dominicana)',
  '10º, situação vazia, sem observação na linha (a exclusão só está na observação do relatório)',
  'RSSSF domrep2025: "NB: Atlético San Cristóbal excluded by FIFA for match fixing" (os jogos que faltavam dados 3-0 aos adversários) e '
  'domrep2027: "Atlético San Cristóbal expelled"; Wikipédia en (LDF): "Atlético San Cristóbal was relegated to the LDF Expansión during '
  'the 2025-26 season", e a lista de clubes de 2026/27 o põe na 2da División | SUGESTÃO: situação "rebaixado" com a observação '
  '"excluído pela FIFA (manipulação de resultados) e rebaixado à LDF Expansión" (não aparece na tela, que não mostra rebaixado); '
  'fonte: ' + RS + 'domrep2025.html ; mexer em: coleta/dom-1/explicacoes.py (REBAIXADOS_OUTRAS_FONTES["2025/26"])',
  RS + 'domrep2025.html ; ' + RS + 'domrep2027.html ; https://en.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol', 'alta')
a('E clubes', '1991; 1992; 1994 (e 2007, 2016)', 'Bancredicard; Barcelona Atlético',
  'Bancredicard (campeão 1991, 1992 e 1994) e Barcelona Atlético (2007 e 2016) são dois cadastros',
  'Wikipédia es "CBA Santo Domingo Fútbol Club": "fundado en marzo de 1989 ... El club se llamaría Bancredicard FC ... en 2004, al '
  'desaparecer Bancrédito ... se cambiaría su nombre a Club Barcelona Atlético (CBA)"; a Primera División es dá ao CBA Santo Domingo os '
  'títulos de 1991, 1992, 1994 e 2007. Pela D-29 a (3), troca de nome na mesma cidade = mesmo clube | SUGESTÃO: um cadastro só '
  '"Barcelona Atlético" com o nome de época "Bancredicard" até 2003 (5 títulos); fonte: '
  'https://es.wikipedia.org/wiki/CBA_Santo_Domingo_F%C3%BAtbol_Club ; mexer em: coleta/dom-1/clubes_dom.py (REGRAS). Pergunta ao '
  'Guilherme (DOM1-D2)', 'https://es.wikipedia.org/wiki/CBA_Santo_Domingo_F%C3%BAtbol_Club ; ' + PDIV, 'media')
a('E clubes', '2005; 2006; 2007', 'Delfines del Este',
  '"La Romana" do Nacional de 2005, da seleção provincial de 2006 e da Liga Mayor 2007 (8º) está no cadastro do Delfines del Este, '
  'e o jogo de 2005 aparece como "Bayaguana x Delfines del Este" (04/09/2005)',
  'a RSSSF só liga o Romana FC de 2014 ao Delfines ("Romana FC were renamed Delfines del Este", domrep2015); a Wikipédia es: Delfines '
  'del Este "fundado en el año 2014 ... se estableció en 2014 después de que la FDF anunciara la creación de una liga profesional" | '
  'SUGESTÃO: "La Romana" de 2005 a 2007 num cadastro à parte (sem fonte de continuidade, como Puerto Plata x Atlântico); 2014 (La '
  'Romana = Romana FC) segue no Delfines; fonte: https://es.wikipedia.org/wiki/Delfines_del_Este_FC ; mexer em: coleta/dom-1/clubes_dom.py '
  '(REGRAS: "La Romana" até 2007). Pergunta ao Guilherme (DOM1-D3)',
  'https://es.wikipedia.org/wiki/Delfines_del_Este_FC ; ' + RS + 'domrep2015.html', 'media')
a('E clubes / A vice', '2006', 'San Cristóbal FC (República Dominicana); La Vega',
  '2006 (Torneo Nacional Superior, por províncias): o vice "San Cristóbal" está no cadastro do clube San Cristóbal FC (campeão de '
  '1993), e La Romana, Puerto Plata, Bayaguana, Salcedo e Castillo também nos clubes; La Vega, Santiago, Azua, Nagua e outros ficaram '
  'com o nome da página. A docstring de clubes_dom.py diz que em 2005 e 2006 as equipes das províncias "ficam com o nome da página"',
  'RSSSF domrep07: as zonas de 2006 são de províncias ("Zona Surcentral: Distrito Nacional, San Cristóbal, ... Azua"); a Wikipédia en '
  '(Primera División) dá o título de 2006 ao "Domingo Savio (La Vega)" | SUGESTÃO: em 2006, todas as equipes com o nome da página '
  '(San Cristóbal, La Romana, Puerto Plata, Bayaguana, Salcedo, Castillo) como seleções provinciais, sem ligar a clube; o campeão '
  '"La Vega" fica como está, com nota da divergência da en; fonte: ' + RS + 'domrep07.html ; mexer em: coleta/dom-1/clubes_dom.py '
  '(REGRAS com ano 2006). Pergunta ao Guilherme (DOM1-D4)',
  RS + 'domrep07.html ; https://en.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Republica_Dominicana', 'media')
a('C jogos (mando)', '2015; 2016; 2018; 2023; 2024', '(12 jogos)',
  'mando da RSSSF em 12 jogos (lista em revisao/DOM1/casos.txt): 2015-03-08 Bauger 0-0 Moca; 2015-05-17 Moca 2-3 Bauger; 2016-05-28 '
  'Cibao 1-1 Moca; 2016-06-19 Pantoja 1-1 Moca; 2018-04-15 U. O&M 3-2 Pantoja; 2018-05-27 Pantoja 2-3 San Francisco; 2018-09-26 '
  'U. O&M 0-1 San Francisco; 2023-04-12 Pantoja 1-1 Vega Real; 2023-08-05 Atlántico 1-1 Cibao; 2023-08-12 Pantoja 0-0 Moca; '
  '2023-09-23 Moca 1-0 Pantoja; 2024-03-09 Moca 1-2 U. O&M',
  'o transfermarkt inverte os 12; a Wikipédia es inverte 9 (com o estádio do mandante: Moca x Bauger no Bragaña García, casa do Moca); '
  'em 7 a própria página fica com o mesmo mando duas vezes na fase (varredura). Em 2016 o Moca jogou como mandante no estádio do '
  'Cibao/Vega Real (Wikipédia es Moca FC) | SUGESTÃO: inverter mandante e visitante (e o placar) nos 11 com 2 provas; o de 2018-09-26 '
  'só com o transfermarkt (a conferir); fonte: ' + TM + ' e ' + ESW + '; mexer em: coleta/dom-1/explicacoes.py (CORRIGE, chave '
  '(temporada, "domrepAAAA:linha") de casos.txt)', TM + ' ; ' + ESW, 'media')
a('C datas', '2018; 2024', '(4 jogos)',
  '2018 Fase final rodada 2: Atlético San Francisco 0-1 Atlético Vega Real sem data e Atlético Pantoja 2-2 Moca FC em 2018-09-17; '
  '2024 rodada 10: Atlético Pantoja 1-2 Cibao FC e Atlético Vega Real 0-0 Moca FC em 2024-05-04',
  'a página da RSSSF escreve "{Sep 16]", "{Sep 18]" (domrep2018) e "{May 5]" (domrep2024) com chave no lugar do colchete, e o leitor '
  'não reconhece a data (o jogo herda a de cima ou fica sem). Transfermarkt: 16/09/2018 e 05/05/2024; Wikipédia es 2024: 5 de mayo | '
  'SUGESTÃO: 2018-09-16, 2018-09-18, 2024-05-05, 2024-05-05; fonte: ' + RS + 'domrep2018.html e ' + RS + 'domrep2024.html; mexer em: '
  'coleta/dom-1/explicacoes.py (CONSERTA_TEXTO: "{" -> "[" nas linhas domrep2018:313, 317 e domrep2024:113 do texto; ou o leitor comum '
  'rsssf_concacaf aceitar "{")', RS + 'domrep2018.html ; ' + RS + 'domrep2024.html ; ' + TM, 'media')
a('A vice', '2001/02; 2004/05', '(Moca FC)',
  'edições só com o campeão (Baninter em 2001/02, Atlético Pantoja em 2004/05), sem vice',
  'Wikipédia es (Primera División, tabela de campeões da Liga Mayor): 2001-02 Baninter Jarabacoa, subcampeón Moca FC; 2004-05 Deportivo '
  'Pantoja, subcampeón Moca FC (a RSSSF não dá vice) | SUGESTÃO: vice Moca FC nas duas, com a fonte "Wikipédia es" e nota "vice só na '
  'Wikipédia"; fonte: ' + PDIV + ' ; mexer em: coleta/dom-1/importar.py (VICES, que hoje só tem 1994)', PDIV, 'media')
a('D artilheiros', '2001/02 a 2025/26', '',
  '0 edições com artilheiro (TOPS vazio em importar.py)',
  'a Wikipédia es (LDF, "Campeones de la LDF") dá o artilheiro das 11 edições da LDF: 2015 Jonathan Faña (Bauger) 17; 2016 Anderson '
  'Arias (Barcelona Atlético) 11; 2017 Armando Maita (Pantoja) 11; 2018 Fredys Arrieta (Atlético San Francisco) 18; 2019 Pablo Marisi '
  '(Pantoja) 13; 2020 Daniel Jamesley (U. O&M) 7; 2021 Juan David Díaz (Pantoja) 18; 2022 Gustavo Azcona (Moca) 14; 2023 Leonardo '
  'Becerra (Atlántico) 18; 2024 Rivaldo Correa (Cibao) e Luis Espinal (Pantoja) 21; 2025-26 Daniel Jamesley (Salcedo) 26; a Wikipédia en '
  '(Primera División) dá 7 da Liga Mayor: 2001-02 Oscar Mejía (Baninter) 11, 2004-05 Jonathan Faña (Don Bosco Moca) 20, 2007 Wilson '
  'Sarilux (San Cristóbal) 18, 2009 Manuel Pérez (Pantoja) 10, 2011-12 Kens Germain (Barcelona) 9, 2012-13 Abiorix Valenzuela (San '
  'Cristóbal) 12, 2013-14 Alexandre Boucicaut (San Cristóbal) 9 | SUGESTÃO: TOPS com essas listas (fonte de cada uma; a en é fraca, '
  'só com nota); fonte: https://es.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol e '
  'https://en.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Republica_Dominicana ; mexer em: coleta/dom-1/importar.py (TOPS, TOPS_FONTE)',
  'https://es.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol ; https://en.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Republica_Dominicana', 'media')
a('A títulos', '1975; 1984', 'Moca FC',
  'Moca FC campeão de 1975 e 1984 (lista da RSSSF), sem nota',
  'a própria lista da RSSSF diz "Moca, who finished 4th in 1972, 2nd in 1973 and 3rd in 1975"; a Wikipédia en (Primera División) dá 1975 '
  'e 1984 como "Unknown"; a Wikipédia es (Moca FC) conta os dois nos 13 títulos | SUGESTÃO: manter (a lista e a contagem de 13 '
  'batem), com a observação na edição de 1975 "a RSSSF também diz que o Moca foi 3º em 1975"; fonte: ' + RS + 'domrepchamp.html ; '
  'mexer em: coleta/dom-1/explicacoes.py (EXPLICACOES["1975"])', RS + 'domrepchamp.html ; https://en.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Republica_Dominicana', 'baixa')
a('B classificação (fonte)', '2020', 'Cibao FC; Atlántico FC; Atlético Vega Real; Jarabacoa FC',
  'fonte "calculada (soma dos jogos: o clube não está na tabela publicada)" nos 4 da Zona Norte; tabelas_publicadas só tem a Zona Sur',
  'a página tem as duas tabelas finais ("Final Tables: Zona Norte ... Zona Sur"); os números do pacote estão certos (iguais à Wikipédia '
  'es 2020) | SUGESTÃO: guardar as duas tabelas e a fonte "RSSSF (domrep2020 + jogos da fase final)" nos oito; fonte: ' + RS +
  'domrep2020.html ; mexer em: coleta/dom-1/ler_rsssf.py (tabelas_texto: duas tabelas seguidas debaixo de um "Final Tables:")',
  RS + 'domrep2020.html', 'baixa')
a('B tabelas publicadas', '2018; 2021 a 2025/26', '',
  'tabelas_publicadas.csv: a tabela da liguilla (6 clubes, 5, 10 ou 15 J) com fase "Primeira fase"; a coluna grupo com o título da '
  'tabela ("Final Table", "Table")',
  'na página é a tabela da "Liguilla" (fase "Fase final" no partidas.csv) | SUGESTÃO: fase "Fase final" nessas tabelas e grupo vazio '
  'quando não há grupo; fonte: ' + RS + 'domrep2021.html ; mexer em: coleta/dom-1/ler_rsssf.py (tabelas_texto, fase da tabela)',
  RS + 'domrep2021.html', 'baixa')
a('F ficha', '2007; 2010; 2011/12; 2015; 2024', '',
  'a ficha (seção 3) diz "Edições com menos jogos que o esperado: 2007 (81 de 80), 2010 (84 de 79) ..." (são jogos a mais: não jogados, '
  'abandonados e repetidos); e, no commit da9789de, a docstring do baixar_rsssf.py e a seção 10 da ficha dizem "1ª divisão da '
  'Nicarágua" (a cópia de trabalho da coleta já troca para República Dominicana, sem commit)',
  'conferencia.csv: jogos > jogos_esperados nessas cinco | SUGESTÃO: rótulo "Edições com número de jogos diferente do esperado" e '
  'rodar o documentar.py de novo; mexer em: coleta/comum-concacaf/documentar.py (seção 3, "incompletas")',
  'data/coleta/dom-1/pacote/conferencia.csv ; coleta/comum-concacaf/documentacao/dom-1.md', 'baixa')
a('E clubes', '1994; 2001/02; 2002/03', 'Baninter',
  'Baninter (Jarabacoa; vice 1994, campeão da Liga Mayor 2001/02 e 2002/03) separado do clube de Jarabacoa da Liga Mayor de 2004/05 em '
  'diante ("sem fonte de continuidade")',
  'a Wikipédia es (Primera División, "Títulos por equipo") dá os títulos de 2001-02 e 2002-03 ao "SDB Jarabacoa"; o banco Baninter quebrou '
  'em 2003 e em 2004/05 a Liga Mayor tem um "Jarabacoa" (rebaixado, nota da lista da RSSSF); contra: a Wikipédia en (Don Bosco Jarabacoa) '
  'diz que o clube "won its first title in 2005" | SUGESTÃO: decisão do Guilherme; rec.: separado até uma 2ª fonte (só a es, sem '
  'citação); se juntar, Baninter = nome de época do Don Bosco Jarabacoa (DOM1-001); fonte: ' + PDIV + ' ; mexer em: '
  'coleta/dom-1/clubes_dom.py. Pergunta ao Guilherme (DOM1-D5)', PDIV + ' ; https://en.wikipedia.org/wiki/Don_Bosco_Jarabacoa_FC', 'baixa')
a('E clubes', '2005; 2006 x 2025/26', 'Salcedo; Salcedo FC',
  'Salcedo (2005-2006) e Salcedo FC (campeão 2025/26) separados "sem fonte de continuidade"',
  'a Wikipédia es (LDF, Equipos participantes) dá ao Salcedo FC a fundação em 1992; o Salcedo de 2005 jogou um Nacional de clubes '
  '(o de 2006 era de províncias) | SUGESTÃO: decisão do Guilherme; rec.: manter separado (a data de fundação sozinha não prova que o '
  'Salcedo de 2005 é o Salcedo FC); fonte: https://es.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol ; mexer em: '
  'coleta/dom-1/clubes_dom.py', 'https://es.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol', 'baixa')
a('E escudos', '2018 a 2025/26', 'Jarabacoa FC',
  'clubes.csv: nomes_fonte "ogol:Don Bosco:2023-2026" e "ogol:Jarabacoa  FC:2018-2022" (com dois espaços) para o Jarabacoa FC; '
  'nomes_ogol.py: "Don Bosco" -> "Jarabacoa FC"',
  'o Don Bosco Jarabacoa é outro clube (DOM1-001): o escudo baixado pelo nome "Don Bosco" pode ser o dele | SUGESTÃO: baixar o escudo '
  'do Jarabacoa FC pela página "Jarabacoa FC" do ogol e conferir na folha de escudos; mexer em: coleta/comum-concacaf/nomes_ogol.py '
  '("dom-1")', 'coleta/comum-concacaf/nomes_ogol.py ; data/coleta/dom-1/pacote/clubes.csv', 'baixa')
# não é erro
a('E clubes', '1975-1999; 2010; 2012/13; 2014', 'Moca FC',
  'Don Bosco (Moca) = FC Don Bosco (Moca) = Moca FC (13 títulos)',
  'a Wikipédia es (Moca FC): fundado em 1971 pelo padre do Centro Juvenil Don Bosco de Moca; "Palmarés: 13 — 1975, 1976, 1977, 1978, 1984, '
  '1985, 1986, 1987, 1995, 1999, 2010, 2012–13 y 2014"; a Primera División es também (Moca FC 13). D-29 a (3). Não há registro em '
  'decisoes-guilherme.md: a "opção A" do Guilherme está só no COMECE-AQUI da coleta (seção das decisões de escopo)',
  'https://es.wikipedia.org/wiki/Moca_FC ; ' + PDIV, 'media', 'nao-e-erro')
a('E clubes', 'várias', 'Atlético Pantoja; Barcelona Atlético; Atlético San Cristóbal; Atlético Vega Real; Atlántico FC; Inter RD',
  'CD/Deportivo/Atlético Pantoja juntos; Barcelona FC = Barcelona Atlético; separados San Cristóbal FC x Atlético San Cristóbal, '
  'Domingo Savio x Atlético Vega Real, Puerto Plata x Atlántico FC, Bayaguana x Inter RD',
  'Wikipédia es: CA Pantoja com os títulos de 2000-01, 2004-05, 2009 e 2011-12; Atlético San Cristóbal "fundado en 2015", Atlético Vega '
  'Real "fundado en el año 2014", Atlántico FC 2015 (tabela de equipes da LDF): clubes novos, separados pela D-29 a (2)',
  'https://es.wikipedia.org/wiki/Club_Atl%C3%A9tico_Pantoja ; https://es.wikipedia.org/wiki/Club_Atl%C3%A9tico_San_Crist%C3%B3bal_(Rep%C3%BAblica_Dominicana) ; '
  'https://es.wikipedia.org/wiki/Atl%C3%A9tico_Vega_Real', 'media', 'nao-e-erro')
a('A campeões e vices', 'todas', '',
  '48 campeões e 21 vices',
  'LDF 2015-2025/26: os 11 campeões, vices e placares das finais = Wikipédia es ("Campeones de la LDF"); Liga Mayor 2001/02-2014: os 9 '
  'campeões e os vices de 2007, 2009, 2010 (DOSA-La Vega = Domingo Savio) e 2011/12 = Primera División es; Nacional 1970-2000/01: '
  'campeões = "Títulos por equipo" da es (Bancredicard ali como CBA: DOM1-005). 2012/13 e 2014: vice SDB Jarabacoa (DOM1-001)',
  ESW.replace('<ano>', '') + ' ; ' + PDIV, 'alta', 'nao-e-erro')
a('C jogos e B tabelas', '2015-2025/26', '',
  'jogos e tabelas da LDF',
  'transfermarkt (DOM1, liguilla DO1P, playoff DOMP; 2019 não abre): 1.014 jogos casados, 0 placares diferentes, 12 mandos (DOM1-008), '
  'datas iguais ou +1 dia (fuso do transfermarkt) em 999; Wikipédia es: 686 jogos casados (2015-2017, 2023-2025/26), 668 iguais; as '
  'diferenças de placar e data são erro da Wikipédia (o transfermarkt fica com o pacote); 26 tabelas, 17 iguais, as outras 9 com erro da '
  'Wikipédia (2021 e 2022: o transfermarkt bate com o pacote; 2023: a Wikipédia não conta o 3º lugar) fora o Moca 2019 (DOM1-003). '
  'Saídas: revisao/DOM1/comparar_tm.txt e comparar_eswiki.txt',
  TM + ' ; ' + ESW, 'media', 'nao-e-erro')
a('B rebaixados (código comum)', 'todas', '',
  '0 rebaixados; nenhuma fase "Desempate"',
  'os defeitos abertos de rebaixados_do_ano() (RC5-107 a 110, 114: frase negada e leitura além do trecho) e de d02() (RC5-111, 113: '
  'grupo "Desempate" fora da soma) não aparecem na dom-1: a frase "bottom-2 theoretically relegated to the second level, should that be '
  'created" (2015, 2016) não marcou ninguém e não há fase de desempate. A LDF não tem rebaixamento até 2025/26 (Wikipédia en: '
  '"relegation: None"); só falta o caso DOM1-004', RS + 'domrep2015.html ; https://en.wikipedia.org/wiki/Liga_Dominicana_de_F%C3%BAtbol', 'media', 'nao-e-erro')
a('C datas', '2023', 'Atlántico FC; Atlético Pantoja',
  'disputa do 3º lugar de 2023 em 2024-03-03, depois da final (2023-10-29): a varredura acusa "data fora dos anos da edição"',
  'a RSSSF ("Third Place Match [Mar 3, 2024; Estadio Leonel Placido]") e a Wikipédia es 2023 ("3 de marzo de 2024") dão a mesma data',
  RS + 'domrep2023.html ; ' + ESW.replace('<ano>', '2023'), 'baixa', 'nao-e-erro')

os.makedirs(os.path.join(S, 'RC6'), exist_ok=True)
with open(os.path.join(S, 'RC6', 'achados_DOM1.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
                'quem_corrige', 'situacao'])
    for k, (item, ed, cl, pa, fd, fo, g, q, s) in enumerate(A, 1):
        w.writerow([f'DOM1-{k:03d}', 'dom-1', item, ed, cl, pa, fd, fo, g, q, s])
from collections import Counter
print(len(A), Counter((x[6], x[8]) for x in A))
