"""Grava SCRATCH/achados_CCB.csv (revisão 4ª rodada, grupo CCB: hon-1, crc-1, gua-1, slv-1, pan-1).
Uso: python -I revisao/CCB/gravar_achados.py"""
import csv
from collections import Counter
S = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad"
RS = "https://www.rsssf.org/tables"
WPHON = "https://es.wikipedia.org/wiki/Liga_Nacional_de_F%C3%BAtbol_Profesional_de_Honduras#Historial"
WPCRC = "https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_Costa_Rica#Campeones_por_a%C3%B1o"
WPGUA = "https://es.wikipedia.org/wiki/Liga_Nacional_de_F%C3%BAtbol_de_Guatemala#Historial"
WPSLV = "https://es.wikipedia.org/wiki/Primera_Divisi%C3%B3n_de_El_Salvador#Historial"
LEITOR = "coleta/comum-concacaf/rsssf_concacaf.py"
A = []


def a(id_, comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit="aberto"):
    A.append([id_, comp, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit])


# ---------------- hon-1
a("HON1-001", "hon-1", "C datas do mata-mata", "52 edições, 1996/97 a 2026 Clausura (lista: python -I revisao/CCB/mesmo_dia.py hon-1)", "vários",
  "319 jogos de mata-mata com data repetida do clube (herdam a data e a rodada do último jogo anterior). Ex.: 1998 Clausura, semifinais e final em 1998-09-13; 2015 Clausura, final de ida e volta em 2015-05-17; 1996/97, final em 1997-06-12 (as duas pernas).",
  f"RSSSF hond98: 'First Legs [Oct 3,4]', 'Second Legs [Oct 11]', 'First Leg [Oct 18]', 'Second Leg [Oct 25]'; hond97: 'First Leg [Jun 22]', 'Second Leg [Jun 29]'. O leitor comum trata 'First Leg [Oct 18]' (título com a data na mesma linha) como título de seção e não lê a data. | SUGESTÃO: ler a data das linhas de título com data ('First Leg [Dec 14]', 'Second Legs [Oct 11]', 'Final [May 3]') e zerar a rodada ao entrar no mata-mata; reimportar e conferir que nenhum clube fica com 2 jogos no mesmo dia; depois casar de novo a ESPN; fonte: {RS}h/hond98.html; mexer em: {LEITOR}, ler() (ramo 'outra linha: título de seção': se achar_data(s), data = fixa_data(...)), e coleta/hon-1/outras_fontes.py",
  f"{RS}h/hond98.html; {RS}h/hond97.html", "media", "coleta-concacaf")
a("HON1-002", "hon-1", "C jogo de outra competição", "1996/97; 1998 Clausura", "Olimpia de Tegucigalpa; Platense de Puerto Cortés; Motagua",
  "A fase 'Final' tem 3 jogos: 1996/97 inclui 'Platense 0-1 Olimpia' (Super Copa 1997); 1998 Clausura inclui 'Motagua 1-0 Platense' (Super Copa 1997-98). No site, Resumo de 1998 Clausura: 'Final · 3 clubes · 3 jogos'.",
  f"RSSSF hond97 'Super Copa 1997 [Aug 15, San Pedro Sula] Platense 0-1 Olimpia'; hond98 'Super Copa 1997-98 [Jan 21, 1999, Tegucigalpa] Motagua 1-0 Platense'. | SUGESTÃO: tirar os 2 jogos (supercopa, fora da liga); mexer em: coleta/hon-1/edicoes.py (fim do trecho em 'Super Copa', FIM_PADRAO)",
  f"{RS}h/hond97.html; {RS}h/hond98.html", "media", "coleta-concacaf")
a("HON1-003", "hon-1", "B rebaixados", "1982; 1989/90; 1995/96; 1997 Apertura a 2026 Clausura; 1967/68; 1985", "vários",
  "Nenhum rebaixado marcado de 1997 Apertura a 2026 Clausura (56 edições) nem em 1982, 1989/90 e 1995/96; e dois marcados a mais: 1967/68 Atlético Español de Honduras e 1985 Tela Timsa (ganharam a repescagem). Só no banco (a tela não mostra 'rebaixado').",
  f"Wikipédia es (Historial, coluna Descendido): Atlético Independiente 1982-83, Curacao 1989-90, Broncos 1995, Palestino Ap.1997, Atlético Independiente Cl.1998, Real Maya 1999, Federal 2000, Broncos 2001, Deportes Savio 2002, Victoria 2003, Real Patepluma 2004, Atlético Olanchano 2005, Hispano 2006, Broncos UNAH 2007, Atlético Olanchano 2008, Real Juventud 2009 e 2010, Hispano 2011, Platense 2012, Atlético Choloma 2013, Deportes Savio 2014, Parrillas One 2015, Victoria 2016, Social Sol 2017, Real Sociedad 2018, Juticalpa 2019, Real de Minas 2021, Platense 2022, Honduras Progreso 2023, Vida 2024, Real Sociedad 2025, Victoria 2026; RSSSF hondhist 1967/68 'Relegation Playoff Atlético Español 3-2 San Pedro' e 1985 'NB: Universidad relegated'. | SUGESTÃO: marcar 'rebaixado' no Clausura de cada temporada pelos 'Relegated' da Aggregate Table da página do ano (hondAAAA) e pela Wikipédia; não marcar quem só foi à 'Relegation Playoff'; mexer em: coleta/hon-1/importar.py situacao() (a regex 'relegat' pega 'Relegation Playoff') e a leitura da tabela acumulada",
  f"{WPHON}; {RS}h/hondhist.html; {RS}h/hond2019.html (Aggregate Table)", "alta", "coleta-concacaf")
