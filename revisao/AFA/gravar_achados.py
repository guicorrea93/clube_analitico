"""Grava SCRATCH/achados_AFA.csv (revisão AFA: egy-1, mar-1, alg-1, tun-1; 03/12/2026)."""
import csv, sys
SCR = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad"
CAB = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"]
R = "https://www.rsssf.org/"
A = []


def a(*x):
    A.append(dict(zip(CAB, x)))


# ---------------- EGITO ----------------
a("EGY1-001", "egy-1", "C datas (ano errado)",
  "1999/00, 2001/02, 2002/03, 2005/06, 2007/08, 2008/09, 2013/14 a 2020/21, 2023/24, 2024/25", "todos",
  "2.812 jogos de 16 edições com o ANO errado (+1 ou -1) a partir do primeiro jogo adiado listado depois de janeiro; ex.: 2015/16 tem jogos em 2016-11 a 2017-12 (Al-Mokawloon Al-Arab x Ghazl El-Mahalla 0-0 em 2016-11-26); 2020/21 com jogos em 2022; 3 datas impossíveis (2017-02-29 Haras El-Hodoud x Ittihad El-Shorta; 2025-02-29 Smouha x Modern Sport e Zamalek x El-Dakhleya). Lista: revisao/AFA/datas_fora.py",
  "RSSSF egy2016: rodadas de out/2015 em diante, com '[Jan 5]', '[Feb 3]' (adiados) antes de '[Dec 6]' (o leitor passa o ano de novo); transfermarkt (calendário completo): 2015/16 258 de 306 jogos só com o ano diferente, 2020/21 277 de 306, 2024/25 108 de 153, 2005/06 89 de 156 | SUGESTÃO: refazer as datas com o acerto de ano pelo mês, como o alg-1 já faz (_acerta_anos); fonte: https://www.transfermarkt.com/egyptian-premier-league/gesamtspielplan/wettbewerb/EGY1/saison_id/2015; mexer em: coleta/egy-1/ler_rsssf.py (copiar _acerta_anos de coleta/alg-1/ler_rsssf.py, como já fizeram rsa, nga, gha e as seguintes) e reimportar",
  R + "tablese/egy2016.html; https://www.transfermarkt.com/egyptian-premier-league/gesamtspielplan/wettbewerb/EGY1/saison_id/2015",
  "media", "coleta-africa", "aberto")
a("EGY1-002", "egy-1", "B classificação / rebaixamento", "1977/78", "Factory 36; Belbeis",
  "Factory 36 em 14º com 16 pts (3-10-13, 12-25), 'calculada (fora das tabelas publicadas)' e SEM rebaixamento; Belbeis 13º",
  "RSSSF egy78: '13.Factory 36  26 3 9 14 12-26 15 Relegated' e '14.Gut Belbais 26 3 3 20 14-47 9 Relegated'; Wikipédia fr 1977-78 igual (13º Factory 36 15 p, 14º Gut Belbais) | SUGESTÃO: 13º Factory 36 (26 3 9 14 12-26 15, rebaixado), 14º Belbeis; a linha da tabela não é lida porque o nome tem número; fonte: https://www.rsssf.org/tablese/egy78.html; mexer em: coleta/egy-1/ler_rsssf.py linhas() (trocar 'Factory 36' por um nome sem número antes do leitor, como o '3SC' do nga-1) ou explicacoes.py CONSERTA_TEXTO",
  R + "tablese/egy78.html; https://fr.wikipedia.org/wiki/Championnat_d%27%C3%89gypte_de_football_1977-1978",
  "alta", "coleta-africa", "aberto")
