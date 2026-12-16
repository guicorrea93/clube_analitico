"""RC6 / SA4: grava SCRATCH/RC6/reconf_SA4.csv e novos_SA4.csv. Uso: python revisao/RC6/SA4/gerar_saidas.py <SCRATCH>"""
import collections, csv, sys

S = sys.argv[1]
F = "banco/site: falta recarga"
P2 = "banco/site: falta recarga (par-2 fora do site)"
R = [
("ARGCOPA-003", "corrigido", f"os 25 placares diferentes da ESPN decididos com a Wikipédia es: col-copa 2014 Santa Fe 2-2 Quindío e 2020 Santa Fe 0-0 América (pên. 3-4) e chi-copa 2019/20 Palestino x Santiago Morning W.O. 0-3 no pacote; 20 ficam (es = pacote); 5 seguem sem 3ª fonte, listados no recado (arg-copa 2018/19 Nueva Chicago x Central Córdoba, 2022 Tigre x Los Andes; chi-copa 2021 Cauquenes x Fernández Vial, 2023 Colo Colo x Magallanes; col-copa 2018 Bucaramanga x Huila); {F}"),
("CHICOPA-003", "corrigido", f"2023 Liga Universitaria 1-1 Bories com pên. 2-4; 2011 rodadas 1-3 na fase 'Fase de pontos' (liga, fases.csv ordem 4); 2012/13 e 1974-1989 já feitos; {F}"),
("PARCOPA-003", "corrigido", f"2019 'rsssf:3 de Februero FBC:2019' agora no 3 de Febrero de Asunción (clubes.csv); o 3 de Febrero (CDE) fica com 2 jogos em 2019 (eram 3); 2024 e 2021 já feitos; {F}"),
("VENCOPA-001", "corrigido", f"2011-2014 e 2016: a ida da Primeira fase sem a data do título (2011: nenhum jogo da 1ª fase com data); voltas de 2007-2009 e 2018 com data; as 3 datas fora da edição saíram (RC5-031); varredura: nenhum clube com 2 jogos no dia em 2007-2016; {F}"),
("BOL1-001", "corrigido", f"1994: os 2 jogos da Final do Apertura, o jogo extra e Ciclón x Always Ready sem data (eram 22/05/1994); classificação de 12 e fases já feitas; o jogo repetido de 22/05 saiu da varredura; {F}"),
("BOL1-002", "corrigido", f"1982: vice Jorge Wilstermann (finalista) com 'a FBF deu o subcampeonato a Blooming (Wikipédia em espanhol)' na edição e na linha do vice, e a briga de datas (es 12/16 e 19/23/12 x RSSSF 2/6 e 19/23/12) na observação da edição; D-54 aplicada: sim; {F}"),
("BOL1-010", "aberto", "notas do subcampeón da FBF em 1982 e 1983 (Blooming), 1985, 1991 e 1997: feitas; faltam 1981 (The Strongest) e 1984 (Oriente Petrolero), que a coleta disse ter feito (pedidos-sulamerica.md, 11/12), mas o edicoes.csv e a linha do vice de 1981 e 1984 saem sem nota (edições sem jogos; a lista es_campeoes.txt l.1333 e 1337 traz os dois); D-54 aplicada: parcial; no ar: sim"),
("BOL1-012", "corrigido", f"2010 Apertura Cristian Díaz 18 (Wikipédia es/en e StatsCrew); nenhum 'Adbiel' no pacote (gols e artilheiros); {F}"),
("BOL1-013", "aberto", "a coleta deixou aberto: falta 3ª fonte para os 63 placares x ESPN (pacote igual); não procurei (63 jogos, fora dos 10 min); no ar: sim"),
("VEN1-001", "corrigido", f"2021: Primeira fase com grupos Central, Occidental e Oriental (84 jogos cada; fases.csv 'grupos', 3); Hexagonal B e Final já feitos; {F}"),
("VEN1-007", "aberto", "pacote igual (1991/92 Vogler 22, 1995/96 Dolgetta 22, 2022 Viveros 21, 2023 Luifer 18); 3ª fonte achada em ~3 min (busca): StatsCrew dá 21 para Viveros em 2022 (= pacote; FBref 18 só na fase de liga, = es) e 17 para Luifer Hernández em 2023 (= es; pacote 18): https://www.statscrew.com/worldfootball/stats/p-viverkev001 ; https://www.statscrew.com/worldfootball/stats/p-hernalui001 ; 1991/92 e 1995/96 sem 3ª fonte; no ar: sim"),
("VEN1-009", "corrigido", f"1986 explicado em explicacoes.py (a Wikipédia es dá Marítimo 3-1 Estudiantes em 13/04; fica a RSSSF, cuja tabela fecha); 1957 fica a RSSSF; {F}"),
("ARG2-001", "corrigido", f"1970: campeão Ferro Carril Oeste, vice Almirante Brown; Morón 8º com a nota '1º da fase regular (30 rodadas); o título foi decidido no grupo final (D-26)' na linha e na edição; D-26 aplicada: sim; {F}"),
("ARG2-012", "aberto", "a coleta deixou aberto: falta 3ª fonte para os 32 placares e 104 datas da amostra (pacote igual); não procurei (lista grande); no ar: sim"),
("ARG2-013", "aberto", "sem 2026: a final do reducido é em 19/12/2026 (a coleta espera o fim); D-30 aplicada: não (edição ainda não terminou); no ar: sim"),
("COL2-003", "corrigido", f"2026-I (Envigado, vice Real Cartagena) e 2026-II (Deportes Quindío, vice Boca Juniors de Cali), 146 jogos cada, classificação de 16; mas o repechaje do 2º acesso (04 e 08/12/2026, Envigado x Real Cartagena) ficou fora: achado novo SA4-N02; D-30 aplicada: sim; {F}"),
("COL2-004", "corrigido", f"Orsomarso em Yumbo (Valle del Cauca), pela Wikipédia es 2026; '|' fora dos nomes e Expreso Rojo, Real Cundinamarca, Real Santander já feitos; nenhum clube do col-2 sem cidade; {F}"),
("ECU2-003", "corrigido", f"1988: campeão e 1º '9 de Octubre de Manta' com a nota 'a franquia virou o Delfín em 1989 (outro clube, cessão de vaga); a lista da RSSSF dá o título ao Delfín, que fica com 2 títulos da Segunda (D-29 f)' na edição e na linha do campeão; D-29 f aplicada: sim; {F}"),
("ECU2-005", "aberto", "a coleta deixou aberto: falta 3ª fonte; pacote igual (Deportivo Azogues 0-0 Imbabura, 28/06/2009); tentei ~4 min (busca; besoccer deu 406) sem achar o jogo; no ar: sim"),
("ECU2-006", "aberto", "Atlético Vinotinto em Quito (Pichincha): feito; seguem sem cidade 5: Abdón Calderón, El Globo, Estudiantes del Guayas, Palestino e San Pedro (a coleta: sem fonte); no ar: sim"),
("RC5-029", "corrigido", f"1969: vice Valencia FC (2º), Deportivo Italia 3º; a ordem da tabela da venez69 (Italia 2º pelo goal average) na observação da linha do vice; {F}"),
("RC5-030", "corrigido", f"2020: 4 fases: 'Apertura' (liga, 54 jogos, anulado), 'Primeira fase' (grupos A 72 e B 57), 'Disputa do 3º lugar' (Caracas 0-1 Lara) e 'Final' (La Guaira 2-0 Táchira, 15/12); nenhum jogo de jan-mar com grupo; classificação igual à de 773deb0b; {F}"),
("RC5-031", "corrigido", f"ven-copa: final de 2009 (Trujillanos x Caracas, 02 e 16/04/2008) e 2017 Atlético Venezuela x Estudiantes (06/09/2015) agora sem data; nenhuma data fora da edição na ven-copa; {F}"),
("RC5-032", "corrigido", f"2025 na ordem de 2024: Apertura, Liguillas do Apertura, Final do Apertura, Clausura, Liguillas do Clausura, Final do Clausura, Final; {F}"),
("RC5-033", "corrigido", f"arg-2 1998/99: Reducido por perna de 27/05 a 24/07/1999 (1ª fase 27/05 e 03/06, quartas 25 e 29/06...), 2 jogos sem data; 1999/00 de 01/06 a 16/07/2000; saíram os 40 jogos repetidos e 54 casos de 2 jogos no dia; {F}"),
("RC5-034", "corrigido", f"24 jogos '(Forfeit)' com resultado_especial 'awd' (1966 2, 1967 1, 1973 15, 1974, 1978, 1979, 1982, 1985 2); nenhum '(Forfeit)' sem marca; {F}"),
("RC5-035", "corrigido", f"uru-2 1953: vice Progreso (2º do triangular da RSSSF: Miramar 3, Progreso 2, Sud América 1) com a versão da Wikipédia es (Sud América 2º) na observação da linha; critério da coleta, sem D-xx; {F}"),
("PAR2-001", "corrigido", f"1929 (C.A.L.T. = Atlético Corrales), 1930, 1931 e 1937 pelas listas, com a versão da parahist na observação de cada edição (a de 1931 cita 1932 Atlético Tembetary; 1937 'não houve Intermedia'); D-68 aplicada: sim; {P2}"),
("PAR2-002", "corrigido", f"rebaixados pela Wikipédia es: 2000 Sport Barrio Guaraní e 12 de Octubre SD; 2001 CP PF, Rubio Ñu, Oriental, Tembetary; 2002 + Olimpia de Itá; 2009 Benjamín Aceval e Silvio Pettirossi; 2015 Tacuary, Carapeguá, 12 de Octubre; 2016 + Cristóbal Colón; 2017; 2019 + R.I. 3 Corrales; 2021 a 2025: todos os do achado no pacote; {P2}"),
("PAR2-003", "corrigido", f"2008: só Presidente Hayes rebaixado; Fernando de la Mora 9º sem marca (regra 'relegated', não casa 'Relegation Playoff'); {P2}"),
("PAR2-004", "corrigido", f"2013 pela tabela (Trinidense 3º 49, Tacuary 4º, Sport Colombia 5º, Independiente CG 6º 47, River 13º 33 com 30 J, San Lorenzo 14º, Martín Ledesma 15º; conferência 239 de 240 jogos); 2015 Fernando de la Mora 4º 47; {P2}"),
("PAR2-005", "aberto", "ordem pela última fase feita: 2000 os 10 da fase final na ordem da RSSSF (Libertad, Sport Colombia, Tacuary, Oriental, Iteño, 2 de Mayo...) e depois os 6; 2001 Recoleta, Sport Colombia, Nacional, 3 de Febrero, Resistencia, Presidente Hayes; 2003 3 de Febrero, General Caballero, Cerro Corá, River; 1999 Universal, Nacional, Sport Colombia, Iteño; falta 1999 pela tabela da liguilla (para99:434-437, 5 J: 13, 9, 6 e 1 pts), como a sugestão pedia ('como a de 1981'): o pacote segue com J=1 e 3/3/0/0 pontos (só os 2 jogos lidos); no ar: não (fora do site)"),
("PAR2-006", "corrigido", f"desempates fora da soma: 2002 Olimpia de Itá e River 26 J; 2003 CP PF e Colegiales 22 J; 2011 CP PF e Carapeguá 26 J; 2014 San Lorenzo e Santaní 30 J 57; 2016 Ovetense 30 J 38 e Cristóbal Colón 30 J 34; 2018 San Lorenzo e FdlM 30 J 51; {P2}"),
("PAR2-007", "corrigido", f"2018 'Primeira fase' e 2019 'Fase única' do tipo liga, nenhum jogo com grupo (eram A/B ao acaso); {P2}"),
("PAR2-008", "corrigido", f"2015-09-26 Fernando de la Mora 2-0 Sport Colombia (Soccerway; explicado no relatório); FdlM 4º 47; {P2}"),
("PAR2-009", "corrigido", f"2011 rodada 19 Cerro Porteño PF x Deportivo Capiatá como awd, observação 'pontos para o Deportivo Capiatá (decisão fora de campo); placar em campo 2-1'; ajuste de pontos de 2011 zerado (Capiatá 12-8-6); {P2}"),
("PAR2-010", "corrigido", f"os 4 pelo Soccerway: 2011 Colegiales 1-0 FdlM, 2012 General Díaz 0-0 Paranaense, 2014 San Lorenzo 1-2 Trinidense, 2023 Sol de América 2-1 Atyrá; 2011 Colegiales 7º; {P2}"),
("PAR2-011", "corrigido", f"2014 rodada 24 em 2014-09-14 (4 jogos; era 14/08); 2012 rodada 28 em 2012-09-29 e 3 de Febrero x Sportivo Iteño em 2012-09-16; 2012 sem datas vazias (eram 9); {P2}"),
("PAR2-012", "corrigido", f"2026: 240 jogos (04/04 a 26/10/2026), campeão Deportivo Santaní (60), vice General Caballero JLM (57), rebaixados Fernando de la Mora, 3 de Noviembre e Tacuary; clube novo 3 de Noviembre sem cidade (SA4-N01); D-30 aplicada: sim; {P2}"),
("PAR2-013", "corrigido", f"2017 Ovetense 30 J 10-12-8 42-39 42, ajuste 0, fonte RSSSF (para2017); {P2}"),
("PAR2-014", "corrigido", f"artilheiros da lista 'Topscorers' da RSSSF: 2004 Fatecha 11, 2007 Ovelar 14, 2008 Victor Gómez 10, 2009 Osvaldo Duarte 11 (e 2000, 2010); {P2}"),
("PAR2-015", "corrigido", f"1923 campeão General Caballero (Zeballos Cué) com 'lista:Deportivo Meilicke:1923' nos nomes e a nota na edição; C.A.L.T. = Atlético Corrales na par-2 (1929) e na par-1 (rsssf:C.A.L.T.:1935); D-29 a aplicada: sim; {P2}"),
("PAR2-016", "corrigido", f"1917 vice Cerro Porteño (reservas) com a final da parahist na observação; 1940, 1954, 1967 e 1977 sem vice, com os nomes da lista na observação; D-69 aplicada: sim; {P2}"),
("PAR2-017", "corrigido", f"12 de Octubre de Santo Domingo em Asunción/Asunción (par-2 e par-copa); {P2}"),
("PAR2-018", "corrigido", f"2002 e 2003: 'Desempate do rebaixamento' antes de 'Desempate da promoção' (fases.csv ordem 5/6 e 3/4); {P2}"),
("PAR2-019", "corrigido", f"2024 Guaireña -3 com a observação 'sem motivo nas fontes achadas (Wikipédia, futbol24, ABC Color)': motivo não achado, a busca está registrada; {P2}"),
("PAR2-020", "aberto", "ficam os placares da Wikipédia (D-13), listados no relatório em 2012 (4), 2014 (2) e 2015 (3); faltam na lista 2013 General Caballero 0-3 Sport Colombia (Soccerway 0-2) e 2025 Independiente CG 1-2 Capiatá em 23/06 (transfermarkt 25/06); 3ª fonte (ABC Color/Última Hora) não buscada; no ar: não (fora do site)"),
("PAR2-021", "corrigido", f"tabelas da RSSSF de 2012, 2013, 2014 e 2017 em tabelas_publicadas (16 linhas cada, além das da Wikipédia); R.I. 3 Corrales lido em 2018 (11º) e 2019 (13º) nas duas fontes; {P2}"),
]
N = [
("SA4-N01", "par-2", "E cidade", "2026", "3 de Noviembre",
 "pacote: '3 de Noviembre' (clube novo da edição 2026, rebaixado) sem região e sem cidade no clubes.csv da par-2 (e da par-copa, 'rsssf:3 de Novembre:2023')",
 "Wikipédia es División Intermedia 2026 (data/coleta/par-2/wikipedia/es_2026.txt l.25: '[[Club 3 de Noviembre|3 de Noviembre]] de [[Asunción]], subcampeón de la Primera División B'; bandeira de Asunción nas l.19 e 318) | SUGESTÃO: região Asunción, cidade Asunción; fonte: https://es.wikipedia.org/wiki/Divisi%C3%B3n_Intermedia_2026 ; mexer em: coleta/par-2/clubes_par2.py (e coleta/par-copa/clubes_copa.py, se o cadastro for dela)",
 "data/coleta/par-2/wikipedia/es_2026.txt", "baixa", "coleta-sulamerica", "aberto"),
("SA4-N02", "col-2", "C jogos que faltam", "2026-II", "Envigado; Real Cartagena",
 "pacote: 2026-I e 2026-II com 146 jogos cada (Primeira fase, Quadrangulares semifinais, Final); o repechaje do 2º acesso não está (nenhum Envigado x Real Cartagena em dezembro), embora a observação de 2026-II cite 'o Real Cartagena (repescagem contra o Envigado)'. Em 2022 o repechaje está como 'Desempate do acesso'.",
 "Wikipédia es Primera B 2026, seção 'Repechaje por el segundo ascenso' (data/coleta/col-2/wikipedia/es_2026.txt l.3460-3505): Envigado 1-0 Real Cartagena (04/12/2026, Polideportivo Sur) e Real Cartagena 2-0 Envigado (08/12/2026, Jaime Morón León); o Real Cartagena sobe | SUGESTÃO: os 2 jogos em 2026-II na fase 'Desempate do acesso' (fora da tabela); fonte: data/coleta/col-2/wikipedia/es_2026.txt (página da temporada 2026 da Primera B na Wikipédia es) ; mexer em: coleta/col-2/edicoes.py (2026: seção sem prefixo de torneio) e coleta/col-2/wikipedia_jogos.py",
 "data/coleta/col-2/wikipedia/es_2026.txt", "media", "coleta-sulamerica", "aberto"),
("SA4-N03", "bol-1; ven-1; arg-2; col-2; uru-2", "B classificação (desempates somados)", "vários", "vários",
 "pacote (igual em 773deb0b: não é regressão, mas a regra só foi corrigida na par-2): J/V/E/D/Pts da classificacao_final contam os jogos das fases que começam por 'Desempate' em 104 linhas: bol-1 19 (ex.: 1977 The Strongest 31 J, 29 sem desempate; 2002 Oriente e The Strongest 47 x 44), ven-1 7 (1972 Galicia 41 x 38), arg-2 41 (1964 Platense, All Boys, Almagro, Deportivo Español, Nueva Chicago 37 x 33), col-2 7 (2019 Boyacá Chicó e Cortuluá 46 x 44), uru-2 30 (1943 seis clubes 16 x 14; 1953 Miramar, Progreso, Sud América 16 x 14). Lista em revisao/RC6/SA4/regressoes_saida.txt ('classificação soma Desempate').",
 "Plano de coleta (docs/coleta/plano-de-coleta.md, 'Desempate fora da tabela'): fase que começa por 'Desempate' não conta na tabela; é o mesmo defeito do PAR2-006 (corrigido só na par-2) e do AR-003/AR-016 | SUGESTÃO: soma() sem as fases 'Desempate' nessas 5 ligas (a ordem continua decidida por elas; onde o desempate conta na tabela, renomear para 'Primeira fase - Desempate'); fonte: docs/coleta/plano-de-coleta.md ; mexer em: coleta/<slug>/importar.py (calc/soma) e coleta/bol-1/importar.py (fora_da_soma só tem 'Desempate do rebaixamento (contra a 2ª divisão)')",
 "revisao/RC6/SA4/regressoes.py", "media", "coleta-sulamerica", "aberto"),
]
ids = [r["id"] for r in csv.DictReader(open(S + r"\RC6\abertos_SA4.csv", encoding="utf-8"))]
assert sorted(ids) == sorted(x[0] for x in R), set(ids) ^ {x[0] for x in R}
ordem = {i: k for k, i in enumerate(ids)}
R.sort(key=lambda x: ordem[x[0]])
with open(S + r"\RC6\reconf_SA4.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"]); w.writerows(R)
with open(S + r"\RC6\novos_SA4.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                "gravidade", "quem_corrige", "situacao"])
    w.writerows(N)
comp = {r["id"]: r["competicao"] for r in csv.DictReader(open(S + r"\RC6\abertos_SA4.csv", encoding="utf-8"))}
c = collections.defaultdict(collections.Counter)
for i, s, _ in R:
    c[comp[i]][s] += 1
for k, v in sorted(c.items()):
    print(k, sum(v.values()), dict(v))
print(len(R), collections.Counter(x[1] for x in R))
