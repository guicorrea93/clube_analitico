"""Revisão KAZ1 (1ª revisão da kaz-1, 25/12/2026): grava SCRATCH/RC6/achados_KAZ1.csv.
Uso (raiz): python -I revisao/KAZ1/gera_csv.py <SCRATCH>"""
import csv, sys

SCRATCH = sys.argv[1]
CAB = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
RU = 'https://ru.wikipedia.org/wiki/Чемпионат_Казахстана_по_футболу_'
TM = 'https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/KAS1/saison_id/'
TMT = 'https://www.transfermarkt.com/premier-liga/tabelle/wettbewerb/KAS1/saison_id/'
RS = 'https://www.rsssf.org/tablesk/'
IMP = 'coleta/kaz-1/importar.py'
L = []


def a(item, ed, clube, painel, fonte_diz, sug, fonte, grav, quem='coleta-europa', sit='aberto'):
    L.append([item, ed, clube, painel, (fonte_diz + (' | SUGESTÃO: ' + sug if sug else '')), fonte, grav, quem, sit])


a('B classificação (desempate)', '2021', 'Aktobe; Shakhter Karagandy',
  '6º Shakhter Karagandy 26 j 9-6-11 25-34 33 pts; 7º Aktobe 9-6-11 35-40 33 (ordem da tabela da Wikipédia en)',
  'RSSSF (kaz2021.html: " 6.FK Aqtöbe 26 9 6 11 35-40 33", " 7.Shakhtyor Qaraghandi ... 25-34 33"), a tabela da Wikipédia ru '
  'e a do transfermarkt põem o Aktobe em 6º; o regulamento de 2021 (Wikipédia ru, "Порядок мест": pontos, depois saldo) dá o Aktobe '
  '(saldo -5) à frente do Shakhter (-9). 3 fontes contra 1',
  '2021: 6º Aktobe, 7º Shakhter Karagandy; fonte: ' + RS + 'kaz2021.html ; ' + RU + '2021 ; mexer em: ' + IMP +
  ', POSICAO_OFICIAL["2021"] (ou o critério "saldo" na temporada)', RS + 'kaz2021.html ; ' + RU + '2021 ; ' + TMT + '2020', 'alta')
a('B classificação (desempate)', '2004', 'Ordabasy; Zhetysu',
  '13º Zhetysu 36 j 11-7-18 34-55 40 pts; 14º Ordabasy 11-7-18 37-43 40',
  'RSSSF (kaz04.html, tabela final) e Wikipédia ru (tabela final: "13 Ордабасы ... 40", "14 Жетысу ... 40") põem o Ordabasy em 13º '
  '(saldo -6 contra -21); o transfermarkt também o põe acima. Só a Wikipédia en (base da ordem do pacote) inverte',
  '2004: 13º Ordabasy, 14º Zhetysu; fonte: ' + RS + 'kaz04.html ; ' + RU + '2004 ; mexer em: ' + IMP + ', POSICAO_OFICIAL["2004"]',
  RS + 'kaz04.html ; ' + RU + '2004', 'alta')
a('B rebaixados', '2022', 'Taraz', 'Taraz 12º de 14 marcado "rebaixado" (regra "não está na temporada seguinte"; a Wikipédia en marca "R" sem nota)',
  'Wikipédia ru 2023 ("Изменения": "«Тараз» — отказ от участия по финансовым причинам", recusou-se a participar por motivo '
  'financeiro); a RSSSF (kaz2022.html) só marca Turan (13º) e Akzhayik (14º) como "Relegated". Pela D-18, desistência não é queda',
  'Taraz 2022 sem "rebaixado", com a observação "não caiu: desistiu de 2023 por motivo financeiro"; fonte: ' + RU + '2023 ; ' + RS +
  'kaz2022.html ; mexer em: ' + IMP + ', NAO_REBAIXADOS[("2022", "Taraz")] e tirar o texto de EXPLICACOES["2022"]',
  RU + '2023 ; ' + RS + 'kaz2022.html', 'alta')