a("EGY1-003", "egy-1", "B classificação / rebaixamento", "1993/94", "El-Merreikh de Port Said; El-Mansoura",
  "El-Merreikh de Port Said em 14º com 20 pts (3-14-9), 'calculada', SEM rebaixamento; El-Mansoura 13º (18 pts)",
  "RSSSF egy94: '13.Marrekh 26 2 14 9 19-28 20 Relegated' (a linha soma 25 jogos e não é lida), '14.Mansoura ... 18 Relegated'; Wikipédia fr 1993-94: 13º Al-Mareekh 2-14-10 19-28 20 p | SUGESTÃO: 13º El-Merreikh de Port Said (rebaixado), 14º El-Mansoura; CONSERTA_TEXTO '26  2 14  9' -> '26  2 14 10' (ou os números dos jogos) ; fonte: https://www.rsssf.org/tablese/egy94.html; mexer em: coleta/egy-1/explicacoes.py CONSERTA_TEXTO",
  R + "tablese/egy94.html; https://fr.wikipedia.org/wiki/Championnat_d%27%C3%89gypte_de_football_1993-1994",
  "alta", "coleta-africa", "aberto")
a("EGY1-004", "egy-1; tun-1", "F História/Pódio por clube (edição sem campeão)", "egy-1 1989/90, 2011/12, 2012/13; tun-1 1951/52",
  "Al-Ahly; Zamalek; Tersana; Ismaily; Espérance de Tunis",
  "Temporadas abandonadas, sem título, dão VICE e 3º no Pódio por clube e nos dados (ED.vice): Zamalek vice em 89/90 e 12/13, Al-Ahly vice em 11/12 (13 vices no cartão), Tersana 3º em 89/90; tun-1 1951/52 Espérance vice. O pacote tem campeão e vice vazios.",
  "Sem campeão não há vice (pacote: campeao e vice vazios; observação 'nenhum título foi dado') | SUGESTÃO: edição sem campeão no pacote não gera vice nem 3º (nem selo no Pódio por clube); o Resumo pode seguir mostrando a tabela do abandono com o aviso; fonte: data/coleta/egy-1/pacote/edicoes.csv; mexer em: gerar_dashboard_v2.py (montagem de ED: vice/terceiro só quando há campeão)",
  "https://clubeanalitico.pages.dev/?c=egy-1#historia/podio; https://clubeanalitico.pages.dev/dados/egy-1.js (ED)",
  "media", "banco-painel", "aberto")
a("EGY1-005", "egy-1", "D artilheiros (co-artilheiros perdidos)", "1948/49, 1976/77, 1993/94, 1994/95, 2008/09, 2010/11", "",
  "Só o primeiro artilheiro de cada edição empatada: 1948/49 Ad-Diba (falta El-Sayed El-Dhizui, Al-Masry, 15); 1976/77 Ali Khalil (falta Hassan Shehata, Zamalek, 17); 1993/94 Ahmed El-Kass (falta Bashir Abdel Samad, Ismaily, 15); 1994/95 Abdullah El-Sawy (falta Ahmed Sari, Al-Ittihad de Alexandria, 10); 2008/09 e 2010/11 idem",
  "Wikipédia en, lista de artilheiros (rowspan=2: a 2ª linha só tem jogador e clube) e Wikipédia fr (Palmarès, dois artilheiros nessas edições) | SUGESTÃO: incluir o 2º artilheiro nas 6 edições; fonte: https://en.wikipedia.org/wiki/Egyptian_Premier_League (Top scorers); mexer em: coleta/egy-1/wiki_tabelas.py artilheiros() (aceitar a linha de continuação do rowspan, com a temporada e os gols da linha de cima)",
  "https://en.wikipedia.org/wiki/Egyptian_Premier_League; https://fr.wikipedia.org/wiki/Championnat_d%27%C3%89gypte_de_football",
  "media", "coleta-africa", "aberto")