a("HON1-004", "hon-1", "E mesmo clube em dois cadastros", "1969/70", "Progreso de Honduras; Honduras Progreso",
  "'Progreso de Honduras' (só 1969/70, 10º, rebaixado) é um cadastro à parte de 'Honduras Progreso' (o 'Honduras' de El Progreso de 1965/66 a 1968/69 e o clube atual).",
  f"RSSSF hondhist, 1968/69: 'NB: Honduras changed name to Progreso for 1969/70'; Wikipédia es: descendido 1969-70 'Honduras'. Mesma cidade, troca de nome = mesmo clube (plano 2.2). | SUGESTÃO (decisão do Guilherme): juntar 'Progreso' 1969/70 em 'Honduras Progreso'; mexer em: coleta/hon-1/clubes_hon.py REGRAS (r'progreso' 1960-1980 -> 'Honduras Progreso')",
  f"{RS}h/hondhist.html; {WPHON}", "media", "coleta-concacaf")
a("HON1-005", "hon-1", "B pontos por vitória", "1974", "todos",
  "pontos_vitoria = 2 e 'ajuste' de +11 a +23 pontos em todos os clubes (ex.: Motagua 18V 15E 3D = 71 pts, ajuste +20).",
  f"RSSSF hondhist 1974: 'NB: 3 points per win'; empates decididos nos pênaltis (1 ponto ao vencedor e 0 ao perdedor nas rodadas 1-9; 2 e 1 nas rodadas 10-36). | SUGESTÃO: pontos_vitoria 3, pontos_empate 0 e os pontos dos pênaltis em ajuste_pontos, com a nota; mexer em: coleta/hon-1/edicoes.py pontos_vitoria() / explicacoes.py",
  f"{RS}h/hondhist.html", "baixa", "coleta-concacaf")
a("HON1-006", "hon-1", "D nomes dos autores", "2001 Apertura; 2006 Clausura; 2006 Apertura", "Olimpia de Tegucigalpa; Marathón; Real España",
  "Autores com lixo do texto: 'Denilson Costa (37', 'Pompilio Cacho 90+', '80 pen', 'Yerbi Hern?ez' (letra perdida na leitura da página).",
  "gols.csv; RSSSF hond02/hond06 | SUGESTÃO: limpar minuto/acréscimo/'pen' do nome e ler a página com a codificação certa (Hernández); mexer em: coleta/hon-1/autores.py e ler_rsssf.linhas() (CONSERTA_TEXTO)",
  f"{RS}h/hond06.html", "baixa", "coleta-concacaf")
a("HON1-007", "hon-1", "E escudos faltando", "—", "Broncos; Hispano; Real Maya; Atlético Indio; Atlético Olanchano; Sula; Independiente de Honduras; Federal; Troya; Atlético Español de Honduras",
  "36 de 55 clubes sem escudo, entre eles 10 com 5 a 18 temporadas (Broncos 18, Hispano 12, Real Maya 9, Atlético Indio 9, Atlético Olanchano 8).",
  "folha de contato SCRATCH/CCB/folha_hon-1_1.png | SUGESTÃO: escudos da Wikipédia es de cada clube ou do calendário do ogol; mexer em: baixar_escudos.py PAGINAS",
  "painel/index.html ESCUDOS", "baixa", "banco-painel")

# ---------------- crc-1
a("CRC1-001", "crc-1", "B classificação de um torneio só", "1999/00; 2001/02; 2002/03; 2003/04", "Alajuelense; Santos de Guápiles; Saprissa; Herediano",
  "Classificação final = tabela de UM torneio (22 jogos) numa temporada de 44: Apertura em 1999/00, 2001/02 e 2002/03; Clausura em 2003/04. O campeão é puxado para o 1º: 2001/02 Alajuelense 1º com 40 pts acima do Santos (44); 2003/04 Saprissa 1º com 47 acima do Herediano (49). No ar.",
  f"RSSSF cos00/cos02/cos03/cos04 trazem a 'Aggregate Table' (44 jogos): 1999/00 Alajuelense 44 32 6 6 106-41 102; 2001/02 Alajuelense 44 27 10 7 95-49 91; 2002/03 Alajuelense 44 29 12 3 96-38 99; 2003/04 Saprissa 44 32 8 4 93-46 104. | SUGESTÃO: classificação = tabela acumulada do ano (ou calculada com todos os jogos, por fase alcançada), campeão e vice da final; mexer em: coleta/crc-1/importar.py classificacao() (preferir a 'Aggregate Table'; hoje as tabelas 'acumulada' são excluídas)",
  f"{RS}c/cos00.html; {RS}c/cos02.html; {RS}c/cos03.html; {RS}c/cos04.html", "alta", "coleta-concacaf")
a("CRC1-002", "crc-1", "B classificação 2000/01 (aviso do painel)", "2000/01", "Limonense; Pérez Zeledón",
  "Classificação final = as duas tabelas de grupo do Clausura (10 jogos cada), sem Limonense e Pérez Zeledón (que têm 38-40 jogos e aparecem no fim com '—'). No ar.",
  f"RSSSF cos01: Apertura 'Table' de 22 jogos (Alajuelense 49, Herediano 38...), grupos do Clausura (10 jogos), cuadrangulares e o rebaixamento (Puntarenas). Aviso do painel = ERRO DO PACOTE. | SUGESTÃO: classificação calculada com todos os jogos da temporada, por fase alcançada; mexer em: coleta/crc-1/importar.py classificacao()",
  f"{RS}c/cos01.html", "alta", "coleta-concacaf")