a('B rebaixados', '1992', 'Kyzylzhar', 'Kyzylzhar (Metallist Petropavlovsk) 19º de 24 marcado "rebaixado"',
  'a RSSSF (kaz92.html) marca "Relegated" só o 22º Arman, o 23º Zenit e o 24º CSKA, e o Metallist (19º) não; a Wikipédia ru 1993 '
  '("Изменения"): «Металлист» (Петропавловск) — 19-е место (недостаток финансирования), saiu por falta de dinheiro. Pela D-18 não é queda. '
  '(Arman e CSKA ficam como estão: "Relegated" na RSSSF, "расформирован" na ru.)',
  'Kyzylzhar 1992 sem "rebaixado", com "não caiu: saiu por falta de financiamento"; fonte: ' + RU + '1993 ; ' + RS + 'kaz92.html ; '
  'mexer em: ' + IMP + ', NAO_REBAIXADOS[("1992", "Kyzylzhar")]', RU + '1993 ; ' + RS + 'kaz92.html', 'alta')
a('B rebaixados / E identidade', '1999; 1997; 1998', 'Okzhetpes (Avtomobilist Shortandy, Khimik e Akmola Stepnogorsk)',
  '1999: 16º e último "Okzhetpes" (o "Akmola" de Stepnogorsk) sem "rebaixado", porque o cadastro Okzhetpes (Kokshetau) está em 2000; '
  'o cadastro junta Avtomobilist (Shortandy, 1997), Khimik (Stepnogorsk, 1998) e Akmola (Stepnogorsk, 1999) ao Okzhetpes de Kokshetau',
  'RSSSF: "11.Avtomobilist Shortandy" (kaz97), "8.Khimik Stepnogorsk" (kaz98), nomes_fonte "Akmola Stepnogorsk:1999"; Wikipédia ru 1997: '
  '"«Автомобилист» (Шортанды) — 1-е место (впервые)" (estreia); ru 2000: "Высшую лигу покинули: «Акмола» (Степногорск) — 16-е место" e '
  '"в Высшую лигу перешли: «Акмола» (Кокшетау) — 3-е место [da 1ª liga]": eram dois times diferentes em 1999 (um na 1ª, outro na 2ª '
  'divisão); o regulamento de 1999 (ru) rebaixa o 15º e o 16º (o Zhetysu, 15º, ficou por decisão da federação)',
  'pergunta KAZ1-D1; se A: cadastro novo (ex. "Akmola (Stepnogorsk)", epoca Avtomobilist 1997 e Khimik 1998) para 1997-1999, com '
  '"rebaixado" em 1999; Okzhetpes só com 1992, 1996 e 2000 em diante; fonte: ' + RU + '2000 ; ' + RU + '1997 ; ' + RS + 'kaz97.html ; ' +
  RS + 'kaz98.html ; mexer em: coleta/comum-europa/clubes_kaz.py (PADROES/LINKS do Avtomobilist, Khimik e Akmola) e ' + IMP,
  RU + '2000 ; ' + RU + '1997 ; ' + RS + 'kaz97.html ; ' + RS + 'kaz98.html', 'alta')
a('B rebaixados', '1996', 'Caspiy; Zhetysu; Tobol', '4º Caspiy (Munayshi), 9º Zhetysu (Kaynar) e 11º Tobol marcados "rebaixado" (regra "não está na seguinte")',
  'RSSSF (kaz96.html): "It would seem that Bulat Temirtau were not relegated after all, as instead Kaynar Taldy-Kurgan, Munayshi '
  'Aktau, Tobol Kustanay, and SKIF Ordabasy Chimkent either withdrew or were relegated"; kaz97: "relegated or withdrew"; Wikipédia ru 1997 '
  'só os lista como "покинули" (saíram), com a posição (4º, 9º, 11º, 16º). Um 4º colocado não cai por posição: é saída (D-18). '
  'O 18º Okzhetpes (Kokshe) desistiu depois da 19ª rodada (ru 1996) e não tem marca (por causa da KAZ1-D1)',
  'pergunta KAZ1-D2; recomendação: Caspiy, Zhetysu e Tobol 1996 sem "rebaixado" ("saiu da liga: desistência ou rebaixamento '
  'administrativo, RSSSF"), Ordabasy (16º) como está; mexer em: ' + IMP + ', NAO_REBAIXADOS[("1996", ...)]',
  RS + 'kaz96.html ; ' + RS + 'kaz97.html ; ' + RU + '1997', 'alta')