a("EGY1-006", "egy-1; mar-1", "F edições sem campeão e sem tabela fora do painel", "egy-1 1954/55, 1971/72, 1973/74; mar-1 1942/43", "",
  "As temporadas não terminadas sem jogos nem tabela não aparecem no seletor nem na História (painel 70 edições x 73 do pacote no Egito; 109 x 110 no Marrocos)",
  "O pacote e o plano da África ('temporada cancelada ou anulada entra como edição sem campeão, com o motivo na observação') | SUGESTÃO: listar essas edições no seletor e na linha do tempo com a observação ('não terminada: ...'); fonte: data/coleta/egy-1/pacote/edicoes.csv; mexer em: gerar_dashboard_v2.py (não descartar edição sem jogos e sem classificação quando tem observação)",
  "https://clubeanalitico.pages.dev/dados/egy-1.js; coleta/comum-africa/COMECE-AQUI.md seção 2",
  "baixa", "banco-painel", "aberto")
a("EGY1-007", "egy-1", "C jogos (texto de nota no campo de autores)", "2013/14", "Zamalek; Haras El-Hodoud",
  "Zamalek x Haras El-Hodoud (grupo B, rodada 5): gols_texto = 'Jan 20]   admitted fans in spite of all matches being...' (pedaço da nota do W.O.)",
  "RSSSF egy2014 linha 340 (nota do resultado dado) | SUGESTÃO: gols_texto vazio; a nota inteira na observação; fonte: https://www.rsssf.org/tablese/egy2014.html; mexer em: coleta/egy-1/explicacoes.py CORRIGE (nota) ou ler_rsssf._sem_resultados()",
  R + "tablese/egy2014.html", "baixa", "coleta-africa", "aberto")
a("EGY1-008", "egy-1", "C placares (amostra transfermarkt)", "2000/01, 2010/11, 2015/16, 2020/21", "vários",
  "Amostra de 1.311 jogos casados com o transfermarkt (6 temporadas): 1.298 placares iguais; 13 diferentes, ex.: 2000/01 Al-Ittihad de Alexandria x Sohag 1-0 (tm 3-1), Al-Masry x Dina Farms 1-0 (tm 2-0); 2010/11 Haras El-Hodoud x Wadi Degla 5-0 em 2011-06-21 e Wadi Degla x Haras 0-1 em 2010-11-04 (tm: o mando dos dois jogos trocado); 2015/16 Al-Ahly x Misr Lel Makkasa 0-1 (tm 2-1). Lista: revisao/AFA/saida/transfermarkt.txt",
  "transfermarkt gesamtspielplan EGY1 | SUGESTÃO: conferir as 13 linhas com uma 3ª fonte (ogol, página do jogo) antes de mudar; parte pode ser mando trocado; mexer em: coleta/egy-1/explicacoes.py CORRIGE",
  "https://www.transfermarkt.com/egyptian-premier-league/gesamtspielplan/wettbewerb/EGY1/saison_id/2010",
  "baixa", "coleta-africa", "aberto")
a("EGY1-009", "egy-1", "E escudos (clubes sem escudo)", "", "Al-Ittihad de Suez; Al-Nasr Lel Taadin; Assiut Cement; Bahareya; Belqas; Goldy; Maleyat Kafr El-Zayat; Suez Petrol; Teram; Younan",
  "10 de 74 clubes sem escudo (os outros 64 olhados um a um na folha de contato: nenhum trocado)",
  "Folha de contato SCRATCH/AFA/escudos_egy-1.png | SUGESTÃO: buscar na Wikipédia ar/en ou no ogol os 10 (vários extintos); mexer em: baixar_escudos.py PAGINAS",
  "painel/index.html (ESCUDOS)", "baixa", "banco-painel", "aberto")