a("CRC1-003", "crc-1", "B clubes da 2ª divisão na tabela", "1995/96", "Puriscal; Barrio México; Cariari Pococí; Limonense; Universidad de Costa Rica; Sagrada Familia; Uruguay de Coronado; Paraíso de Cartago; La Unión de Tres Ríos",
  "Classificação final com 21 clubes: do 13º ao 21º são os grupos A e B da Segunda División (9-11 jogos). num_clubes = 28. No ar (Classificação de 1995/96, 'Ver todos os 21 clubes').",
  f"RSSSF cos96: a tabela da Primera División tem 12 clubes; depois vem 'Costa Rica 1995/96 Segunda Division, Grupo A / Grupo B'. | SUGESTÃO: cortar o trecho em 'Segunda Division' (12 clubes); mexer em: coleta/crc-1/edicoes.py (fim do trecho, FIM_PADRAO) e conferir num_clubes",
  f"{RS}c/cos96.html", "alta", "coleta-concacaf")
a("CRC1-004", "crc-1", "A vice", "1932", "La Libertad; Orión",
  "Vice La Libertad, puxado para o 2º (16 pts) acima de Orión (18) e Gimnástica Española (17). No ar.",
  f"RSSSF cos32 (tabela final): 2.Orión FC 13 8 2 3 43-26 18; 4.CS La Libertad 16. Wikipédia es: subcampeón 1932 Orión. A lista coschamp diz 'La Libertad (Orión?)'. | SUGESTÃO: vice Orión, tabela na ordem publicada; mexer em: coleta/crc-1/importar.py VICES / explicacoes.py",
  f"{RS}c/cos32.html; {RS}c/coschamp.html; {WPCRC}", "alta", "coleta-concacaf")
a("CRC1-005", "crc-1", "C jogos de outra divisão (aviso do painel)", "1998/99", "Ciudad Colón; Tournón",
  "Dois jogos 'Ciudad Colón 2-2 Tournón' e 'Tournón 0-0 Ciudad Colón' na 'Primeira fase'; os dois clubes ganham uma participação na 1ª divisão (num_clubes 14).",
  f"RSSSF cos99: 'Third Level (futbol aficionado) Championship Playoff: Ciudad Colon 2-2 0-0 Tournon [4-3 pen]; Ciudad Colon promoted to 2nd level'. Aviso do painel = ERRO DO PACOTE. | SUGESTÃO: tirar os 2 jogos e os 2 clubes; mexer em: coleta/crc-1/edicoes.py (fim do trecho antes de 'Third Level') e clubes_crc.py",
  f"{RS}c/cos99.html", "media", "coleta-concacaf")
a("CRC1-006", "crc-1", "B clube fora da tabela (aviso do painel)", "2025 Apertura; 2026 Clausura", "Guadalupe",
  "Guadalupe tem 18-22 jogos e não está na classificação (9 clubes em vez de 10).",
  f"RSSSF cos2026: ' 9 Guadalupe FC 18 2 7 9 17-32 13' (Apertura) e '10 Guadalupe FC 18 3 5 10 13-37 14' (Clausura), sem o ponto depois da posição: o leitor de tabelas descarta a linha. Aviso do painel = ERRO DO PACOTE. | SUGESTÃO: aceitar posição sem ponto em _LINHA_TAB; Guadalupe 9º no Apertura 2025 e 10º no Clausura 2026; mexer em: {LEITOR} _LINHA_TAB / linha_tabela()",
  f"{RS}c/cos2026.html", "media", "coleta-concacaf")
a("CRC1-007", "crc-1", "C datas com o ano errado", "1999/00; 2003/04", "vários",
  "132 jogos do Clausura de 1999/00 com data de 2001 (ex.: Carmelita 0-1 Alajuelense em 2001-01-09) e 91 jogos do Clausura de 2003/04 com data de 2005 (ex.: San Carlos 1-1 Carmelita em 2005-02-01); também 1999/00 Municipal Puntarenas 2-0 Santa Bárbara em 2000-12-23 e 2003/04 Herediano 1-2 Pérez Zeledón em 2004-12-27. Colidem com os jogos da temporada seguinte (clube com 2 jogos no mesmo dia).",
  f"RSSSF cos00: 'Clausura ... Round 1 (Jan 9)' (janeiro de 2000); cos04: Clausura de 2004. A virada de ano em fixa_data() conta duas vezes quando a página lista um jogo adiado de dezembro depois de um de janeiro. | SUGESTÃO: datas de 1999/00 e 2003/04 com o ano da temporada (jul-dez = ano_inicio, jan-jun = ano_fim) e conferir que nenhuma data sai da temporada; mexer em: {LEITOR} fixa_data() (limitar a ano_fim nas temporadas que cruzam o ano)",
  f"{RS}c/cos00.html; {RS}c/cos04.html", "media", "coleta-concacaf")
a("CRC1-008", "crc-1", "C datas do mata-mata", "44 edições, 1996/97 a 2026 Clausura", "vários",
  "267 jogos de mata-mata com data repetida do clube. Ex.: 2023 Apertura, final Herediano 1-2 Saprissa e Saprissa 1-0 Herediano em 2023-12-10 (a data da semifinal); 2018 Apertura, final e grande final em 2018-11-25.",
  f"RSSSF cos2024: 'First Leg [Dec 14] Herediano 1-2 Saprissa', 'Second Leg [Dec 17] Saprissa 1-0 Herediano'. Mesma causa do HON1-001. | SUGESTÃO: idem HON1-001; mexer em: {LEITOR} ler()",
  f"{RS}c/cos2024.html", "media", "coleta-concacaf")
a("CRC1-009", "crc-1", "C ESPN casada com o jogo errado", "2010 Apertura; 2011 Apertura", "Santos de Guápiles; San Carlos; Pérez Zeledón; Cartaginés; Herediano; Saprissa; Alajuelense",
  "Quartas de 2010 Apertura com data, hora e estádio de jogos do Verano 2010 (2010-03-13, 04-11, 04-18); semifinais e final de 2011 Apertura com datas 2011-01-17, 02-06, 02-09, 03-06, 08-28 e 11-09. O placar da ESPN desses jogos é outro (ex.: Cartaginés 1-2 Herediano casado com um 3-1 de 28/08/2011).",
  f"Arquivos ESPN da coleta (data/coleta/crc-1/espn) x RSSSF cos2011/cos2012; Wikipédia es: final do Invierno 2011 em dezembro (1-1, 1-1, 6-5 pen). Efeito das datas herdadas (CRC1-008) no casamento. | SUGESTÃO: refazer o casamento com a ESPN depois do CRC1-008, exigindo data a até 3 dias; mexer em: coleta/crc-1/outras_fontes.py",
  f"{RS}c/cos2012.html; {WPCRC}", "media", "coleta-concacaf")
