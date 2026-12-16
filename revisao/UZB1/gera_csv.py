"""Revisão UZB1: escreve SCRATCH/RC6/achados_UZB1.csv (1ª revisão da uzb-1, 16/12/2026, pacote do commit 8f85e2e7).
Uso (raiz): python -I revisao/UZB1/gera_csv.py <caminho do csv>"""
import csv, sys

RU = 'https://ru.wikipedia.org/wiki/Чемпионат_Узбекистана_по_футболу_'
RUL = 'https://ru.wikipedia.org/wiki/Чемпионат_Узбекистана_по_футболу#Все_победители_и_призёры'
TM = 'https://www.transfermarkt.com/super-league/gesamtspielplan/wettbewerb/UZ1/saison_id/'
RS = 'https://www.rsssf.org/tableso/'
C = 'uzb-1'
A = []


def ach(item, edicao, clube, painel, fonte_diz, fonte, grav, quem, sit='aberto'):
    A.append([item, edicao, clube, painel, fonte_diz, fonte, grav, quem, sit])


# ---------------------------------------------------------------- altos
ach('B classificação (rebaixados)', '2005', "Shurtan Guzar; Sogdiana Jizzakh",
    "Os dois (13º e 14º) com situacao = rebaixado. Os dois jogaram a edição de 2006 (estão na classificação de 2006).",
    "RSSSF oez05: \"13.Sho'rtan G'uzor ... Relegation play-off; 14.So'g'diyona Jizzox ... Relegation play-off\" e, no torneio "
    "de promoção/rebaixamento (Toshkent, 13 a 17/11), \"1.Sho'rtan G'uzor 3 3 0 0 14-3 9 Remained in Oliy Liga; "
    "2.So'g'diyona Jizzox 3 2 0 1 7-5 6 Remained in Oliy Liga\". O leitor marca \"relegat\" sem \"playoff\", e a RSSSF escreve "
    "\"play-off\" com hífen (2005 é a única tabela assim). | SUGESTÃO: tirar a marca dos dois, com a nota \"ficou na Oliy Liga "
    "pelo torneio de promoção/rebaixamento\"; fonte: " + RS + "oez05.html ; mexer em: coleta/uzb-1/importar.py classificacao() "
    "(variável caiu: trocar r\"(?i)playoff\" por r\"(?i)play-?off\").",
    RS + 'oez05.html', 'alta', 'coleta-asia')

# ---------------------------------------------------------------- médios
ach('C jogos (2001)', '2001', 'vários',
    "295 jogos; a tabela refeita dos jogos do pacote fecha com a da RSSSF em só 4 de 18 clubes (Navbahor com 35 jogos, Neftchi "
    "95-30 em vez de 93-27, Dustlik 15-5-12 em vez de 14-5-15...). Jogos errados: rodada 2 \"Angren 0-2 Navbahor\" (repete a "
    "rodada 1); rodada 10 \"Pakhtakor 3-1 Navbahor\" (o Pakhtakor tem o Turon ppd na mesma rodada e outro Pakhtakor 2-1 "
    "Navbahor na 34); rodada 34 \"Dustlik 3-4 Neftchi\" (o Neftchi joga duas vezes na rodada 34); rodada 26 \"Zarafshon 3-2 "
    "Kimyogar Chirchiq\"; rodada 26 \"Dustlik 3-2 Orol\" (Dustlik em casa duas vezes); rodada 6 \"Zarafshon 0-3 Nasaf\".",
    "Matriz de resultados da Wikipédia ru (306 jogos, refaz a tabela da RSSSF em 17 de 18 clubes): Traktor 3:1 Navbahor (a "
    "rodada 10 é desse jogo), Dustlik 3:4 Nasaf (a rodada 34 é desse jogo), Zarafshon 2:3 Kimyogar, Orol 4:3 Dustlik, "
    "Zarafshon 1:3 Nasaf, e o 2º Angren x Navbahor é Navbahor 6:1 Angren (já está na rodada 36). Lista jogo a jogo em "
    "revisao/UZB1/caso2001.txt e a conta em ru_matriz_tabela.txt. | SUGESTÃO: CONSERTA_TEXTO para a rodada 10 "
    "(Pakhtakor > Traktor), a 34 (Neftchi > Nasaf) e tirar a 2ª linha \"Semurg 0-2 Nawbahor\" da rodada 2; Zarafshon x "
    "Kimyogar 2-3; os outros com a decisão UZB1-D2 (matriz ru onde fecha com a RSSSF); fonte: " + RU + "2001 ; mexer em: "
    "coleta/uzb-1/explicacoes.py CONSERTA_TEXTO e JOGO_CORRIGE.",
    RS + 'oez01.html ; ' + RU + '2001', 'media', 'coleta-asia')
