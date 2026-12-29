"""RC6/SA7: grava SCRATCH/RC6/reconf_SA7.csv e novos_SA7.csv. Uso: python revisao/RC6/SA7/gravar_saidas.py <SCRATCH/RC6>"""
import csv, sys, os
R = sys.argv[1]
FR = "banco/site: falta recarga"
rec = {
"CH-028": ("aberto", "chi-1 sem mudança de jogos desde 06582ab0: 1951-1957, 1959 (1/183), 1967 (0/306), 1969 e 1970 seguem sem data; motivo verdadeiro: RSSSF chile51-70 sem cabeçalho de data e a Wikipédia es (Primera División de Chile 1967, baixada em 29/12) sem data de jogo; falta fonte. no ar: não"),
"CHI2-001": ("corrigido", f"1954 campeão O'Higgins Braden (cadastro próprio, Rancagua, 18 jogos); O'Higgins só de 1964 em diante. D-198 A aplicada: sim. {FR}"),
"CHI2-002": ("corrigido", f"vices 1984 Deportes Concepción, 1985 Fernández Vial, 1986 O'Higgins, 1988 Unión San Felipe (a sugestão do achado). {FR}"),
"CHI2-003": ("corrigido", f"1984 18, 1985 20 e 1986 24 clubes (duas zonas + liguillas); finais de 1984 (3-0, 2-2) e 1985 (0-2, 0-1, 1-0) e 'Desempate do rebaixamento' de 1985 (Super Lo Miranda 3-0 e 2-2 Victoria); campeões em 1º. Super Lo Miranda marcado rebaixado mesmo ganhando o desempate: a ficha es o dá em 'Descendidos' e ele não joga 1986 (aceito). Bônus [+N] de 1986 fora: SA7-N03. {FR}"),
"CHI2-004": ("corrigido", f"1987 com 28 clubes (Lota, da 1ª, fora; rebaixados Laja, Santa Cruz, Iván Mayo, Quintero, Soinca Bata); 1988 com 24, Rangers 1º, O'Higgins (1ª) fora; fases de desempate do título, da promoção e do rebaixamento. {FR}"),
"CHI2-005": ("corrigido", f"clubes da 1ª fora da tabela de 1976-1982 (16 a 22 clubes); Rangers 1976, Wanderers 1977 e Aviación 1980 sem marca; 1976 com Primeira fase, Fase final, Grupo do rebaixamento e Desempate da promoção, na ordem da RSSSF chile76 (Ñublense, O'Higgins, Trasandino, Audax ... San Felipe 16º). Grupos de 1976: SA7-N05. {FR}"),
"CHI2-006": ("corrigido", f"1989-1991, 2017 Transición (La Calera x Wanderers, pênaltis 4-5) e 2021 (Copiapó x Huachipato) como 'Desempate da promoção (contra a 1ª divisão)'; San Felipe 1989, Everton e Naval 1990, Everton e U. de Chile 1991, Wanderers 2017 T e Huachipato 2021 fora da tabela. {FR}"),
"CHI2-007": ("corrigido", f"liguilla de 2019-2025 interna da 2ª (Quartas, Semifinal, Final; 2019 'Final da promoção'), contada na campanha. Ordem dos finalistas: SA7-N02. {FR}"),
"CHI2-008": ("corrigido", f"76 rebaixados (eram 41): os 39 da lista do achado, edição por edição, mais o Super Lo Miranda 1985 (ficha es). {FR}"),
"CHI2-009": ("corrigido", f"1968 Iberia sem marca; Rangers 1976, Wanderers 1977, Aviación 1980 e Lota 1987 fora da classificação da 2ª. {FR}"),
"CHI2-010": ("corrigido", f"ajustes na classificação: 2009 Melipilla -21 (rebaixado), Concepción -6, Lota -3; 2021 San Marcos -23 (16 pts, 16º) com os 0-3 do tribunal; 2024 Barnechea -45, Curicó -9; 2025 Santiago Morning -9; 2026 Curicó -3; 2002 (4), 2004 (4), 2006 Temuco -3, 2007 (3), 1991 Ñublense -3, 1996 Cobresal -3. {FR}"),
"CHI2-011": ("corrigido", f"bônus do Apertura como ajuste em 1979-1983 (4, 4, 4, 4 e 3 linhas, com a linha da RSSSF na observação). {FR}"),
"CHI2-012": ("corrigido", f"sem soma em dobro: J 2008 44-46, 2009 37-40, 2011 38, 2012 38, 2015/16 30-36. {FR}"),
"CHI2-013": ("aberto", "1989-1991 com as duas fases (32, 32 e 36 jogos), mas 4 linhas sem V-E-D (LINHAS_NAO_LIDAS: chile89 Regional Atacama; chile91 Regional Atacama, Deportes Iquique e Soinca Bata) deixam o clube com uma fase só e fora do lugar: 1991 Soinca Bata 19º com 18 j (é o 3º da Liguilla Ascenso, 22 pts, Promotion Playoff; o 3º da edição sai Deportes Puerto Montt); 1989 Regional Atacama 24º, abaixo do rebaixado La Calera (é o 6º da Liguilla de Ascenso Norte). Falta ler a linha só com J, gols e pontos (ao menos para a ordem). no ar: não"),
"CHI2-014": ("corrigido", f"placar dentro do Enlace roto lido: 2015/16 com 254, 2016/17 com 210 e 2018 com 248 jogos (+135); nenhum jogo repetido nem clube com 2 jogos no dia novo. {FR}"),
"CHI2-015": ("corrigido", f"ano_fim 1988-1991 em 1987-1990 e 2020-2022 em 2019-2021; playoffs de 1987-1990 e liguillas de 2019 e 2020 no ano seguinte (ex.: 1988 Rangers x San Felipe 15 e 22/01/1989; final de 2020 em 03 e 07/02/2021). {FR}"),
"CHI2-016": ("corrigido", f"2021 San Marcos x Barnechea 'awd' (2-1 em campo na nota) e Cobreloa x San Marcos W.O.; 2023 La Serena x Iquique 'awd' (0-0 em campo); 2024 os 4 cancelados ou não disputados sem gols, com nota. D-59 aplicada: sim. {FR}"),
"CHI2-017": ("corrigido", f"2024 La Serena 1-0 Santiago Morning; 2023 não é erro: a tabela da RSSSF chile2023 fecha com os placares do pacote (conferi: Cobreloa 16-6-8 41-30, Puerto Montt 7-9-14 25-41, San Luis 12-8-10 43-31, Temuco 14-8-8 39-36). {FR}"),
"CHI2-018": ("corrigido", f"ficam 9 artilheiros com a es e a RSSSF (1996, 1999, 2001-2007); saíram 1975 (fonte única) e 2008-2010 (as duas divergem). D-75 aplicada: sim. Os outros anos em que as duas listas concordam não entraram (completar, não erro). {FR}"),
"CHI2-019": ("corrigido", f"1943-1948 'División de Ascenso', 1949-1951 DIVHA; entram 1946 Fortín Mapocho, 1950 Maestranza Central (vice Rangers) e 1951 Soinca Bata (vice Maestranza Central), vices conferidos na es e na en (cache CHI2/es_divha e en_divha). D-199 B aplicada: sim. {FR}"),
"CHI2-020": ("corrigido", f"vices 1935 Carlos Walker, 1936 Ferroviarios, 1937 e 1938 Santiago National, 1940 Colo Colo (reservas), 1941 Maestranza Central, 1943 Metropolitano, 1944 Iberia, 1949 Maestranza Central (es = en); 1947 Walter Müller (RSSSF). Observações velhas: SA7-N04. {FR}"),
"CHI2-021": ("corrigido", f"um clube só, Deportes Santa Cruz, na chi-2, chi-3 e chi-copa ('Unión Santa Cruz' saiu dos três clubes.csv; a chi-1 não tem o clube). D-200 A aplicada: sim. {FR}"),
"CHI2-022": ("aberto", "feitos Iván Mayo (Villa Alemana, Valparaíso) e 'Metropolitana de Santiago' em todos; falta a cidade de época do Badminton (Curicó, 1970-1972) e do Iberia (Puente Alto nos anos 1960, Los Ángeles depois): o cadastro segue 'Santiago' nos dois, sem observação. no ar: não"),
"CHI2-023": ("corrigido", f"nenhum autor com resto de texto (0 de 6.416 com dígito, colchete ou chave); ex.: Quintanilla 78' pênalti, Jirón 11' pênalti. {FR}"),
"CHI2-024": ("corrigido", f"2002 Fernández Vial 4-1 La Serena em 16/10 e Ovalle 2-1 San Marcos em 23/10; o Sixth Place Playoff como 'Desempate do 6º lugar', fora da tabela. {FR}"),
"CHI2-025": ("aberto", "2014/15 com 263 de 266 datas (anexo es) e 2017 T com os pênaltis 4-5; os 3 da rodada 23 (Curicó 0-1 Rangers, Santiago Morning 1-3 Temuco, San Luis 1-2 Everton) seguem sem data: o motivo é verdadeiro (o anexo escreve '18 de enero de 2014' no meio da Fecha 23, de 17-18/01/2015); dá para gravar 18/01/2015 com a nota. no ar: não"),
"CHI2-026": ("corrigido", f"2015/16: 'Apertura: Semifinal/Final', 'Clausura: Semifinal/Final' e 'Final da promoção' (Everton x Puerto Montt). {FR}"),
"CHICL-001": ("corrigido", f"estádio com o nome do cadastro (Estadio Nacional Julio Martínez Prádanos, Monumental David Arellano...) e cidade 'Santiago' para as comunas; o Santa Laura é Santiago na copa-liga e na supercopa. {FR}"),
"CHISC-001": ("corrigido", f"artilheiros.csv da chi-supercopa vazio. D-75 aplicada: sim. {FR}"),
"CHISC-002": ("corrigido", f"os 12 jogos da RSSSF com estádio e cidade nas colunas (ex.: 2013 Calvo y Bascuñán, Antofagasta); 2024 vazio de propósito (começou no Nacional e terminou no El Teniente, na nota). {FR}"),
"CHI3-001": ("corrigido", f"2013/14 com 132 jogos e 436 gols (eram 816); os 10 placares certos (Trasandino 3-2 Linares, Audax B 1-1 Melipilla, Linares 0-0 Ñublense B, Valdivia 2-1 Iberia...). {FR}"),
"CHI3-002": ("corrigido", f"2013 Transición com 132 jogos: Colo-Colo B 5-3 San Antonio (27/02), Ñublense B 3-0 U. Española B (04/03), Ñublense B 4-3 Audax B (18/03). {FR}"),
"CHI3-003": ("corrigido", f"2026 com 14 clubes na ordem da Liguilla de Ascenso (Trasandino, Colchagua, Linares, Osorno, Santiago City...), vice Colchagua, rebaixados Santiago Morning, Real San Joaquín e Santiago City (desafiliado); -3 Linares, Santiago City e Rengo (o ajustar_puntos_SAN da es é o Santiago City, não o Santiago Morning do achado). Os 101 jogos do Soccerway não entraram (completar). {FR}"),
"CHI3-004": ("corrigido", f"1985 Apertura com 23 clubes, Laja campeão, vice Soinca Bata, Peumo rebaixado; Campos de Batalla x Peumo como desempate. {FR}"),
"CHI3-005": ("corrigido", f"1984 22, 1985 Clausura 20, 1986 22, 1997 28 e 1998 29 clubes; desempates fora; final de 1998 (1-1 e 2-0). 1997 só com os pontos (J, V, E, D e gols vazios: a RSSSF só dá pontos e as tabelas da es não fecham com ela, explicado no explicacoes.py). {FR}"),
"CHI3-006": ("corrigido", f"65 rebaixados: todos os da lista do achado, mais 1990 Juventud O'Higgins (ficha es), 1997 Juventud O'Higgins, Arsenal e Rengo ('+ Relegated', RSSSF chile97), 2008 mais 4 da ficha es (Quilicura, Talagante, Juventud Puente Alto, Ferroviarios) e 2026 Santiago City; conferi as fichas. {FR}"),
"CHI3-007": ("corrigido", f"2020 Lautaro -6, Colina -3 e Vallenar -3 (o módulo es tem DCO = Deportes Colina e VAL = Vallenar; o achado leu Concepción e Valdivia por engano); 2021 Valdivia -3; 2022 Limache -1; 2024 Fernández Vial -11 e Melipilla -3; 2025 Melipilla -54 e San Antonio -52 no fim e rebaixados, Osorno -3. {FR}"),
"CHI3-008": ("corrigido", f"2024: 'Desempate do título' em 31/10, Melipilla 0-0 Concepción (4-2 pên., El Teniente), fora da campanha; Melipilla -3; campeão Concepción com a nota da desafiliação. {FR}"),
"CHI3-009": ("corrigido", f"2021 Lautaro 3-3 General Velásquez e 2022 General Velásquez 0-3 Limache. {FR}"),
"CHI3-010": ("corrigido", f"os 6 jogos da última rodada de 2020 em 12 e 13/02/2021. {FR}"),
"CHI3-011": ("corrigido", f"fases no fases.csv em 1983 e 1987-1996 (Primeira fase, Grupo do rebaixamento, Segunda fase, Fase final); 1995 com a final Magallanes 3-2 General Velásquez e o U. de Concepción (grupo do rebaixamento) 17º, abaixo dos grupos de acesso; ordem de 1984, 1989, 1990 e 2018 conferida nas liguillas de ascenso da es. {FR}"),
"CHI3-012": ("corrigido", f"desempates fora da campanha: 1981 Fernández Vial 28 j, 2002 Copiapó 46 e Malleco 43; 2017 Transición Melipilla x Vallenar como 'Desempate do acesso' (Melipilla 8º, 20 j), com a nota dos pênaltis repetidos. {FR}"),
"CHI3-013": ("corrigido", f"2003: U. Católica (reservas) 7º, abaixo de UNIACC (5º) e Constitución (6º); 3º Iberia. {FR}"),
"CHI3-014": ("corrigido", f"'Ferroviarios de Victoria' com os jogos de 2000 (grupo C) e 2001; as 8 datas com 2 jogos do mesmo clube saíram. {FR}"),
"CHI3-015": ("corrigido", f"um clube só (Deportes Santa Cruz) na chi-3, chi-2 e chi-copa; campeão de 1991 e vice de 1989-1990 com o nome do cadastro. D-200 A aplicada: sim. {FR}"),
"CHI3-017": ("corrigido", f"2010 Rengo x Quilicura como 'Desempate do acesso e rebaixamento (contra a Tercera B)'. {FR}"),
"CHI3-018": ("corrigido", f"1999-2011: 262 jogos com a cidade e 37 com o estádio nas colunas; sobram 2 notas de local (2003-0411 'in Molina, suspended' e 2003-0412). {FR}"),
"CHI3-020": ("nao-e-erro", "1985 com dois títulos (Apertura Deportes Laja, Clausura Ñublense), como está. D-201 A aplicada: sim"),
}
ent = list(csv.DictReader(open(os.path.join(R, "abertos_SA7.csv"), encoding="utf-8")))
ids = [x["id"] for x in ent]
assert set(ids) == set(rec), (set(ids) ^ set(rec))
with open(os.path.join(R, "reconf_SA7.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    for i in ids:
        w.writerow([i, *rec[i]])
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
       "quem_corrige", "situacao"]
nov = [
    ["SA7-N01", "chi-copa", "C tabelas publicadas (regressão da parte 1)", "1974; 1980; 1981; 1982",
     "O'Higgins; Everton de Viña del Mar; Deportes La Serena; Universidad Católica",
     "pacote: 9 linhas novas no tabelas_publicadas.csv (não estavam em 06582ab0), uma por tabela, com o número da coluna J colado "
     "no nome e os números deslocados: 1974 'O'Higgins 22' 11 j 3-3-5 39-32 25 (duas vezes, linhas 490 e 992); 1980 'Everton 8' "
     "3 j 1-2-0 15-22 9 (duas vezes); 1981 'La Serena 8' 2 j 1-1-0 e 'Universidad Católica 10' 3 j 0-3-0 (duas vezes cada); "
     "1982 'Universidad Católica 3' 1 j 0-1-0; e 'O'Higgins 22', 'Everton 8' no nomes_fonte do clubes.csv",
     "RSSSF chile74:490 ' 4.O'Higgins 22 11 3 3 5 39-32 25' (J 22, V 11 e uma coluna a mais); chile80, 81 e 82: tabelas "
     "'P W +1 D -1 L GF GA PT' (ex.: ' 3.Everton 8 3 1 2 0 3 15-22 9' = J 8, V 3, V+1 1, E 2, E-1 0, D 3). Só a linha que "
     "por acaso tem 5 números entra; as outras da mesma tabela ficam de fora | SUGESTÃO: não gravar linha de tabela com coluna "
     "a mais (ou ler o formato com bônus inteiro); tirar as 9 linhas e os 2 nomes_fonte antes de recarregar; fonte: "
     "https://www.rsssf.org/tablesc/chile74.html ; https://www.rsssf.org/tablesc/chile80.html ; mexer em: "
     "coleta/comum-sulamerica/rsssf_sul.py (linha_tabela) e a leitura de tabelas da coleta/chi-copa",
     "https://www.rsssf.org/tablesc/chile74.html ; https://www.rsssf.org/tablesc/chile80.html ; "
     "https://www.rsssf.org/tablesc/chile81.html ; https://www.rsssf.org/tablesc/chile82.html",
     "media", "coleta-sulamerica", "aberto"],
    ["SA7-N02", "chi-2", "B ordem dos finalistas da liguilla (D-02)", "2024; 2025",
     "Deportes Limache; Rangers de Talca; Deportes Concepción; Cobreloa",
     "pacote: 2024 3º Rangers de Talca (perdeu a final da liguilla) e 4º Deportes Limache (ganhou: 3-1 e 1-3, 4-3 nos "
     "pênaltis, e subiu); 2025 3º Cobreloa (perdeu: 1-1 e 2-3) e 4º Deportes Concepción (ganhou e subiu): dentro da fase "
     "'Final' a ordem sai pelos pontos (igual em 06582ab0)",
     "Jogos do próprio pacote (2024-0251/0252, 2025-0251/0252) e RSSSF chile2024 e chile2025 (liguilla de promoção) | "
     "SUGESTÃO: na mesma fase alcançada, o vencedor do mata-mata acima do perdedor (2024: Limache 3º, Rangers 4º; 2025: "
     "Concepción 3º, Cobreloa 4º); mexer em: coleta/comum-sulamerica/ordem_final.py (ordem da fase de mata-mata) ou "
     "coleta/chi-2/importar.py",
     "https://www.rsssf.org/tablesc/chile2024.html ; https://www.rsssf.org/tablesc/chile2025.html",
     "media", "coleta-sulamerica", "aberto"],
    ["SA7-N03", "chi-2", "B bônus de pontos (como o CHI2-011)", "1986; 1987",
     "O'Higgins; Coquimbo Unido; Santiago Wanderers; Malleco Unido; Deportes La Serena; Deportes Temuco",
     "pacote: ajuste_pontos 0 em 1986 e 1987; 1986 O'Higgins 40 pts (32 j) e Coquimbo 38; 1987 La Serena 37 (27 j), O'Higgins 31, "
     "Coquimbo 30, Temuco 28",
     "RSSSF chilecup86 (zona Norte: O'Higgins [+2], Coquimbo [+1], Wanderers [+1]; Sul: Malleco [+1]) e chile87 (La Serena [+2], "
     "Coquimbo [+1], O'Higgins [+1], Temuco [+2]) | SUGESTÃO: ajuste = bônus da tabela, como em 1979-1983 (1986 O'Higgins 42; "
     "1987 O'Higgins 32, empatado com o Antofagasta); mexer em: coleta/comum-sulamerica/ajustes_sul.py (marca '[+N]') e "
     "coleta/chi-2/importar.py",
     "https://www.rsssf.org/tablesc/chilecup86.html ; https://www.rsssf.org/tablesc/chile87.html",
     "baixa", "coleta-sulamerica", "aberto"],
    ["SA7-N04", "chi-2", "D observação das edições antigas", "1935-1941; 1947", "-",
     "pacote: edicoes.csv de 1935, 1936, 1937, 1938, 1940 e 1941 com vice e a observação 'a divisão de baixo da liga "
     "profissional (RSSSF: só o campeão)'; 1947 com o vice Walter Müller sem a nota de fonte única",
     "CHI2-020 (os vices vêm das Wikipédias es e en; 1947 'com a fonte única na observação') | SUGESTÃO: observação 'vice pelas "
     "Wikipédias em espanhol e em inglês (a RSSSF só dá o campeão)' em 1935-1941 e 'vice só pela RSSSF' em 1947; mexer em: "
     "coleta/chi-2/edicoes.py ou importar.py (observação das edições sem jogos)",
     "https://es.wikipedia.org/wiki/Serie_B_Profesional_de_Chile ; https://www.rsssf.org/tablesc/chile2champ.html",
     "baixa", "coleta-sulamerica", "aberto"],
    ["SA7-N05", "chi-2", "C grupos da primeira fase", "1976", "-",
     "pacote: 'Primeira fase' com 168 jogos e o grupo vazio (turno triplo: 56 pares mandante x visitante repetidos); fases.csv "
     "'liga' sem num_grupos (igual em 06582ab0)",
     "RSSSF chile76: First Stage em 'Northern Group' e 'Southern Group' (8 clubes, 21 jogos cada) | SUGESTÃO: grupo Norte/Sul "
     "nos jogos e tipo 'grupos' (2) na fase; fonte: https://www.rsssf.org/tablesc/chile76.html ; mexer em: "
     "coleta/chi-2/ler_rsssf.py (cabeçalho 'Northern/Southern Group')",
     "https://www.rsssf.org/tablesc/chile76.html", "baixa", "coleta-sulamerica", "aberto"],
    ["SA7-N06", "chi-copa", "C campo cidade", "2015-2025 (23 jogos)", "Deportes La Serena e outros",
     "pacote: 23 jogos com a cidade = nome do estádio (ex.: 2015-0025 e 2016-0001 'Estadio La Portada'; 7 em 2025), igual em "
     "06582ab0",
     "Mesmo defeito do CH-024 da chi-1 (a ESPN traz o estádio no campo da cidade) | SUGESTÃO: a cidade do estádio (La Serena "
     "etc.); mexer em: a leitura da ESPN da coleta/chi-copa",
     "data/coleta/chi-copa/espn/", "baixa", "coleta-sulamerica", "aberto"],
    ["SA7-N07", "chi-supercopa", "C data de jogo suspenso e completado", "2024", "Huachipato; Colo Colo",
     "pacote: 2024-0001 com a data 13/11/2024 (o fim) e a nota 'suspenso em 11/02/2024 ... os 12 restantes jogados em "
     "13/11/2024'",
     "Critério da coleta no QU-005 (arg-1, arg-2, arg-3): jogo suspenso e completado depois fica com a data do início e a nota | "
     "SUGESTÃO: 11/02/2024 com a mesma nota, se o critério do QU-005 for confirmado; mexer em: coleta/chi-supercopa/importar.py",
     "https://en.wikipedia.org/wiki/2024_Supercopa_de_Chile", "baixa", "coleta-sulamerica", "aberto"],
]
with open(os.path.join(R, "novos_SA7.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(CAB)
    w.writerows(nov)
print(len(ids), "ids;", len(nov), "novos")
