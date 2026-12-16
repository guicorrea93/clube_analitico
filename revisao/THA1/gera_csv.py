"""Revisão THA1 (16/12/2026): grava os achados da primeira revisão da tha-1 em <SCRATCH>/RC6/achados_THA1.csv.
Uso (raiz): python -I revisao/THA1/gera_csv.py <SCRATCH>"""
import csv, os, sys

SCRATCH = sys.argv[1]
C = 'tha-1'
Q = 'coleta-asia'
SW = 'https://int.soccerway.com/thailand/thai-league-1-'
TM = 'https://www.transfermarkt.com/thai-league/gesamtspielplan/wettbewerb/THA1/saison_id/'
THW = 'https://th.wikipedia.org/wiki/'
ENW = 'https://en.wikipedia.org/wiki/'
CL = 'coleta/tha-1/clubes_tha.py'
EX = 'coleta/tha-1/explicacoes.py (JOGO_CORRIGE)'
P = 'pacote (a tha-1 está no banco local, igual ao pacote, e não está no site): '

A = [
    # ---------------- E: identidade
    ('E clube (identidade) / A títulos', '1996/97 a 2018; 2023/24 a 2025/26', 'Uthai Thani (Royal Thai Air Force)',
     P + 'um clube só "Uthai Thani" com os títulos de 1997 e 1999, os vices de 1998 e 2000 e as temporadas do Royal Thai Air '
     'Force / Air Force Central (1996/97-2003/04, 2014, 2018); o painel daria 2 títulos ao Uthai Thani',
     'Wikipédia th do Air Force United (25/12/2019): "ขายสิทธิ์การทำทีมให้กับนายชาดา ไทยเศรษฐ์" (vendeu o direito de fazer o '
     'time ao deputado de Uthai Thani), "ปิดฉาก 73 ปี" (fim dos 73 anos); a en cita a Thai PBS "แอร์ฟอร์ซ ขายสิทธิ์ทำทีม '
     'เปลี่ยนชื่อเป็น อุทัยธานี เอฟซี" (https://news.thaipbs.or.th/content/287402); a th do Uthai Thani dá fundação 2010 '
     '(Uthai Thani Forest) e 2019 e só títulos da T2/T3; transfermarkt "Air Force United FC (1937-2019)" x "Uthai Thani FC"; '
     'Soccerway "Air Force Central" x "Uthai Thani"; a lista de campeões th liga 1997 e 1999 ao Air Force United | SUGESTÃO '
     '(decisão THA1-D1, rec. B): clube "Royal Thai Air Force" (nome atual: Air Force United; Bangkok/Pathum Thani) de '
     '1996/97 a 2018, com os títulos de 1997 e 1999; "Uthai Thani" só de 2023/24 em diante (venda da vaga, D-29 a 2, como o '
     f'Krung Thai Bank x BG Pathum United); fonte: {THW}สโมสรฟุตบอลแอร์ฟอร์ซ_ยูไนเต็ด e {THW}สโมสรฟุตบอลอุทัยธานี ; '
     f'mexer em: {CL} (REGRAS linha 114: "air force..." para um clube novo; CLUBES; CIDADE_POR_ANO linha 104; docstring linhas 11-12)',
     f'{THW}สโมสรฟุตบอลแอร์ฟอร์ซ_ยูไนเต็ด', 'alta'),
    ('E clube (identidade)', '1996/97 a 2003/04; 2008 a 2016', 'Sinthana; BBCU',
     P + 'Sinthana (1996/97-2003/04, campeão de 1998, vice de 1997) e BBCU (2008-2016) em cadastros separados; motivo da '
     'coleta: "na fusão de 2004 o Chula-Sinthana ficou com a história do Chula, fundado em 1976 como Bangtoey"',
     'o Bangtoey de 1976 é a origem do Sinthana, não do Chula: Wikipédia th do BBCU "ก่อตั้ง พ.ศ. 2519 ในชื่อ ทีมฟุตบอลบางเตย / '
     'พ.ศ. 2533 ในชื่อ สโมสรสินธนา", dono a "สมาคมสโมสรสินธนา", 1 título da liga como Sinthana, e "outro clube que o '
     'Chamchuri United (ex-Chulalongkorn University FC)"; en do BBCU (arquivo da própria coleta): "BBCU\'s predecessor, '
     'Sinthana FC... won one Thai League 1 title"; Soccerway chama o Sinthana de "BBCU" (2000 a 2003/04); transfermarkt '
     '"Big Bang Chula United (1976-2017)" | SUGESTÃO (decisão THA1-D2, rec. A): juntar Sinthana ao BBCU (D-29 a 4), com '
     f'"Sinthana" como nome da época; fonte: {THW}สโมสรฟุตบอลบีบีซียู ; mexer em: {CL} (REGRAS linha 158 "sinthana" -> '
     '"BBCU"; tirar "Sinthana" de CLUBES; docstring linhas 31-32)', f'{THW}สโมสรฟุตบอลบีบีซียู', 'media'),
    ('E clube (identidade)', '1996/97 a 2001/02', 'Bangkok Metropolitan Administration; Rattana Bundit',
     P + 'SET = BMA num cadastro (1996/97-2000, vice de 1996/97) e Rattana Bundit (2001/02, 12º) noutro ("a confirmar" na '
     'ficha)',
     'Wikipédia th do RBAC: a BMA "เทคโอเวอร์ทีม ในปี 2540" e o time "ตกชั้นใน ฤดูกาล 2544/45 ซึ่งเป็นปีแรกที่รวมทีมเข้ากับทาง '
     'มหาวิทยาลัยรัตนบัณฑิต" (caiu em 2001/02, primeiro ano junto com a universidade); a lista de resultados do artigo vai de '
     '1996/97 (4º, vice da fase final) a 2001/02 (12º); Soccerway "RBAC FC" em 2000 e 2001/02; a lista de campeões th liga o '
     'vice de 1996/97 ao RBAC | SUGESTÃO (decisão THA1-D3, rec. A): um clube só, nome de exibição "RBAC" (o último), com SET, '
     f'BMA e Rattana Bundit como nomes da época; fonte: {THW}สโมสรฟุตบอลอาร์แบค ; mexer em: {CL} (REGRAS linhas 120 e 152 '
     'para o mesmo clube; CLUBES; docstring linhas 29-31)', f'{THW}สโมสรฟุตบอลอาร์แบค', 'media'),
    ('E clube (identidade)', '2014 a 2017', 'Sisaket United (= Sisaket FC / Esan United)',
     P + '"Sisaket United" (2014-2017, rebaixado em 2017) separado do "Esan United" (Sisaket FC 2010-2011, Esan United '
     '2012-2013); a coleta diz que o de 2014 é "o clube novo de Sisaket" (POR_ANO)',
     'o Sisaket United (2012) nunca jogou a 1ª divisão (Regional League Division 2 / T3: '
     f'{ENW}Sisaket_United_F.C.); en do Sisaket F.C. (arquivo da coleta): "The club returned to the Thai Premier League in '
     '2014, returning to their old name of Sisaket"; th "สโมสรฟุตบอลศรีสะเกษ" igual; os artigos en de 2014-2017 ligam ao '
     'Sisaket F.C.; transfermarkt "Sisaket FC (1999-2022)"; Soccerway "Sisaket" de 2010 a 2017 | SUGESTÃO (THA1-D4, rec. A): '
     'um clube só (nome de exibição "Sisaket"; "Esan United" como nome de 2012-2013; cidade Ubon Ratchathani em 2012), sem o '
     f'cadastro "Sisaket United"; fonte: {ENW}Sisaket_F.C. ; mexer em: {CL} (POR_ANO linhas 175-176: o mesmo clube nos dois '
     'períodos; REGRAS linha 132; CLUBES linha 86; CIDADE_POR_ANO linha 109)', f'{ENW}Sisaket_F.C.', 'media'),
    ('E clubes (identidade)', 'todas', 'Buriram United; Samut Prakan City; Super Power Samut Prakan; Police Tero; Police '
     'United; BG Pathum United; Krung Thai Bank; Sriracha; Songkhla United; Port; Navy; TOT; Thailand Tobacco Monopoly',
     P + 'Buriram United = PEA; Samut Prakan City = Pattaya United = Coke-Bangpra; Super Power = Osotspa; Police Tero = BEC '
     'Tero; separados Police United x Police Tero e Krung Thai Bank x BG Pathum United; Sriracha só 2009-2011',
     'Wikipédia th: a lista de campeões liga o título de 2008 (PEA) ao Buriram United; Samut Prakan City "เปลี่ยนชื่อ... '
     'และย้าย" pelo mesmo dono do Pattaya United; Super Power: artigo único desde o Osotspa de 1971; KTB: a BGFC Sport '
     '"เทคโอเวอร์" e jogou "แทนที่" (no lugar) do KTB em 2009 (compra da vaga, separado está certo); Sriracha: o artigo th '
     'segue até hoje e nenhum outro clube da tha-1 é a mesma linhagem; Songkhla United = Wuachon United (th: Buriram FC 2009 > '
     'Wuachon 2012 > Songkhla 2013; o Buriram FC não está na tha-1). Nenhum dos 56 nomes colide com clube de outra '
     'competição do banco | certo', f'{THW}ไทยลีก', 'baixa', 'nao-e-erro'),
    # ---------------- C: jogos (mando, placar, datas)
    ('C jogos (mando invertido, RSSSF)', '2002/03; 2003/04; 2004/05; 2006', '11 jogos (lista em revisao/THA1/mando.txt)',
     P + '11 jogos com o mandante trocado, todos de pares com o mesmo mandante nos dois jogos ("mesmo mando repetido" na '
     'varredura): 2002/03 Port x KTB (12/11), SPSP x BCC (29/11), KTB x BCC (19/01), Bangkok Bank x BCC (16/03), Uthai Thani '
     'x Port (22/03), Sinthana x TOT (23/03), BCC x TTM (17/05); 2003/04 Uthai Thani x Bangkok United (27/02); 2004/05 '
     'Buriram United x Port (03/12); 2006 SPSP x TTM (03/06), TTM x KTB (17/06)',
     'Soccerway dá o mando trocado na MESMA data e com o mesmo placar nos 11 (e o par fica com um jogo em cada casa); a RSSSF '
     'escreveu os dois jogos do par com o mesmo mandante | SUGESTÃO: inverter mandante e visitante (e o placar) nos 11, com '
     f'a nota "mando pelo Soccerway; a RSSSF repete o mandante"; fonte: {SW}2002-2003/results/ (e 2003-2004, 2004-2005, '
     f'2006) ; mexer em: {EX} (uma entrada por jogo)', f'{SW}2002-2003/results/', 'media'),
    ('C jogos (mando invertido, ogol)', '2011; 2012; 2014; 2018; 2019', '13 jogos (lista em revisao/THA1/mando.txt)',
     P + '13 jogos do ogol com o mandante trocado: 2011 MTU x Police United (03/12), Esan x TOT (10/12), TTM x TOT (17/12), '
     'Army x Samut Prakan City (24/12), MTU x Buriram (31/12); 2012 Police United x BG (10/10); 2014 Buriram x Police Tero e '
     'Sisaket x Chainat (15/03), Samut Songkhram x TOT (31/05), SPSP x Uthai Thani (08/06); 2018 Navy x MTU (08/04); 2019 '
     'Chiangrai x Buriram e MTU x Chainat (03/04). Os de 2011 e 2014 são as "diferenças com a matriz da Wikipédia" do '
     'relatório da coleta',
     'transfermarkt (2014, 2018, 2019) e Soccerway (2011, 2012) dão o mando trocado na mesma data e com o mesmo placar; a RSSSF '
     'e a matriz da Wikipédia en dão o mesmo mando que eles em 2014; 10 dos 13 são pares com o mesmo mandante duas vezes no '
     'pacote | SUGESTÃO: inverter mandante e visitante (e o placar); regra no importar.py: quando o ogol põe o mesmo mandante '
     'nos dois jogos do par e a RSSSF (ou a matriz) dá o outro mando naquela data, fica o mando da RSSSF; 2012 Police x BG só '
     f'com o Soccerway (a matriz en dá Police mandante): conferir antes; fonte: {TM}2013 , {SW}2011/results/ ; mexer em: '
     'coleta/tha-1/importar.py (depois do casamento ogol x RSSSF) ou ' + EX, f'{TM}2013', 'media'),
    ('C jogos (placar da Wikipédia, 2011)', '2011', 'TOT; Esan United',
     P + 'TOT 0-0 Esan United (28/05) e Esan United 2-0 TOT (10/12), os dois com "placar da Wikipédia" (o ogol dava 2-0 e '
     '0-0): a troca pôs cada placar no jogo errado. Os outros 5 placares trocados em 2011 conferem com o Soccerway (Chiangrai '
     'x Police Tero, TTM x Port, Police United x BG, Army x Buriram) ou não têm 3ª fonte (Esan x Navy, 19/02)',
     'Soccerway 10/12/2011: TOT 0-0 Esan United (TOT mandante); matriz en: Esan-TOT 2-0, TOT-Esan 0-0; o ogol tinha o mando '
     'trocado nos dois jogos, não o placar | SUGESTÃO: 28/05 Esan United 2-0 TOT e 10/12 TOT 0-0 Esan United; e, no mesmo '
     'caso, 2011 Samut Prakan City 3-3 Army United (04/06) -> Army 3-3 Samut Prakan City (matriz en Army-SPC 3-3, Soccerway '
     '24/12 SPC 1-0 Army) e Samut Songkhram 0-1 TOT (22/01/2012) -> TOT 1-0 Samut Songkhram em 04/01/2012 (Soccerway; matriz '
     'SS-TOT 3-1 é o outro jogo); regra: na troca pela Wikipédia, tentar antes inverter o mando do ogol; fonte: '
     f'{SW}2011/results/ ; mexer em: coleta/tha-1/importar.py (troca de placar pela matriz, ~linha 195) e {EX}',
     f'{SW}2011/results/', 'media'),
    ('C datas (ogol x RSSSF + 2 fontes)', '2014; 2018; 2020/21', 'PTT Rayong x Chainat Hornbill; Samut Songkhram x Super Power '
     'Samut Prakan; Suphanburi x Sisaket United; Chiangrai United x Uthai Thani; Nakhon Ratchasima x Ratchaburi Mitr Phol',
     P + '2014: PTT Rayong 2-0 Chainat em 30/08, Samut Songkhram 0-2 SPSP e Suphanburi 2-0 Sisaket em 31/08; 2018: Chiangrai '
     '1-1 Uthai Thani em 08/08 (dia das quartas da FA Cup entre os dois); 2020/21: Nakhon Ratchasima 1-0 Ratchaburi em '
     '05/07/2020, no meio da parada da covid (rodada 18, mediana 10/02/2021) — datas do ogol',
     'RSSSF, transfermarkt e Soccerway: 23/08/2014, 24/08/2014, 24/08/2014, 04/08/2018 e 10/02/2021; o importar.py só troca a '
     'data do ogol pela da RSSSF quando a diferença é de 1 dia ou a do ogol cai fora da janela | SUGESTÃO: as 5 datas da '
     'RSSSF; regra: data do ogol a mais de 1 dia da RSSSF e a mais de 60 dias da mediana da rodada (ou em dia de outro jogo '
     f'do clube noutra competição) fica a da RSSSF; fonte: {TM}2013 , {TM}2017 , {TM}2020 ; mexer em: coleta/tha-1/importar.py '
     '(bloco "data da RSSSF nos jogos do ogol", ~linha 212)', f'{TM}2020', 'media'),
    ('C datas (temporadas de dois anos, JANELA, 2020/21, 2014)', '1996/97; 2001/02 a 2004/05; 2020/21 a 2025/26; 2014',
     '', P + 'datas das temporadas que atravessam o ano pela JANELA do ler_rsssf.py; 2020/21 com a regra própria; 2014 com 7 '
     'datas da RSSSF (jogos adiados) no lugar das do ogol',
     'nenhuma data com ano trocado: transfermarkt 2020/21 a 2025/26 dá as mesmas datas em 1.438 de 1.440 jogos (os 2 são o '
     'Nakhon Ratchasima x Ratchaburi acima e Buriram x Rayong 2020/21, 11/11 no pacote e na RSSSF, 19/09 no transfermarkt: '
     'manter); Soccerway 2001/02 a 2004/05 com as mesmas datas em 352 de 354; nenhum jogo a mais de 120 dias da mediana da '
     'rodada fora dos adiados conhecidos; os 7 adiados de 2014 batem 7/7 com o transfermarkt; das 24 datas trocadas pela '
     'RSSSF, 23 batem com o transfermarkt/Soccerway (a outra, 2014 Ratchaburi x Uthai Thani, ogol e transfermarkt 22/03, '
     'RSSSF 23/03) | certo', f'{TM}2020', 'baixa', 'nao-e-erro'),
    ('C rodadas', '2016; 2019; 2020/21; 2021/22; 2023/24; 2024/25', '58 jogos (lista em revisao/THA1/rodadas_tm.txt)',
     P + '2016 (RSSSF): rodadas 2, 3 e 4 nos jogos das rodadas 1, 2 e 3 (27 jogos; não há rodada 1); ogol: jogos de ida e de '
     'volta com as rodadas trocadas (2021/22: 16, ex.: Nongbua x Nakhon Ratchasima 03/09/2021 na rodada 30 e o returno '
     '04/05/2022 na rodada 1; 2023/24: 6; 2019: 3; 2020/21 e 2024/25: 2)',
     'transfermarkt (mesma data e mando) dá a rodada pela ordem do calendário | SUGESTÃO: rodada do transfermarkt nesses 58 '
     f'jogos (2016: rodada - 1 nas rodadas 2 a 4); fonte: {TM}2021 ; mexer em: coleta/tha-1/fontes.py (rodada do ogol) e '
     'ler_rsssf.py (rodadas de 2016)', f'{TM}2021', 'baixa'),
    ('C hora', '2009 a 2025/26 (jogos do ogol)', '', P + 'hora no horário de Brasília, não no local: 2023/24 Nakhon Pathom x '
     'Port "09:00" (19:00 na Tailândia); o mesmo no qat-1 ("13:30" = 19:30 em Doha); a jpn-1 e a kor-1 estão na hora local',
     'transfermarkt 11/08/2023 "2:00 PM" (hora da Europa Central, 19:00 em Bangkok); o ogol.com.br mostra a hora de Brasília | '
     'SUGESTÃO: somar 10 h (Tailândia, UTC+7) às horas do ogol, ou guardar sem hora; vale para o qat-1 (+6 h); fonte: '
     f'{TM}2023 ; mexer em: coleta/tha-1/fontes.py (ogol(), campo hora) e coleta/qat-1', f'{TM}2023', 'baixa'),
    ('C 1996/97 jogos repetidos', '1996/97', 'Bangkok Bank; TOT; Port; Navy',
     P + 'TOT 1-1 Bangkok Bank (08/01/1997) e Bangkok Bank 0-0 TOT (09/01/1997): o par joga em dias seguidos (e de novo na '
     'semifinal); Port e Navy com 2 jogos em 23/01 (bloco "23/25- 1-97")',
     'é como a RSSSF escreve ("known results"); nenhuma outra fonte tem os jogos de 1996/97 (Soccerway começa em 2000; a th '
     'só tem a fase final) | SUGESTÃO: nota nos dois jogos de janeiro ("a RSSSF dá os dois; um pode ser de outra '
     f'competição"); fonte: https://www.rsssf.org/tablest/thai97.html ; mexer em: {EX}', 'https://www.rsssf.org/tablest/thai97.html',
     'baixa'),
    ('C fase final 1996/97', '1996/97', 'Bangkok Bank; Bangkok Metropolitan Administration; Thai Farmers Bank; TOT',
     P + 'semifinais 23/02/1997 SET 2-0 Thai Farmers Bank e Bangkok Bank 3-2 TOT; final 16/03/1997 Bangkok Bank 2-0 SET; 3º e 4º '
     'pelos semifinalistas', 'Wikipédia th 1996/97 (fonte que a coleta não usou): mesmas datas e placares, autores (Aung Kyaw '
     'Moe 68\' e 74\'; Khrongphon 36\', Apirak 45\' e 47\'; final 18\' e 68\'); sem disputa de 3º lugar | certo; os autores da '
     f'fase final podem entrar (só a th os dá); fonte: {THW}ไทยแลนด์ซอกเกอร์ลีก_ฤดูกาล_2539/40',
     f'{THW}ไทยแลนด์ซอกเกอร์ลีก_ฤดูกาล_2539/40', 'baixa', 'nao-e-erro'),
    # ---------------- B: rebaixados, punições, saídas
    ('B rebaixados (sem marca)', '1996/97; 1997; 1999; 2001/02; 2010', 'TTM, Super Power Samut Prakan, Bangkok Bank of '
     'Commerce, Rajvithi, Krung Thai Bank, Singha-Thamrongthai (1996/97); Police United, Navy (1997); Army United (1999); Navy, '
     'Police United, Rattana Bundit (2001/02); Bangkok United (2010)',
     P + '13 rebaixados sem a marca "rebaixado" (só o marcado na tabela da RSSSF entra); no banco, não na tela',
     'RSSSF thai97 NB: "Another six teams, who failed to make it into the top 12 elite... will join... a new second tier"; '
     'tabelas da Wikipédia th (revisao/THA1/th_tabelas.txt): 1996/97 status R nos 13º-18º, 1997 R no 11º e 12º, 1999 no 11º, 2001/02 no 10º-12º; th 1997: Police perdeu a repescagem com o Osotspa (0-0 e 0-1), Navy último; en 1997 '
     '"relegated = Royal Thai Police, Royal Thai Navy"; en 1999 "relegated = Royal Thai Army, Bangkok Bank of Commerce"; en '
     '2001-02 "relegated = Navy, Police, Rattana Bundit" (redução para 10); en 2010 "relegated = Bangkok United" (repescagem) '
     '| SUGESTÃO: situacao "rebaixado" nos 13, com o motivo na observação (redução da liga, repescagem); fonte: '
     f'https://www.rsssf.org/tablest/thai97.html e {THW}ไทยแลนด์ซอกเกอร์ลีก_ฤดูกาล_2540 ; mexer em: coleta/tha-1/importar.py '
     '(rebaixado só pela marca da RSSSF: acrescentar REBAIXADOS por temporada em explicacoes.py)',
     'https://www.rsssf.org/tablest/thai97.html', 'media'),
    ('B saídas sem explicação', '2000; 2008; 2015; 2019', 'Thai Farmers Bank; Krung Thai Bank; Saraburi; PTT Rayong',
     P + 'clubes que saem da liga sem rebaixamento e sem nota: Thai Farmers Bank (3º em 2000), Krung Thai Bank (6º em 2008), '
     'Saraburi (14º em 2015), PTT Rayong (11º em 2019)',
     'Wikipédia th do KTB: em 2009 a BGFC Sport "เทคโอเวอร์" o clube e jogou no lugar dele (a ficha já diz); en/th: Thai Farmers '
     'Bank desfeito depois de 2000, Saraburi saiu depois de 2015, PTT Rayong desfeito no fim de 2019 | SUGESTÃO: observação '
     'na classificação de cada um ("vaga vendida ao Bangkok Glass", "clube desfeito"); fonte: '
     f'{THW}สโมสรฟุตบอลธนาคารกรุงไทย ; mexer em: coleta/tha-1/explicacoes.py (observações por clube e temporada)',
     f'{THW}สโมสรฟุตบอลธนาคารกรุงไทย', 'baixa'),
    ('B punições sem motivo', '2008; 2014', 'Customs United; Muangthong United; Port',
     P + 'ajustes -3 (Customs United 2008), -9 (Muangthong United 2014) e -9 (Port 2014) com a observação "punição ou bônus"',
     'a tabela da RSSSF dá os pontos, não o motivo | SUGESTÃO: escrever o motivo quando a fonte der (2014: Muangthong e Port '
     'punidos depois do jogo de 2014 entre os dois; conferir no artigo en/th de 2014); fonte: '
     f'{ENW}2014_Thai_Premier_League ; mexer em: coleta/tha-1/explicacoes.py', f'{ENW}2014_Thai_Premier_League', 'baixa'),
    ('B classificação (números)', '1996/97', 'Uthai Thani (Royal Thai Air Force); Singha-Thamrongthai; Sinthana; Police United',
     P + 'Royal Thai Air Force 14-12-8 60-50 (a mesma linha do Royal Thai Army, que a RSSSF avisa: "mistake with RTAF?"), '
     'Singha-Thamrongthai 1-6-27 26-111, Sinthana 45-45, Police 53-39 (tabela da RSSSF)',
     'Wikipédia th 1996/97 (módulo da tabela, fonte: fat.or.th/web/tpl1996.php pelo archive.org): Air Force 48-35, '
     'Singha-Thamrongthai 26-101, Sinthana 45-53, Police 51-39; a en dá os dois primeiros iguais à th | SUGESTÃO: Air Force '
     '48-35 e Singha-Thamrongthai 26-101 (en + th, e a RSSSF admite o erro), com a nota "números da Wikipédia; a tabela não '
     'fecha em nenhuma fonte"; Sinthana e Police ficam (só a th); fonte: '
     f'{THW}ไทยแลนด์ซอกเกอร์ลีก_ฤดูกาล_2539/40 ; mexer em: coleta/tha-1/explicacoes.py (TABELA_RSSSF["1996/97"])',
     f'{THW}ไทยแลนด์ซอกเกอร์ลีก_ฤดูกาล_2539/40', 'media'),
    ('B classificação (tabelas x Wikipédia th)', '1997 a 2023/24', '',
     P + 'classificação final (tabela da RSSSF; 1997 da Wikipédia en)',
     'Wikipédia th, 26 temporadas com tabela (2020/21 está parada no meio; 2024/25 e 2025/26 sem tabela): 381 linhas casadas '
     'pelos números, iguais em ordem e pontos menos 1996/97 (fase final e o THA1 acima) e os casos abaixo; diferenças de 1-2 '
     'gols: 2010 Chonburi (th 56-27, pacote 57-28), 2011 Chonburi, Port, Navy e Sriracha (th = en), 2016 Navy (th = en), 2017 '
     'Sukhothai (th 52-66, pacote 54-66: os jogos do pacote batem 306/306 com o transfermarkt, erro da th), 2008 Army (th '
     '5-7-18 21-54, não fecha os 25 pontos); 2008 Customs 20 pontos na th (sem o -3 da RSSSF); 2013 Police United x Chainat '
     '(38 pontos): th e en põem o Police em 9º pelo saldo, o pacote põe o Chainat pelo confronto direto (1-0 e 0-0), o '
     'critério da época | certo (manter a RSSSF; 2010, 2011 e 2016 sem 3ª fonte independente: a th copia a en)',
     f'{THW}ไทยพรีเมียร์ลีก_ฤดูกาล_2554', 'baixa', 'nao-e-erro'),
    # ---------------- A: títulos
    ('A campeões e vices', 'todas (29)', '', P + 'campeão e vice das 29 edições',
     'lista de campeões da Wikipédia th ("ทำเนียบสโมสรชนะเลิศ" do artigo ไทยลีก): 29/29 campeões e 29/29 vices iguais (com a '
     'identidade de cada um à parte: THA1-001 a 004); 2016 Muangthong campeão pela tabela de 13/10 (th igual) | certo',
     f'{THW}ไทยลีก', 'baixa', 'nao-e-erro'),
    # ---------------- D: artilheiros
    ('D artilheiros', 'todas', '', P + 'nenhum artilheiro (0 de 29 edições; 167 gols com autor)',
     'a Wikipédia en dá o artilheiro das 29 temporadas (infobox) e a th dá a lista de cada temporada (seção "ผู้ทำประตูสูงสุด"); '
     'transfermarkt tem a lista de 2013 em diante | SUGESTÃO (D-75): importar o artilheiro onde duas fontes conferem (en + '
     'transfermarkt de 2013 em diante; en + th antes, comparando nome e gols), ex.: 1996/97 Ampon Ampansuwan (TOT) 21 nas '
     f'duas; fonte: {ENW}1996–97_Thai_League e {THW}ไทยแลนด์ซอกเกอร์ลีก_ฤดูกาล_2539/40 ; mexer em: coleta/tha-1/importar.py '
     '(artilheiros)', f'{THW}ไทยแลนด์ซอกเกอร์ลีก_ฤดูกาล_2539/40', 'baixa'),
    # ---------------- E: país
    ('E país (bandeira)', 'todas', '', P + 'país novo THA (Tailândia, AFC) no banco; painel/bandeiras/th.png não existe',
     'as outras ligas têm bandeira (qa.png, jp.png...) | SUGESTÃO: acrescentar painel/bandeiras/th.png na carga; mexer em: '
     'painel (agente 1)', 'painel/bandeiras/', 'baixa'),
]


def main():
    os.makedirs(os.path.join(SCRATCH, 'RC6'), exist_ok=True)
    extra = []
    try:
        from extra_tabelas import EXTRA  # achados do confronto com as tabelas da th (gerados à mão depois)
        extra = EXTRA
    except ImportError:
        pass
    linhas = A + extra
    with open(os.path.join(SCRATCH, 'RC6', 'achados_THA1.csv'), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte',
                    'gravidade', 'quem_corrige', 'situacao'])
        for i, a in enumerate(linhas, 1):
            item, ed, clube, pacote, fonte_diz, fonte, grav = a[:7]
            sit = a[7] if len(a) > 7 else 'aberto'
            qc = 'banco-painel' if item.startswith('E país') else Q
            w.writerow([f'THA1-{i:03d}', C, item, ed, clube, pacote, fonte_diz, fonte, grav, qc, sit])
    print(len(linhas), 'achados')


if __name__ == '__main__':
    sys.path.insert(0, 'revisao/THA1')
    main()