# ---------------- MARROCOS ----------------
a("MAR1-001", "mar-1", "A vice / B classificação", "1972/73", "MAS Fès; FUS Rabat",
  "Vice FUS Rabat; tabela 2º FUS Rabat 61 pts acima de 3º MAS Fès 65 pts (e Raja, DH El Jadida, TAS, RS Settat um lugar abaixo)",
  "RSSSF maro73 (tabela final): 2.MAS Fès 65 [-1], ..., 7.FUS Rabat 61; Wikipédia fr 1972-73: 2º Maghreb de Fès 65, 7º FUS 61. Só a LISTA de campeões da RSSSF diz FUS Rabat | SUGESTÃO: vice MAS Fès e a classificação na ordem da tabela (2º MAS Fès, 3º Raja, 4º DH El Jadida, 5º TAS, 6º RS Settat, 7º FUS Rabat); fonte: https://www.rsssf.org/tablesm/maro73.html; mexer em: coleta/mar-1/importar.py podio() (não mover o vice da lista quando a tabela da página diz outro 2º; avisar no log) e o vice do edicoes.csv",
  R + "tablesm/maro73.html; https://fr.wikipedia.org/wiki/Championnat_du_Maroc_de_football_1972-1973; https://clubeanalitico.pages.dev/?c=mar-1#campeonato/classificacao/1972/73",
  "alta", "coleta-africa", "aberto")
a("MAR1-002", "mar-1", "A vice", "1973/74", "Raja Casablanca; FUS Rabat",
  "Vice FUS Rabat (edição 'só o campeão e o vice', sem tabela)",
  "Wikipédia en (lista de campeões: vice Raja CA) e Wikipédia fr 1973-74 (infobox 'deuxième = Raja CA' e tabela: 1.Raja de Beni Mellal 66, 2.Raja CA 63, ..., 10.FUS 59). Só a lista da RSSSF diz FUS Rabat (a mesma lista erra 1972/73) | SUGESTÃO: vice Raja Casablanca; e a tabela da fr como classificação (16 clubes, 3-2-1), se o Guilherme aceitar a fonte (D-AFA-03); fonte: https://fr.wikipedia.org/wiki/Championnat_du_Maroc_de_football_1973-1974; mexer em: coleta/mar-1/edicoes.py (vice) e importar.py (TABELAS_CLASS ou tabela à mão)",
  "https://fr.wikipedia.org/wiki/Championnat_du_Maroc_de_football_1973-1974; https://en.wikipedia.org/wiki/Botola (champions)",
  "alta", "coleta-africa", "aberto")
a("MAR1-003", "mar-1", "C datas (ano errado)",
  "1931/32, 1934/35, 1938/39, 1943/44, 1944/45, 2002/03, 2003/04, 2005/06 a 2008/09, 2013/14, 2017/18 a 2019/20, 2021/22, 2023/24", "todos",
  "2.093 jogos de 17 edições com o ano errado (ex.: 2013/14 com jogos em 2015-02 a 2015-12: FUS Rabat x FAR Rabat em 2015-05-26; 2002/03 com jogos em 2004) e 13 datas impossíveis (1938-02-29 x4, 2005-02-29 x8, 2021-02-29)",
  "Mesmo defeito do egy-1 (leitor avança o ano no jogo adiado); as temporadas da amostra do transfermarkt sem o defeito batem (2010/11 193 de 210 datas iguais; 2024/25 207 de 210) | SUGESTÃO: acerto de ano pelo mês (_acerta_anos do alg-1) e reimportar; fonte: https://www.rsssf.org/tablesm/maro2014.html; mexer em: coleta/mar-1/ler_rsssf.py",
  R + "tablesm/maro2014.html", "media", "coleta-africa", "aberto")
a("MAR1-004", "mar-1", "A campeões da era colonial (divergência entre fontes)", "1919/20, 1942/43 (e 1923/24, 1925/26)", "US Marocaine; USD Meknès; Olympique Marocain; US Fès",
  "1919/20 campeão US Marocaine; 1942/43 sem campeão (abandonado); 1923/24 Olympique Marocain; 1925/26 US Fès (lista da RSSSF)",
  "Wikipédia en (lista) e fr (Palmarès par saison e Bilan par club): 1919/20 USD Meknès e 1942/43 US Marocaine campeã (a US Marocaine tem 15 títulos nos dois casos: a fr conta 1943 e não 1920); a fr por temporada ainda dá 1923/24 US Fès e 1925/26 OM Rabat; a RSSSF escreve '1923/24 Olympique Marocaine (Casablanca)' (a cidade não é a do OM de Rabat) | SUGESTÃO: decisão D-AFA-01; até lá fica a RSSSF; mexer em: coleta/mar-1/edicoes.py (campeao_rsssf/cancelada)",
  R + "tablesm/marochamp.html; https://fr.wikipedia.org/wiki/Championnat_du_Maroc_de_football (Palmarès par saison); https://en.wikipedia.org/wiki/Botola",
  "media", "coleta-africa", "aberto")