a('C placares (matriz que não fecha)', '1996; 1999; 2006', 'vários',
  '1996: Zhiger 0-0 Zhetysu, Okzhetpes 0-3 Aktobe, Zhiger 0-0 Kaisar, Taraz 0-1 Kaisar, Okzhetpes 1-2 Zhenis; 1999: Kairat 2-0 Ordabasy, '
  'Taraz 5-1 Zhiger; 2006: Okzhetpes 1-4 Kaisar, Ordabasy 0-0 Ekibastuz (14/05), Ordabasy 5-1 Shakhter, Okzhetpes 2-1 Kairat '
  '(matriz da Wikipédia en; a ficha diz "limite de fonte, sem 3ª fonte jogo a jogo")',
  'transfermarkt (fonte nova, jogo a jogo com data): 1996 Zhiger 1-1 Zhetysu (28/06), Okzhetpes 2-2 Aktobe (18/07), Zhiger 1-2 Kaisar '
  '(26/07), Taraz 2-0 Kaisar (31/08), Okzhetpes 0-3 Zhenis (24/09); 1999 Kairat 3-0 Ordabasy (26/09), Taraz 1-0 Zhiger (21/10); 2006 '
  'Okzhetpes 2-1 Kaisar (30/04), Ordabasy 5-1 Ekibastuz (14/05, = RSSSF), Ordabasy 0-0 Shakhter (13/10), Okzhetpes 1-4 Kairat (04/11) '
  '(a matriz trocou as linhas de dois adversários). Com esses 11 placares as tabelas publicadas fecham inteiras: 1996 36 de 36 linhas '
  '(hoje 22), 1999 32 de 32 (hoje 24), 2006 31 de 32 (hoje 24; a que sobra é erro de digitação da RSSSF no Ekibastuz). O 6º placar do TM '
  'em 1996 (Shakhter 3-0 Okzhetpes) piora e fica o 4-0 (revisao/KAZ1/testa_tm.txt)',
  'os 11 placares do transfermarkt (com as datas dele); depois, a classificação dos 14 clubes fica com os números dos jogos (iguais aos '
  'publicados); fonte: ' + TM + '1995 , ' + TM + '1998 , ' + TM + '2005 ; mexer em: ' + IMP + ', CORRIGE_OGOL/DESEMPATE_MATRIZ (ou um '
  'dicionário novo PLACAR_TM por temporada) e tirar 1996, 1999 e 2006 do "Matrizes que não fecham" da ficha',
  TM + '1995 ; ' + TM + '1998 ; ' + TM + '2005', 'media')
a('B números da classificação', '2006', 'Ekibastuz', '16º Ekibastuz (Energetik) 30 j 6-9-15 27-39 27 pts (números dos jogos, sem observação)',
  'Wikipédia en e ru, e o transfermarkt: 6-8-16 28-44 26 pts (o 0-0 com o Ordabasy foi 5-1, KAZ1-007). A regra da ficha ("nos clubes '
  'em que a soma dos jogos não fecha, os números publicados") não foi aplicada neste clube, porque a tabela da RSSSF tem "6-10-16"',
  'Ekibastuz 2006: 30 6-8-16 28-44 26 (sai sozinho com o placar do KAZ1-007); fonte: ' + RU + '2006 ; ' + TMT + '2005 ; mexer em: ' + IMP +
  ' (consequência do KAZ1-007)', RU + '2006 ; ' + TMT + '2005', 'media')
