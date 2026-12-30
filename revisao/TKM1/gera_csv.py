"""Revisão TKM1 e BHR1 (30/12/2026): grava SCRATCH/RC6/achados_TKM1.csv e achados_BHR1.csv. Uso: python -I revisao/TKM1/gera_csv.py"""
import csv, sys
sys.stdout.reconfigure(encoding='utf-8')
CAB = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
S = r'C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6'

tkm = [
 ['TKM1-001', 'tkm-1', 'B rebaixados', '2002', 'Ahal',
  'Pacote 330f3215b: Ahal 9º marcado "rebaixado" em 2002',
  'A RSSSF dá "9.Akhal Ak-Dashayak ... Relegation play-off" ("no direct relegation, the bottom team to play promotion/relegation games with the first (very amateur) league winners") e o Ahal Ak-Dashayak joga 2003 (turkm03, 9º). O leitor tira a marca só com "playoff" sem hífen: "play-off" escapa (o mesmo defeito do UZB1-001). | SUGESTÃO: sem marca, com a nota "jogou a repescagem e ficou na 1ª divisão"; fonte: https://www.rsssf.org/tablest/turkm02.html e turkm03.html; mexer em: coleta/tkm-1/importar.py (caiu = ... not re.search("playoff") por volta da linha 567: aceitar "play-?off") e o mesmo nas ligas que copiaram o modelo (código comum)',
  'https://www.rsssf.org/tablest/turkm02.html (Final Table, 9º)', 'alta', 'coleta-asia', 'aberto'],
 ['TKM1-002', 'tkm-1', 'B rebaixados', '1997/98; 2006; 2010; 2014; 2015', 'Büzmeýin; Nisa; Talyp Sporty; Lebap; Hazyna',
  'Sem marca de rebaixado: 1997/98 Büzmeýin (6º); 2006 Nisa (8º); 2010 Talyp Sporty (10º); 2014 Talyp Sporty (8º) e Lebap (10º); 2015 Hazyna (7º). Todos fora da 1ª divisão no ano seguinte.',
  '1997/98: a própria RSSSF, depois da tabela, "Relegated: Bezmeyin / Promoted: Akhal Ak-Dashayak and Turan Tashauz" (a Wikipédia ru pinta o Büzmeýin de vermelho). 2006, 2010, 2014, 2015: a Wikipédia en marca "R"/"relegated" (2006 status_NIS=R; artigo de 2011: "Talyp Sporty Aşgabat were relegated"; 2014 "relegated = Talyp Sporty, Lebap"; 2015 "relegated = Hazyna"). O leitor só lê a marca da linha da tabela (herdado de UZB1-012). | SUGESTÃO: marcar rebaixado nos 6 (1997/98 pela linha "Relegated:" da página; os outros pela Wikipédia en + ausência em seguida), ou, se faltar 2ª fonte, nota "fora no ano seguinte"; fonte: https://www.rsssf.org/tablest/turkm98.html ; https://en.wikipedia.org/wiki/2014_%C3%9Dokary_Liga ; mexer em: coleta/tkm-1/importar.py (situação; ler a linha "Relegated:" de depois da tabela) e explicacoes.py',
  'https://www.rsssf.org/tablest/turkm98.html (fim da página); Wikipédia en, artigos das temporadas 2006, 2011, 2014, 2015', 'media', 'coleta-asia', 'aberto'],
 ['TKM1-003', 'tkm-1', 'B saídas sem nota', '1992; 1993; 1994; 1996; 2000; 2003; 2005; 2008; 2011; 2016; 2017', 'vários',
  'Clubes que saem da liga sem marca nem nota: 1992 Ahal (3º); 1993 Balkan Nebit-Dag, Khazar, Kolhozçy, TSHT; 1994 Babadaýhan, Pagtaçy Çärjew, Şagadam, Lebap (1995 só com 6); 1996 Turan Daşoguz, Pagtaçy Çärjew; 2000 SMM+ Garatamak, Dagdan; 2003 Lebap; 2005 Gazçy Gazojak (vice), Ahal; 2008 Gara Altyn, Ahal; 2011 Gara Altyn, Turan Daşoguz; 2016 HTTU (desistiu: a nota está só na edição); 2017 Turan Daşoguz',
  'RSSSF: 1992 Akhal "withdrew from the 1993 championship"; 1993 "Balkan, Khazar, Kolkozchi, and TSHT disappeared" (a Wikipédia en marca os 4 como "R"); 2017 Wikipédia en "Exceptionally there will be no relegation". Herdado de UZB1-018. | SUGESTÃO: nota na linha de cada um ("desistiu", "sumiu da liga (RSSSF)", "fora no ano seguinte, sem fonte para o motivo"); 1993: decidir se os 4 "disappeared" são rebaixados (en) ou só nota (RSSSF) — recomendação: só nota; fonte: https://www.rsssf.org/tablest/turkm92.html , turkm93.html; mexer em: coleta/tkm-1/explicacoes.py (notas de classificação)',
  'https://www.rsssf.org/tablest/turkm93.html (fim); lista em revisao/TKM1 (saída do script de participantes no relatório)', 'baixa', 'coleta-asia', 'aberto'],
 ['TKM1-004', 'tkm-1', 'A vice / B classificação', '1997/98', 'Nisa; Dagdan',
  'Classificação = tabela da RSSSF de 20 das 28 rodadas ("Final table unavailable"): 2º Nisa 43, 3º Dagdan 40',
  'Tabela final de 28 rodadas do Sport-Express de 20/08/1998: Köpetdag 75, Dagdan 64, Nisa 60, Nebitçi 41 (43-48), Lebap 29, Büzmeýin 26, Merw 24, Şagadam 5 (1-2-24: digitação, 1-2-25 fecha). Conferida pela revisão: cada linha é continuação possível da de 20 rodadas (nenhum número desce) e as 8 últimas rodadas fecham (V 29 = D 29, gols 119 = 119). As Wikipédias ru e en copiam o Sport-Express (a en com Nebitçi 43-38, por isso não fecha); a national-football-teams copia a RSSSF (Nisa 2º). Nenhuma 3ª fonte independente achada. Só 2º e 3º trocam; do 4º ao 8º a ordem é a mesma. | SUGESTÃO: decisão TKM1-D1 (recomendação A: a tabela do Sport-Express vira a classificação final, Dagdan vice, com nota de time B); fonte: https://web.archive.org/web/20230317193326/https://www.sport-express.ru/newspaper/1998-08-20/14_1/ ; mexer em: coleta/tkm-1/importar.py / explicacoes.py (tabela final de 1997/98 e o vice)',
  'data/cache/se-tkm-1/1998-08-20_14_1.html (Sport-Express, "ТУРКМЕНИСТАН"); https://www.rsssf.org/tablest/turkm98.html', 'alta', 'coleta-asia', 'aberto'],
 ['TKM1-005', 'tkm-1', 'C placares', '2015', 'Ahal; Altyn Asyr; FK Aşgabat',
  'Os 3 placares trocados pelos da RSSSF (explicacoes._M2015): 2015-06-24 Ahal 0-2 Altyn Asyr; 2015-09-26 Ahal 3-5 FK Aşgabat; 2015-11-25 Altyn Asyr 2-1 FK Aşgabat',
  'Fonte nova, Soccerway: Ahal 2-5 FK Aşgabat (26/09) e Altyn Asyr 3-1 FK Aşgabat (25/11), como o ogol. A matriz da Wikipédia en (que a coleta tem e não cita nessa correção) dá Ahal 0–1 Altyn Asyr no 1º turno e Ahal 2–5 FK Aşgabat e Altyn Asyr 2–1 FK Aşgabat no 2º. Contagem: 26/09 três fontes (ogol, matriz, Soccerway) contra a RSSSF; 24/06 duas (ogol, matriz) contra uma; 25/11 dois a dois. A tabela da RSSSF fecha com as 3 trocas, mas ela mesma não fecha com a da Wikipédia (Ahal 15-10-11 x 16-10-10). | SUGESTÃO: 2015-0123 Ahal 2-5 FK Aşgabat e 2015-0070 Ahal 0-1 Altyn Asyr (maioria das fontes), 2015-0151 fica 2-1; nota de que a tabela da RSSSF dá 1 gol a mais ao Ahal; fonte: https://www.soccerway.com/turkmenistan/yokary-liga-2015/results/ ; data/coleta/tkm-1/wikipedia/temporadas/2015.txt (match_AHA_ALT, match_AHA_ASH); mexer em: coleta/tkm-1/explicacoes.py (_M2015 e o dicionário de placares)',
  'https://www.soccerway.com/turkmenistan/yokary-liga-2015/results/ ; revisao/TKM1/comparar_sw.txt', 'media', 'coleta-asia', 'aberto'],
 ['TKM1-006', 'tkm-1', 'C datas (D-246)', '2007; 2008; 2022', '',
  'Dias com "?" na página sem a nota da D-246: 2022-0100 Ahal 3-0 Altyn Asyr em 09/12/2022 sem nota (RSSSF "[Dec 9?]"; o Soccerway dá 10/12); 2008 "[Sep 2?]", "[Nov 12?]", "[Nov 15?]"; 2007 "[Jun 27 - played later?]". Nenhum jogo do pacote tem "data incerta".',
  'D-246: "data incerta (a página: 09/12?)". A coleta já disse que a D-246 falta nestas ligas (bloco de regras comuns). | SUGESTÃO: nota da D-246 nos jogos desses cabeçalhos; fonte: https://www.rsssf.org/tablest/turkm2022.html (Round 23); mexer em: coleta/tkm-1/ler_rsssf.py (cabeçalho com "?") pelo bloco de regras comuns',
  'https://www.rsssf.org/tablest/turkm2022.html ; turkm07.html ; turkm08.html', 'baixa', 'coleta-asia', 'aberto'],
 ['TKM1-007', 'tkm-1', 'D artilheiros (D-75)', '2005', 'Berdimyrat Samyradow',
  'Artilheiro de 2005: Samyradow (HTTU) 30, só pela lista da RSSSF (a soma dos autores dá 27)',
  'D-75: artilheiro só com duas fontes que se conferem. Wikipédia en e ru de 2005 não têm a lista. | SUGESTÃO: tirar o artilheiro de 2005 (ou deixar com nota "só a RSSSF; a soma dos gols com autor dá 27") até uma 2ª fonte; fonte: https://www.rsssf.org/tablest/turkm05.html ; mexer em: coleta/tkm-1/importar.py (artilheiros pela lista)',
  'https://www.rsssf.org/tablest/turkm05.html (Top scorers)', 'baixa', 'coleta-asia', 'aberto'],
 ['TKM1-008', 'tkm-1', 'C mando', '2012', 'Altyn Asyr; Ahal',
  '2012-0122 (03/10/2012) Ahal 2-2 Altyn Asyr: mando trocado para o da RSSSF pelo equilíbrio do par',
  'Soccerway (fonte nova) dá Altyn Asyr 2-2 Ahal em 03/10/2012, como o ogol: duas fontes contra a lista da RSSSF; o Altyn Asyr fica com 3 dos 4 jogos do par em casa (comum quando os dois jogam em Aşgabat). | SUGESTÃO: voltar ao mando do ogol e do Soccerway, com nota; fonte: https://www.soccerway.com/turkmenistan/yokary-liga-2012/results/ ; mexer em: coleta/tkm-1/explicacoes.py (mando de 2012)',
  'https://www.soccerway.com/turkmenistan/yokary-liga-2012/results/', 'baixa', 'coleta-asia', 'aberto'],
 ['TKM1-009', 'tkm-1', 'C jogos (fonte nova)', '2011-2026', '',
  'Placares e datas de 2011 a 2026',
  'Soccerway, fonte nova (feed da página de resultados, ~105 últimos jogos de cada ano): 2012-2026 1.459 jogos iguais em placar e data; 22 com 1 dia ou mais de diferença (o Soccerway sozinho; ex. 2014-0145, 2023-0088, 2026-0086: a RSSSF e o ogol concordam com o pacote); 45 "placar diferente" que são jogos dados sem gols (o Soccerway põe 0-0) e 4 placares só do Soccerway. 2011 (matriz da Wikipédia, sem data): 108 de 109 placares do Soccerway estão no par certo. 2024: o Soccerway confirma a RSSSF nos 30 jogos em que o ogol diverge (0-0 provisórios). 2026-0088 FK Aşgabat 0-4 Altyn Asyr: ogol e Soccerway dão 2-4, mas os 4 autores da RSSSF são do Altyn Asyr: fica 0-4. | Não é erro.',
  'https://www.soccerway.com/turkmenistan/yokary-liga-<ano>/results/ ; revisao/TKM1/comparar_sw.txt, sw2011.txt', 'baixa', 'coleta-asia', 'nao-e-erro'],
 ['TKM1-010', 'tkm-1', 'A campeões e vices', '1992-2026', '',
  'Campeão, vice e 3º',
  'Wikipédia ru, lista "Все призёры" (32 edições): 28 iguais nos 3. Diferenças: 1997/98 (TKM1-004); 1993 a lista ru dá "Balkan" 2º e Büzmeýin 3º, mas o artigo ru da temporada e a RSSSF dão Büzmeýin 2º e Nebitçi 3º, como o pacote; 2002 "Karakum" e 2005 "Gazchi" são o Lebap e o Gazçy (nomes). Campeões 34/34 com a lista da RSSSF. Tabelas ru de 1992 a 2000 (as de 2001 em diante são cópia da RSSSF): 63 de 72 linhas iguais; as diferenças são 1992 (os 4 clubes da tabela de confrontos, já explicado), 1993 Turan (ru 9-5-19, digitação) e 1994 Lebap (ru 0 pontos, digitação). | Não é erro.',
  'https://ru.wikipedia.org/wiki/Чемпионат_Туркменистана_по_футболу (Все призёры); revisao/TKM1/podio_ru.txt, tabelas_ru.txt', 'baixa', 'coleta-asia', 'nao-e-erro'],
]

