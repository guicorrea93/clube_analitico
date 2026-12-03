"""Grava SCRATCH/achados_EUA.csv (revisão de 03/12/2026: ned-1, sco-1, bel-1). Uso: python -I -X utf8 revisao/EUA/gerar_achados.py <saida.csv>"""
import csv, sys
from collections import Counter

FB = "https://www.fitbastats.com/celtic/comphist_tables.php?opposition=0&from={0}&to={0}&competition=1&venue=0"
FR = "https://www.fitbastats.com/{1}/team_results_season.php?opposition=0&from={0}&to={0}&competition=1&venue=0"
TM = "https://www.transfermarkt.com/{0}/gesamtspielplan/wettbewerb/{1}/saison_id/{2}"
A = []


def ad(*r):
    assert len(r) == 11, r[0]
    A.append(r)


# ---------------------------------------------------------------- ned-1
ad("NED1-001", "ned-1", "A campeões (era antiga)", "1888/89; 1889/90; 1892/93; 1896/97", "Concordia (1890); Koninklijke HFC; RAP Amsterdam",
   "Sem campeão nas 4 edições (nota 'sem campeão declarado' em 1892/93 e 1896/97). Títulos no painel: RAP Amsterdam 4, Koninklijke HFC 1, Concordia 0. Em 1892/93 o 1º da tabela é o Koninklijke HFC (8 pts) e em 1896/97 o RAP.",
   "RSSSF (nedchamp.html, base da coleta): 1892/93 'not awarded', 1896/97 'not contested' (campeões de seção RAP e Vitesse), 1888/89 e 1889/90 sem liga. "
   "Wikipédia en (List of Dutch football champions, citando voetbalarchieven.nl) e voetbalarchieven.nl: 1888/89 Concordia, 1889/90 HFC, 1892/93 HFC, 1896/97 RAP (RAP 5 títulos, HFC 3); "
   "voetbalarchieven diz que até 1897 o título era 'officieus' (o campeão do oeste), o que vale também para 1890/91-1895/96, que o pacote já conta. "
   "| SUGESTÃO: decisão do Guilherme (decisoes_EUA.md, NED-A). Se B: campeão Koninklijke HFC em 1892/93 e RAP Amsterdam em 1896/97 (RAP 5, HFC 2); fonte: https://www.voetbalarchieven.nl/overzichten/overzicht-kampioenen/ ; "
   "mexer em: coleta/ned-1/antigo.py (campeões lidos de nedchamp.html, dicionário camp: exceção para 1892 e 1896)",
   "https://en.wikipedia.org/wiki/List_of_Dutch_football_champions ; https://www.voetbalarchieven.nl/overzichten/overzicht-kampioenen/ ; https://www.rsssf.org/tablesn/nedchamp.html",
   "alta", "coleta-europa", "aberto")
ad("NED1-002", "ned-1", "F pódio de edição sem campeão", "1892/93; 1896/97; 2019/20", "HVV Den Haag; AZ Alkmaar; Ajax",
   "Edição sem campeão mostra vice e pódio: 2019/20 Resumo com o Ajax no degrau dourado '1º' e o AZ como '2º'; o Pódio por clube conta vice para o HVV em 1892/93 e 1896/97 (3 vices) e para o AZ em 2019/20.",
   "KNVB: '2020 geen kampioen' (competição encerrada sem campeão); sem campeão não há vice. "
   "| SUGESTÃO: quando campeao é vazio, ED.vice e ED.terceiro vazios e o pódio da edição sem degraus (só a tabela); mexer em: gerar_dashboard_v2.py (ED: vice/terceiro) e painel/index.html (cp-podio quando e.campeao é null)",
   "https://www.knvb.nl/competities/eredivisie/historie ; https://clubeanalitico.pages.dev/?c=ned-1#campeonato/resumo/2019%2F20",
   "baixa", "banco-painel", "aberto")