a('C placar / B números', '2011', 'Aktobe; Astana',
  'Aktobe 1-0 Astana (10/09/2011, grupo do título; ogol e matriz da Wikipédia en); classificação: 3º Aktobe 16-8-8 53-30 34 (ajuste -22), '
  '4º Astana 16-6-10 49-37 33 (ajuste -21), números dos jogos',
  'Wikipédia ru 2011, matriz do grupo do título: "Актобе ... АСТ 1:1" (e Astana 3:2 Aktobe no returno); as tabelas en, RSSSF e ru '
  'contam o empate: Aktobe 15-9-8 53-31 34, Astana 16-7-9 50-37 33. É a 3ª fonte que a coleta pediu (recado, item 7)',
  'Aktobe 1-1 Astana (10/09/2011); Aktobe 32 j 15-9-8 53-31 34 (ajuste -20), Astana 16-7-9 50-37 33 (ajuste -22); fonte: ' + RU +
  '2011 ; mexer em: ' + IMP + ', CORRIGE_OGOL (o jogo de 10/09/2011) e EXPLICACOES["2011"]', RU + '2011', 'media')
a('B números da classificação', '2002', 'Kyzylzhar; Okzhetpes',
  '9º Kyzylzhar 32 j 10-7-15 32-37 37; 12º Okzhetpes 6-6-20 27-57 24 (números dos jogos, sem observação)',
  'Wikipédia en, RSSSF (kaz02.html) e Wikipédia ru dão Kyzylzhar 31-35 e Okzhetpes 25-56 (as três de acordo); a ficha diz que, onde a '
  'matriz não fecha (2ª fase de 2002), ficam os números publicados, mas esses dois clubes ficaram com os da soma dos jogos',
  'Kyzylzhar 2002: 31-35; Okzhetpes 2002: 25-56 (com a observação "números da tabela publicada"); fonte: ' + RS + 'kaz02.html ; ' + RU +
  '2002 ; mexer em: ' + IMP + ', PUBLICADOS_CONFIRMADOS["2002"] (ou o teste que escolhe os publicados por clube)', RS + 'kaz02.html ; ' + RU + '2002', 'media')
a('B punição', '2007', 'Zhenis', '8º Zhenis (FK Astana) 38 pts, -3 de punição (só a Wikipédia en, "adjust_points")',
  'RSSSF (kaz07.html) 41, Wikipédia ru 2007 (tabela final) 41 e transfermarkt 41, sem punição: 3 fontes contra 1. A posição não muda '
  '(41, empatado com o Vostok, 7º pelas vitórias, critério de 2007 na ru)',
  'Zhenis 2007: 41 pts, ajuste 0, 8º; fonte: ' + RS + 'kaz07.html ; ' + RU + '2007 ; mexer em: ' + IMP + ', EXPLICACOES["2007"] e o ajuste '
  'que vem da Wikipédia (PONTOS_OFICIAIS[("2007", "Zhenis")] = 41)', RS + 'kaz07.html ; ' + RU + '2007 ; ' + TMT + '2006', 'media')
a('B punição', '2011', 'Vostok', '12º Vostok 17 pts (ajuste -9: só a metade dos pontos da 1ª fase)',
  'Wikipédia ru 2011 ("С «Востока» снято 3 очка по решению юридических органов ФФК") e RSSSF (kaz2011.html) dão 14 pts; a Wikipédia en, 17',
  'Vostok 2011: 14 pts (ajuste -12, com a punição de 3), "punições: Vostok -3 pontos" na edição; fonte: ' + RU + '2011 ; ' + RS +
  'kaz2011.html ; mexer em: ' + IMP + ', PONTOS_OFICIAIS[("2011", "Vostok")]', RU + '2011 ; ' + RS + 'kaz2011.html', 'media')
a('C datas (2 fontes contra 1)', '2009', 'Tobol/Vostok; Atyrau/Shakhter Karagandy',
  '21/03/2009 Tobol 6-2 Vostok e 27/09 Vostok 1-2 Tobol; 19/04 Shakhter 2-0 Atyrau e 30/08 Atyrau 2-0 Shakhter (a regra "2 fontes contra 1" '
  'trocou os placares entre as datas do ogol)',
  'RSSSF (kaz09.html, rodada a rodada): Round 3 [Mar 21] "Vostok 1-2 Tobil", Round 24 [Sep 27] "Tobil 6-2 Vostok", Round 6 [Apr 19] '
  '"Atirau 2-0 Shakhtyor", Round 21 [Aug 30] "Shakhtyor 2-0 Atirau"; o transfermarkt dá as mesmas datas. O ogol tinha o MANDO invertido '
  'nos dois jogos de cada par (não o placar): o mesmo defeito do CRO1-005',
  '21/03 Vostok 1-2 Tobol (r3), 27/09 Tobol 6-2 Vostok (r24), 19/04 Atyrau 2-0 Shakhter (r6), 30/08 Shakhter 2-0 Atyrau (r21); no código, '
  'antes de trocar o placar, testar o par com o mando invertido e o mesmo placar; fonte: ' + RS + 'kaz09.html ; ' + TM + '2008 ; mexer em: ' +
  IMP + ', bloco "2 fontes contra 1" (~l.2417)', RS + 'kaz09.html ; ' + TM + '2008', 'media')