bhr = [
 ['BHR1-001', 'bhr-1', 'B rebaixados', '1998/99; 2005/06', 'Al-Najma de Manama; Bahrain Club',
  'Marcados "rebaixado" e na 1ª divisão no ano seguinte: 1998/99 Al-Najma de Manama (Al-Hilal, 10º) e 2005/06 Bahrain Club (10º)',
  'RSSSF: 2005/06 "eventually Bahrain\'s relegation was annulled and the top level extended to 12 clubs" (bah06); 1998/99 o Al-Hilal joga o grupo 2 de 1999/00 (bah00; a liga foi a 12). Herdado de UZB1-011 (readmitidos). | SUGESTÃO: sem marca, com a nota "rebaixamento anulado; a liga cresceu"; fonte: https://www.rsssf.org/tablesb/bah06.html , bah00.html; mexer em: coleta/bhr-1/explicacoes.py (readmitidos) e importar.py (situação, linha ~676)',
  'https://www.rsssf.org/tablesb/bah06.html (NB depois da tabela); https://www.rsssf.org/tablesb/bah00.html', 'media', 'coleta-asia', 'aberto'],
 ['BHR1-002', 'bhr-1', 'B rebaixados', '2003/04; 2004/05; 2006/07; 2008/09; 2023/24', 'Al-Hidd; Manama Club; Malkiya',
  'Sem marca de rebaixado: 2003/04 Al-Sahel (=Al-Hidd, 10º, abaixo da linha da RSSSF); 2004/05 Manama Club (9º); 2006/07 Malkiya (10º); 2008/09 Al-Hidd (11º); 2023/24 Al-Hidd (9º). Todos fora no ano seguinte.',
  'RSSSF: 2004/05 "Manama lost playoff against Malikiya"; 2008/09 "Hadd relegated"; 2006/07 e 2023/24 "Relegation Playoff" e fora em seguida (2024/25: o Soccerway tem Al-Hidd 1-3 Malkiya na repescagem); 2003/04 10º abaixo da linha cheia. O leitor ignora a nota "playoff" e só marca "Relegated" (herdado de UZB1-012). | SUGESTÃO: marcar rebaixado nos 5, com a nota "caiu na repescagem"; fonte: https://www.rsssf.org/tablesb/bah05.html , bah07.html, bah09.html, bah04.html, bah2024.html; mexer em: coleta/bhr-1/importar.py (situação ~linha 676: o perdedor da repescagem) e explicacoes.py',
  'https://www.rsssf.org/tablesb/bah05.html (NB: Manama lost playoff); bah09.html (NB: Hadd relegated)', 'media', 'coleta-asia', 'aberto'],
 ['BHR1-003', 'bhr-1', 'B saídas sem nota', '2000/01; 2009/10', 'Qalali; Al-Shabab de Manama; Malkiya',
  '2000/01 Qalali (11º) sai sem nota (a liga de 2001/02 é a de 18 da reforma); 2009/10 Al-Shabab (7º) e Malkiya (9º) não estão na tabela de 2010/11 e não têm nota em 2009/10',
  'RSSSF: 2000/01 sem marca (Qalali se funde no Al-Hidd em 2002); 2010/11 "withdrew, results annulled" (a nota está só em 2010/11). | SUGESTÃO: nota na linha ("fundiu-se no Al-Hidd em 2002"; "desistiu de 2010/11, jogos anulados"); fonte: https://www.rsssf.org/tablesb/bah01.html , bah2011.html; mexer em: coleta/bhr-1/explicacoes.py',
  'https://www.rsssf.org/tablesb/bah01.html ; https://www.rsssf.org/tablesb/bah2011.html', 'baixa', 'coleta-asia', 'aberto'],
 ['BHR1-004', 'bhr-1', 'C mando', '2014/15; 2015/16; 2022/23', '',
  'Pares com o mesmo mandante nos dois jogos (lista da RSSSF, ogol igual): 201415-0049 Busaiteen 0-0 Al-Hala; 201516-0078 Manama Club 0-0 Al-Ahli de Manama; 201516-0004 Al-Riffa 1-0 East Riffa; 202223-0119 Al-Ahli de Manama 0-0 Al-Shabab de Manama; 202223-0113 Bahrain Club 0-0 Al-Muharraq',
  'Soccerway (fonte nova) dá o outro mando nesses 5 jogos, o que equilibra o par. Nos outros 54 jogos em que o Soccerway dá o mando trocado, o par do pacote já é equilibrado (é só a ordem de quem aparece primeiro; quase tudo no Estádio Nacional). | SUGESTÃO: virar o mando dos 5 pelo Soccerway, com nota; fonte: https://www.soccerway.com/bahrain/premier-league-2015-2016/results/ (e 2014-2015, 2022-2023); mexer em: coleta/bhr-1/explicacoes.py (mando)',
  'revisao/BHR1/mando_sw.txt', 'baixa', 'coleta-asia', 'aberto'],
 ['BHR1-005', 'bhr-1', 'D artilheiros', '2003/04-2024/25', '',
  'Sem artilheiro em nenhuma edição (autores só em 2003/04 e 2005/06)',
  'A Wikipédia ar tem a lista "الهدافين" de 2003/04 a 2024/25 (ex.: 2006/07 Rico, Al-Muharraq, 25; 2021/22 Mahdi Abduljabbar, Manama, 17). Com a Wikipédia en das temporadas seriam 2 fontes (D-75), se não forem cópia uma da outra. | SUGESTÃO: buscar a 2ª fonte (en, kooora) e pôr os que batem; fonte: https://ar.wikipedia.org/wiki/الدوري_البحريني_الممتاز (الهدافين); mexer em: coleta/bhr-1/importar.py (artilheiros por lista)',
  'https://ar.wikipedia.org/wiki/الدوري_البحريني_الممتاز', 'baixa', 'coleta-asia', 'aberto'],
 ['BHR1-006', 'bhr-1', 'A campeões / E identidade', '1956/57-2024/25', 'Al-Najma de Manama',
  'Campeões e título de 1974/75 do Al-Najma de Manama (Al-Arabi)',
  'Wikipédia ar, "قائمة الأبطال": 69 de 69 campeões iguais (1956/57 a 2024/25); o de 1974/75 é "العربي" com link para نادي النجمة (o Al-Najma), como a linhagem da coleta; Al-Riffa = West Riffa ("7 باسم الرفاع الغربي"). | Não é erro.',
  'https://ar.wikipedia.org/wiki/الدوري_البحريني_الممتاز ; revisao/BHR1/campeoes_ar.txt', 'baixa', 'coleta-asia', 'nao-e-erro'],
 ['BHR1-007', 'bhr-1', 'B/C jogos e tabelas (fonte nova)', '2005/06-2025/26', '',
  'Placares, datas e tabelas',
  'Soccerway, fonte nova: 1.741 jogos iguais em placar e data (2005/06 a 2024/25) e 95 em 2025/26; 59 com o mando trocado e o mesmo placar (ver BHR1-004); 9 placares e 12 datas diferentes, todos do Soccerway sozinho (ex.: 2005/06 rodada 9 em outubro no Soccerway e "[Dec 21-23]" na RSSSF, entre as rodadas de dezembro; 200506-0082 Sitra 0-2 Al-Najma com os 2 autores na RSSSF). Tabela refeita com os jogos do Soccerway em 12 temporadas completas (2005/06, 2009/10, 2012/13 a 2021/22): campeão e vice iguais nas 12; 116 de 120 linhas iguais (as 4 são os 2 placares só do Soccerway). | Não é erro.',
  'https://www.soccerway.com/bahrain/premier-league-<ano>-<ano>/results/ ; revisao/BHR1/comparar_sw.txt, tabela_sw.txt', 'baixa', 'coleta-asia', 'nao-e-erro'],
]
for nome, linhas in (('TKM1', tkm), ('BHR1', bhr)):
    with open(rf'{S}\achados_{nome}.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(CAB)
        w.writerows(linhas)
    print(nome, len(linhas))