a("MAR1-005", "mar-1", "E identidade de clube", "1915/16, 1916/17, 1922/23", "Racing Club Marocain; Racing Casablanca",
  "Racing Club Marocain (1915-1923) e Racing Casablanca (desde 1928/29, = RAC = ADM) são dois clubes",
  "Wikipédia fr 'Racing AC': 'fondé en 1915 sous le nom de Racing Club Marocain' (noms précédents: Racing Club Marocain, Racing Avant-garde...); a tabela fr por temporada liga 'Racing CM' ao artigo Racing AC | SUGESTÃO: decisão D-AFA-02 (juntar ou manter separados, com o motivo); mexer em: coleta/mar-1/clubes_mar.py REGRAS (r'(rc marocain|...)')",
  "https://fr.wikipedia.org/wiki/Racing_AC", "media", "coleta-africa", "aberto")
a("MAR1-006", "mar-1", "C data do desempate", "1946/47", "USA Casablanca; ASPTT Casablanca",
  "Desempate do título USA Casablanca 3-0 ASPTT Casablanca em 1947-05-11 (mesmo dia da última rodada: os dois com 2 jogos na data)",
  "RSSSF maro47: 'Championship Playoff [May 25] USA Casablanca 3-0 ASPTT Casablanca' | SUGESTÃO: data 1947-05-25; fonte: https://www.rsssf.org/tablesm/maro47.html; mexer em: coleta/mar-1/explicacoes.py CORRIGE (data)",
  R + "tablesm/maro47.html", "baixa", "coleta-africa", "aberto")
a("MAR1-007", "mar-1", "B ordem da classificação", "2000/01", "IZ Khémisset; FAR Rabat",
  "8º IZ Khémisset 35 pts acima de 9º FAR Rabat 37 pts",
  "A própria RSSSF maro01 tem essa ordem; Wikipédia fr 2000-01: 8º FAR 37, 9º Ittihad Khémisset 35 | SUGESTÃO: 8º FAR Rabat, 9º IZ Khémisset; fonte: https://fr.wikipedia.org/wiki/Championnat_du_Maroc_de_football_2000-2001; mexer em: coleta/mar-1/importar.py (TABELAS_CLASS/ordem) ou CONSERTA_TEXTO",
  R + "tablesm/maro01.html; https://fr.wikipedia.org/wiki/Championnat_du_Maroc_de_football_2000-2001",
  "baixa", "coleta-africa", "aberto")
a("MAR1-008", "mar-1", "E escudos (clubes sem escudo)", "", "US Marocaine; Olympique de Casablanca; RS Settat; EJS Casablanca; USA Casablanca; Stade Marocain; Olympique Marocain; SA Marrakech; US Sidi Kacem; TAS Casablanca e mais 57",
  "67 de 100 clubes sem escudo, entre eles 10 campeões (US Marocaine 15 títulos, Olympique Marocain, Stade Marocain, USA Casablanca, SA Marrakech, EJS Casablanca, RS Settat, Olympique de Casablanca, USD Meknès, US Fès); os 33 com escudo estão certos (folha de contato)",
  "Folha SCRATCH/AFA/escudos_mar-1.png | SUGESTÃO: Wikipédia fr/ar para os campeões e os clubes atuais (RS Settat, US Sidi Kacem, TAS, Olympique de Casablanca); mexer em: baixar_escudos.py PAGINAS",
  "painel/index.html (ESCUDOS)", "baixa", "banco-painel", "aberto")