ad("NED1-003", "ned-1", "C datas", "1969/70; 1979/80", "PSV; Telstar; PEC Zwolle; Twente",
   "1969/70: PSV 3-1 Telstar em 17/08/1969 (rodada 19) e Telstar 0-1 PSV em 28/12/1969 (rodada 2): datas trocadas entre os dois jogos. 1979/80: PEC Zwolle com 2 jogos em 13/02/1980 (Twente 1-0 PEC Zwolle e PEC Zwolle 2-2 Willem II).",
   "ogol e transfermarkt: Telstar 0-1 PSV em 17/08/1969 (rodada 2) e PSV 3-1 Telstar em 28/12/1969 (rodada 19); transfermarkt: Twente 1-0 PEC Zwolle em 20/02/1980 (engsoccerdata e ogol dão 13/02). "
   "| SUGESTÃO: 1969/70 PSV x Telstar em 1969-12-28 e Telstar x PSV em 1969-08-17; 1979/80 Twente x PEC Zwolle em 1980-02-20 (fonte: transfermarkt, gesamtspielplan NL1 1969 e 1979); "
   "mexer em: data/coleta/ned-1/correcoes/ (datas, com a fonte) ou dicionário de datas em coleta/ned-1/importar.py; vale testar no importador: data da base a mais de 45 dias da mediana da rodada do ogol fica com a data do ogol",
   TM.format("eredivisie", "NL1", 1969) + " ; " + TM.format("eredivisie", "NL1", 1979), "media", "coleta-europa", "aberto")
ad("NED1-004", "ned-1", "C datas (1 dia, sem terceira fonte)", "1969/70; 1975/76; 1979/80; 1984/85; 1993/94", "vários",
   "Datas 1 dia diferentes do transfermarkt: 1975/76 56 jogos, 1979/80 cerca de 120, 1984/85 95 (banco = engsoccerdata = ogol no domingo; TM no sábado); 1993/94 83 (banco = engsoccerdata = football-data no sábado; TM = ogol no domingo). Placar igual em todos.",
   "transfermarkt gesamtspielplan NL1: 15 temporadas comparadas inteiras (4.152 jogos), placar igual em 4.151; o único diferente (SVV 1-3 Telstar, 1969/70) é erro do TM, porque as tabelas fecham com 1-3. "
   "| SUGESTÃO: não mudar sem terceira fonte (jornais, Delpher); anotar como limite de fonte; mexer em: coleta/comum-europa/documentar.py (LIMITES do ned-1)",
   TM.format("eredivisie", "NL1", 1979) + " ; " + TM.format("eredivisie", "NL1", 1993), "baixa", "coleta-europa", "aberto")
ad("NED1-005", "ned-1", "D artilheiros (nomes)", "1956/57-2025/26", "—",
   "Artilheiros só com o sobrenome da RSSSF ('Dillen', 'Canjels', 'Bergkamp') e grafias estranhas: 'Cruĳff' (1966/67, 1971/72), 'Van Nistelrooĳ' (1998/99, 1999/00), 'Kuĳt' (2004/05) com a letra 'ĳ', 'Jøorgensen' (2016/17), 'Kerkhoffs' (1962/63). "
   "Os gols batem com a Wikipédia en em todas as temporadas comparadas (1991/92 Bergkamp 24: a en diz 22, a nl confirma 24).",
   "Wikipédia en (List of Dutch football champions, coluna Top scorer): Coen Dillen, Johan Cruyff, Ruud van Nistelrooy, Dirk Kuyt, Nicolai Jørgensen, Pierre Kerkhofs. "
   "| SUGESTÃO: nome completo pela lista da Wikipédia en; 'ĳ' -> 'ij' (Johan Cruijff, Ruud van Nistelrooij, Dirk Kuijt); 'Jøorgensen' -> 'Nicolai Jørgensen'; mexer em: coleta/ned-1/importar.py (leitura de nedtops.html; criar NOMES_ARTILHEIRO como no bel-1)",
   "https://en.wikipedia.org/wiki/List_of_Dutch_football_champions ; https://nl.wikipedia.org/wiki/Eredivisie_1991/92", "baixa", "coleta-europa", "aberto")