a("CRC1-010", "crc-1", "B tabela que a página tem e não entrou", "1971 a 1979; 1992/93", "todos",
  "Só campeão e vice (2 linhas, 'lista de campeões da Wikipédia em inglês') em 10 edições; o relatório da coleta diz 'só a tabela'.",
  f"RSSSF cos71 a cos79: 'Aggregate Table' com os 8 a 10 clubes (ex.: 1975 Saprissa 30 16 9 5 53-23 41 ... Universidad 18) e as tabelas finais (Cuadrangular 1975, Pentagonal 1976); cos93: 'First Stage' com os 12 clubes (só pontos). | SUGESTÃO: ler a 'Aggregate Table' (e a fase final, para a ordem do topo); 1992/93 com a 1ª fase, só pontos; mexer em: coleta/crc-1/edicoes.py / importar.py (tabelas das páginas cos7x)",
  f"{RS}c/cos75.html; {RS}c/cos93.html", "media", "coleta-concacaf")
a("CRC1-011", "crc-1", "C fase 'Final' com a grande final junto", "1997/98; 2018 Apertura; 2019 Apertura; 2021 Apertura; 2022 Clausura; 2022 Apertura; 2023 Clausura; 2024 Apertura", "vários",
  "A final do mata-mata e a 'grande final' (vencedor da fase regular x vencedor do mata-mata) ficam na mesma fase 'Final' (4 jogos; 3 clubes em 2018, 2021 e 2024 Apertura). 1997/98: 'Final do Clausura' com 4 jogos e 3 clubes.",
  f"RSSSF cos2019/cos2022/cos2025: 'Final' (mata-mata) e depois 'Final' entre os vencedores das duas fases; Wikipédia es (coluna Resultado). Campeão e vice estão certos. | SUGESTÃO: fase 'Grande final' para a decisão entre os vencedores das duas fases; mexer em: coleta/crc-1/ler_rsssf.py FASES",
  f"{RS}c/cos2019.html; {WPCRC}", "baixa", "coleta-concacaf")
a("CRC1-012", "crc-1", "B rebaixados", "2007 Apertura a 2026 Clausura", "vários",
  "Nos torneios curtos só há rebaixado em 2020 Apertura e 2021 Clausura; a queda pela tabela acumulada do ano não entra (ex.: Carmelita 2018/19). Só no banco.",
  f"RSSSF cos2019 'Aggregate Table 2018/19 ... 12.AD Carmelita 44 8 11 25 50-80 35 Relegated' (idem nas outras páginas do ano). | SUGESTÃO: marcar 'rebaixado' no Clausura pelos 'Relegated' da Aggregate Table; mexer em: coleta/crc-1/importar.py situacao() e leitura da acumulada",
  f"{RS}c/cos2019.html", "alta", "coleta-concacaf")
a("CRC1-013", "crc-1", "F nome da época", "2007 Apertura a 2017 Clausura", "—",
  "Rótulos 'Apertura'/'Clausura' de 2007/08 a 2016/17.",
  f"Wikipédia es (Campeonatos cortos): 'I. 2007' (Invierno) e 'V. 2008' (Verano) até 'V. 2017'; 'A. 2017' em diante. | SUGESTÃO: nome da época na edição (Invierno/Verano), como na D-03; mexer em: coleta/crc-1/edicoes.py nome_oficial",
  WPCRC, "baixa", "coleta-concacaf")
a("CRC1-014", "crc-1", "D nomes dos autores", "2005/06", "Pérez Zeledón; Carmelita",
  "'Alexander Madrigal 49+', 'John Jairo García 47+', 'Johnny Woodly 83peb'.",
  "gols.csv; RSSSF cos06 | SUGESTÃO: tirar minuto/'+'/'peb' do nome; mexer em: coleta/crc-1/autores.py",
  f"{RS}c/cos06.html", "baixa", "coleta-concacaf")
a("CRC1-015", "crc-1", "E escudos faltando", "—", "Santos de Guápiles; Gimnástica Española; Orión; La Libertad; Municipal Puntarenas; Ramonense; Limonense; Brujas de Escazú; Turrialba; Barrio México",
  "40 de 59 clubes sem escudo; 10 deles com 8 a 42 temporadas (Santos de Guápiles 42, Gimnástica Española 39, Orión 38, La Libertad 36, Municipal Puntarenas 26).",
  "folha de contato SCRATCH/CCB/folha_crc-1_1.png | SUGESTÃO: Wikipédia es de cada clube ou calendários do ogol; mexer em: baixar_escudos.py PAGINAS",
  "painel/index.html ESCUDOS", "baixa", "banco-painel")

# ---------------- gua-1
GUAC = ("2001 Clausura (Antigua GFC), 2007 Clausura (Marquense), 2007 Apertura (Suchitepéquez), 2009 Apertura (Comunicaciones), "
        "2010 Clausura (Xelajú MC), 2011 Apertura (Comunicaciones), 2012 Clausura (Municipal), 2013 Apertura (Heredia), 2014 Clausura (Municipal), "
        "2014 Apertura (Municipal), 2015 Apertura (Guastatoya), 2016 Clausura (Comunicaciones), 2017 Clausura (Guastatoya), 2017 Apertura (Municipal), "
        "2018 Clausura (Xelajú MC), 2018 Apertura (Comunicaciones), 2019 Clausura (Malacateco), 2019 Apertura (Antigua GFC), 2021 Apertura (Comunicaciones), "
        "2023 Clausura (Antigua GFC), 2023 Apertura (Guastatoya), 2024 Clausura (Mixco), 2024 Apertura (Cobán Imperial)")