ach('C jogos (2000)', '2000', 'Sogdiana Jizzakh; Bukhara; Zarafshon Navoiy',
    "Três jogos Sogdiana x Bukhara: rodada 16 Sogdiana 0-1 Bukhara (04/06), rodada 23 Bukhara 3-2 Sogdiana e rodada 26 "
    "Sogdiana 3-2 Bukhara; o Sogdiana x Zarafshon não existe (a varredura acusa \"mesmo mando repetido\").",
    "RSSSF oez00, rodada 26: \"Sogdiana 3-2 Bukhoro [Alikulov 78, 82, Pereudin 89 - Ayzatullov 12, Kasymov 86]\": Kasymov é "
    "do Zarafshon (rodadas 20, 24 e 30 da mesma página); a matriz da Wikipédia ru tem Sogdiana 3:2 Zarafshon e os dois "
    "Sogdiana x Bukhara (0:1 e 2:3). | SUGESTÃO: rodada 26 = Sogdiana 3-2 Zarafshon Navoiy; fonte: " + RU + "2000 ; mexer "
    "em: coleta/uzb-1/explicacoes.py CONSERTA_TEXTO (2000).",
    RS + 'oez00.html ; ' + RU + '2000', 'media', 'coleta-asia')
ach('C jogos (mando)', '2002, 2005', 'Pakhtakor; Zarafshon Navoiy; Kokand; Qizilqum; Mash\'al Mubarek; Metallurg Bekabad',
    "Mando invertido da RSSSF (herdado de THA1-006 e AUS1-031), o par fica com o mesmo mandante nos dois turnos: 2002 "
    "rodada 9 Pakhtakor 6-0 Zarafshon (e rodada 22 Pakhtakor 4-2 Zarafshon); 2002 rodada 30 Qizilqum 1-2 Kokand (e rodada 1 "
    "Qizilqum 3-0 Kokand); 2005 rodada 20 Mash'al 2-0 Metallurg (e rodada 7 Mash'al 3-1 Metallurg).",
    "Matriz da Wikipédia ru: Zarafshon 0:6 Pakhtakor, Kokand 2:1 Qizilqum, Metallurg 0:2 Mash'al (o mesmo placar com o outro "
    "mando); a tabela não muda. | SUGESTÃO: inverter o mando dos três (2002-05-12 Zarafshon 0-6 Pakhtakor; 2002-12-01 Kokand "
    "2-1 Qizilqum; 2005-09-25 Metallurg 0-2 Mash'al); fonte: " + RU + "2002 e " + RU + "2005 ; mexer em: "
    "coleta/uzb-1/explicacoes.py JOGO_CORRIGE (ou CONSERTA_TEXTO).",
    RU + '2002 ; ' + RU + '2005', 'media', 'coleta-asia')
ach('C placares', '2011, 2012', 'Qizilqum; Bunyodkor; Bukhara; Andijon',
    "2011-05-15 Qizilqum 1-3 Bunyodkor e 2012-11-17 Bukhara 1-0 Andijon (o ogol e a matriz da Wikipédia en). Por isso a "
    "classificação (tabela da RSSSF: Bunyodkor 51-14, Qizilqum 23-40; Bukhara 25-31, Andijon 29-53) não fecha com os jogos.",
    "2011: transfermarkt 1:4, matriz da Wikipédia ru 1:4 e a tabela da RSSSF (e a da ru) fecham com 1-4. 2012: transfermarkt "
    "2:0, lista de jogos da ru (17.11.2012) 2:0 e as tabelas da RSSSF e da ru fecham com 2-0 (a matriz da ru dá 1:0). | "
    "SUGESTÃO: Qizilqum 1-4 Bunyodkor e Bukhara 2-0 Andijon, tirando as duas linhas do TABELA_RSSSF; fonte: " + TM + "2010 , "
    + TM + "2011 , " + RU + "2011 , " + RU + "2012 ; mexer em: coleta/uzb-1/explicacoes.py OGOL_CORRIGE e TABELA_RSSSF.",
    TM + '2010 ; ' + TM + '2011 ; ' + RU + '2012', 'media', 'coleta-asia')