ad("NED1-006", "ned-1", "B desempate de rebaixamento e nota de 1957/58", "1957/58", "GVAV; Elinkwijk; SC Enschede",
   "GVAV em 16º (rebaixado) acima do Elinkwijk em 17º (ficou), embora o GVAV tenha perdido o jogo extra (Elinkwijk 2-1); a faixa de rebaixamento da Corrida pula o 17º. A nota da coleta diz 'DOS e Ajax empatados em pontos' e 'o último lugar também (Elinkwijk 2-1 GVAV)'.",
   "Wikipédia en 1957-58 Eredivisie: DOS e SC Enschede empatados com 47 pontos (DOS 1-0 na prorrogação, em Nijmegen); play-off de rebaixamento Elinkwijk 2-1 GVAV ('therefore GVAV relegated'); o último foi o BVV. "
   "| SUGESTÃO: Elinkwijk 16º e GVAV 17º (quem perde o desempate fica abaixo); EXPLICACOES[1957]: 'DOS e SC Enschede empatados' e 'o rebaixamento também (Elinkwijk 2-1 GVAV)'; mexer em: coleta/ned-1/importar.py (EXPLICACOES e ordem final de 1957)",
   "https://en.wikipedia.org/wiki/1957–58_Eredivisie", "baixa", "coleta-europa", "aberto")
ad("NED1-007", "ned-1", "E escudos faltando", "1888/89-1955/56", "HVV Den Haag; RAP Amsterdam; Koninklijke HFC; HBS Den Haag; Be Quick Groningen; Velocitas e outros",
   "34 dos 93 clubes sem escudo (bolinha de cor), quase todos da era antiga: HVV Den Haag (17 edições, 10 títulos), Be Quick Groningen (13), RAP Amsterdam (9; 4 títulos), Koninklijke HFC (9), Velocitas (9), HBS Den Haag (7; 3 títulos), Quick Den Haag, Stormvogels, RCH Heemstede, Limburgia. "
   "Escudos iguais GVAV/Groningen, Alkmaar '54/AZ e Rapid JC/Roda JC já estão no CL4-033.",
   "Os clubes têm artigo na Wikipédia nl/en (ex.: https://nl.wikipedia.org/wiki/HVV_(voetbalclub)). | SUGESTÃO: buscar os escudos na Wikipédia nl; mexer em: baixar_escudos.py (PAGINAS)",
   "folha de contato: SCRATCH/EUA/folha_ned-1_1.png e folha_ned-1_2.png", "baixa", "banco-painel", "aberto")
# ---------------------------------------------------------------- sco-1
ad("SCO1-001", "sco-1", "C datas com ano 0000", "1890/91-1914/15 (17 edições)", "vários",
   "674 jogos com o ano '0000' na data (pacote e banco): 88 '0000-00-00' (1890/91 20, 1894/95 68) e 586 '0000-MM-DD' (1905/06 100, 1892/93 90, 1890/91 20, 1894/95 16, 1897/98, 1898/99, 1900/01, 1901/02 e 1913/14 40 cada; "
   "1891/92, 1899/00, 1902/03, 1903/04, 1904/05, 1910/11, 1911/12 e 1914/15 20 cada). Ex.: Celtic 2-0 Cowlairs '0000-00-00' (1890/91).",
   "O ogol grava esses jogos sem o ano no link (/jogo/0000-04-25-...). fitbastats (resultados por clube, com a data completa): Celtic 2-0 Cowlairs em 14/03/1891; dos 62 jogos '0000' da amostra, 45 têm o dia e o mês certos e 17 não (ex.: Celtic 1894/95: Hearts 4-0 Celtic em 16/02/1895). "
   "| SUGESTÃO: '0000-MM-DD' -> ano pela temporada (mês >= 7: ano de início; senão, o seguinte), conferido com o fitbastats; '0000-00-00' -> data do fitbastats (página de resultados de cada clube na temporada); barrar ano 0000 no pacote.py/testar_carga.py; "
   "mexer em: coleta/sco-1/importar.py (jogos do ogol) e coleta/comum-europa/ogol.py (calendario: data tirada do link)",
   FR.format(103, "celtic") + " ; " + FR.format(121, "celtic"), "media", "coleta-europa", "aberto")