a("GUA1-001", "gua-1", "A vice (torneios curtos)", "23 edições de 2001 Clausura a 2024 Apertura", "ver a lista",
  "Vice = 2º da tabela da fase regular, não o finalista: ex. 2023 Apertura vice Achuapa (pódio no site: Achuapa 2º), mas a final foi Comunicaciones x Guastatoya (6º da tabela); 2024 Clausura vice Antigua GFC, finalista Mixco. A classificação final é a tabela da fase regular com o campeão puxado para o 1º (sem fase alcançada). No ar.",
  f"Wikipédia es (Torneos cortos, coluna Subcampeón) e os próprios jogos da fase 'Final' do pacote; vice certo: {GUAC}. | SUGESTÃO: vice = perdedor da final; classificação por fase alcançada e depois a campanha (D-02 A); mexer em: coleta/gua-1/importar.py classificacao() (hoje fica com a tabela publicada da fase regular e só move o campeão) e o vice da linha 374 (final[1])",
  WPGUA, "alta", "coleta-concacaf")
a("GUA1-002", "gua-1", "A vice (temporadas longas com fase final)", "1957/58; 1969/70; 1975; 1977; 1979/80; 1980; 1981; 1985/86; 1989/90; 1990/91; 1992/93; 1993/94; 1994/95; 1998/99", "ver a lista",
  "Vice = 2º da tabela da fase regular: 1957/58 Aurora, 1969/70 Comunicaciones, 1975 Municipal, 1977 Xelajú MC, 1979/80 Juventud Retalteca, 1980 Galcasa, 1981 Cobán Imperial, 1985/86 Aurora, 1989/90 Galcasa, 1990/91 Juventud Retalteca, 1992/93 Suchitepéquez, 1993/94 Sacachispas, 1994/95 Municipal, 1998/99 Aurora. No ar.",
  f"Wikipédia es (subcampeón): 1957-58 Municipal, 1969-70 Aurora, 1975 Comunicaciones, 1977-78 Municipal, 1979-80 Cobán Imperial, 1980 Juventud Retalteca, 1981 Xelajú MC, 1985 Juventud Retalteca, 1989-90 Suchitepéquez, 1990-91 Municipal, 1992-93 Comunicaciones, 1993-94 Escuintla, 1994-95 Aurora, 1998-99 Municipal. A RSSSF confirma onde tem a fase final: guat58 'Second Place Playoff Municipal 2-1 Aurora'; guat70 'Hexagonal Final 2.Aurora'; guat75 'Triangular Final 2.Comunicaciones'; guat94 'Championship Playoff Municipal, Escuintla'; guat99 'Title Playoff 2.Municipal'. | SUGESTÃO: vice da fase final (Wikipédia es onde a RSSSF não tem a fase final) e a classificação com a fase final no topo; mexer em: coleta/gua-1/importar.py classificacao() e VICES",
  f"{WPGUA}; {RS}g/guat58.html; {RS}g/guat70.html; {RS}g/guat75.html; {RS}g/guat99.html", "alta", "coleta-concacaf")
a("GUA1-003", "gua-1", "C repescagem contra a 2ª divisão (aviso do painel)", "1998/99", "Achuapa; Chimaltenango; Jalapa",
  "Os jogos 'Suchitepéquez 2-1 Achuapa', 'Sacachispas 3-1 Chimaltenango' e 'Carchá 5-0 Jalapa' estão no 'Grupo do rebaixamento'; os três clubes da 2ª divisão ficam com jogos e fora da tabela.",
  f"RSSSF guat99 'Relegation Playoffs' (Achuapa, Chimaltenango e Jalapa estão na tabela da 2ª divisão da mesma página). Plano 2.2: promoção contra outra divisão fica fora da tabela. Aviso do painel = ERRO DO PACOTE. | SUGESTÃO: fase 'Desempate do rebaixamento' (ou tirar os jogos); mexer em: coleta/gua-1/ler_rsssf.py FASES",
  f"{RS}g/guat99.html", "media", "coleta-concacaf")
a("GUA1-004", "gua-1", "E mesmo clube em dois cadastros (aviso do painel)", "1996/97", "Fundazúcar; Azucareros",
  "O jogo 'Izabal JC 1-1 Fundazúcar' (rodada 1) é de um clube 'Fundazúcar' que só tem esse jogo e fica fora da tabela; o Azucareros (6º, 22 jogos na tabela) fica com 21.",
  f"RSSSF guat97: a tabela da 1ª fase tem 'Azucareros 22 7 9 6 25-19 30' e não tem Fundazúcar; os outros jogos do clube são 'Azucareros'. Aviso do painel = ERRO DO PACOTE. | SUGESTÃO: 'Fundazucar' -> 'Azucareros' (1996/97); mexer em: coleta/gua-1/clubes_gua.py REGRAS (r'fundazucar')",
  f"{RS}g/guat97.html", "media", "coleta-concacaf")
a("GUA1-005", "gua-1", "C datas do mata-mata", "52 edições", "vários",
  "306 jogos de mata-mata com data repetida do clube. Ex.: 2023 Apertura, final Guastatoya 1-1 Comunicaciones e Comunicaciones 1-0 Guastatoya em 2023-12-10 (data da semifinal).",
  f"Mesma causa do HON1-001 (título com data: 'First Leg [Dec 14]'). | SUGESTÃO: idem HON1-001; mexer em: {LEITOR} ler()",
  f"{RS}g/guat2024.html", "media", "coleta-concacaf")