ach('C datas (ogol)', '2010, 2016 a 2020, 2024, 2025', 'vários',
    "74 jogos com a data do ogol contra a RSSSF e o transfermarkt, que concordam entre si (herdado de THA1-009 e MAS1-007): "
    "2020 47 (o ogol põe o 1º dia da rodada em todos os jogos: 2020-02-27 para a rodada 1, que foi de 27/02 a 01/03), 2018 "
    "10, 2010 4, 2019 4, 2025 4 (um deles 2025-12-30 Khorazm 2-0 Neftchi, fora da temporada), 2017 3, 2016 1, 2024 1. Em 4 "
    "deles (2017 Lokomotiv x Qizilqum, Dinamo x Mash'al, Lokomotiv x Bunyodkor; 2018 OKMK x Nasaf) a coleta trocou o placar "
    "do ogol pelo da RSSSF e deixou a data do ogol, que é de outro jogo.",
    "Transfermarkt (calendário completo) e RSSSF dão a mesma data; em 2020 também a lista de jogos da Wikipédia ru. A regra "
    "do importar.py só troca quando a diferença é de 1 dia. Lista em revisao/UZB1/datas_erradas.txt (parte A). | SUGESTÃO: a "
    "data da RSSSF quando o transfermarkt (ou a ru) confirma, qualquer que seja a diferença; e, quando o placar do ogol é "
    "trocado pelo da RSSSF, a data também; fonte: " + TM + "2019 (2020) e " + RS + "oez2020.html ; mexer em: "
    "coleta/uzb-1/importar.py edicao() (bloco \"data da RSSSF nos jogos do ogol\").",
    TM + '2019 ; ' + RS + 'oez2020.html', 'media', 'coleta-asia')
ach('C datas (regra do dia seguinte)', '2015', 'vários',
    "7 jogos da rodada de 15-16/08/2015 com a data da RSSSF no lugar da do ogol (\"o dia seguinte nos jogos da noite\"): "
    "Andijon x OKMK, Navbahor x Neftchi, Mash'al x Metallurg e Qizilqum x Dinamo em 16/08; Kokand 1912 x Nasaf, Shurtan x "
    "Bunyodkor e Bukhara x Pakhtakor em 15/08 (herdado de AUS1-011: a regra vale também quando a RSSSF é que erra).",
    "O ogol, o transfermarkt e a lista de jogos da Wikipédia ru dão o contrário (os 4 primeiros em 15/08, os 3 últimos em "
    "16/08): a RSSSF trocou os dois dias da rodada. Lista em revisao/UZB1/datas_erradas.txt (parte B). | SUGESTÃO: voltar à "
    "data do ogol nos 7; não trocar a data do ogol quando outra fonte concorda com ela; fonte: " + TM + "2014 e " + RU +
    "2015 ; mexer em: coleta/uzb-1/importar.py edicao() (troca de datas).",
    TM + '2014 ; ' + RU + '2015', 'media', 'coleta-asia')
ach('C datas (mando do ogol)', '2011, 2019', 'Bunyodkor; Metallurg Bekabad; Nasaf; Kokand 1912',
    "O ogol inverte o mando nos dois jogos do par e a coleta corrigiu trocando os placares, não o mando: as datas ficaram "
    "trocadas. 2011: 20/03 Metallurg 2-1 Bunyodkor e 22/10 Bunyodkor 3-1 Metallurg. 2019: 18/05 Kokand 1912 1-0 Nasaf e "
    "27/08 Nasaf 2-0 Kokand 1912.",
    "Transfermarkt: 20/03/2011 Bunyodkor 3-1 Metallurg e 23/10/2011 Metallurg 2-1 Bunyodkor. 2019: RSSSF, transfermarkt e "
    "Wikipédia ru: 18/05 Nasaf 2-0 Kokand 1912 e 27/08 Kokand 1912 1-0 Nasaf. | SUGESTÃO: JOGO_CORRIGE com o mando (como os 4 "
    "de 2017 e 2019) em vez do placar; fonte: " + TM + "2010 , " + TM + "2018 , " + RS + "oez2019.html ; mexer em: "
    "coleta/uzb-1/explicacoes.py JOGO_CORRIGE.",
    TM + '2010 ; ' + TM + '2018 ; ' + RS + 'oez2019.html', 'media', 'coleta-asia')
ach('C datas (cabeçalho de vários dias)', '1997, 1998', 'vários',
    "28 rodadas com o cabeçalho de dois ou três dias (1997: 11, \"[Aug 25,26,27]\", \"[Sep 4-6]\"...; 1998: 17, \"[Mar 18,19]\"...) "
    "com todos os jogos no 1º dia (ex.: 1998 rodada 1, os 8 jogos em 18/03). Herdado de RC5-129 e AUS1-032.",
    "RSSSF oez97 e oez98: \"Round 1 [Mar 18,19]\". Nenhuma outra fonte achada tem as datas jogo a jogo (a ru só tem a matriz). "
    "| SUGESTÃO: data do 1º dia com a observação \"rodada de 18 e 19/03 (RSSSF)\", ou a data vazia; fonte: " + RS +
    "oez98.html ; mexer em: coleta/uzb-1/ler_rsssf.py _data() (datas_rsssf.mes_dia).",
    RS + 'oez97.html ; ' + RS + 'oez98.html', 'media', 'coleta-asia')