ad("SCO1-002", "sco-1", "C datas erradas (ogol)", "1891/92; 1894/95; 1976/77; 1977/78; 1978/79; 1979/80; 1983/84; 2007/08", "vários",
   "Datas do ogol contra duas fontes: 1891/92 Dumbarton 8-2 Clyde em 15/11/1891 (domingo), Abercorn 3-3 Clyde e Clyde 2-0 Cambuslang em 15/12/1891; 1894/95 Celtic 4-0 Leith em 25/08/1894; 1976/77 Hibernian 1-1 Hearts em 26/10/1976; "
   "1977/78 Rangers 0-2 Hibernian em 20/03/1977 (antes da temporada); 1978/79 Dundee United 2-1 Celtic em 14/10/1978 (mesmo dia do outro Dundee United x Celtic: 'jogo repetido' na varredura); 1979/80 Partick 0-0 Celtic em 27/10/1979 (Celtic com 2 jogos no dia); "
   "1983/84 4 jogos em 17/09/1993 e 5 em 12/04/1984; 2007/08 St Mirren 0-3 Rangers em 11/08/2007 (Rangers com 2 jogos no dia).",
   "fitbastats: 14/11/1891, 26/12/1891, 19/12/1891, 16/03/1895, 30/10/1976, 20/08/1977, 11/04/1979, 06/10/1979, 17/09/1983 (Dundee 1-2 Hearts, Hibernian 3-1 St Mirren, Rangers 0-2 Aberdeen, St Johnstone 1-2 Dundee United), "
   "12/05/1984 (Celtic 1-1 Dundee United, Motherwell 0-1 Hearts, Dundee 2-0 St Johnstone, Hibernian 0-0 Rangers, St Mirren 3-2 Aberdeen); transfermarkt: St Mirren 0-3 Rangers em 19/05/2008. "
   "| SUGESTÃO: estas datas; conferir no fitbastats os outros casos de 'clube com 2 jogos no mesmo dia' da varredura (1896/97 Dundee e Hearts em 22/08/1896; 1912/13 Clyde e Hamilton em 17/08/1912; 1916/17 Clyde em 14/04/1917, Rangers e Queen's Park em 21/04/1917; "
   "1923/24 Ayr e Falkirk em 05/04/1924; 1924/25 Airdrieonians em 07/03/1925; 1928/29 Queen's Park em 25/12/1928); o Celtic com 2 jogos em 15/04/1916 é real; mexer em: data/coleta/sco-1/correcoes/ (datas, com a fonte) ou dicionário de datas em coleta/sco-1/importar.py",
   FR.format(29, "hearts") + " ; " + FR.format(34, "celtic") + " ; " + TM.format("scottish-premiership", "SC1", 2007), "media", "coleta-europa", "aberto")
ad("SCO1-003", "sco-1", "B punições que não existiram", "1920/21; 1997/98", "Celtic; Dunfermline",
   "1920/21 Celtic com -6 pontos (60; 30 V, 6 E, 6 D = 66) e 1997/98 Dunfermline com -1 (36; 8 V, 13 E, 15 D = 37), as duas 'punições tiradas da tabela da RSSSF'; a ficha lista as duas. A ordem não muda.",
   "Wikipédia en (1920-21 Scottish Division One: Celtic 66; 1997-98 Scottish Premier Division: Dunfermline 37) e fitbastats (66 e 37): ponto a menos só na RSSSF é erro de digitação, pela regra da própria coleta. "
   "| SUGESTÃO: Celtic 1920/21 com 66 pontos e Dunfermline 1997/98 com 37 (ajuste 0); só aceitar punição da RSSSF quando a Wikipédia também a traz (ou numa lista PUNICOES com a fonte); mexer em: coleta/sco-1/importar.py (bloco 'punição que só a RSSSF traz', perto da linha 601)",
   FB.format(85) + " ; " + FB.format(15) + " ; https://en.wikipedia.org/wiki/1920–21_Scottish_Division_One", "media", "coleta-europa", "aberto")
