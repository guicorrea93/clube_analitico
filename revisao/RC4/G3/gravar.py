"""RC4/G3: grava reconf_G3.csv e novos_G3.csv (notas a partir das conferências it*/es*/en*/de*/fr*/pt*/consist.py)."""
import csv, collections, sys
sys.stdout.reconfigure(encoding="utf-8")
S = "C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad/RC4"
NA = "no ar: n/a (site não mostra o campo)"
ND = "no ar: n/a (site sem datas)"
R = {
"ES-011": ("aberto", "ED.nota segue vazia em 1979/80, 2003/04, 2014/15, 1994/95 e 1986/87 (site); o painel só usa o dicionário NOTAS e não lê edicao.observacao (o banco tem 'punições: CD Málaga -3 pontos' etc.); falta gerar_dashboard_v2.py notas(); no ar: sim"),
"ES-012": ("aberto", "painel/escudos/cd-malaga.webp = malaga.webp e ad-almeria.webp = almeria.webp (mesmo md5; data/escudos idem); escudos da época não baixados; no ar: sim"),
"ES-013": ("aberto", "site ainda mostra 'Atlético de Madrid' campeão de 1939/40 e 1940/41 (ED) e nenhum nome de época (Aviación, Madrid FC, Español) aparece no esp-1.js; D-03 aplicada: não (só no Brasil); no ar: sim"),
"ES-014": ("aberto", "CUR.campeoes ainda em ano de início: seq 'de 1960 a 1964', jejum 'Valencia 1970 ... 2001'; TX 'de 1928 a hoje' e 'de 1928 em diante'; só Pódio/cartões usam anoT (t); no ar: sim"),
"EN-004": ("nao-e-erro", "D-17 c: fica Albert Shepherd 26 em 1905/06 (pacote, banco e site artof), com a divergência (RSSSF: Walter White 26; biografia 25) anotada na fonte do artilheiro; D-17 aplicada: sim; no ar: sim"),
"EN-009": ("aberto", "EDS sem campo de rebaixados (1987/88: só 'ac'=None) e o JS de Participantes continua com '—' quando v===0 (sem '↓ caiu'/'↑ subiu'); no ar: sim"),
"EN-010": ("aberto", "ED.nota vazia em 1890/91, 1990/91, 1996/97, 2009/10 e 2023/24; Classificação mostra Everton 40 e Forest 32 (ajuste -8/-4 dentro do Pts) sem nota nem marca; no ar: sim"),
"EN-013": ("aberto", "CSS .cu-um continua sem flex-wrap e varios() põe todos os escudos numa linha; hoje o cartão do eng-1 tem só 1 escudo (Man City 2011/12, efeito do RC-003), então o estouro não aparece; no ar: não"),
"EN-016": ("corrigido", "nenhum jogo do eng-1 com gol e sem autor desde 2002/03 (pacote e banco; GOLS_MANUAIS com fonte BDFutbol); Man City 1-0 Man United 2014/15 com Agüero 63'; site art 2014/15 Agüero 26; no ar: sim"),
"IT-001": ("corrigido", "1945/46: os 7 sem 'rebaixado' no pacote e no banco, com observação (fusão na Sampdoria; clube da Serie B no torneio misto); " + NA),
"IT-002": ("corrigido", "1947/48: Napoli 21º (observação do declassamento), Salernitana 18º, Alessandria 19º, Vicenza 20º no pacote, banco e site; no ar: sim"),
"IT-003": ("corrigido", "Cremonese 0-2 Milan (18/05/1930) awd com 'em campo, 0-3' (pacote/banco); site 0-2; Milan 52 pró, Cremonese 83 contra; no ar: sim"),
"IT-004": ("corrigido", "Legnano 0-2 Lazio (14/12/1930) awd com 'em campo, 0-1'; site 0-2; Lazio 45 pró, Legnano 71 contra; no ar: sim"),
"IT-005": ("corrigido", "Bari 0-2 Genoa (03/05/1964) awd com 'em campo, 1-2'; site 0-2; Genoa 34 contra, Bari 20 pró; no ar: sim"),
"IT-006": ("corrigido", "Torino 3-1 Palermo (30/11/1952) no pacote, banco e site; Torino 50 contra, Palermo 43 pró; no ar: sim"),
"IT-007": ("corrigido", "Napoli 3-1 Palermo (16/12/1962) no pacote, banco e site; Napoli 59 contra, Palermo 18 pró; no ar: sim"),
"IT-008": ("corrigido", "as 622 datas de revisao/IT/datas_corrigir.csv batem com data_certa no pacote e no banco (622/622); nenhum clube com 2 jogos no mesmo dia desde 1929/30; " + ND),
"IT-009": ("corrigido", "1945/46 Napoli x Siena 13/01/1946, Siena x Napoli 07/04/1946, Roma x Palermo 06/01/1946, Palermo x Roma 07/04/1946 e 2001/02 Brescia x Lecce 16/09/2001 no pacote e no banco; " + ND),
"IT-010": ("corrigido", "os 31 jogos de revisao/IT/tavolino_sem_awd.txt com resultado_especial awd no pacote e no banco (31/31); placar oficial já era o certo; " + NA),
"IT-011": ("aberto", "Ancona, Pescara, Salernitana e Siena ainda contam participação em 1945/46 (PART, edição 1945/46) e o site dá 2 estreantes em 1945/46 (Pescara e Siena); D-21 aplicada: não; no ar: sim"),
"IT-012": ("corrigido", "1942/43 Bari e Sampierdarenese, 1954/55 SPAL e Pro Patria, 2005/06 Messina sem 'rebaixado' e com 'rebaixado em campo e readmitido' (pacote e banco); D-18 d aplicada: sim; " + NA),
"IT-013": ("aberto", "2005/06: site mostra Milan 58, Fiorentina 44, Lazio 32 (ajuste -30 só dentro do Pts, sem '(-30)') e Juventus 20º com 91 sem explicação; ED.nota vazia (o banco tem as observações); no ar: sim"),
"IT-014": ("corrigido", "ordem da Wikipédia it (classifica avulsa) nas 7 temporadas, fonte 'Wikipédia it (ordem oficial, classifica avulsa)'; ex. 1988/89 Cesena 10º, Lazio 11º, Ascoli 12º, Bologna 13º, Verona 14º, Pescara 15º, Torino 16º; banco = site; D-19 a aplicada: sim; no ar: sim"),
"IT-015": ("corrigido", "site ita-1.js com 124 edições até 2025/26 (campeã Inter, vice Napoli), igual ao banco e ao pacote; no ar: sim"),
"IT-016": ("corrigido", "1945/46: os 8 finalistas com os números do grupo final (14 jogos; Torino 22, Juventus 21, Milan 16, Inter 14, Napoli 13, Roma 11, Livorno 10, Bari 5) no pacote, banco e site; no ar: sim"),
"IT-017": ("corrigido", "era antiga 1898-1928/29 entrou (124 edições); títulos no pacote, banco e site: Juventus 36, Inter 21, Milan 19, Genoa 9, Pro Vercelli 7, Bologna 7, Torino 7; D-05 a aplicada: sim (regressões da era antiga já registradas pelo RC4); no ar: sim"),
"IT-018": ("corrigido", "fase 'Desempate' com 34 jogos (14 temporadas da Serie A, 1953/54 e era antiga), ex. 1963/64 Bologna 2-0 Inter; pacote 34, banco 34, site xj 34 (fora da tabela); D-04 b aplicada: sim; no ar: sim"),
"FR-001": ("corrigido", "os 14 'rebaixados' falsos sumiram (1932/33 só Club Français, Red Star, Hyères, Metz, Mulhouse, Alès; 1938/39 só Antibes; 1966/67 Toulouse FC (1937) com observação de fusão); RC Roubaix como fusão; D-18 c aplicada: sim; " + NA),
"FR-002": ("corrigido", "1974/75 e 1975/76 com bônus por vitória de 3+ gols de diferença e ajuste_pontos 0 (sem as 39 punições); observação da edição certa; menor ponto na classificação de rodada = 0; site: Saint-Étienne 58, OM 49 em 1974/75; no ar: sim"),
"FR-003": ("corrigido", "1951/52 OM 0-0 Racing awd ('vitória do Racing ... em campo, 2-3'); Racing 14º 31 (13-5-16), Rennes 15º 28, OM 16º 27 (9-9-16) no banco e no site; no ar: sim"),
"FR-004": ("corrigido", "1955/56 Nancy 0-0 OM awd ('vitória do OM ... em campo, 2-4'); OM 5º 40 (16-8-10), Racing 6º, Sochaux 11º, Nancy 12º 32 no banco e no site; no ar: sim"),
"FR-005": ("corrigido", "1946/47: os 9 placares da base de volta (8-0, 3-0, 1-3, 4-1, 5-2, 2-1, 6-1, 2-1; OM 0-0 Bordeaux awd); OM 45 (17-11-10), Bordeaux 31 (12-7-19), CORT 71-47, Lille 89-52 no banco e no site; a conferência do OM x Bordeaux em jornal ficou como limite de fonte; no ar: sim"),
"FR-006": ("corrigido", "1992/93 Valenciennes x OM awd sem placar ('derrota para os dois ... em campo, 0-1'), ajuste 0; OM 22-9-7 53 e Valenciennes 9-11-18 29 no banco e no site (o jogo some da aba Jogos por não ter placar); a observação da classificação ainda fala em '1 ponto a menos' (G3-N03); no ar: sim"),
"FR-007": ("corrigido", "1947/48 Racing 5-1 Stade Français (30/11/1947) e Stade Français 1-0 Racing (25/04/1948) no pacote e no banco; no ar: sim"),
"FR-008": ("corrigido", "1958/59 Sochaux 4-3 Rennes de volta; Sochaux 72-66, Rennes 63-63 no banco e no site; no ar: sim"),
"FR-009": ("aberto", "os 41 de 3+ dias corrigidos (39 + 2 do Toulouse FC (1937)) no pacote e no banco; os 99 de 1-2 dias seguem com a data da base (a coleta fechou como limite de fonte em 24/11); no ar: não"),
"FR-010": ("corrigido", "2008/09 Le Havre 26 pontos, ajuste 0, no pacote, banco e site; no ar: sim"),
"FR-011": ("corrigido", "1979/80 Onnis (Monaco) e Kostedde 21; 1983/84 Onnis e Garande (Auxerre) 21; 1992/93 Bokšić 23 com a nota da RSSSF (22) na fonte; banco e site artof iguais; D-17 b aplicada: sim; no ar: sim"),
"FR-012": ("corrigido", "clube novo 'Toulouse FC (1937)' em 1946/47-1966/67 (19 classificações) e 'Toulouse' desde 1982/83, no pacote, banco e site; D-24 a aplicada: sim; no ar: sim"),
"FR-013": ("aberto", "identidade mantida (Lyon OU junto do Lyon, SO Montpellier separado), mas sem a nota: clube.observacao vazio e nenhuma observação em 1945/46 nem no clube_nome; D-24 b aplicada: parcial; no ar: não"),
"FR-014": ("corrigido", "nenhuma observação em inglês nem código solto (OL, EAR, OM, NIC, BOR, MET) no pacote e no banco do fra-1; viraram texto em português; " + NA),
"FR-015": ("corrigido", "observações 'rebaixado administrativamente pela DNCG' (1990/91 Bordeaux, Brest, Nice; 2000/01 Toulouse; 2016/17 Bastia) e 'rebaixado pela FFF (caso VA-OM)' (1993/94 OM) no pacote e no banco; " + NA),
"FR-016": ("corrigido", "textos coerentes: 2000/01 'vitória do Toulouse dada no tribunal com 0-0; em campo, 1-0'; 2013/14 idem Bastia, 2-0; 2016/17 Bastia x Lyon 'placar de campo (0-0 (abandonado no intervalo)) fica' (parênteses duplos); " + NA),
"FR-017": ("aberto", "placares da base mantidos e as 4 dúvidas anotadas em EXPLICACOES e na ficha (1935/36, 1937/38, 1945/46, 1950/51); a conferência em jornal, que decide, ficou como limite de fonte em 24/11; no ar: sim"),
"FR-018": ("corrigido", "critério por época (média de gols até 1961/62, saldo desde 1962/63) nas fases do pacote e do banco; 1953/54 Nancy 12º e Metz 13º no banco e no site; no ar: sim"),
"FR-019": ("corrigido", "nomes da lista no banco: Thadée Cisowski (um só), Sékou Touré, André Abegglen, Robert Mercier, Désiré Koranyi, Édouard Kargu, Pauleta, Alen Bokšić, Zlatan Ibrahimović, Vahid Halilhodžić; formatos crus fora da lista em G3-N02; no ar: sim"),
"FR-020": ("corrigido", "1932/33 Antibes com 'excluído da final por suborno; não há 3º lugar oficial' (pacote e banco); o site segue com Antibes em 3º, como a sugestão admitia (ordem por grupo com observação); no ar: sim"),
"FR-021": ("corrigido", "clube 'Évian' (152 jogos) no pacote, banco e site; sobra no banco um clube 'Evian' (id 1255) sem jogos, com os mesmos clube_nome; no ar: sim"),
"FR-022": ("corrigido", "docstring de coleta/fra-1/importar.py (linha 7) e relatorio() dizem que os arquivos da França não têm árbitro; " + NA),
"RC-003": ("aberto", "site eng-1: CUR.campeoes.pc_desde 1992 e apertados só Man City 2011/12 (faltam 1923/24, 1949/50, 1952/53, 1964/65, 1988/89); gerar_dashboard_v2.py não mudou a definição de 'moderna'; no ar: sim"),
"RC-004": ("corrigido", "banco: 'Fernando Morientes' (eng-1 8, fra-1 11, esp-1 42) e 'Sávio' (fra-1 7); nenhum 'Sanchez Morientes' nem 'Pimentel Savio' no banco nem nos .js do site; no ar: sim"),
"DE-001": ("corrigido", "1971/72 Arminia 18º com 0 pontos, ajuste -19 e observação em português no pacote, banco e site; no ar: sim"),
"DE-002": ("corrigido", "fases: 'pontos, média de gols' em 1963/64-1968/69 e 'pontos, saldo de gols, gols pró' em 57 temporadas (pacote e banco); 1999/00 rodada 1 Eintracht Frankfurt 4º (site e banco); no ar: sim"),
"DE-003": ("corrigido", "as 102 datas 'corrigir' de revisao/DE/datas_corrigir.csv batem no pacote e no banco (102/102), mais Schalke x Düsseldorf 07/03/1981; nenhum clube com 2 jogos no mesmo dia desde 1963; " + ND),
"DE-004": ("nao-e-erro", "os 3 casos ficaram com a data da base: o ogol concorda com a base contra o transfermarkt (2 fontes x 1), registrado em 24/11 (ad7d05d6); prova: ogol; " + ND),
"DE-005": ("corrigido", "5 jogos com awd e o placar de campo na observação (1970/71 M'gladbach x Werder 1-1; 1976/77 0-1; 1992/93 Uerdingen x Frankfurt 2-5; 1994/95 Frankfurt x Bayern 2-5; 2010/11 St. Pauli x Schalke 0-2) no pacote e no banco; " + NA),
"DE-006": ("corrigido", "edicao.observacao no pacote e no banco: 1964/65 Hertha (licença; Karlsruhe e Schalke ficaram), 1971/72 Arminia de ofício, 1994/95 Dresden; o site não mostra observação da edição (ED.nota vazia, como no ES-011); faixa de 1964/65 marca só o 14º, certo; no ar: não"),
"DE-007": ("corrigido", "observações da classificação em português (ex. 'Schalke 04 e Frankfurt desempatados pelo confronto direto' no lugar de 'S04'); nenhuma em inglês no pacote e no banco; " + NA),
"DE-008": ("corrigido", "banco e site: Márcio Amoroso, Thomas Christiansen, Giovane Élber, Aílton, Luca Toni, Grafite, Mario Gómez, Harry Kane; nenhum formato RSSSF da lista no ger-1.js (Huntelaar 2011/12 vai em G3-N02); no ar: sim"),
"DE-009": ("aberto", "34 dos 35 pares acertados no pacote e no banco; falta: 'Ailton' (62 gols, sem acento; sugestão Aílton) separado de 'Aílton' (11, fichas do ogol 1999-2001) no Werder, e o par 'De Deus Santos Leandro' (2) / 'Camara Do Amaralo Leandro' (1) sem decisão; site ARTC Werder mostra Ailton 62; no ar: sim"),
"DE-010": ("aberto", "de 36 jogos sem autor (2001/02+) restam 18, fora o awd Union x Bochum 2024/25 (ex.: 2011/12 seis jogos do Leverkusen, 2019/20 Augsburg 1-3 Hoffenheim); a coleta fechou o resto como limite de fonte; no ar: sim"),
"DE-011": ("corrigido", "1963/64-2000/01: 34.085 de 36.335 gols com autor (RSSSF e ogol), 529 jogos com gol sem autor (só onde a soma não fecha), no pacote e no banco; no ar: sim"),
"DE-012": ("corrigido", "28 temporadas com a nota da Relegation em edicao.observacao (pacote e banco), ex. 2025/26 Wolfsburg x Paderborn; o site não mostra observação da edição; D-04 a aplicada: sim (dados); no ar: não"),
"DE-013": ("corrigido", "1979/80 Stuttgart 3º com edicao.observacao '3º lugar dividido ... 41 pontos e 75-53'; o site mantém Stuttgart 3º (decidido) e a nota não aparece; D-19 d aplicada: sim; no ar: sim"),
"DE-014": ("corrigido", "era antiga 1902/03-1962/63 no pacote, banco e site; títulos Bayern 35, Nuremberg 9, Dortmund 8, Schalke 7, Hamburgo 6; no ar: sim"),
"DE-015": ("corrigido", "site ger-1.js com 2025/26 (Bayern campeão, vice Dortmund), selo 1902/03 a 2025/26; no ar: sim"),
"PT-002": ("corrigido", "1994/95 Benfica 1-2 Sporting (30/04/1995) no pacote, banco e site; Sporting 55 (23-9-2, 59-21), Benfica 47 (21-5-8, 60-30); no ar: sim"),
"PT-003": ("corrigido", "1944/45: vice Sporting; 2 Sporting, 3 Belenenses, 6 Olhanense, 7 Estoril no pacote, banco e site (ED vice Sporting); no ar: sim"),
"PT-004": ("corrigido", "1986/87 Braga x Benfica awd, derrota para os dois ('em campo, 1-1', sem placar pela regra do plano); Benfica 48 (20-8-2) campeão, Braga 11º 25; 9º-13º Académica, Portimonense, Braga, Rio Ave, Marítimo no banco e no site; D-20 b aplicada: sim; no ar: sim"),
"PT-005": ("corrigido", "2005/06 13º Naval 1º de Maio, 14º Académica, 15º Belenenses no pacote, banco e site; D-19 c aplicada: sim; no ar: sim"),
"PT-006": ("corrigido", "2007/08 Porto 75 (ajuste 0, observação da devolução em 2017) e União de Leiria 13 (-3, observação) no banco e no site; D-20 a aplicada: sim; no ar: sim"),
"PT-007": ("corrigido", "1980/81 Benfica 2-1 Espinho e Espinho 2-0 Benfica no pacote, banco e site; no ar: sim"),
"PT-009": ("corrigido", "a coleta conferiu a ficha do ogol ('derrota administrativa') e manteve CUF 1-1 Vitória de Setúbal awd (vitória do CUF), com o motivo reescrito; totais iguais aos das 4 fontes; no ar: sim"),
"PT-010": ("aberto", "corrigidos 1979/80 Marítimo x Portimonense 16/12/1979, 1993/94 Sporting x Famalicão 25/05/1994, 1997/98 Leça x Boavista 10/05/1998; faltam 1938/39 Belenenses x Sporting (06/02/1939) e 1939/40 Académico do Porto com 2 jogos em 04/02/1940 (coleta: limite de fonte); no ar: não"),
"PT-011": ("corrigido", "os 26 jogos 'pacote isolado' de revisao/PT/datas_divergentes.txt com a data do football-data/TM no banco (26/26); os 3 com três datas diferentes ficaram como estavam; " + ND),
"PT-012": ("corrigido", "2018/19 Haris Seferovic 23 no pacote, banco e site; no ar: sim"),
"PT-013": ("corrigido", "2025/26 'Luis Suárez' (28) sem o travessão no pacote, banco e site; no ar: sim"),
"PT-014": ("corrigido", "nenhum código cru (PAÇ, BRA, MOR...) nas observações do por-1 (pacote e banco); viraram o texto da nota; " + NA),
"PT-015": ("corrigido", "nenhuma observação em inglês no por-1 (pacote e banco); punições, desempates e quedas em português; " + NA),
"PT-016": ("corrigido", "observação na linha do rebaixado em 1950/51, 1961/62, 1973/74, 1997/98 (Leça e Chaves), 2005/06, 2008/09 e 2019/20 no pacote e no banco; " + NA),
"PT-017": ("corrigido", "Estrela da Amadora um clube só, com observação da refundação em 2023/24 (classificação); D-24 c aplicada: sim; " + NA),
"PT-018": ("corrigido", "SL Elvas e O Elvas separados; SL Elvas 1946/47 com a observação da fusão; D-24 d aplicada: sim; " + NA),
"PT-019": ("aberto", "1999/00-2005/06 quase todos com autor (ex. 2002/03 806/806), mas 2001/02 tem 103 jogos sem autor (409 de 818 gols) e 2010/11 27 jogos (478 de 584); a coleta fechou como limite de fonte; no ar: sim"),
"PT-020": ("aberto", "árbitro em 0 de 20.978 jogos do por-1 (pacote e banco); a coleta deixou como pendência/limite de fonte; o site não mostra árbitro; no ar: não"),
"QE-001": ("corrigido", "critério fixo espanhol em 94 fases (pacote e banco); recalculei a Corrida pela regra (revisao/QE/desempate_esp.py, cópia em revisao/RC4/G3): só 1986/87 (formato com fase final) difere, contra 11.351 posições antes; última rodada = classificação em 1954/55, 1963/64, 1969/70, 1972/73, 1981/82 e 1995/96 no site; no ar: sim"),
"QE-002": ("corrigido", "1960/61: 6º Athletic Bilbao, 7º Betis, 8º Real Sociedad (fonte 'RSSSF (ordem oficial)') no pacote, banco e site; D-19 b aplicada: sim; no ar: sim"),
"QE-003": ("corrigido", "Barcelona 1-1 Sevilla 2003/04 em 2003-09-03 às 00:05 no pacote e no banco; " + ND),
"QE-004": ("corrigido", "Real Madrid x Real Sociedad (05/01/2005) e Granada x Athletic (11/12/2023) com a observação do jogo suspenso e completado no pacote e no banco; " + NA),
"QE-005": ("corrigido", "Sheffield Wednesday 3-1 Aston Villa 1953/54 em 1953-11-07 no pacote e no banco; " + ND),
"QE-006": ("corrigido", "árbitro com nome completo em 9.880/9.880 jogos de 2000/01+ (nenhum 'Elleray, D. R.', 'D Elleray' ou 'Ellaray'; Everton x Charlton 2000/01 = Neale Barry) no banco; " + NA),
"QE-007": ("corrigido", "nenhuma observação em inglês no eng-1 (8 linhas, em português) e no esp-1 (pacote e banco); as de vaga europeia hipotética saíram; " + NA),
}