ach('E clubes (Chirchiq)', '1992 a 1995, 2000, 2001', 'Kimyogar Chirchiq',
    "Um clube só, \"Kimyogar Chirchiq\" (Chirchiq FK de 1992 a 1995 e Qimyogar/Kimyogar Chirchiq em 2000 e 2001); a coleta "
    "marcou \"a confirmar\" (\"mesma cidade\").",
    "Wikipédia ru: dois clubes. \"Чирчик\" (fundado em 1988 como Selmashevets, \"Chirchiq\" de 1990 a 1995, extinto em 1995; "
    "12º da Oliy Liga em 1992) e \"Кимёгар (Чирчик)\" (fundado em 1953 como Khimik, \"Kimyogar\" de 1992 a 2008; em 1992 foi "
    "o 2º da fase final da Segunda Liga, ao mesmo tempo em que o Chirchiq FK jogava a Oliy Liga; Oliy Liga em 2000 e 2001). "
    "| SUGESTÃO (decisão UZB1-D1 b): separar: \"Chirchiq\" (1992-1995) e \"Kimyogar Chirchiq\" (2000-2001); fonte: "
    "https://ru.wikipedia.org/wiki/Чирчик_(футбольный_клуб) e https://ru.wikipedia.org/wiki/Кимёгар_(футбольный_клуб,_Чирчик) ; "
    "mexer em: coleta/uzb-1/clubes_uzb.py (CLUBES e a regra r\"^(chirchiq|qimyogar chirchiq|...)$\").",
    'https://ru.wikipedia.org/wiki/Чирчик_(футбольный_клуб) ; https://ru.wikipedia.org/wiki/Кимёгар_(футбольный_клуб,_Чирчик)',
    'media', 'coleta-asia')
ach('B classificação (rebaixados readmitidos)', '2001, 2004', 'Surkhon Termez; Dinamo Samarqand',
    "Marcados como rebaixados: 2001 Surkhon Termez (15º) e 2004 Dinamo Samarqand (13º); os dois jogaram a edição seguinte.",
    "RSSSF oez02: \"Academia Toshkent were replaced by an Olympic club ... [vaga para o] Surxon Termiz, presumably as the best "
    "relegated club 2001\"; oez04: \"13.Samarqand-Dinamo ... Relegated\", e ele está na tabela de 2005 (o Surkhon, 12º, foi "
    "para a 2ª divisão de 2005, onde a RSSSF o marca \"[-]\"). Pela D-18 d (MAS1-004): sem marca, com nota. | SUGESTÃO: tirar "
    "a marca, com \"rebaixado em campo, readmitido\"; fonte: " + RS + "oez02.html e " + RS + "oez05.html ; mexer em: "
    "coleta/uzb-1/importar.py classificacao() (caiu) e um dicionário de casos em explicacoes.py.",
    RS + 'oez02.html ; ' + RS + 'oez04.html ; ' + RS + 'oez05.html', 'media', 'coleta-asia')
ach('B classificação (rebaixados sem marca)', '2004, 2017, 2021, 2022, 2024', 'vários',
    "Sem marca de rebaixado (herdado de THA1-015 e MAS1-003): 2021 Mash'al Mubarek (12º), 2022 Lokomotiv Tashkent (12º), "
    "2024 Olympic Tashkent (12º) e Metallurg Bekabad (13º) perderam a repescagem e não estão na edição seguinte; 2004 Surkhon "
    "Termez (12º) caiu; 2017 Mash'al Mubarek (7º) teve a licença negada e foi para a Pro Liga.",
    "RSSSF: \"Relegation Playoff\" na tabela final (oez2021, oez2022, oez2024) e os clubes fora da edição seguinte; oez05, 2ª "
    "divisão: \"8.Surxon Termiz ... [-]\"; oez2017: \"7.Mash'al Muborak ... Denied License\" e Wikipédia ru 2017 "
    "\"Выбывание в Про-лигу 2018\". Lista de entradas e saídas em revisao/UZB1/rebaixados.txt. | SUGESTÃO: marcar os 6, com "
    "\"perdeu a repescagem\" / \"licença negada\" na observação; fonte: " + RS + "oez2024.html ; mexer em: "
    "coleta/uzb-1/importar.py classificacao() (caiu: \"Relegation Playoff\" + fora da edição seguinte = rebaixado).",
    RS + 'oez2021.html ; ' + RS + 'oez2022.html ; ' + RS + 'oez2024.html ; ' + RU + '2017', 'media', 'coleta-asia')