ad("SCO1-004", "sco-1", "B rebaixado (Rangers 2012)", "2011/12", "Rangers",
   "Rangers (2º, 73 pontos) marcado 'rebaixado' em 2011/12 no pacote e no banco; na Corrida de 2011/12 a faixa de rebaixamento aparece no 2º lugar (no ar).",
   "Wikipédia en 2011-12 Scottish Premier League: rebaixado só o Dunfermline (12º); a empresa do Rangers foi liquidada e o clube recomeçou na Third Division em 2012/13 (não foi rebaixamento esportivo; a coleta já decidiu que o Rangers é um clube só). "
   "| SUGESTÃO: NAO_REBAIXADOS[(2011, 'Rangers')] = 'liquidação da empresa em 2012; recomeçou na Third Division' (situacao vazia); mexer em: coleta/sco-1/importar.py (NAO_REBAIXADOS)",
   "https://en.wikipedia.org/wiki/2011–12_Scottish_Premier_League ; https://clubeanalitico.pages.dev/?c=sco-1#campeonato/corrida/2011%2F12", "alta", "coleta-europa", "aberto")
ad("SCO1-005", "sco-1", "B rebaixados de 1938/39", "1938/39", "Queen's Park; Raith Rovers; St Johnstone; Ayr United; Albion Rovers; Arbroath",
   "Rebaixados em 1938/39: St Johnstone (8º), Ayr United (14º), Albion Rovers (16º), Arbroath (17º) e Raith Rovers (20º); o Queen's Park (19º) não. Faixas de rebaixamento na Corrida no 8º, 14º, 16º-17º e 20º (no ar).",
   "Rebaixamento esportivo de 1939: Queen's Park (19º) e Raith Rovers (20º) caíram para a 2ª divisão de 1939/40; os outros quatro só ficaram fora da Divisão A na reorganização de 1946 "
   "(a Wikipédia en marca os 5 como 'Relegated to the 1946-47 Division B' e explica em nota que o Queen's Park caiu e foi incluído na Divisão A em 1946). "
   "| SUGESTÃO: decisão do Guilherme (decisoes_EUA.md, SCO-A); recomendado: rebaixados Queen's Park e Raith Rovers, com observação sobre 1946; mexer em: coleta/sco-1/importar.py (NAO_REBAIXADOS e rebaixados de 1938)",
   "https://en.wikipedia.org/wiki/1938–39_Scottish_Division_One", "media", "coleta-europa", "aberto")
ad("SCO1-006", "sco-1", "A vice com título dividido", "1890/91", "Celtic; Cambuslang; Rangers",
   "Painel: 1890/91 com vice Celtic e 3º Cambuslang (dados ED); o Pódio por clube dá um vice ao Celtic (90/91; 33 vices) e um 3º ao Cambuslang. A classificação da edição está certa (Dumbarton e Rangers em 1º, Celtic 3º) e o Rangers soma 55 títulos.",
   "Wikipédia en (List of Scottish football champions): 1890/91 Dumbarton e Rangers campeões, Celtic 3º; sem vice. "
   "| SUGESTÃO: com co_campeao, vice vazio e terceiro = Celtic (o 3º da classificação); mexer em: gerar_dashboard_v2.py (ED: vice e terceiro quando há co_campeao)",
   "https://en.wikipedia.org/wiki/List_of_Scottish_football_champions ; https://clubeanalitico.pages.dev/?c=sco-1#historia/podio", "media", "banco-painel", "aberto")