# ---------------- ARGÉLIA ----------------
a("ALG1-001", "alg-1", "A vice / B classificação", "2019/20", "MC Alger; ES Sétif",
  "Vice ES Sétif (37 pts em 22 j), 3º MC Alger (37 em 21); classificação por pontos",
  "A federação fechou a temporada pela média de pontos por jogo (a observação do pacote diz isso): Wikipédia en 2019-20 (team2=MCA; Liga dos Campeões 2020-21: CR Belouizdad e MC Alger; Copa das Confederações: ES Sétif e JS Kabylie) e Wikipédia fr (Bilan par année: dauphin MC Alger) | SUGESTÃO: vice MC Alger; classificação pela média (CRB, MC Alger, ES Sétif, JS Kabylie...); fonte: https://en.wikipedia.org/wiki/2019%E2%80%9320_Algerian_Ligue_Professionnelle_1; mexer em: coleta/alg-1/importar.py (ordem da tabela 'calculada' de 2019/20: média de pontos) e edicoes.py",
  "https://en.wikipedia.org/wiki/2019%E2%80%9320_Algerian_Ligue_Professionnelle_1; https://fr.wikipedia.org/wiki/Bilan_par_ann%C3%A9e_du_championnat_d%27Alg%C3%A9rie_de_football; https://clubeanalitico.pages.dev/?c=alg-1#campeonato/classificacao/2019/20",
  "alta", "coleta-africa", "aberto")
a("ALG1-002", "alg-1", "A vice / B classificação", "1999/00", "MO Constantine; MC Oran",
  "Vice MC Oran (38 pts, saldo +21), 3º MO Constantine (38, +8)",
  "Wikipédia en (lista de campeões: vice MO Constantine; tabela da temporada: team2=MOC), Wikipédia fr (Bilan par année: dauphin MO Constantine; artigo 1999-2000: 2º MOC); confronto direto do MOC (MC Oran 0-2 MO Constantine, 0-0 na volta). Só a tabela da RSSSF alg00 põe o MC Oran em 2º | SUGESTÃO: vice MO Constantine, MC Oran 3º; fonte: https://en.wikipedia.org/wiki/1999%E2%80%9300_Algerian_Championnat_National; mexer em: coleta/alg-1/importar.py (ordem de 1999/00, desempate pelo confronto direto) e edicoes.py",
  "https://en.wikipedia.org/wiki/1999%E2%80%9300_Algerian_Championnat_National; " + R + "tablesa/alg00.html; https://clubeanalitico.pages.dev/?c=alg-1#campeonato/resumo/1999/00",
  "alta", "coleta-africa", "aberto")
a("ALG1-003", "alg-1", "C jogos das rodadas copiadas", "1974/75, 1975/76", "vários",
  "Nas rodadas copiadas da RSSSF faltam os jogos verdadeiros (8 por temporada; o recado da coleta diz 'não deu'): 1974/75 os 8 jogos de volta do par jogado em 1975-01-12; 1975/76 os de 1975-09-21",
  "Wikipédia fr (tabela de confrontos 'Foot résultat' de cada temporada) traz os 16 placares: 1974/75 CR Belouizdad 8-2 USM Sétif, ES Sétif 0-1 MO Constantine, JS Kabylie 0-1 WA Boufarik, MC Alger 5-1 USM Bel-Abbès, MC Oran 2-2 USM Alger, MC Saïda 2-0 USM Blida, NA Hussein Dey 3-1 Hamra Annaba, USM Khenchela 1-1 RC Kouba; 1975/76 CR Belouizdad 0-3 RC Kouba, ES Sétif 1-0 MC Alger, Hamra Annaba 1-1 CA Batna, JS Kabylie 4-0 ASM Oran, MC Oran 0-0 USM Bel-Abbès, USM Alger 2-1 WA Boufarik, USM Khenchela 1-1 MO Constantine, USM El Harrach 0-1 NA Hussein Dey | SUGESTÃO: entrar com os 16 em EXTRAS (sem data) se fecharem com a tabela e o Guilherme aceitar a fonte (D-AFA-03); mexer em: coleta/alg-1/explicacoes.py EXTRAS",
  "https://fr.wikipedia.org/wiki/Championnat_d%27Alg%C3%A9rie_de_football_1974-1975; https://fr.wikipedia.org/wiki/Championnat_d%27Alg%C3%A9rie_de_football_1975-1976",
  "media", "coleta-africa", "aberto")