ach('D artilheiros', '2004, 2005', 'Navbahor Namangan; Pakhtakor',
    "2004: Shuhrat Mirxoldirshoyev 29 (soma dos gols com autor). 2005: Anvar Soliyev 16 (a soma separa \"Anvar Soliyev\" 16 "
    "e \"Soliyev\" 13; o Mirxoldirshoyev do Mash'al tem 20 em três grafias).",
    "RSSSF oez04 \"1.Shuhrat Mirxoldirshoyev (Navbahor) 31\" e Wikipédia ru 2004 \"31 мяч\"; RSSSF oez05 \"1.Anvar Soliyev "
    "(Paxtakor) 29\" e Wikipédia ru 2005 \"29 мячей\". | SUGESTÃO (D-75, duas fontes): 2004 Mirxoldirshoyev 31; 2005 Anvar "
    "Soliyev 29; juntar as grafias do mesmo jogador antes da soma; fonte: " + RS + "oez04.html , " + RS + "oez05.html , " +
    RU + "2005 ; mexer em: coleta/uzb-1/importar.py (artilheiros.csv) e um ARTILHEIRO com a lista da RSSSF em explicacoes.py.",
    RS + 'oez04.html ; ' + RS + 'oez05.html ; ' + RU + '2004', 'media', 'coleta-asia')
ach('C jogos que faltam', '1996, 1997, 1999, 2000, 2001', 'vários',
    "Faltam 3 jogos em 1996, 64 em 1997 (rodadas 1 a 7), 1 em 1999, 10 em 2000 e 11 em 2001; a coleta diz que \"nenhuma fonte "
    "acessível tem\".",
    "A matriz de resultados da Wikipédia ru tem todos (sem data): com eles a tabela refeita fecha com a da RSSSF em 16/16 "
    "(1996), 16/18 (1997; os outros 2 são erros de digitação da RSSSF, UZB1-015), 16/16 (1999), 15/20 (2000) e 17/18 (2001). "
    "Lista em revisao/UZB1/ru_matriz_tabela.txt. | SUGESTÃO (decisão UZB1-D2): importar os jogos da matriz ru sem data, com a "
    "fonte e aviso, só nas edições onde fecha com a RSSSF; fonte: " + RU + "1997 ; mexer em: coleta/uzb-1/fontes.py (leitor da "
    "matriz ru) e importar.py.",
    RU + '1996 ; ' + RU + '1997 ; ' + RU + '1999 ; ' + RU + '2000 ; ' + RU + '2001', 'media', 'coleta-asia')
# ---------------------------------------------------------------- baixos
ach('B classificação (1997)', '1997', 'Atlaschi; Khorazm',
    "Atlaschi 34 jogos 6-2-25 (V+E+D = 33) e Khorazm 34 jogos 13-3-19 (35); a varredura acusa \"V+E+D != jogos\".",
    "Tabela da Wikipédia ru: Atlaschi 6-2-26; a matriz ru dá Khorazm 13-3-18 e Atlaschi 6-2-26 (os pontos, 42 e 20, e os gols "
    "não mudam). | SUGESTÃO: Atlaschi 26 derrotas e Khorazm 18; fonte: " + RU + "1997 ; mexer em: coleta/uzb-1/explicacoes.py "
    "TABELA_RSSSF (1997).", RU + '1997', 'baixa', 'coleta-asia')
ach('C placares sem 3ª fonte', '1994, 2002', 'Pakhtakor; Neftchi Fergana; Mash\'al Mubarek; Zarafshon Navoiy; Nasaf; Traktor Tashkent',
    "1994-10-29 Pakhtakor 2-0 Neftchi; 2002-04-06 Mash'al 0-1 Zarafshon; 2002-04-27 Nasaf 2-0 Traktor (RSSSF; os jogos fecham "
    "com a tabela da RSSSF).",
    "Matriz e tabela da Wikipédia ru: 1:1, 1:0 e 3:0 (Neftchi 21-9-0 51 pts em 1994; em 2002 o Mash'al 8º e o Zarafshon 16º). "
    "Não muda título nem rebaixamento. | SUGESTÃO: manter (a RSSSF tem jogos e tabela coerentes) até uma 3ª fonte; fonte: " +
    RU + "1994 e " + RU + "2002 ; mexer em: nada por ora.", RU + '1994 ; ' + RU + '2002', 'baixa', 'coleta-asia')
ach('B classificação (empates)', '2000, 2001, 2002, 2011, 2013, 2017', 'vários',
    "Ordem entre clubes empatados em pontos (RSSSF): 2000 Navbahor > Bukhara (65); 2001 Andijon > Bukhara (48); 2002 Surkhon > "
    "Mash'al > Andijon (33); 2011 Metallurg > Bukhara (31); 2013 Metallurg > Bukhara (33); 2017 Navbahor > Bukhara (46) e "
    "Mash'al > OKMK (44).",
    "Wikipédia ru dá a ordem contrária nos 7 casos; nenhuma das duas segue sempre o saldo ou sempre o confronto direto "
    "(revisao/UZB1/empates.txt). Não muda título, vaga nem rebaixamento. | SUGESTÃO (D-19, regulamento da época): manter a "
    "RSSSF até achar o regulamento da PFL; fonte: " + RU + "2013 ; mexer em: nada por ora.", RU + '2011 ; ' + RU + '2013',
    'baixa', 'coleta-asia')