ad("SCO1-007", "sco-1", "C placares em dúvida", "1891/92; 1924/25; 1938/39", "Clyde; Abercorn; Queen's Park; St Mirren; St Johnstone; Queen of the South",
   "Três jogos em que o banco (ogol) e uma tabela publicada concordam e a outra tabela e o fitbastats discordam: 1891/92 Clyde 7-2 Abercorn (30/01/1892); 1924/25 Queen's Park 2-2 St Mirren (30/08/1924); 1938/39 St Johnstone 3-1 Queen of the South (25/01/1939).",
   "fitbastats (resultados e tabela) e Wikipédia en: Clyde 7-3 Abercorn (Clyde 63-62, Abercorn 45-59); fitbastats e RSSSF: Queen's Park 2-1 St Mirren (St Mirren 18-4-16, 65-63, 40) e St Johnstone 3-0 QoS (QoS 69-64). Duas linhagens contra duas. "
   "| SUGESTÃO: não mudar sem jornal da época (British Newspaper Archive); anotar em EXPLICACOES de 1891, 1924 e 1938; mexer em: coleta/sco-1/importar.py (EXPLICACOES)",
   FR.format(102, "clyde") + " ; " + FR.format(81, "stmirren") + " ; " + FR.format(67, "qofs"), "baixa", "coleta-europa", "aberto")
ad("SCO1-008", "sco-1", "E escudos", "—", "Clydebank (1914); Cowlairs; Port Glasgow Athletic",
   "Clydebank (1914) e Cowlairs sem escudo; Port Glasgow Athletic com o escudo do clube refundado (com '2016'). Os outros 43 escudos conferem.",
   "Wikipédia en: https://en.wikipedia.org/wiki/Clydebank_F.C._(1914) ; https://en.wikipedia.org/wiki/Cowlairs_F.C. "
   "| SUGESTÃO: escudo da Wikipédia en (ou a bolinha) e, no Port Glasgow Athletic, o escudo antigo ou nenhum; mexer em: baixar_escudos.py (PAGINAS)",
   "folha de contato: SCRATCH/EUA/folha_sco-1_1.png", "baixa", "banco-painel", "aberto")
# ---------------------------------------------------------------- bel-1
ad("BEL1-001", "bel-1", "B rebaixados (clube excluído na temporada seguinte)", "2001/02; 2008/09", "KFC Lommel SK; Excelsior Mouscron",
   "KFC Lommel SK (13º em 2001/02) e Excelsior Mouscron (11º em 2008/09) marcados 'rebaixado', mas jogaram a temporada seguinte (excluídos no meio dela, com os jogos anulados); faixas de rebaixamento na Corrida no 13º (2001/02) e no 11º (2008/09), no ar.",
   "Wikipédia en 2001-02 Belgian First Division: 'Relegated teams: Eendracht Aalst (no license), R.W.D. Molenbeek (no license)'; o próprio pacote tem o Lommel em 2002/03 e o Mouscron em 2009/10 (EXCLUIDOS). "
   "| SUGESTÃO: contar os clubes de EXCLUIDOS da temporada seguinte como presentes (prox_clubes |= set(EXCLUIDOS.get(prox, {}))): 2001/02 sem marca no Lommel e 2008/09 sem marca no Mouscron; mexer em: coleta/bel-1/importar.py (cálculo de rebaixados, perto da linha 865)",
   "https://en.wikipedia.org/wiki/2001–02_Belgian_First_Division ; https://clubeanalitico.pages.dev/?c=bel-1#campeonato/corrida/2008%2F09", "alta", "coleta-europa", "aberto")
ad("BEL1-002", "bel-1", "B jogos de desempate dentro da tabela", "2008/09; 1899/00; 1901/02; 1902/03", "Standard Liège; Anderlecht",
   "2008/09: Standard 36 J, 25-6-5, 68-27 e Anderlecht 36 J, 24-6-6, 76-32 (somam os 2 jogos do desempate do título, Anderlecht 1-1 Standard e Standard 1-0 Anderlecht), com ajuste_pontos -4 e -1 para chegar a 77 (pacote, banco e site). O mesmo nas edições de grupos com 'Desempate' (1899/00, 1901/02, 1902/03).",
   "Wikipédia en 2008-09 Belgian First Division (tabela guardada no pacote): Standard 34 J, 24-5-5, 66-26, 77; Anderlecht 34 J, 24-5-5, 75-30, 77. Plano de coleta 2.2: a fase 'Desempate' fica fora da tabela. "
   "| SUGESTÃO: classificação sem os jogos da fase Desempate (Standard 34 J 24-5-5 66-26 77 e Anderlecht 34 J 24-5-5 75-30 77, ajuste 0); mexer em: coleta/bel-1/importar.py (total = calcular(jogos, pv): tirar os jogos da fase 'Desempate')",
   "https://en.wikipedia.org/wiki/2008–09_Belgian_First_Division ; https://clubeanalitico.pages.dev/?c=bel-1#campeonato/classificacao/2008%2F09", "media", "coleta-europa", "aberto")