a('C datas (jogos adiados)', '2007; 2009; 2016; 2019; 2025', 'vários',
  '16 jogos com a data do ogol (a da rodada, não a do jogo): 2007 Kairat 3-1 Atyrau 26/05, Aktobe 1-0 Tobol 15/09; 2009 Aktobe 5-2 Tobol '
  '29/08; 2016 os 6 jogos da 14ª rodada em 04/06 e Akzhayik 2-1 Taraz 08/06; 2019 Astana 3-1 Atyrau 13/07, Irtysh 0-4 Astana 20/07, '
  'Kairat 2-0 Atyrau 27/07, Atyrau 1-4 Astana 18/08, Okzhetpes 0-1 Astana 01/09; 2025 Atyrau 0-2 Astana 25/07',
  'RSSSF (rodada a rodada, com a data do jogo adiado) e transfermarkt de acordo: 2007 03/07 e 17/09; 2009 29/10; 2016 02/06 (rodada 14) '
  'e 11/06; 2019 03/04, 15/05, 24/04, 25/09, 30/10; 2025 30/04. Lista: revisao/KAZ1/comparar_tm.txt (linhas "data:"). Em 2008 Kairat 3-1 '
  'Zhetysu (17/06) o pacote está certo e o TM erra',
  'as 16 datas da RSSSF; no código, conferir a data de cada jogo do ogol com a da rodada da RSSSF (datas_rsssf, já usada de 1997 a 2006) '
  'e ficar com a da RSSSF quando passa de 1 dia; fonte: ' + RS + 'kaz07.html , kaz2016.html , kaz2019.html , kaz2025.html ; mexer em: ' + IMP +
  ', datas_rsssf/casar_rsssf também nas temporadas do ogol', RS + 'kaz2019.html ; ' + RS + 'kaz2016.html ; ' + TM + '2018', 'media')
a('E nome único (D-35)', '2026', 'Altai', 'clube "Altai" (Oskemen, KAZ)',
  'o banco já tem "Al-Tai" (Ha\'il, KSA, da ksa-1); sem acento, caixa e pontuação os dois viram "altai" (D-35): a chave do escudo e a '
  'junção pelo nome do painel colidem (o teste de carga passa porque o carregador usa a chave)',
  'nome de exibição "Altai (Oskemen)" ou "Altai Oskemen"; fonte: db/futebol.db (clube "Al-Tai"); mexer em: coleta/comum-europa/clubes_kaz.py, '
  'EXIBICAO', 'db/futebol.db ; data/coleta/ksa-1/pacote/clubes.csv', 'media')
a('B gols de W.O. na classificação', '2014', 'Aktobe; Kairat',
  'Aktobe 3-0 Kairat (01/11/2014, W.O.; 1-0 em campo); classificação: Aktobe 52-31, Kairat 58-31 (os gols de campo, como a Wikipédia en)',
  'RSSSF (kaz2014.html) e Wikipédia ru 2014 contam o 3-0: Aktobe 54-31, Kairat 58-33 (2 contra 1); o jogo no pacote já é 3-0',
  'Aktobe 2014 54-31; Kairat 58-33 (ou deixar como está e escrever a escolha na observação); fonte: ' + RS + 'kaz2014.html ; ' + RU +
  '2014 ; mexer em: ' + IMP + ', MESA/PONTOS_OFICIAIS de 2014', RS + 'kaz2014.html ; ' + RU + '2014', 'baixa')