a("GUA1-006", "gua-1", "C nome de fase", "1997/98", "—",
  "Fase 'Final' com 30 jogos e 6 clubes (é o hexagonal final).",
  "RSSSF guat98 (Hexagonal) | SUGESTÃO: 'Fase final' (liga); mexer em: coleta/gua-1/ler_rsssf.py FASES",
  f"{RS}g/guat98.html", "baixa", "coleta-concacaf")
a("GUA1-007", "gua-1", "B rebaixados", "1999 Apertura a 2026 Clausura", "vários",
  "Nos torneios curtos só há rebaixado em 2001 Reordenamiento e 2002 Clausura. Só no banco.",
  f"RSSSF guat2019 'Tabla Anual 2018/19 ... 11.Chiantla Relegated, 12.Petapa Relegated' (idem nas outras páginas do ano). | SUGESTÃO: marcar 'rebaixado' no Clausura pelos 'Relegated' da Tabla Anual; mexer em: coleta/gua-1/importar.py situacao()",
  f"{RS}g/guat2019.html", "alta", "coleta-concacaf")
a("GUA1-008", "gua-1", "D nomes dos autores", "2006 Apertura; 2008; 2009 Clausura; 2024 Clausura", "Xelajú MC; Petapa; Antigua GFC",
  "'Miguel Fern?ez' (6 gols), 'Tr?ito Montepe', 'Feb 4] players simultaneously'.",
  "gols.csv | SUGESTÃO: ler a página com a codificação certa (Fernández, Tránsito Montepeque) e tirar a nota; mexer em: coleta/gua-1/autores.py / ler_rsssf.linhas()",
  f"{RS}g/guat2009.html", "baixa", "coleta-concacaf")
a("GUA1-009", "gua-1", "A número de clubes", "1961/62; 1965/66; 1969/70; 1970/71; 1971; 1978; 1988/89; 1996/97; 1998/99", "—",
  "num_clubes do edicoes.csv maior que a tabela (24, 14, 12, 14, 12, 19, 13, 13 e 15 contra 12, 12, 10, 10, 10, 12, 12, 12 e 12): conta clubes da repescagem/2ª divisão.",
  "RSSSF guat70 (Repechaje com Cobán e Retalteca, da 2ª) | SUGESTÃO: num_clubes = clubes da 1ª divisão; mexer em: coleta/gua-1/importar.py (num_clubes)",
  f"{RS}g/guat70.html", "baixa", "coleta-concacaf")
a("GUA1-010", "gua-1", "E escudos faltando", "—", "Tipografía Nacional; Juventud Retalteca; Escuintla; Jalapa; Galcasa; Izabal JC; IRCA; Tally Juca; Finanzas; Amatitlán",
  "40 de 68 clubes sem escudo; 10 com 8 a 37 temporadas (Tipografía Nacional 37, Juventud Retalteca 30, Escuintla 27, Jalapa 25, Galcasa 17).",
  "folha de contato SCRATCH/CCB/folha_gua-1_1.png | SUGESTÃO: Wikipédia es de cada clube; mexer em: baixar_escudos.py PAGINAS",
  "painel/index.html ESCUDOS", "baixa", "banco-painel")

# ---------------- slv-1
a("SLV1-001", "slv-1", "A campeão", "2020 Clausura", "Once Deportivo de El Salvador; El Vencedor",
  "Campeão Once Deportivo e vice El Vencedor (tabela de 11 rodadas do torneio abandonado). No ar (pódio de 2020 Clausura).",
  "Wikipédia en (List of Salvadoran football champions): 'Season Cancelled due to the COVID-19 pandemic; Once Deportivo were originally given the championship ... but the title was later retracted' (El Gráfico, 29/04/2020: 'FESFUT ya no reconoce al Once Deportivo como campeón'); Wikipédia es: 'Torneo cancelado'. A RSSSF (elsalchamp, elsal2020) ainda dá o título. | SUGESTÃO (decisão do Guilherme): edição sem campeão, como o Clausura 2023, com a nota; mexer em: coleta/slv-1/edicoes.py lista() / explicacoes.py",
  "https://en.wikipedia.org/wiki/List_of_Salvadoran_football_champions; https://www.elgrafico.com/futbol/FESFUT-ya-no-reconoce-al-Once-Deportivo-como-campeon-y-congela-el-descenso-y-ascenso-20200429-0024.html; " + WPSLV, "alta", "coleta-concacaf")
a("SLV1-002", "slv-1", "A vice", "1987/88", "Luis Ángel Firpo; FAS",
  "Vice Luis Ángel Firpo (3º da fase regular, puxado para o 2º). No ar.",
  f"RSSSF elsalhist 1987/88 'Second Stage Final Table: 1.CD Águila 8, 2.CD FAS 6, 3.Luis Ángel Firpo 5, 4.Acajutla 5'; Wikipédia es e en: subcampeón FAS (a lista elsalchamp diz 'not determined'). | SUGESTÃO: vice FAS; mexer em: coleta/slv-1/edicoes.py lista() (vice) / explicacoes.py",
  f"{RS}e/elsalhist.html; {WPSLV}", "alta", "coleta-concacaf")
a("SLV1-003", "slv-1", "B clube fora da tabela (aviso do painel)", "2006 Apertura; 2007 Clausura", "Independiente de San Vicente",
  "Independiente de San Vicente tem 18 jogos em cada torneio e não está na classificação (9 de 10 clubes); a queda de 2006/07 também falta.",
  f"RSSSF elsal07: '10.Indep. Nacional 1906 18 4 3 11 13-32 15' e na tabela anual '10.Indep. Nacional 1906 36 8 8 20 29-59 32 Relegated': o número no nome ('1906') faz o leitor de tabelas descartar a linha. Aviso do painel = ERRO DO PACOTE. | SUGESTÃO: aceitar nome com número em _LINHA_TAB (os 7 últimos números são J V E D GP GC P) ou escrever o número por extenso em linhas(); mexer em: {LEITOR} linha_tabela() ou coleta/slv-1/ler_rsssf.linhas()",
  f"{RS}e/elsal07.html", "media", "coleta-concacaf")