ach('B classificação (saídas sem nota)', '1996, 1999, 2001, 2003, 2007, 2008, 2011, 2014, 2017', 'vários',
    "Saídas e permanências fora do padrão sem nota (herdado de THA1-016 e MAS1-013): 1996 Mash'al (14º) sai e 15º e 16º ficam; "
    "2001 Akademiya Tashkent (5º) sai; 2003 Kokand e Dustlik saem; 2007 Traktor e To'palang saem; 2017 Obod sai; readmitidos "
    "sem nota: 2007 Metallurg (15º), 2008 Bukhara (15º), 2011 Qizilqum (13º); sem queda: 1999 e 2014.",
    "RSSSF: oez96 \"A.S.K. Termiz and presumably DINAMO Urganch escaped relegation\"; oez02 \"Academia Toshkent were replaced by "
    "an Olympic club ... dissolved\"; oez04 \"FK Qo'qon 1912 and Do'stlik ... excluded for being unable to pay their debts\"; "
    "oez07 \"Traktor ... Withdrew; To'palang ... Withdrew\"; oez08 \"Buxoro escaped relegation due to the withdrawal of "
    "promoted\"; oez2011 \"Guliston were denied a license\"; oez2017 \"Obod withdrew after round 23\"; oez99 \"No teams were "
    "relegated\"; oez2014 \"no clubs relegated as league was extended to 16 clubs\". | SUGESTÃO: a nota de cada caso na "
    "observação da linha; fonte: " + RS + "oez04.html ; mexer em: coleta/uzb-1/importar.py classificacao() (obs_linha) e "
    "explicacoes.py.", RS + 'oez96.html ; ' + RS + 'oez04.html ; ' + RS + 'oez07.html ; ' + RS + 'oez2017.html', 'baixa',
    'coleta-asia')
ach('B punições', '2004, 2016', 'Surkhon Termez; Bukhara; Shurtan Guzar',
    "\"-3 ponto(s) na tabela (RSSSF; punição ou bônus)\" sem o motivo (herdado de THA1-017 e AUS1-010).",
    "RSSSF oez04: \"Surxon and Buxoro have 3 points deducted for non-payment of participation fees\"; oez2016 \"Sho'rtan 3 points "
    "deducted\" (sem motivo; a Wikipédia ru também só diz \"снято 3 очка\"). | SUGESTÃO: o motivo na observação (2004: taxa de "
    "participação não paga; 2016: \"motivo não informado\"); fonte: " + RS + "oez04.html ; mexer em: coleta/uzb-1/importar.py "
    "classificacao() (texto do ajuste).", RS + 'oez04.html ; ' + RS + 'oez2016.html', 'baixa', 'coleta-asia')
ach('C hora', '2009 a 2026', 'vários',
    "Hora do ogol no horário de Brasília (herdado de THA1-012): 3.046 jogos, quase todos entre 07:00 e 12:00.",
    "Lista de jogos da Wikipédia ru (hora local, UZT, UTC+5): em 1.236 jogos casados a hora local é 6 a 9 h depois (7 h em 531, "
    "8 h em 373), ex.: 2010-10-21 Lokomotiv x Qizilqum 08:30 no pacote e 14:30 na ru. | SUGESTÃO: converter para a hora local "
    "(+8 h; +7 h no horário de verão do Brasil) ou apagar; fonte: " + RU + "2012 ; mexer em: coleta/uzb-1/fontes.py ogol().",
    RU + '2012', 'baixa', 'coleta-asia')
ach('D artilheiros (que faltam)', '1995, 2000, 2024', 'Navbahor Namangan; Dustlik; Pakhtakor',
    "Sem artilheiro (menos de 95% dos gols com autor).",
    "Duas fontes iguais (D-75): 1995 Oleg Shatskikh 26 (RSSSF oez95 e ru); 2000 Jafar Irismetov 45 (RSSSF oez00 e ru); 2024 "
    "Dragan Ćeran 13 (RSSSF oez2024 e ru). De 2009 a 2021 a ru tem o artilheiro e o transfermarkt tem a lista (não conferido "
    "aqui). | SUGESTÃO: incluir os 3; fonte: " + RS + "oez00.html e " + RU + "2000 ; mexer em: coleta/uzb-1/explicacoes.py "
    "(ARTILHEIRO) e importar.py.", RS + 'oez95.html ; ' + RS + 'oez00.html ; ' + RU + '2024', 'baixa', 'coleta-asia')