NOVOS = [
("G3-N01", "ger-1; por-1; fra-1", "D nomes de jogadores (mesmo jogador com duas grafias)", "ger-1 1998/99-2005/06; por-1 2003/04-2010/11; fra-1 2003/04-2012/13", "Werder Bremen; Bayern de Munique; Sporting; Toulouse",
 "Banco (gol): o mesmo jogador no mesmo clube com duas grafias, quase sempre por fonte (ESPN x RSSSF/ogol, novas desde 23/11 no ger-1 e no por-1): ger-1 32 pares, ex. 'Ailton' 62 (RSSSF/ESPN) + 'Aílton' 11 (ogol 1999-2001), 'Elber' 23 (RSSSF) + 'Élber' 8 (ogol), 'Kevin Kuranyi' 70 + 'Kevin Kurányi' 1; por-1 51 pares (alguns falsos, como Pepe x Pepê), ex. 'Liedson' 55 (RSSSF/ogol) + 'Liédson' 30 (ESPN); fra-1 19 pares só na ESPN, ex. 'Achille Emana' 8 + 'Achille Emaná' 15. O site soma separado (ARTC Werder: Ailton 62; Sporting: Liedson 55)",
 "Varredura revisao/RC4/G3/nomes_fontes.py (nome sem acento igual no mesmo clube) | SUGESTÃO: uma grafia por jogador (a com acento: Aílton, Élber, Kevin Kurányi, Liédson, Achille Emaná), aplicada a todas as fontes; atenção aos falsos pares (Pepe x Pepê no Porto são dois jogadores); fonte: banco (gol, por clube) e https://de.wikipedia.org/wiki/Ailton ; mexer em: coleta/comum-europa/nomes_jogadores.py (dicionário aplicado também aos gols da RSSSF e das fichas do ogol, não só aos da ESPN)",
 "banco: gol x clube (revisao/RC4/G3/nomes_fontes.py)", "baixa", "coleta-europa"),
("G3-N02", "por-1; fra-1; ger-1", "D artilheiros (nomes no formato da RSSSF)", "por-1 1935/36-2010/11 (16); fra-1 1948/49, 1995/96, 1999/00, 2000/01, 2011/12; ger-1 2011/12", "",
 "Lista oficial de artilheiros (aba Artilharia, artof) com o nome completo ou o apelido entre aspas da RSSSF: por-1 'Artur de Sousa \"Pinga\"', 'Lucas Fonseca \"Matateu\"', 'Paulo Bacinello \"Paulinho Cascavel\"', 'Anderson Miguel da Silva \"Nene\"' (2008/09), 'Givanildo Vieira de Souza \"Hulk\"' (2010/11) e mais 11; fra-1 '\"Sonny\" Anderson' (3x), 'Jozef \"Pépi\" Humpal', 'Anderson Luiz de Carvalho Nenê'; ger-1 'Dirk Jan Klaas Huntelaar'. Mesmo problema do DE-008 e do FR-019, fora das edições que eles listaram",
 "Nome usual nas listas de artilheiros das Wikipédias | SUGESTÃO: Pinga, Matateu, Paulinho Cascavel, Nenê, Hulk, Sonny Anderson, Josef Humpal, Klaas-Jan Huntelaar (e os demais da lista por-1 em revisao/RC4/G3); fonte: https://pt.wikipedia.org/wiki/Bola_de_Prata_(Portugal) e https://fr.wikipedia.org/wiki/Meilleurs_buteurs_du_championnat_de_France_de_football ; mexer em: coleta/por-1/importar.py, coleta/fra-1/importar.py e coleta/ger-1/importar.py, artilheiros(): dicionário de nomes (como NOMES_ARTILHEIRO do DE-008)",
 "data/coleta/por-1/pacote/artilheiros.csv; data/coleta/fra-1/pacote/artilheiros.csv", "baixa", "coleta-europa"),
("G3-N03", "fra-1", "B observação (texto) contraditória", "1992/93", "Olympique de Marseille; Valenciennes",
 "classificacao_final.observacao (pacote e banco): 'Marseille e Valenciennes: 1 ponto a menos pelo escândalo de suborno (caso VA-OM)', mas ajuste_pontos = 0 nos dois e o jogo virou derrota para os dois (FR-006); é a nota da Wikipédia en traduzida pelo FR-014, que o FR-006 mandou ignorar. O site não mostra o campo",
 "Wikipédia fr: o jogo foi 'déclaré perdant pour les deux équipes sur un score de 0-0', sem punição de pontos | SUGESTÃO: observação 'Valenciennes x Marseille (20/05/1993) declarado perdido para os dois (caso VA-OM); sem desconto de pontos' ou vazia; fonte: https://fr.wikipedia.org/wiki/Championnat_de_France_de_football_1992-1993 ; mexer em: coleta/fra-1/importar.py (observação da classificação final: não usar a nota da Wikipédia en quando o TRIBUNAL tem vencedor 'nenhum')",
 "https://fr.wikipedia.org/wiki/Championnat_de_France_de_football_1992-1993", "baixa", "coleta-europa"),
("G3-N04", "ita-1; ger-1", "A vice em edição sem campeão", "ita-1 1926/27; ger-1 1903/04, 1921/22", "Bologna; VfB Leipzig; Nuremberg",
 "Site (ED): vice 'Bologna' em 1926/27 (título revogado do Torino), 'VfB Leipzig' em 1903/04 (final anulada, não jogada) e 'Nuremberg' em 1921/22 (final empatada duas vezes, título não atribuído), com campeão vazio; no banco e no pacote o vice é vazio nessas três. O site tira o vice do 2º da classificação montada, e esses vices entram no Pódio e na Corrida de vices",
 "Pacote/banco (edicao.vice_id vazio) e listas oficiais: https://www.rsssf.org/tablesd/duitchamp.html ; https://it.wikipedia.org/wiki/Albo_d%27oro_del_campionato_italiano_di_calcio | SUGESTÃO: sem vice (e sem 3º) quando edicao.campeao_id e vice_id são vazios; mexer em: gerar_dashboard_v2.py (montagem de ED: vice/terceiro pela classificação só quando há campeão)",
 "data/cache/revisao/RC4/site/ita-1.js e ger-1.js (ED)", "media", "banco-painel"),
]

ids = [x["id"] for x in csv.DictReader(open(S + "/abertos_G3.csv", encoding="utf-8"))]
assert set(ids) == set(R) and len(ids) == len(R), (set(ids) - set(R), set(R) - set(ids))
with open(S + "/reconf_G3.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    for i in ids:
        w.writerow([i, *R[i]])
with open(S + "/novos_G3.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"])
    for n in NOVOS:
        w.writerow([*n, "aberto"])
ab = list(csv.DictReader(open(S + "/abertos_G3.csv", encoding="utf-8")))
print(len(ids))
for chave in ("competicao", "quem_corrige"):
    c = collections.defaultdict(collections.Counter)
    for x in ab:
        c[x[chave]][R[x["id"]][0]] += 1
    for k, v in sorted(c.items()):
        print(chave, k, dict(v), sum(v.values()))
print([(x["id"], R[x["id"]][1][-12:]) for x in ab if x["gravidade"] == "alta" and R[x["id"]][0] == "aberto"])