a('C datas (fonte nova)', '1992 a 2006', '', '4.955 de 7.958 jogos com data; nenhuma de 1992 a 1999 ("limite de fonte, fechado")',
  'o transfermarkt (gesamtspielplan) tem a data de cerca de 2.300 jogos que o pacote não tem: 1.942 de 1994 a 2006 (todos de 1994 a '
  '1999 e os que faltam em 2000, 2001, 2004, 2005 e 2006), 359 da 1ª fase de 1992 e 1993, e mais os 88 de 1994-1996 com o mando invertido. '
  'Onde as duas têm data (1.069 jogos de 2000 a 2006, datas da RSSSF), 1.065 são iguais, 3 com 1 dia e 1 diferente',
  'datas do transfermarkt para os jogos sem data de 1994 a 2006 (e de 1992-1993 só onde o par e o placar casam); fonte: ' + TM +
  '1993 a ' + TM + '2005 ; mexer em: coleta/kaz-1/baixar.py (gesamtspielplan KAS1, saison_id = ano - 1) e ' + IMP + ' (leitor do TM da '
  'coleta Europa)', TM + '1998 ; revisao/KAZ1/comparar_tm.txt', 'baixa')
a('D artilheiros', '1992 a 2025', '', '0 temporadas com artilheiro ("a RSSSF não tem a lista")',
  'a Wikipédia ru ("Призёры по годам", com o artilheiro e os gols de cada ano, 1992-2025) e as páginas de temporada da Wikipédia en '
  '(Top scorers) dão os artilheiros: 2 fontes, o que a D-75 pede',
  'artilheiros 1992-2025 pela Wikipédia ru + en; fonte: https://ru.wikipedia.org/wiki/Чемпионат_Казахстана_по_футболу (seção '
  '"Призёры по годам"); mexer em: ' + IMP + ', ARTILHEIRO_CERTO', 'https://ru.wikipedia.org/wiki/Чемпионат_Казахстана_по_футболу', 'baixa')
a('E nome da época (D-03)', 'vários', 'Aktobe; Kaisar; Ekibastuzets; Vostok; Kairat; Irtysh Pavlodar',
  'sem nome de época: Aktobe-Lento (2001-2004), Kaisar-Hurricane / Kaisar-Munai, Ekibastuzets-NK (2001), Vostok-Altyn / Vostok Adil, '
  'Kairat-Almaty KTZh (2004-2006), Batyr (Ekibastuzets, 2000) e Ertis (Irtysh, 2020)',
  'os nomes estão nas tabelas da Wikipédia (nomes_fonte "wikipedia:Aktobe-Lento:2001-2004" etc.); epocas() descarta o nome que contém a '
  'chave ou está contido nela ("if w <= k or k <= w: continue"), e as linhas sem jogos (Batyr 2000, Ertis 2020) não passam pelas tabelas. '
  'Também: nomes de época iguais aos de outro clube (Astana = Zhenis 1997-1998 e 2006-2008, x Astana de 2009; Khimik = Tobol 1992-1994 e '
  'Okzhetpes 1998; Metallist = Kyzylzhar 1992 e Ulytau 1993-1996)',
  'epocas(): só descartar o nome que é igual à chave (ou à chave com a cidade), não os prefixos/sufixos; pôr a época da RSSSF nas linhas '
  'sem jogos; avisar o agente 1 dos nomes de época repetidos; mexer em: ' + IMP + ', epocas() (~l.3250); o mesmo código está no '
  'coleta/geo-1/importar.py', 'data/coleta/kaz-1/pacote/clubes.csv (nomes_fonte)', 'baixa')