a("SLV1-004", "slv-1", "B classificação de uma fase só", "2020 Apertura; 2021 Clausura", "todos",
  "Classificação final = as tabelas da 2ª fase de grupos (10 jogos); a 1ª fase de grupos (6 jogos) e o mata-mata não contam (os clubes têm 16 a 22 jogos).",
  f"RSSSF elsal2021: 'First Group Stage' (3 grupos, 6 jogos), 'Second Group Stage' (2 grupos, 10 jogos), 'Playoff Stage'. | SUGESTÃO: classificação calculada com todos os jogos do torneio, por fase alcançada; mexer em: coleta/slv-1/importar.py classificacao()",
  f"{RS}e/elsal2021.html", "media", "coleta-concacaf")
a("SLV1-005", "slv-1", "C datas do mata-mata", "49 edições", "vários",
  "227 jogos de mata-mata com data repetida do clube e 24 sem data. Ex.: 2014 e 2015 Clausura, 'Desempate do título' com data anterior à da semifinal.",
  f"Mesma causa do HON1-001. | SUGESTÃO: idem HON1-001; mexer em: {LEITOR} ler()",
  f"{RS}e/elsal2015.html", "media", "coleta-concacaf")
a("SLV1-006", "slv-1", "B rebaixados", "1999 Apertura a 2026 Clausura", "vários",
  "Nos torneios curtos só há rebaixado em 2000 Apertura e 2001 Clausura. Só no banco.",
  f"RSSSF elsal2019 'Tabla Anual 2018/19 ... 12.Luis Ángel Firpo 44 ... 31 Relegated'; elsal07 '10.Indep. Nacional 1906 ... Relegated'. | SUGESTÃO: marcar 'rebaixado' no Clausura pelos 'Relegated' da Tabla Anual; mexer em: coleta/slv-1/importar.py situacao()",
  f"{RS}e/elsal2019.html", "alta", "coleta-concacaf")
a("SLV1-007", "slv-1", "D nomes dos autores (aparecem na Artilharia)", "1998/99; 2002 Apertura; 2006 Apertura; 2007 Apertura; 2008 Apertura", "FAS; Luis Ángel Firpo; Alianza de El Salvador; Isidro Metapán",
  "Autores 'Estadio Juan Torres (Usulutan', 'Mauricio Do Santos 12 penalties:', '2nd half', 'Manuel Martínez 65 penalties:', 'Victor Vel?uez' (4 gols); a artilharia de 1998/99 no site mostra o estádio como goleador.",
  "gols.csv; RSSSF elsal99 | SUGESTÃO: tirar estádio/notas do texto dos autores e ler com a codificação certa (Velásquez); mexer em: coleta/slv-1/autores.py / CONSERTA_TEXTO",
  f"{RS}e/elsal99.html", "baixa", "coleta-concacaf")
a("SLV1-008", "slv-1", "F nome de grupo", "2022 Apertura", "—",
  "Grupos 'Grupo A' e 'Grupo B' na Primeira fase (o painel escreve 'Grupo Grupo A').",
  "varredura (revisao/CCB/varredura_saida.txt) | SUGESTÃO: grupo 'A'/'B'; mexer em: coleta/slv-1/ler_rsssf.py (grupo)",
  f"{RS}e/elsal2023.html", "baixa", "coleta-concacaf")
a("SLV1-009", "slv-1", "E identidade (vaga comprada)", "1927; 1928; 1929/30; 2025 Apertura; 2026 Clausura", "Hércules de El Salvador",
  "O Hércules de 2025 (ficou com a vaga do Once Deportivo) e o Hércules campeão de 1927 a 1929/30 são um cadastro só (o escudo é o do histórico, 'C.D. Hércules 1904').",
  "coleta/slv-1/clubes_slv.py: 'o Hércules de 2025 é tratado como o histórico Hércules renascido'; plano de coleta 2.2 (25/11, depois desta coleta): 'A mudança de cidade, a compra de vaga e a refundação geram outro clube'. | SUGESTÃO (decisão do Guilherme): separar o Hércules de 2025 do histórico; mexer em: coleta/slv-1/clubes_slv.py REGRAS",
  "docs/coleta/plano-de-coleta.md seção 2.2; coleta/slv-1/clubes_slv.py", "baixa", "coleta-concacaf")
a("SLV1-010", "slv-1", "E homônimo (sem acento/espaço)", "1942; 1943 e outras", "Ferrocarril",
  "'Ferrocarril' (Santa Ana, SLV) e 'Ferro Carril' (bra-rs-1) ficam iguais sem espaço.",
  "revisao/CCB/homonimos.py (data/coleta/bra-rs-1/pacote/clubes.csv) | SUGESTÃO: 'Ferrocarril de Santa Ana'; mexer em: coleta/slv-1/clubes_slv.py",
  "data/coleta/slv-1/pacote/clubes.csv", "baixa", "coleta-concacaf")
a("SLV1-011", "slv-1", "E escudos faltando", "—", "Once Municipal; Juventud Olímpica; ADET; Vista Hermosa; Sonsonate FC; San Salvador FC; Atlante de El Salvador; Santa Anita; Once Lobos; Quequeisque",
  "45 de 71 clubes sem escudo; 10 com 8 a 32 temporadas (Once Municipal 32, Juventud Olímpica 28, ADET 15, Vista Hermosa 14).",
  "folha de contato SCRATCH/CCB/folha_slv-1_1.png | SUGESTÃO: Wikipédia es de cada clube; mexer em: baixar_escudos.py PAGINAS",
  "painel/index.html ESCUDOS", "baixa", "banco-painel")