a("ALG1-004", "alg-1; tun-1", "B ordem da classificação (pontos dos jogos sem reordenar)", "alg-1 1967/68, 1981/82; tun-1 1990/91",
  "Hamra Annaba; USM Alger; CS Hammam-Lif",
  "Linhas trocadas pelos 'números dos jogos' ficaram na posição da tabela da RSSSF com pontos fora de ordem: alg 1967/68 9º Hamra Annaba 43 abaixo do 8º MC Saïda 42; alg 1981/82 14º USM Alger 58 abaixo de 13º e 12º com 57; tun 1990/91 8º CS Hammam-Lif 60 abaixo do 7º JS Kairouan 59",
  "Wikipédia fr 1981-82: USK Alger 11º com 58 (8-12-10) | SUGESTÃO: reordenar a tabela quando a linha muda de pontos (ou manter os números da tabela publicada e só anotar a divergência); mexer em: coleta/alg-1/importar.py e coleta/tun-1/importar.py (classificacao(): reordenar depois de usar os números dos jogos)",
  "https://fr.wikipedia.org/wiki/Championnat_d%27Alg%C3%A9rie_de_football_1981-1982; " + R + "tablesa/alg82.html",
  "media", "coleta-africa", "aberto")
a("ALG1-005", "alg-1", "C datas impossíveis / repetidas", "1963/64, 2010/11, 1965/66", "vários",
  "Data inexistente 1963-11-31 em 7 jogos de 1963/64 e 2010-11-31 em ES Sétif x MC Alger (2010/11); 1965/66: rodadas 3, 4 e 5 inteiras em 1965-10-03 (24 jogos, os clubes com 3 jogos no dia)",
  "RSSSF alg64/alg2011 (dia escrito '[Nov 31]') e alg66 ('Round 3 [Oct 3]', 'Round 4 [Oct 3]', 'Round 5 [Oct 3]': erro de digitação da página) | SUGESTÃO: 1963-11-31 e 2010-11-31 -> conferir no ogol/jornal (provável 30/11 ou 01/12); 1965/66 rodadas 4 e 5 sem data (ou a data do ogol, se tiver) e o motivo na observação; mexer em: coleta/alg-1/explicacoes.py CORRIGE (data)",
  R + "tablesa/alg66.html; " + R + "tablesa/alg64.html", "baixa", "coleta-africa", "aberto")
a("ALG1-006", "alg-1", "E escudos (clubes sem escudo)", "", "Hamra Annaba; OM Saint-Eugène; SCM Oran; RCG Oran; DNC Alger e mais 20",
  "25 de 81 clubes sem escudo, entre eles o campeão Hamra Annaba (1963/64); os 56 com escudo estão certos (folha de contato)",
  "Folha SCRATCH/AFA/escudos_alg-1.png | SUGESTÃO: Wikipédia fr dos clubes antigos; mexer em: baixar_escudos.py PAGINAS",
  "painel/index.html (ESCUDOS)", "baixa", "banco-painel", "aberto")

# ---------------- TUNÍSIA ----------------
a("TUN1-001", "tun-1", "C datas (ano errado)", "2001/02, 2007/08, 2010/11, 2011/12, 2012/13, 2018/19, 2019/20, 2020/21, 2022/23, 2024/25", "todos",
  "1.260 jogos de 10 edições com o ano errado (ex.: 2020/21 com jogos de 2021-12 a 2022-05; 2024/25 com jogos em 2024-01 a 2024-05; 2010/11 com jogos em 2012)",
  "transfermarkt: 2010/11 106 de 182 jogos só com o ano diferente, 2020/21 132 de 156, 2024/25 118 de 210; nas temporadas sem o defeito as datas batem (2005/06 181 de 182, 2015/16 238 de 240) | SUGESTÃO: acerto de ano pelo mês (_acerta_anos do alg-1) e reimportar; fonte: https://www.transfermarkt.com/ligue-professionnelle-1/gesamtspielplan/wettbewerb/TUN1/saison_id/2020; mexer em: coleta/tun-1/ler_rsssf.py",
  "https://www.transfermarkt.com/ligue-professionnelle-1/gesamtspielplan/wettbewerb/TUN1/saison_id/2020",
  "media", "coleta-africa", "aberto")