a('B classificação (clube anulado)', '1993; 1992', 'Okzhetpes (Kokshetau)',
  '1993 com 25 clubes, sem o Kokshetau; NAO_REBAIXADOS 1992 diz que o Okzhetpes "virou o Azhar" (RSSSF "(?)")',
  'Wikipédia ru 1993: 26 participantes, "«Кокшетау» — снялся после 8-го тура, результаты проведённых им матчей были аннулированы" '
  '(desistiu depois da 8ª rodada, resultados anulados); o Azhar de 1993 é o Zenit de 1992 (23º, "Relegated" na RSSSF, readmitido). '
  'Batyr 2000 e Ertis 2020, no mesmo caso, ficam no fim da tabela sem números',
  'Okzhetpes em 1993 no fim da classificação, sem números ("desistiu depois da 8ª rodada; resultados anulados"); texto do NAO_REBAIXADOS '
  '1992 trocado; fonte: ' + RU + '1993 ; mexer em: ' + IMP + ', NAO_REBAIXADOS[("1992","Okzhetpes")] e EXCLUI_CLUBE/linha sem jogos de 1993',
  RU + '1993 ; ' + RS + 'kaz92.html', 'baixa')
a('E identidade (refundação)', '2024 a 2026', 'Yelimay (Elimai)',
  'um cadastro "Yelimay" para o Yelimay/Spartak Semey (1992-2014) e o Elimai (2024-2026), pelo redirecionamento da Wikipédia en',
  'Wikipédia ru: o Elimai de 2024-2026 é outro artigo, "Елимай (футбольный клуб, 2022)", à parte do "Спартак (футбольный клуб, Семей)" '
  '(o Yelimay campeão de 1994, 1995 e 1998). Pela D-29 a (2), refundação = outro clube',
  'pergunta KAZ1-D3; se A: cadastro "Elimai" para 2024-2026; mexer em: coleta/comum-europa/clubes_kaz.py (LINKS/PADROES do Elimai)',
  RU + '2024 ; ' + RU + '2025', 'media')
# conferido e certo
a('A campeões, vices e 3º', '1992 a 2026', '', 'campeão, vice e 3º das 35 edições',
  'iguais à Wikipédia ru ("Призёры по годам", 1992-2025: 34 de 34 nas três posições) e ao transfermarkt em 2026 (Ordabasy 68, Kairat 65, '
  'Astana 54)', '', 'https://ru.wikipedia.org/wiki/Чемпионат_Казахстана_по_футболу ; ' + TMT + '2025', 'baixa', sit='nao-e-erro')
a('B punições (escolhas da coleta)', '2012; 2013; 2009', 'Akzhayik; Irtysh Pavlodar; Vostok',
  '2012 Akzhayik 31 (-3, pela RSSSF); 2013 a punição de 3 pontos no Irtysh (24), não no Ordabasy (26); 2009 Vostok 10º "rebaixado"',
  'a Wikipédia ru confirma: 2012 "«Акжайык» лишён 3 очков"; 2013 "С «Иртыша» снято 3 очка" (Irtysh 24*, Ordabasy 26). 2009: a ru diz que '
  'o Vostok foi "исключен" (excluído) e o Okzhetpes ficou com o lugar, mas a RSSSF diz "Vostok were relegated instead of Oqjetpes": '
  'fica como está', '', RU + '2012 ; ' + RU + '2013 ; ' + RU + '2010 ; ' + RS + 'kaz09.html', 'baixa', sit='nao-e-erro')
a('C placares (amostra)', '1994 a 2026', '', '7.958 jogos',
  'transfermarkt: 6.683 jogos casados de 1994 a 2026 (o TM não tem as 2ªs fases de 2002, 2010, 2011, 2015 e 2016; em 1992-1993 mistura '
  'grupos e fases); 15 placares diferentes: os 11 do KAZ1-007, o W.O. de 2014 (KAZ1-016) e 3 erros do TM (1994 Shakhter-Bulat x '
  'Ekibastuzets e 1996 Shakhter x Okzhetpes pioram as tabelas); 88 jogos de 1994-1996 com o mando invertido no TM (o mesmo placar visto do '
  'outro lado; a matriz da Wikipédia en e a da RSSSF concordam entre si: fica o pacote). De 2007 a 2026: 0 placar diferente',
  '', TM + '<ano-1> ; revisao/KAZ1/comparar_tm.txt', 'baixa', sit='nao-e-erro')

with open(f'{SCRATCH}/RC6/achados_KAZ1.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for i, l in enumerate(L, 1):
        w.writerow([f'KAZ1-{i:03d}', 'kaz-1'] + l)
print(len(L), 'linhas')