# ---------------- pan-1
a("PAN1-001", "pan-1", "B clube fora da tabela (aviso do painel)", "1997/98; 1998/99; 2000/01; 2005 Apertura; 2005 Clausura; 2006 Apertura; 2006 Clausura", "Sporting San Miguelito",
  "Sporting San Miguelito tem os jogos e não está na classificação em 7 edições (no site, no fim da tabela com '—').",
  f"RSSSF panama98 ' 4.Sporting 89 14 4 5 5 14-18 17'; panama05 ' 8.Sporting '89 18 4 5 9 13-21 17': o número no nome faz o leitor de tabelas descartar a linha. Aviso do painel = ERRO DO PACOTE. | SUGESTÃO: idem SLV1-003 (nome com número); mexer em: {LEITOR} linha_tabela() ou coleta/pan-1/ler_rsssf.linhas()",
  f"{RS}p/panama98.html; {RS}p/panama05.html", "media", "coleta-concacaf")
a("PAN1-002", "pan-1", "C jogo de outra competição", "1998/99", "Árabe Unido; San Francisco",
  "Fase 'Final' com 'Árabe Unido 1-0 San Francisco' além da final contra o Tauro (2 jogos, 3 clubes); a final está em 1999-01-31.",
  f"RSSSF panama99: 'Championship Final [Feb 7] Arabe Unido 3-0 Tauro'; 'UNCAF Cup Qualifying Match [Dec 1998] Arabe Unido 1-0 S Francisco'. | SUGESTÃO: tirar o jogo da UNCAF; final em 1999-02-07; mexer em: coleta/pan-1/edicoes.py (fim do trecho em 'UNCAF')",
  f"{RS}p/panama99.html", "media", "coleta-concacaf")
a("PAN1-003", "pan-1", "C data impossível", "2023 Apertura", "San Francisco; CD Universitario",
  "San Francisco 2-1 CD Universitario em 2023-04-31 (no banco também).",
  f"RSSSF panama2023 'Round 12 [Apr 31]' (erro da página: a rodada 11 é de 24-26/03 e o jogo seguinte de 01/04). | SUGESTÃO: 2023-03-31; mexer em: coleta/pan-1/explicacoes.py CORRIGE (e fixa_data() recusar dia inexistente)",
  f"{RS}p/panama2023.html", "baixa", "coleta-concacaf")
a("PAN1-004", "pan-1", "C datas do mata-mata", "45 edições", "vários",
  "158 jogos de mata-mata com data repetida do clube e 23 sem data. Ex.: 2025 Apertura, semifinal CD Universitario 1-2 San Francisco e final Plaza Amador 6-0 San Francisco em 2025-05-24.",
  f"Mesma causa do HON1-001. | SUGESTÃO: idem HON1-001; mexer em: {LEITOR} ler()",
  f"{RS}p/panama2025.html", "media", "coleta-concacaf")
a("PAN1-005", "pan-1", "B rebaixados", "1988 a 2026 Clausura", "vários",
  "Só 2 rebaixados marcados em 66 edições. Só no banco.",
  f"RSSSF panama2019 'Aggregate Table ... 10.Santa Gema FC 36 ... 22 Relegated' (idem nas outras páginas do ano). | SUGESTÃO: marcar 'rebaixado' pela tabela acumulada; mexer em: coleta/pan-1/importar.py situacao()",
  f"{RS}p/panama2019.html", "alta", "coleta-concacaf")
a("PAN1-006", "pan-1", "D nomes dos autores (aparecem na Artilharia)", "1996/97; 2006 Clausura a 2009 Apertura", "vários",
  "24 autores com lixo: 'all games 1-0 to the winners' (1996/97, aparece como goleador do Tauro), 'date?', 'Óscar Vargas Oct 31?', 'Anthony Basile 1-0', 'Ángel Lombardo ~90', 'Julio Medina 45+', 'Jhon Valenzuela79', 'Anthony Basile 70püen'...",
  "gols.csv | SUGESTÃO: tirar placar parcial, minuto e notas do nome; mexer em: coleta/pan-1/autores.py",
  f"{RS}p/panama08.html", "baixa", "coleta-concacaf")
a("PAN1-007", "pan-1", "D artilheiro de uma final só", "1994/95 LINFUNA; 1995/96 LINFUNA", "Árabe Unido",
  "artilheiros.csv dá como artilheiro Carlos Rodríguez (1994/95) e Lisandro Solís (1995/96) com 1 gol: é o único gol do único jogo (a final).",
  "RSSSF panamachamp (LINFUNA: só a final 1-0) | SUGESTÃO: sem artilheiro nessas edições; mexer em: coleta/pan-1/importar.py (artilheiros só com a edição completa)",
  f"{RS}p/panamachamp.html", "baixa", "coleta-concacaf")
a("PAN1-008", "pan-1", "C mando de campo", "2014 Apertura; 2017 Clausura; 2024 Apertura", "Alianza de Panamá; Tauro; Atlético Veragüense; CD Universitario; Plaza Amador",
  "4 jogos com mandante e visitante trocados em relação ao transfermarkt: Tauro x Alianza (2014-10-19), CD Universitario x Atlético Veragüense (2017-04-30), Plaza Amador x Alianza (2024-02-03) e Alianza x Plaza Amador (2024-04-14).",
  "transfermarkt PN1A/PN1C (gesamtspielplan) x RSSSF; só duas fontes, conferir numa terceira (ogol) antes de trocar | SUGESTÃO: conferir no ogol e, se confirmar, trocar o mando em CORRIGE; mexer em: coleta/pan-1/explicacoes.py",
  "https://www.transfermarkt.com/x/gesamtspielplan/wettbewerb/PN1A/saison_id/2023", "baixa", "coleta-concacaf")

with open(S + "/achados_CCB.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    w.writerows(A)
print(len(A), sorted(Counter((x[1], x[8]) for x in A).items()))