ad("BEL1-003", "bel-1", "F classificação sem a coluna Pts (play-offs)", "2008/09-2025/26 (17 edições com play-off ou desempate)", "—",
   "A tabela da edição esconde a coluna de pontos quando há mais de uma fase (semPts), justamente nos anos em que a ordem vem dos pontos oficiais (metade da fase regular + play-off): ex. 2023/24 Club Brugge 1º com 21 V e Union 2º com 25 V, sem pontos à vista. O tur-1 tem o mesmo efeito.",
   "Pacote: pontos oficiais em classificacao_final.pontos (recado da coleta: 'o painel não deve recalcular os pontos pela soma dos jogos'); ex. 2023/24 Club Brugge 50, Union 49. "
   "| SUGESTÃO: mostrar a coluna Pts com os pontos oficiais (ptsE + ajuste já dá o oficial) quando a edição tem fases de liga, e esconder só no mata-mata; mexer em: painel/index.html (semPts e a coluna Pts em mostrar())",
   "https://clubeanalitico.pages.dev/?c=bel-1#campeonato/classificacao/2016%2F17", "media", "banco-painel", "aberto")
ad("BEL1-004", "bel-1", "C datas", "2002/03; 2008/09; 1995/96", "Gent; Anderlecht; Antwerp; Westerlo; Charleroi; RAA Louviéroise; Excelsior Mouscron; KSK Beveren",
   "Data do ogol contra football-data e transfermarkt: 2008/09 Gent 1-2 Anderlecht em 23/01/2009 (data original do jogo adiado); 2002/03 Antwerp 1-2 Westerlo, Charleroi 1-1 RAA Louviéroise e Excelsior Mouscron 0-0 KSK Beveren em 04/12/2002 e Anderlecht 2-2 Gent em 30/08/2002. "
   "Em 1995/96, 139 jogos 1-2 dias diferentes do transfermarkt (banco = ogol = football-data): sem terceira fonte.",
   "football-data (B1 0809 e 0203) e transfermarkt: 18/02/2009; 07/12/2002 (os três); 31/08/2002. Amostra de 11 temporadas (2.771 jogos do transfermarkt): todos os placares iguais ao TM, menos os 3 decididos fora de campo em 1995/96 (Aalst e Seraing, já explicados). "
   "| SUGESTÃO: estas 5 datas; quando football-data e transfermarkt concordam contra o ogol, ficar com eles; 1995/96 fica como limite; mexer em: data/coleta/bel-1/correcoes/ (datas) ou coleta/bel-1/importar.py",
   TM.format("jupiler-pro-league", "BE1", 2008) + " ; " + TM.format("jupiler-pro-league", "BE1", 2002) + " ; https://www.football-data.co.uk/mmz4281/0809/B1.csv", "media", "coleta-europa", "aberto")