a("TUN1-002", "tun-1", "C jogos (cobertura: fonte nova)", "1955/56, 1956/57, 1962/63, 1981/82, 1983/84, 1984/85, 1985/86, 1986/87", "",
  "8 edições 'sem jogos (só a tabela final)'",
  "A Wikipédia fr de cada temporada tem a tabela de confrontos completa (1.306 placares; cita kawarji.com e a RSSSF); onde o pacote tem jogos, a mesma tabela bate (1987/88 a 1995/96: 1.635 de 1.638 iguais) | SUGESTÃO: importar os placares (sem data) dessas 8 edições, se o Guilherme aceitar a fonte (D-AFA-03); fonte: https://fr.wikipedia.org/wiki/Championnat_de_Tunisie_de_football_1984-1985; mexer em: coleta/tun-1 (novo leitor da tabela de confrontos da fr, como ler_rsssf.matriz)",
  "https://fr.wikipedia.org/wiki/Championnat_de_Tunisie_de_football_1984-1985",
  "baixa", "coleta-africa", "aberto")
a("TUN1-003", "tun-1; mar-1; alg-1", "C data dos jogos refeitos", "tun-1 2007/08; mar-1 1999/00; alg-1 2004/05",
  "Espérance x Stade Gabésien, CS Hammam-Lif x CA Bizertin, AS Marsa x EGS Gafsa; AS Salé x Raja Casablanca; CS Constantine x MC Oran",
  "O jogo refeito tem a data do jogo abandonado (2007-10-13; 2000-03-04; 2005-02-17): o clube aparece com 2 jogos no mesmo dia; a data verdadeira está na observação ('Oct 17, replays', 'Oct 24, replay', 'Apr 12')",
  "RSSSF tun08 (linhas 128-133), maro00 (linha 211) | SUGESTÃO: data do replay = a da observação (2007-10-17 e 2007-10-24; 2000-04-12); a nota 'Oct 17, replays' saiu na observação de Olympique Béja x Jendouba (tirar); alg 2004/05: data do replay se a página tiver; mexer em: coleta/<slug>/explicacoes.py CORRIGE (data)",
  R + "tablest/tun08.html; " + R + "tablesm/maro00.html", "baixa", "coleta-africa", "aberto")
a("TUN1-004", "tun-1", "E escudos (clubes sem escudo)", "", "Sfax Railways Sports; Racing Club de Tunis; Stade Gaulois; US Tunisienne; Italia de Tunis; CO Transports; Stade Soussien e mais 37",
  "44 de 74 clubes sem escudo, entre eles 12 campeões (Racing Club de Tunis, Sfax Railways Sports, Stade Gaulois, US Tunisienne, Italia de Tunis, Sporting Club de Tunis, Sporting de Ferryville, Avant-Garde, Savoia, CS Gabésien...) e clubes atuais (CO Transports, AS Rejiche, Jendouba Sport); os 30 com escudo estão certos",
  "Folha SCRATCH/AFA/escudos_tun-1.png | SUGESTÃO: Wikipédia fr dos clubes; mexer em: baixar_escudos.py PAGINAS",
  "painel/index.html (ESCUDOS)", "baixa", "banco-painel", "aberto")

w = csv.DictWriter(open(SCR + "/achados_AFA.csv", "w", encoding="utf-8", newline=""), CAB)
w.writeheader()
w.writerows(A)
print(len(A), "achados")