ach('C datas (limite da fonte)', '1995', 'Neftchi Fergana; Bukhara',
    "Nurafshon (Bukhara) 0-3 Neftchi dado (rodada 29) com a data do Neftchi 3-1 Politotdel (28/10, rodada 24): o Neftchi tem 2 "
    "jogos no dia (varredura).",
    "Como na RSSSF oez95; a Wikipédia ru não tem datas de 1995. | SUGESTÃO: data vazia no jogo dado, com a nota (a data da "
    "rodada 29 não é conhecida); fonte: " + RS + "oez95.html ; mexer em: coleta/uzb-1/explicacoes.py.", RS + 'oez95.html',
    'baixa', 'coleta-asia')
ach('E país novo', 'todas', '',
    "País novo UZB (Uzbequistão, AFC) no paises.csv; ainda não está no banco.",
    "Precisa da bandeira e do país na carga (como AUS1-030). | SUGESTÃO: cadastrar UZB com a bandeira na carga; fonte: "
    "data/coleta/uzb-1/pacote/paises.csv ; mexer em: carregador do agente 1 (país e bandeira).",
    'data/coleta/uzb-1/pacote/paises.csv', 'baixa', 'banco-painel')
# ---------------------------------------------------------------- decisões (identidade)
ach('E clubes (Kokand)', '1992-1995, 1998-2000, 2002-2003 x 2015-2026', 'Kokand; Kokand 1912',
    "Dois clubes: \"Kokand\" (Temiryo'lchi de 1992 a 2001, \"FK Qo'qon 1912\" na RSSSF de 2002 e 2003) e \"Kokand 1912\" "
    "(2015 em diante), pela refundação (D-29 a 2).",
    "Wikipédia ru e en: um artigo só, fundado em 1912; ru: nomes \"1992-2002 Темирйулчи; 2002-2006 Коканд 1912; 2007-2008 "
    "Курувчи-Коканд 1912; 2008-2009 Бунёдкор-Коканд 1912; 2012- Коканд 1912\" e \"сезоны 2010-2011 клуб пропустил, фактически "
    "перестав существовать. В 2012 году он был возрождён\"; RSSSF oez-names \"QO'QON 1912 FK 1992-01 TEMIRYO'LCHI Qo'qon\"; a ru "
    "liga a tabela de 1992 ao artigo do Kokand 1912. | SUGESTÃO (decisão UZB1-D1 a): manter separados (refundação depois de 2 "
    "anos sem time; D-29 a 2 e o caso Pas Hamedan) e pôr a nota \"o clube atual se diz o mesmo\" nos dois; fonte: "
    "https://ru.wikipedia.org/wiki/Коканд_1912_(футбольный_клуб) ; mexer em: coleta/uzb-1/clubes_uzb.py (só a nota).",
    'https://ru.wikipedia.org/wiki/Коканд_1912_(футбольный_клуб) ; ' + RS + 'oez-names.html', 'baixa', 'coleta-asia')
ach('E clubes (Guliston)', '2000', 'Guliston; Yangiyer',
    "O \"FK Guliston\" de 2000 (e 2003) no cadastro do Guliston (Shifokor de 1993-1994), como o artigo en do Guliston.",
    "RSSSF oez99: \"FK Yangier moved to Gulistan and renamed FK Gulistan\" (o Yangiyer foi o 16º e \"No teams were relegated\"); "
    "Wikipédia en do Guliston conta 2000 como dele e diz \"In 2001 FK Guliston and FK Yangiyer merged into FK Sirdaryo\"; a ru do "
    "Guliston dá \"1994-2004 Гулистан\" sem falar do Yangiyer; a RSSSF de 2000 ainda tem um \"FK Yangiyer\" na copa. Pela D-29 a "
    "1, mudança de cidade é o mesmo clube. | SUGESTÃO (decisão UZB1-D1 c): manter no Guliston (provas divididas), com a nota "
    "da RSSSF; fonte: " + RS + "oez99.html e https://en.wikipedia.org/wiki/FK_Guliston ; mexer em: coleta/uzb-1/clubes_uzb.py.",
    RS + 'oez99.html ; https://en.wikipedia.org/wiki/FK_Guliston ; https://ru.wikipedia.org/wiki/Гулистан_(футбольный_клуб)',
    'baixa', 'coleta-asia')
# ---------------------------------------------------------------- não é erro
ach('A edições e títulos', '1992 a 2026', '',
    "Campeão, vice e 3º das 35 edições; 1992 com título dividido (Pakhtakor campeão pelo saldo, Neftchi co-campeão, vice "
    "vazio, D-07); pontos por vitória 2 até 1994 e 3 depois.",
    "Wikipédia ru (lista \"Все победители и призёры\", 1992-2025): 34/34 em campeão, vice e 3º; 1992 \"победителями стали сразу "
    "2 клуба ... Серебряные медали не вручались\"; 2026 pela tabela dos 240 jogos do transfermarkt: Neftchi 65 (saldo +40) e "
    "Pakhtakor 65 (+24), Navbahor 61. | SUGESTÃO: nada; fonte: " + RUL + " e " + TM + "2025 ; mexer em: nada.",
    RUL + ' ; ' + TM + '2025', 'baixa', 'coleta-asia', 'nao-e-erro')