ad("BEL1-005", "bel-1", "D artilheiros", "1976/77; 2014/15; 1946/47; 1951/52; 1962/63; 2015/16; 2021/22; 2022/23", "vários",
   "Sem artilheiro em 1976/77 e 2014/15. Diferenças: 1946/47 Jef Mermans 38; 1951/52 Rik Coppens 23; 1962/63 Victor Wegria 24; 2015/16 Jeremy Perbet 20; 2021/22 Deniz Undav 25; 2022/23 Hugo Cuypers 27. Grafias: 'Attila Ladinsky', 'Hans Postumus', 'Arnor Gudjohson', 'Ole Martin Aarst'. Nada antes de 1945/46.",
   "Wikipédia en (Belgian Pro League top scorers): 1976/77 François Van der Elst 21; 2014/15 Aleksandar Mitrović 20; Mermans 39; 1951/52 Jozef Mannaerts (KRC Mechelen) 25; Wegria 29; Perbet 22; Undav 26; Cuypers 24 (os gols do play-off podem explicar parte); "
   "Ladinszky, Posthumus, Guðjohnsen, Årst; e a lista dos artilheiros de 1900 a 1943/44. | SUGESTÃO: completar 1976/77, 2014/15 e os anos antes de 1945/46 por essa lista; conferir os 6 números com um critério só (com ou sem play-off); corrigir as grafias; "
   "mexer em: coleta/bel-1/importar.py (artilheiros e NOMES_ARTILHEIRO)",
   "https://en.wikipedia.org/wiki/Belgian_Pro_League_top_scorers", "baixa", "coleta-europa", "aberto")
ad("BEL1-006", "bel-1", "A ficha: metade dos pontos listada como punição", "2008/09-2025/26", "—",
   "A ficha da coleta (seção 6, 'Punições em pontos') lista cerca de 200 'punições' que são o ajuste da metade dos pontos do play-off (ex.: 2009/10 Anderlecht -34) e o desempate de 2008/09 (Standard -4, Anderlecht -1); as punições reais (2016/17 Standard -3, jogo com o Charleroi parado aos 68 min) se perdem no meio.",
   "Pacote: observação 'pontos do play-off do título: N de partida (a metade dos pontos da fase regular)'. "
   "| SUGESTÃO: a seção de punições ignora o ajuste das edições com play-off e de desempate e lista só as punições com motivo; mexer em: coleta/comum-europa/documentar.py (punições a partir de ajuste_pontos)",
   "coleta/comum-europa/documentacao/bel-1.md (seção 6)", "baixa", "coleta-europa", "aberto")
ad("BEL1-007", "bel-1", "F observação da edição não aparece", "2019/20; 2002/03; 2009/10; 2016/17", "—",
   "O painel só mostra a nota da edição quando não há campeão: a interrupção de 2019/20 (Club Brugge declarado campeão, sem play-offs), as exclusões do Lommel (2002/03) e do Mouscron (2009/10) e o jogo parado de 2016/17 não aparecem. "
   "O mesmo no sco-1 (1890/91 título dividido; 2019/20 decidido pela média de pontos) e no ned-1 (1914/15 e 1939/40, não oficiais na época).",
   "edicoes.csv do pacote, coluna observacao. | SUGESTÃO: mostrar a observação curta da edição também quando há campeão; mexer em: gerar_dashboard_v2.py (nota de ED/EDS) e painel/index.html (cp-nota)",
   "https://clubeanalitico.pages.dev/?c=bel-1#campeonato/resumo/2019%2F20", "baixa", "banco-painel", "aberto")
ad("BEL1-008", "bel-1", "E escudos faltando", "1895/96-1958/59", "Racing Club de Bruxelles; Racing Gent; Léopold Club; Lyra e outros",
   "20 dos 81 clubes sem escudo: Racing Club de Bruxelles (40 edições, 6 títulos), Racing Gent (21), Léopold Club (18), Lyra (12), Athletic & Running Club, Excelsior SC, Uccle Sport, La Forestoise, Tubantia, Tienen, US Tournai, Stade Leuven, Racing Tournai e outros. "
   "Escudos iguais AS Oostende/Oostende e RAA Louviéroise/RAAL La Louvière já estão no CL4-033.",
   "Wikipédia fr/nl de cada clube (ex.: https://fr.wikipedia.org/wiki/Racing_Club_de_Bruxelles). | SUGESTÃO: buscar os escudos; mexer em: baixar_escudos.py (PAGINAS)",
   "folha de contato: SCRATCH/EUA/folha_bel-1_1.png e folha_bel-1_2.png", "baixa", "banco-painel", "aberto")

with open(sys.argv[1], "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow("id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao".split(","))
    for r in A:
        w.writerow(r)
print(len(A), sorted(Counter((r[1], r[8]) for r in A).items()))
