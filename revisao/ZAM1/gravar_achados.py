"""Revisão ZAM1 (16/12/2026): grava os achados da primeira revisão da zam-1 (coleta África, commit 882db7c4) em
<SCRATCH>/RC6/achados_ZAM1.csv. Uso (raiz): python -I revisao/ZAM1/gravar_achados.py <SCRATCH>"""
import csv, os, sys

SCRATCH = sys.argv[1]
RS = 'https://www.rsssf.org/tablesz/'
EN = 'https://en.wikipedia.org/wiki/'
SW = 'https://int.soccerway.com/zambia/super-league-'
ZF = 'https://zambianfootball.co.zm/60-years-of-the-zambian-football-league-1962-2022/'
ZS = 'https://zedsoccer.com/mtn-super-league-winners-complete-list-from-1962-to-2026/'
C = 'zam-1'
Q = 'coleta-africa'
IMP = 'coleta/zam-1/importar.py'
LER = 'coleta/zam-1/ler_rsssf.py'
CLU = 'coleta/zam-1/clubes_zam.py'
COM = 'coleta/comum-africa/rsssf_africa.py'

A = [
    # 001
    ('A vice (edições antigas)', '1963; 1964; 1965; 1967; 1971; 1973; 1975; 1976; 1980; 1982',
     'Mufulira Blackpool; Bancroft North End; Broken Hill Warriors; City of Lusaka; Kalulushi Modern Stars; Lusaka Tigers; Kabwe Warriors',
     'Vice de 10 edições sem fonte: o 2º da classificação "calculada com os jogos que a página traz" (o vencedor do único '
     'jogo conhecido: 1963 Mufulira Blackpool 15-2, 1964 Bancroft North End 7-6, 1967 City of Lusaka 2-0, 1971 Kalulushi '
     'Modern Stars 2-1, 1973 Lusaka Tigers 3-2, 1975 Mufulira Blackpool 1-0, 1976 Kabwe Warriors 2-1; 1982 Kabwe Warriors '
     'com 2 jogos) ou o 3º da ordem parcial subido para 2º (1965 Broken Hill Warriors, 1980 Kabwe Warriors). Em 1973 e 1975 '
     'o campeão fica em 1º com 0 pontos. Só no banco (a zam-1 não está no site)',
     'RSSSF: zamb63 "Roan United [runners-up]" e "Mufulira Blackpool [finished 7th]"; zamb64 "Runners-up: Roan United" e '
     '"NB: Mufulira Blackpool finished 7th"; zamb82 "Top Final Table: 1.Nkana Red Devils 2.Mufulira Blackpool 3.Power '
     'Dynamos - 5.Kabwe Warriors"; zamb65 "1.Mufulira Wanderers . 3.Broken Hill Warriors"; zamb80 "1.Nchanga Rangers . '
     '3.Kabwe Warriors"; zamb67, zamb71, zamb73, zamb75 e zamb76 não dão o 2º (1976: "Ndola United finished 3rd") | '
     'SUGESTÃO: 1963 vice Roan United; 1964 vice Roan United; 1982 vice Mufulira Blackpool; 1965, 1967, 1971, 1973, 1975, '
     '1976 e 1980 sem vice (a fonte não dá o 2º); nunca tirar o vice da classificação calculada com 1 ou 2 jogos; fonte: '
     f'{RS}zamb63.html , {RS}zamb64.html , {RS}zamb82.html , {RS}zamb65.html , {RS}zamb80.html ; mexer em: {IMP} (gravar(): '
     '"vice = final[1]" só quando a linha 2 vem de tabela publicada; dicionário VICE da página para 1963, 1964 e 1982; '
     'podio(): sem vice quando a classificação é "calculada")',
     f'{RS}zamb63.html', 'alta'),
    # 002
    ('B classificação e vice', '1997', 'City Snipers; Nkana; Indeni; Lifebuoy Strikers',
     '1997: vice City Snipers (o último, 7 pts) em 2º; Indeni 3º; Nkana (64 pts, o 2º da tabela) 4º; Lifebuoy Strikers 16º '
     '"calculada" com 2 jogos; Lusaka City Council e Indeni rebaixados, Lifebuoy Strikers e City Snipers sem a marca. Causa: '
     'a linha "15.Lifebuoy Strikers 30 5 10 14" (V+E+D = 29) é descartada pelo leitor, a tabela se parte em duas (linhas 16 '
     'e 32) e o "Final Round" (Power 7-0 Indeni) vira "Fase final", que abre a classificação. Só no banco',
     'RSSSF zamb97 "Final Table: 1.Power Dynamos 66 Champions 2.Nkana FC 64 3.Nchanga Rangers 56 ... 13.Lusaka City '
     'Council Relegated 14.Indeni Relegated 15.Lifebuoy Strikers 30 5 10 14 20-37 25 Relegated 16.City Snipers 30 1 4 25 '
     '5-61 7 Relegated" | SUGESTÃO: classificação = a tabela da página, 16 linhas na ordem (Lifebuoy com os números '
     'publicados e nota "V+E+D = 29 na página"), vice Nkana, 4 rebaixados; fonte: '
     f'{RS}zamb97.html ; mexer em: {COM} (linha_tabela, l.116 "if v + e + d != j: return None": guardar a linha com aviso '
     f'em vez de descartar) e {LER} (FASES: "Final Round" não é fase, ZAM1-009)',
     f'{RS}zamb97.html', 'alta'),
    # 003
    ('B classificação', '1999',
     'Lusaka Tigers; Green Buffaloes; Railway Express; Ndola Wanderers; Nkwazi; Kalulushi Modern Stars; Mufulira Blackpool',
     '1999: Lusaka Tigers (10º da "Last Table Known", 28 j, 36 pts) fora das linhas lidas e posto em 16º "calculada" com 20 '
     'jogos e 29 pts; Green Buffaloes a Mufulira Blackpool sobem uma posição (os 11º a 16º viram 10º a 15º). Mesma causa '
     'do ZAM1-002 (linha "10.Lusaka Tigers 28 11 6 12": V+E+D = 29). Só no banco',
     'RSSSF zamb99 "Last Table Known: ... 9.Roan United 27 ... 40 10.Lusaka Tigers 28 11 6 12 27-43 36 11.Green Buffaloes '
     '27 ... 36 ... 16.Mufulira Blackpool ... 16"; o tabelas_publicadas.csv de 1999 pula a posição 10 | SUGESTÃO: Lusaka '
     'Tigers 10º com os números publicados (36 pts) e nota; 11º a 16º como a página; fonte: '
     f'{RS}zamb99.html ; mexer em: {COM} (linha_tabela, como no ZAM1-002)',
     f'{RS}zamb99.html', 'alta'),
    # 004
    ('B rebaixados (faltam)', '1986; 1981', 'Konkola Blades; Kabwe United; Roan United',
     '1986: Konkola Blades (9º) e Kabwe United (10º) sem a marca de rebaixado (e somem da tabela de 1987). 1981: Roan United '
     'rebaixado, fora da classificação (só o campeão e o vice) e sem nota. Herdado: é o LBY1-001 (o código só lê o '
     '"Relegated" da linha da tabela, não a linha "Relegated: ..."). Os rebaixados de 2002 a 2025/26 estão certos (24 edições)',
     'RSSSF zamb86 "Relegated: Konkola Blades, Kabwe United"; zamb81 "Relegated: Roan United"; a tabela de 1987 não tem os '
     'dois | SUGESTÃO: marcar "rebaixado" em Konkola Blades e Kabwe United (1986); 1981: nota da edição "rebaixado: Roan '
     f'United"; fonte: {RS}zamb86.html , {RS}zamb81.html ; mexer em: {IMP} (situacao(): ler a linha "Relegated: ..." da '
     'página também nas classificações parciais; é o conserto do LBY1-001)',
     f'{RS}zamb86.html', 'alta'),
    # 005
    ('A vice', '1962', 'Nchanga Sports; City of Lusaka',
     '1962: vice Nchanga Sports (do "Top of table (Dec 1962)" da página). A mesma página põe "City of Lusaka (runners-up)" '
     'na lista dos 13 participantes, e duas fontes novas dizem City of Lusaka. Decisão ZAM1-D2',
     'RSSSF zamb62: "Participating Teams (13): Roan United (champions), City of Lusaka (runners-up) ..." x "Top of table '
     '(Dec 1962): 1.Roan United 2.Nchanga Sports 3.City of Lusaka"; zambianfootball.co.zm (60 anos): "On 21st October, they '
     'faced second placed City of Lusaka ... At the end of the season, Roan were crowned champions after edging out City of '
     'Lusaka"; Wikipédia en (Zambia Super League, History): "Roan United won the first championship, finishing ahead of '
     'City of Lusaka" | SUGESTÃO: vice City of Lusaka, com a outra ordem da RSSSF na observação; fonte: '
     f'{RS}zamb62.html , {ZF} , {EN}Zambia_Super_League ; mexer em: {IMP} (dicionário VICE do ZAM1-001)',
     f'{RS}zamb62.html', 'alta'),
    # 006
    ('B classificação parcial (posições)', '1965; 1966; 1968; 1980; 1982',
     'Broken Hill Warriors; Kitwe United; Mufulira Blackpool; Kabwe Warriors; Power Dynamos; Strike Rovers; Red Arrows',
     'As classificações parciais perdem os buracos da página e renumeram 1, 2, 3...: 1965 Broken Hill Warriors 2º (a página: '
     '3º); 1966 Kitwe United 3º e Mufulira Blackpool 4º (6º e 7º); 1968 Kitwe United 3º (4º); 1980 Kabwe Warriors 2º (3º); '
     '1982 calculada com 4 jogos (Kabwe 2º, Power 3º, Strike Rovers 4º, Red Arrows 5º) em vez da "Top Final Table" '
     '(2º Mufulira Blackpool, 3º Power Dynamos, 5º Kabwe Warriors com 20 pts, 12º City of Lusaka com 9)',
     'RSSSF zamb65 "1.Mufulira Wanderers . 3.Broken Hill Warriors"; zamb66 "1.Mufulira Wanderers 2.Rhokana United . '
     '6.Kitwe United 7.Mufulira Blackpool"; zamb68 "1.Kabwe Warriors 2.Ndola United . 4.Kitwe United"; zamb80 "1.Nchanga '
     'Rangers 34 46 . 3.Kabwe Warriors"; zamb82 "Top Final Table" | SUGESTÃO: manter a posição da página (não renumerar) e '
     f'ler a tabela parcial de 1982; fonte: {RS}zamb66.html , {RS}zamb82.html ; mexer em: {IMP} (podio(): "for k, r in '
     'enumerate(linhas, 1): r[pos] = k" renumera; em parcial_class usar a posição da página) e coleta/zam-1/edicoes.py '
     '(_PARCIAL: incluir 1982)',
     f'{RS}zamb66.html', 'media'),
    # 007
    ('B classificação', '1979', 'Kabwe United; Mufulira Blackpool',
     '1979: Kabwe United (12º) e Mufulira Blackpool (16º) fora da classificação (14 de 16 linhas), pela mesma regra do '
     'ZAM1-002 (V+E+D != J na página: 5+11+9 = 25 em 24 jogos; 4+4+11 = 19 em 22). A tabela é a "Reported Table" (17 a 25 '
     'jogos por clube, não a final), mas a observação diz "só a tabela final"',
     'RSSSF zamb79 "Reported Table: ... 12.Kabwe United 24 5 11 9 38-49 20 ... 16.Mufulira Blackpool 22 4 4 11 37-49 18" '
     '| SUGESTÃO: as 16 linhas com os números publicados e a nota "tabela relatada (incompleta), não a final"; fonte: '
     f'{RS}zamb79.html ; mexer em: {COM} (linha_tabela) e coleta/zam-1/edicoes.py (obs de 1979)',
     f'{RS}zamb79.html', 'media'),
    # 008
    ('B classificação (fases)', '2019', 'Buildcon; Zanaco; Red Arrows; Nkwazi; Kabwe Warriors; Forest Rangers; Lusaka Dynamos',
     '2019 (duas séries, final e jogo do 3º lugar): Zanaco 3º e Buildcon 4º, mas o Buildcon venceu o jogo do 3º lugar '
     '(Zanaco 1-3 Buildcon, 29/06). Do 5º em diante, os clubes das duas séries intercalados pela posição na série, não '
     'pelos pontos (5º Red Arrows 33, 6º Nkwazi 29, 7º Kabwe 31, 8º Forest Rangers 26, 9º Lusaka Dynamos 28, 12º Green '
     'Buffaloes 20, 13º Nkana 23...). Herdado: é o CIV1-019 (D-02 A)',
     'RSSSF zamb2019 "Third Place Match [Jun 29] Zanaco 1-3 Buildcon"; tabelas das séries A e B; varredura (pontos fora '
     'de ordem) | SUGESTÃO: 1 Zesco United, 2 Green Eagles, 3 Buildcon, 4 Zanaco, depois por pontos (D-02 A); fonte: '
     f'{RS}zamb2019.html ; mexer em: {IMP} (classificacao(): "Jogos de classificação" decide o 3º; conserto comum do CIV1-019)',
     f'{RS}zamb2019.html', 'media'),
    # 009
    ('B fases', '1981; 1997; 2019/20', '',
     'A última rodada vira a fase "Fase final" (tipo liga) no fases.csv e nos jogos: 1981 ("Final Round": 2 jogos, com a '
     'data 02/08 herdada), 1997 ("Final Round": Power 7-0 Indeni; é o que desmonta a classificação do ZAM1-002) e 2019/20 '
     '(18 jogos das rodadas 26 e 27, por causa da nota "at the end of that supposedly final round"). No site, o Resumo '
     'mostraria "Primeira fase" e "Fase final" numa liga de turno e returno',
     'RSSSF zamb81 "Final Round"; zamb97 "Final Round / Power 7-0 Indeni"; zamb2020 l.600-602 "NB: ... at the end of that '
     'supposedly / final round, it was announced ..." | SUGESTÃO: fase única nas três (rodada final é rodada); 1981 sem '
     f'data nos 2 jogos da rodada final; fonte: {RS}zamb81.html , {RS}zamb2020.html ; mexer em: {LER} (FASES l.33: '
     '"Final (Group|Round|Stage|Tournament)": tirar "Round" ou exigir o cabeçalho sozinho na linha, fora de nota "NB:")',
     f'{RS}zamb2020.html', 'media'),
    # 010
    ('C datas (herdadas)', '1999; 2000', '',
     'Rodadas sem data na página herdam a data da rodada anterior: 1999, cerca de 41 jogos (Weeks 9, 17, 18, 19, 23, 24, '
     '25 e 29; ex.: 32 jogos em 26/06/1999, quando só as Weeks 13 e 14 são de 26/06) e 2000, os 7 da Week 28 com 22/10 (a '
     'data da Week 27). Por isso a varredura acha 43 "clube com 2 jogos no mesmo dia" em 1999 e 23 em 2000. Herdado: o '
     'mesmo defeito do RC5-083/TAN1-001/LBY1-017. Lista: revisao/ZAM1/datas_herdadas.txt',
     'RSSSF zamb99 "Week 13 [Jun 26] ... Week 14 [Jun 26] ... Week 16 / Week 17 / Week 18" (sem data); zamb00 "Week 27 '
     '[Oct 22] ... Week 28" (sem data; só "[Nov 25] Mufulira Wanderers 7-0 Profund Warriors" tem linha própria) | '
     'SUGESTÃO: jogo de rodada sem data fica sem data (fora o que tem a linha de data própria); fonte: '
     f'{RS}zamb99.html , {RS}zamb00.html ; mexer em: {COM} (cabeçalho "Week N" sem colchete zera a data corrente; conserto '
     'comum do RC5-083)',
     f'{RS}zamb99.html', 'media'),
    # 011
    ('C jogo repetido', '2000', 'Green Buffaloes; Nchanga Rangers',
     '2000, Week 5 (08/04): Green Buffaloes 1-0 Nchanga Rangers entra duas vezes (a página lista 9 jogos na rodada, o 2º '
     'com a grafia "Nchanga Ranches"). A conferência não pegou porque 2000 está como "sem tabela para conferir" (a página '
     'tem a "Final Table")',
     'RSSSF zamb00 (Week 5 [Apr 8]) "Green Buffaloes 1-0 Nchanga Rangers ... Green Buffaloes 1-0 Nchanga Ranches"; '
     'varredura: "jogo repetido (mesma data)" | SUGESTÃO: tirar o 2º (fonte_id rsssf:zamb00:104); conferir 2000 e 2001 '
     f'contra a "Final Table" (os jogos que faltam ficam como diferença explicada); fonte: {RS}zamb00.html ; mexer em: '
     f'{LER} (CONSERTA_TEXTO ou lista de linhas ignoradas para zamb00) e coleta/zam-1/conferir.py',
     f'{RS}zamb00.html', 'media'),
    # 012
    ('D artilheiros', '2002 a 2008; 2013 a 2025/26; 1962; 1972; 1995', '',
     'Os 29 artilheiros (20 temporadas) são "contagem dos gols com autor", fonte única, contra a D-75 (só onde duas fontes '
     'se conferem). A própria RSSSF tem a lista de artilheiros (1962, 1972, 1976, 1988, 1995, 2002 a 2008, 2013 a 2015, 2018 '
     'a 2021, 2023) e a Wikipédia en também (artigo da liga, que a coleta guardou, e artigos de temporada: 2002 a 2008, 2013 '
     'a 2024/25). A contagem só bate com as duas em 2013 (Kampamba 18), 2015 (Kalengo 18), 2018 (Mbombo 20) e 2020/21 '
     '(Moses Phiri 17). Diferem: 2003 (D.Fichite 14 x Kombe e Lomani 18), 2004 (Bruce Banda 11 x Jimmy Mumba 15), 2005 '
     '(Cosmas Banda 13 x Dube Phiri 28), 2006 (Kalengo 15 x 28), 2007 (Kalaba e Lottie Phiri 12 x Kalaba 23), 2008 (8 '
     'empatados com 7 x Roger Kola 13), 2014 (Jimmy Ndhlovu 14 x Jackson Mwanza 15), 2016 (Bwalya 23 x 24), 2017 (Mugalu '
     '20 x 21), 2019 (só Muwowo x Mavugo, Muwowo e Zikiru 10), 2021/22 (Ricky Banda 16 x 15), 2022/23 (Andrew Phiri 13 x '
     'Andy Boyeli 19 na RSSSF, "Chambishi 7/Power Dynamos 12": a contagem por clube partiu o artilheiro em dois), 2023/24 e '
     '2024/25. Faltam, com duas fontes: 1962 (Ron Jervis 45), 1972 (Chitalu 49), 1995 (Aaron Lubunda 18 na liga), 2002 '
     '(Kilambe e Simukonda 17) e 2019/20 (Chamanga 16)',
     'RSSSF "Topscorers:" em zamb02, zamb03 a zamb08, zamb2013, zamb2014, zamb2015, zamb2018 a zamb2021, zamb2023; '
     'Wikipédia en Zambia_Super_League#Top_goalscorers e top_goalscorer dos artigos de temporada 2014 a 2025-26; '
     'zambianfootball.co.zm (1962 Jervis "45 league goals", 1972 Chitalu "49 ... in the league", 1995 Lubunda 18 na liga) '
     '| SUGESTÃO: pela D-75, artilheiro = lista da RSSSF onde a en (ou o zambianfootball) confere: 1962, 1972, 1995 '
     '(Lubunda, liga), 2002, 2003 (Kombe e Lomani 18), 2004 a 2008 (ver ZAM1-D3: listas com gols de copa), 2013, 2014 '
     '(Mwanza 15), 2015, 2018, 2019 (Mavugo e Muwowo 10), 2019/20 (Chamanga 16), 2020/21 (Moses Phiri 17, Zanaco como a '
     'RSSSF); sem artilheiro onde não há duas fontes iguais (2009, 2011, 2016, 2017, 2021/22, 2022/23, 2023/24, 2024/25); '
     f'fonte: {RS}zamb06.html , {RS}zamb2023.html , {EN}Zambia_Super_League ; mexer em: {IMP} (bloco "artilheiros": tirar '
     'a contagem; TOPS com a lista da RSSSF conferida com a en)',
     f'{RS}zamb2023.html', 'media'),
    # 013
    ('E clube (mesmo clube)', '2001', 'Kalulushi Modern Stars; Chibuluma Modern Stars',
     '2001: o mesmo clube em dois cadastros. A tabela tem "Chibuluma Modern Stars (Kalulushi)" com a nota "[*] new name '
     'for Kalulushi Modern Stars"; o pacote põe o Chibuluma 15º (rebaixado) e um 17º "Kalulushi Modern Stars" calculado com '
     '1 jogo (rodada 1, 1-1 Konkola Blades); num_clubes 17 (são 16). Decisão ZAM1-D1 e',
     'RSSSF zamb01 "15.Chibuluma Modern Stars (Kalulushi) 30 6 9 15 26-41 27 Relegated [*] / [*] new name for Kalulushi '
     'Modern Stars" | SUGESTÃO: juntar (D-29 a: troca de nome), "Chibuluma Modern Stars" como nome da época em 2001; sem a '
     f'17ª linha; num_clubes 16; fonte: {RS}zamb01.html ; mexer em: {CLU} (REGRAS: Chibuluma -> Kalulushi Modern Stars)',
     f'{RS}zamb01.html', 'media'),
    # 014
    ('E clube (mesmo clube)', '1987 a 2000; 2012 a 2025/26', 'Profund Warriors; NAPSA Stars',
     'Profund Warriors (1987-2000) e NAPSA Stars (2012-2025/26) em cadastros separados; a RSSSF diz que é troca de nome. '
     'Decisão ZAM1-D1 c',
     'RSSSF zamb2011 "NB: Profund Warriors were renamed NAPSA Stars ahead of the 2012 season"; zamb2012 "[*] promoted side '
     'Profund Warriors were renamed NAPSA Stars"; Wikipédia en NAPSA Stars F.C.: "Previously known as Profund Warriors" | '
     'SUGESTÃO: juntar (D-29 a), "Profund Warriors" como nome da época até 2011; fonte: '
     f'{RS}zamb2012.html , {EN}NAPSA_Stars_F.C. ; mexer em: {CLU} (REGRAS)',
     f'{RS}zamb2012.html', 'media'),
    # 015
    ('E clube (mesmo clube)', '2003 a 2023/24; 2025/26', 'Prison Leopards; FC Leopards',
     'Prison Leopards (2003-2023/24) e FC Leopards (2025/26) separados ("sem fonte que os junte", diz a coleta); a própria '
     'página de 2025/26 diz que é troca de nome, e o Soccerway chama o clube de Prison Leopards em 2025/26 (por isso 11 '
     'jogos do Soccerway ficaram sem par). Decisão ZAM1-D1 d',
     'RSSSF zamb2026 "17.FC Leopards (Kabwe) ... Relegated [*] / [*] Prison Leopards were renamed FC Leopards"; zamb2025 '
     '"4.Prison Leopards (Kabwe) ... Promoted" (2ª divisão); Wikipédia en Prison_Leopards_F.C.: "FC Leopards, called Prison '
     'Leopards Football Club before 2025"; Soccerway 2025-2026 | SUGESTÃO: juntar (D-29 a), "FC Leopards" como nome da '
     f'época em 2025/26; fonte: {RS}zamb2026.html , {EN}Prison_Leopards_F.C. , {SW}2025-2026/results/ ; mexer em: {CLU} '
     '(REGRAS e docstring)',
     f'{RS}zamb2026.html', 'media'),
    # 016
    ('E clube (mesmo clube)', '1962 a 1965; 1968 a 2025/26', 'Broken Hill Warriors; Kabwe Warriors',
     'Broken Hill Warriors (1962-1965) e Kabwe Warriors (1968 em diante) separados; Broken Hill é o nome antigo de Kabwe '
     '(até 1966) e a RSSSF diz que o clube trocou de nome. Decisão ZAM1-D1 a',
     'RSSSF zamb65 "3.Broken Hill Warriors [later renamed Kabwe Warriors]"; Wikipédia en Kabwe_Warriors_F.C.: "changed '
     'their name to Kabwe Warriors in 1966" | SUGESTÃO: juntar (D-29 a), "Broken Hill Warriors" como nome da época até '
     f'1965; fonte: {RS}zamb65.html , {EN}Kabwe_Warriors_F.C. ; mexer em: {CLU} (REGRAS)',
     f'{RS}zamb65.html', 'media'),
    # 017
    ('E clube (mesmo clube)', '1962 a 1964; 1979 a 2025/26', 'Bancroft North End; Konkola Blades',
     'Bancroft North End (1962-1964; Bancroft é o nome antigo de Chililabombwe) e Konkola Blades (1979 em diante, '
     'Chililabombwe) separados; a imprensa zambiana diz que é o mesmo clube, e a RSSSF tem o "Bancroft Blades" em 1966 e '
     '1970. Decisão ZAM1-D1 b',
     'zambianfootball.co.zm (60 anos): "Bancroft North End (now called Konkola Blades) lifted the Heinrich Cup"; RSSSF '
     'zamb66 "Bancroft Blades 2-1 Kitwe United", zamb70 "Participants included: ... Bancroft Blades" | SUGESTÃO: juntar '
     f'(D-29 a), "Bancroft North End" como nome da época; fonte: {ZF} , {RS}zamb70.html ; mexer em: {CLU} (REGRAS)',
     ZF, 'media'),
    # 018
    ('E clube (mesmo clube)', '2004 a 2006; 2021/22', 'Lusaka Celtic; Kafue Celtic',
     'Lusaka Celtic (2004-2006) e Kafue Celtic (2021/22) separados; a RSSSF diz que o Lusaka Celtic mudou para Kafue e '
     'trocou de nome. Decisão ZAM1-D1 f',
     'RSSSF zamb2010 "[*] Lusaka Celtic moved to Kafue and were renamed Kafue Celtic"; Wikipédia en Kafue_Celtic_F.C. '
     '(fundado em 2002) | SUGESTÃO: juntar (D-29 a: mudança de cidade e de nome), "Lusaka Celtic" (Lusaka) como nome da '
     f'época até 2006; fonte: {RS}zamb2010.html , {EN}Kafue_Celtic_F.C. ; mexer em: {CLU} (REGRAS)',
     f'{RS}zamb2010.html', 'media'),
    # 019
    ('E clube (clubes diferentes juntados)', '1962', 'Ndola United; Ndola FC',
     '1962: o "Ndola FC" (clube só de brancos, um dos 13 inscritos) está no cadastro do Ndola United (outro dos 13): o '
     'Ndola United tem 5 jogos em 1962, 3 deles do Ndola FC (Roan United 3-1, Mufulira Wanderers 8-1, Kitwe United 9-1). '
     'Decisão ZAM1-D1 g',
     'RSSSF zamb62 "Participating Teams (13): ... Ndola United, Ndola FC / NB: Ndola FC, Nchanga Sports and Mufulira United '
     'were all white clubs"; zambianfootball.co.zm (os 13 inscritos: "Ndola F.C.", "Ndola United") | SUGESTÃO: clube '
     f'próprio "Ndola FC" (1962) com os 3 jogos; fonte: {RS}zamb62.html , {ZF} ; mexer em: {CLU} (REGRAS: "Ndola FC" de '
     '1962 não é o Ndola United)',
     f'{RS}zamb62.html', 'media'),
    # 020
    ('E clube (clubes diferentes juntados)', '1999; 2000', 'Nkwazi; Nkwiza',
     '2000: o "Nkwiza (Kitwe)" (promovido para 2000, 14º e rebaixado) está no cadastro do Nkwazi (Lusaka, da polícia), que '
     'caiu em 1999 e voltou em 2002. Efeito: o Nkwazi aparece rebaixado em 1999 e jogando 2000. Decisão ZAM1-D1 h',
     'RSSSF zamb99 "Relegated: Ndola Wanderers, Nkwazi, Kalulushi Modern Stars and Mufulira Blackpool / Promoted: Indeni '
     '(Ndola), Lusaka Dynamos, Nkhwiza (Kitwe) and Profund Warriors"; zamb00 "14.Nkwiza (Kitwe) ... Relegated"; zamb98 '
     '(copa) "Nkwiza - Zacks United" no ano em que o Nkwazi está na liga; zamb01 (2ª divisão) "1.Nkwazi 67 Promoted"; '
     'Wikipédia en Nkwazi_F.C. (Lusaka, Zambia Police) | SUGESTÃO: clube próprio "Nkwiza" (Kitwe) em 2000; fonte: '
     f'{RS}zamb99.html , {RS}zamb00.html ; mexer em: {CLU} (REGRAS: "Nkwiza", "Nkwiza (Kitwe)" fora do Nkwazi)',
     f'{RS}zamb00.html', 'media'),
    # 021
    ('C datas (faltam)', '2017', '',
     '2017, rodada 38: 10 jogos sem data (a página não dá); o Soccerway dá 02/12/2017 para os 10, com os mesmos placares',
     f'RSSSF zamb2017 "Round 38" (sem data); Soccerway 2017 (feed da página de resultados) | SUGESTÃO: data 2017-12-02 com '
     f'a fonte (Soccerway) na observação; fonte: {SW}2017/results/ ; mexer em: {IMP} (correções de data de 2017)',
     f'{SW}2017/results/', 'baixa'),
    # 022
    ('C datas e mando (Soccerway)', '2006; 2007; 2008; 2009; 2014; 2020/21', '',
     'Contra o Soccerway (2006 a 2025/26, 2.254 jogos casados): 41 datas diferentes, quase todas de 1 a 3 dias (2007: 10, '
     'rodadas de 02/09 e 13/10; 2009: 13, de 17/10 e 14/11); 2006 Power Dynamos 2-1 Red Arrows em 20/08 no pacote e '
     '20/07 no Soccerway; 3 mandos invertidos (2008 Power Dynamos 0-1 Konkola Blades; 2014 Green Eagles 0-0 Nakambala '
     'Leopards; 2020/21 Buildcon 2-7 Zesco United). Lista: revisao/ZAM1/sw_x_pacote.txt',
     f'Soccerway {SW}2007/results/ , {SW}2009/results/ , {SW}2006/results/ | SUGESTÃO: manter a RSSSF (as tabelas '
     f'fecham) até uma 3ª fonte; anotar a outra data/mando na observação; fonte: {SW}2006/results/ ; mexer em: {IMP} '
     '(observação dos jogos)',
     f'{SW}2009/results/', 'baixa'),
    # 023
    ('A número de clubes', '1962; 1963; 1964; 1965; 1966; 1980; 1981', '',
     'Nas edições parciais o num_clubes é o número de linhas da classificação: 1962 = 3 (a página lista 13 inscritos), '
     '1963 = 3 (10), 1964 = 3 (13 começaram, 9 terminaram), 1965 = 2 (10), 1966 = 4 (12), 1980 = 2 (18), 1981 = 2 (12). '
     'O cartão de clubes do site mostraria 2 ou 3',
     'RSSSF zamb62 "Participating Teams (13)"; zamb63 "Participating teams (10)"; zamb64 "13 clubs ... started the season, '
     '9 finished it"; zamb65 "number of participants reduced to 10"; zamb66 "12 participants"; zamb80 "the bottom 6 (of '
     '18)"; zamb81 "Super League (12 clubs)" | SUGESTÃO: num_clubes da página (13, 10, 9 ou 13, 10, 12, 18, 12); fonte: '
     f'{RS}zamb62.html ; mexer em: coleta/zam-1/edicoes.py (num_clubes por edição) e {IMP}',
     f'{RS}zamb62.html', 'baixa'),
    # 024
    ('A pontos por vitória', '1988; 1989; 1990', '',
     'pontos_vitoria = 2 de 1988 a 1990; a imprensa zambiana diz que os 3 pontos começaram em 1988 (as três edições só têm '
     'o campeão: sem efeito em tabela)',
     f'zambianfootball.co.zm (60 anos): "3 points for a win was introduced in 1988"; RSSSF zamb87 (2 pontos) e zamb91 (3 '
     f'pontos) | SUGESTÃO: 3-1-0 desde 1988; fonte: {ZF} ; mexer em: coleta/zam-1/edicoes.py (sistema: ano_inicio < 1988)',
     ZF, 'baixa'),
    # 025
    ('B classificação (ordem)', '2013', 'Red Arrows; Zanaco',
     '2013: 4º Red Arrows 47 acima do 5º Zanaco 49 (a ordem da página, sem nota que explique). As outras linhas fecham',
     f'RSSSF zamb2013 "4.Red Arrows 30 11 14 5 30-22 47 / 5.Zanaco 30 13 10 7 41-26 49"; sem 3ª fonte (a classificação do '
     f'Soccerway é montada no navegador) | SUGESTÃO: Zanaco 4º e Red Arrows 5º pelos pontos, ou manter com nota "ordem da '
     f'RSSSF"; fonte: {RS}zamb2013.html ; mexer em: {IMP} (ordem final de 2013)',
     f'{RS}zamb2013.html', 'baixa'),
    # 026
    ('A observação da edição', '1998', 'Kabwe Warriors; Power Dynamos; Roan United',
     '1998: a tabela de 15 clubes (28 jogos) sai sem dizer que o Roan United falta nem que outras fontes dão o Power '
     'Dynamos em 2º (vice do pacote: Kabwe Warriors, como a tabela)',
     'RSSSF zamb98 "NB: other sources claimed Power Dynamos finished 2nd, Nkana 3rd; it is also unclear why Roan United are '
     'missing from this table" | SUGESTÃO: observação da edição com as duas notas; vice Kabwe Warriors (a tabela) fica; '
     f'fonte: {RS}zamb98.html ; mexer em: coleta/zam-1/edicoes.py (obs de 1998)',
     f'{RS}zamb98.html', 'baixa'),
    # 027
    ('F país novo (bandeira)', '', '',
     'País novo ZAM: não há painel/bandeiras/zm.png (o recado pede "conferir a bandeira"); a zam-1 ainda não está no site '
     '(/dados/zam-1.js devolve a página inicial) nem em painel/dados',
     'painel/bandeiras (74 arquivos, sem zm.png); https://clubeanalitico.pages.dev/dados/zam-1.js (16/12: página inicial) '
     '| SUGESTÃO: pôr a bandeira zm.png antes de liberar; fonte: https://flagcdn.com/w80/zm.png ; mexer em: '
     'painel/bandeiras e a lista COMPS do painel/index.html',
     'https://clubeanalitico.pages.dev/dados/zam-1.js', 'baixa'),
    # 028
    ('A texto (código e conferência)', '2000; 2001; 2019/20', '',
     'Textos copiados de outras ligas: baixar_rsssf.py ("campeonato nacional da Líbia"), baixar_wikipedia.py ("Libyan '
     'Premier League"), outras_fontes.py ("liga egípcia"); a ficha (seção 8) fala da ESPN, que não foi usada. Conferência: '
     '2000 e 2001 como "sem tabela para conferir" (a página tem a "Final Table"; por isso o jogo repetido do ZAM1-011 '
     'passou) e 2019/20 "245 de 263 esperados" (parou na rodada 27: 243 jogos + 2 refeitos)',
     'coleta/zam-1/baixar_rsssf.py, baixar_wikipedia.py, outras_fontes.py (docstrings); docs/coleta/zam-1.md; RSSSF '
     'zamb2020 "the last seven rounds were cancelled" | SUGESTÃO: corrigir as docstrings; conferir 2000 e 2001 com a '
     f'tabela; esperados de 2019/20 = 27 rodadas; fonte: {RS}zamb2020.html ; mexer em: coleta/zam-1/*.py (docstrings), '
     f'coleta/zam-1/conferir.py e {IMP} (esperados())',
     f'{RS}zamb2020.html', 'baixa'),
    # 029
    ('A escopo (registro)', '1962 a 2025/26', '',
     'O escopo "aprovado pelo Guilherme em 16/12" não está em docs/revisao/decisoes-guilherme.md nem em '
     'docs/coleta/pedidos-africa.md (só no COMECE-AQUI e na ficha da coleta). Concordo com o escopo: os 65 campeões são os '
     'da lista da RSSSF, da Wikipédia en e do zedsoccer (65/65) e do zambianfootball.co.zm (61/61, 1962 a 2021/22); a liga '
     'de 1961 (Rodésia e Niassalândia) fora, como a fonte',
     f'{RS}zambchamp.html ; {ZS} ; {ZF} | SUGESTÃO: só registrar a aprovação do escopo em decisoes-guilherme.md; fonte: '
     f'{ZS} ; mexer em: docs/revisao/decisoes-guilherme.md (agente principal)',
     ZS, 'baixa', 'nao-e-erro'),
    # 030
    ('E identidades pedidas pela coleta', '1962 a 2025/26',
     'Nkana; Green Buffaloes; Power Dynamos; City of Lusaka; Lusaka City Council; Green Eagles; Choma Eagles',
     'Conferidas as identidades que o recado pediu: Nkana = Rhokana United = Nkana Red Devils; Green Buffaloes = Zambia '
     'Army; o "Dynamos" de 1993 = Power Dynamos; City of Lusaka e Lusaka City Council separados; e Choma Eagles '
     '(2009-2010) separado do Green Eagles. Todos certos',
     'zambianfootball.co.zm: "Nkana Red Devils (formerly known as Rhokana United and later simply as Nkana FC)"; Wikipédia en '
     'Green_Buffaloes_F.C.: "Founded in 1965 as the Zambian Army Football Club"; zedsoccer "Zambia Army (Green Buffaloes)"; '
     'RSSSF zamb93 "Promoted: ... Lusaka Dynamos" (para 1994); zamb97 (City of Lusaka 11º e Lusaka City Council 13º na '
     'mesma tabela); zamb08 "[*] Builders Brigade (Kasupe) were renamed Choma Eagles and relocated to Choma following the '
     'promotion of sister club Green Eagles" | SUGESTÃO: nada (a en diz "Green Eagles ... founded in 1997 as Choma Eagles", '
     f'contra a RSSSF; fica a RSSSF); fonte: {RS}zamb08.html ; mexer em: nada',
     f'{RS}zamb08.html', 'baixa', 'nao-e-erro'),
]

os.makedirs(os.path.join(SCRATCH, 'RC6'), exist_ok=True)
arq = os.path.join(SCRATCH, 'RC6', 'achados_ZAM1.csv')
with open(arq, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte',
                'gravidade', 'quem_corrige', 'situacao'])
    for i, a in enumerate(A, 1):
        item, ed, cl, painel, fonte_diz, fonte, grav = a[:7]
        sit = a[7] if len(a) > 7 else 'aberto'
        q = 'banco-painel' if item.startswith('F ') else Q
        w.writerow([f'ZAM1-{i:03d}', C, item, ed, cl, painel, fonte_diz, fonte, grav, q, sit])
print(arq, len(A))