ach('E clubes (identidade)', 'várias', 'MHSK; Kimyogar Olmaliq; OKMK; Surkhon Termez; Orol Nukus',
    "MHSK = \"Paxtakor-79\" de 1992; Kimyogar Olmaliq (1992) separado do OKMK; Surkhon = \"Surxon-2011\"; Orol = Turon Nukus.",
    "Wikipédia ru: MHSK \"1992 Пахтакор-79; 1993 Бинокор-Пахтакор-79; 1993-2000 МХСК\"; Kimyogar (Almalyk) existiu de 1990 a "
    "1994 e foi extinto, e o АГМК foi fundado em 2004 \"как преемник расформированных\" (sucessor depois de 10 anos: "
    "separado, D-29 a 2 e Pas Hamedan; a RSSSF oez-names liga os dois, mas não há continuidade); Surkhon: um clube desde 1968 "
    "(\"Термез\" 2010-2011); RSSSF oez99 \"Aral (Nukus) changed name to Turan (Nukus)\". | SUGESTÃO: nada; fonte: "
    "https://ru.wikipedia.org/wiki/МХСК_(футбольный_клуб) , https://ru.wikipedia.org/wiki/АГМК_(футбольный_клуб) ; mexer em: "
    "nada.", 'https://ru.wikipedia.org/wiki/МХСК_(футбольный_клуб) ; https://ru.wikipedia.org/wiki/Кимёгар_(футбольный_клуб,_Алмалык)',
    'baixa', 'coleta-asia', 'nao-e-erro')
ach('B classificação (2018)', '2018', '',
    "1º a 6º pela tabela do grupo do título e 7º a 12º pela do grupo do rebaixamento (20 jogos cada: os 10 da primeira fase "
    "entre os 6 e os 10 da segunda); a varredura acusa \"pontos fora de ordem\" (6º Bukhara 10 < 7º Nasaf 34).",
    "Wikipédia ru 2018: \"Таблица финальной группы\" e \"Группа выживания\" iguais linha a linha (Lokomotiv 14-4-2 46; Nasaf "
    "9-7-4 34; Neftchi rebaixado; Sogdiana na repescagem, fora da tabela pelo plano 2.2). É a D-74 (tabela publicada da "
    "última fase). | SUGESTÃO: nada; fonte: " + RU + "2018 ; mexer em: nada.", RU + '2018', 'baixa', 'coleta-asia',
    'nao-e-erro')
ach('C jogos dados', '1992, 1994, 1995, 2001, 2017', '',
    "24 jogos dados com 3-0 \"awd\" (1992 10, 1994 1, 1995 13; e o \"+:-\" de 2001) e os 7 do Obod em 2017 sem placar (vencedor "
    "na observação).",
    "RSSSF: \"3-0 [awarded]\" (1992, 1994, 1995) e \"awarded 0-0 loss to Obod\" (2017); as tabelas da RSSSF e da ru contam os "
    "jogos sem os gols (D-15); a matriz ru de 1992 dá \"+:-\". O transfermarkt põe 3-0 no Obod. | SUGESTÃO: nada; fonte: " + RS +
    "oez92.html e " + RS + "oez2017.html ; mexer em: nada.", RS + 'oez92.html ; ' + RS + 'oez2017.html', 'baixa',
    'coleta-asia', 'nao-e-erro')
ach('C placares (amostra)', '1992 a 2026', '',
    "7.806 jogos com placar.",
    "Conferidos com a matriz da Wikipédia ru (1992-2026, menos 2018-2019) e o calendário do transfermarkt (2007-2026): 7.733 "
    "iguais (1990s 1.949/1.950, 2000s 2.455/2.469, 2010s 1.939/1.997, 2020s 1.390/1.390); as diferenças são os achados acima, o "
    "0:0 provisório do transfermarkt em 2016 e erros da ru (revisao/UZB1/amostra.txt, comparar_tm.txt, comparar_ru.txt). As "
    "correções do explicacoes.py conferem: o \"0.2\" de 2001 (ru 0:2), os 4 placares de 2009 (ru e transfermarkt) e os 4 "
    "mandos de 2017 e 2019 (transfermarkt). | SUGESTÃO: nada; fonte: " + TM + "2019 ; mexer em: nada.", TM + '2019 ; ' + RU +
    '2009', 'baixa', 'coleta-asia', 'nao-e-erro')

out = sys.argv[1]
with open(out, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
                'quem_corrige', 'situacao'])
    for i, a in enumerate(A, 1):
        w.writerow(['UZB1-%03d' % i, C] + a)
print(len(A), 'linhas')
