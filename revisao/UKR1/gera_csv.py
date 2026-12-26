"""Revisão UKR1: grava SCRATCH/RC6/achados_UKR1.csv (1ª revisão da ukr-1, 25/12/2026). Uso (raiz): python -I revisao/UKR1/gera_csv.py <SCRATCH/RC6>"""
import csv, sys
CAB = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
R = 'https://www.rsssf.org/tableso/'
UK = 'https://uk.wikipedia.org/wiki/'
TM = 'https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/UKR1/saison_id/'
L = [
    ('UKR1-001', 'B rebaixados', '2002/03; 2012/13; 2013/14; 2015/16; 2020/21',
     'Oleksandriya; Kryvbas Kryvyi Rih; Sevastopol; Metalist Kharkiv; Hoverla Uzhhorod; Olimpik Donetsk',
     'situacao "rebaixado" em 6 clubes que não caíram em campo: 2002/03 Oleksandriya (13º), 2012/13 Kryvbas (7º), '
     '2013/14 Sevastopol (9º), 2015/16 Metalist (10º) e Hoverla (13º, acima da linha), 2020/21 Olimpik (13º). É a regra '
     '"rebaixado = ausente na temporada seguinte" sem o motivo (o NAO_REBAIXADOS só tem 8 casos)',
     'RSSSF: 2002/03 "[*3] after the season FC Olexandria went bankrupt" (caíram Metalurh Zaporizhzhia, 15º, e Metalist, 16º); '
     '2012/13 Kryvbas 7º "Expelled ... after the team failed attestation"; 2013/14 só o Tavriya "Relegated" (o Sevastopol, 9º, '
     'acabou com a anexação da Crimeia; na uk "Вибули: Таврія"); 2015/16 "[*] Metalist Kharkiv and Hoverla Uzhhorod have not '
     'obtained a license for 2016-17 and will sit out the season" (a linha de queda fica abaixo do 13º; só o Metalurh, 14º, '
     'expulso); 2020/21 Olimpik 13º "Withdrew" ("after the season, Olimpik Donets\'k withdrew; because of that, FC Mynaj were '
     'reinstated") | SUGESTÃO: tirar o "rebaixado" dos 6 e pôr "não caiu: <motivo>" (falência; expulso por não obter o '
     'atestado; dissolvido com a anexação da Crimeia; sem licença para 2016/17; desistiu), como a coleta já faz com o Metalurh '
     'Zaporizhzhia 2015/16 e o Rukh 2025/26 (D-18); fonte: ' + R + 'oekr03.html, oekr2013.html, oekr2014.html, oekr2016.html, '
     'oekr2021.html; ' + UK + "Чемпіонат_України_з_футболу_2012—2013:_Прем'єр-ліга (quadro: \"Вибули: Кривбас (не отримав "
     'атестата)"); mexer em: coleta/ukr-1/importar.py, NAO_REBAIXADOS (e a regra que marca "rebaixado" quem não está na '
     'seguinte: só com o motivo na fonte)',
     R + 'oekr2013.html ; ' + R + 'oekr2014.html ; ' + R + 'oekr2016.html ; ' + R + 'oekr2021.html ; ' + R + 'oekr03.html',
     'alta', 'coleta-europa', 'aberto'),
    ('UKR1-002', 'B rebaixados (nota)', '2002/03; 2012/13; 2020/21', 'Metalurh Zaporizhzhia; Hoverla Uzhhorod; Mynai',
     'sem marca e sem observação: 2002/03 Metalurh Zaporizhzhia (15º), 2012/13 Hoverla (15º) e Metalurh Zaporizhzhia (16º), '
     '2020/21 Mynai (14º), todos na zona de queda e readmitidos',
     'RSSSF 2012/13: "[*2] Hoverla Uzhhorod were to be relegated but due to the expulsion of Kryvbas ... allowed to remain"; '
     '"[*3] Metalurh Zaporizhzhja were to be relegated, but as Stal\' Alchevs\'k ... refused promotion, Metalurh was allowed to '
     'remain"; 2003/04 "[*1] Metalurh Zaporizhzhja finished 15th and were relegated in 2003, but ..."; 2020/21 "FC Mynaj were '
     'reinstated" | SUGESTÃO: observação "rebaixado em campo, readmitido (<motivo>)", sem a marca (D-18 d); fonte: ' + R +
     'oekr2013.html, oekr04.html, oekr2021.html; mexer em: coleta/ukr-1/importar.py (observação da linha da classificação, '
     'como OBS_LINHA do mkd-1)',
     R + 'oekr2013.html ; ' + R + 'oekr04.html ; ' + R + 'oekr2021.html', 'baixa', 'coleta-europa', 'aberto'),
    ('UKR1-003', 'C jogos (desempate)', '2005/06', 'Shakhtar Donetsk; Dynamo Kyiv',
     'falta o jogo extra pelo título: o pacote tem só os 240 jogos da liga; Shakhtar e Dynamo empatados com 75 pontos, e o '
     'Shakhtar 1º sem o jogo que decidiu',
     'RSSSF 2005/06: "1.Shakhtar ... 75 Championship Playoff / Dynamo Kyiv ... 75 Championship Playoff" e "Golden Match for '
     'Championship [May 14, Kryvyj Rih] Shakhtar Donets\'k 2-1 Dynamo Kyiv [aet]" | SUGESTÃO: fase "Desempate" com o jogo '
     '(14/05/2006, Kryvyi Rih, Shakhtar 2-1 Dynamo na prorrogação), fora dos números da classificação, como os desempates de '
     '2002 e 2004 da blr-1 e de 1964 e 1970 da urs-1; fonte: ' + R + 'oekr06.html; mexer em: coleta/ukr-1/importar.py, '
     'EXTRAS_OGOL (vazio; na blr-1 é o mesmo dicionário) e fases.csv',
     R + 'oekr06.html', 'media', 'coleta-europa', 'aberto'),
    ('UKR1-004', 'C jogos (tribunal)', '2007/08', 'Metalist Kharkiv; Karpaty Lviv',
     'Metalist 4-0 Karpaty (19/04/2008, 26ª rodada) como jogo normal; Metalist 30 19-6-5 51-27 63 e Karpaty 29-41; a '
     'classificação só tem a observação "perdeu a medalha de bronze por decisão do CAS"',
     'Wikipédia uk 2007/08: o jogo "(4:0) анульований" pela comissão disciplinar da FFU (09/08/2010) e pelo CAS (02/08/2013), '
     'derrota para os dois ("−:−" na matriz); tabela Metalist 30 18-6-6 47-27 60 e Karpaty 29-37 33; "Металіст" позбавлена '
     'бронзових медалей | SUGESTÃO: derrota para os dois, sem placar, com o 4-0 de campo na observação (D-20 b; como o '
     'Shakhtyor x Belshina de 2022 da blr-1); a ordem não muda (Metalist 60, Dnipro 59), o 3º fica com a nota do bronze '
     'cassado; fonte: ' + UK + 'Чемпіонат_України_з_футболу_2007—2008:_вища_ліга; mexer em: coleta/ukr-1/importar.py, '
     'DERROTA_DOIS (vazio)',
     UK + 'Чемпіонат_України_з_футболу_2007—2008:_вища_ліга', 'media', 'coleta-europa', 'aberto'),
    ('UKR1-005', 'C datas', '1995/96 a 2005/06; 2024/25', '(106 jogos)',
     'datas do ogol erradas: 106 jogos com 2 dias ou mais de diferença em que o transfermarkt e a RSSSF dão a mesma outra data '
     '(1995/96 9, 1996/97 3, 1997/98 9, 1998/99 31, 1999/00 15, 2000/01 13, 2001/02 14, 2002/03 7, 2003/04 3, 2005/06 2): o '
     'jogo adiado fica com a data da rodada (ex.: 1995/96 Nyva Ternopil x Dynamo Kyiv 06/08/1995, jogado em 16/11). Mais: '
     '2005/06 com 3 jogos em julho de 2006, depois do fim da temporada (Stal Alchevsk x Metalist 22/07, Vorskla x Arsenal '
     '23/07, Dnipro x Metalurh Donetsk 26/07); 2024/25 Vorskla x Polissya em 11/04/2025 e Polissya x Vorskla (9ª rodada) em '
     '13/04/2025',
     'transfermarkt + RSSSF (as rodadas com data e os adiados com a data na linha, "[November 16]"): a lista está em '
     'revisao/UKR1/datas_erradas.txt (e desempate_rsssf.txt). 2005/06: RSSSF 19/09/2005 (Dnipro x Metalurh D) e 30/10/2005 '
     '(Vorskla x Arsenal); 2024/25: Polissya 2-1 Vorskla em 06/10/2024 e Vorskla 0-2 Polissya em 13/04/2025. Com 1 dia de '
     'diferença (318), a RSSSF fica com o tm em 108 e com o pacote em 70: não é sistemático | SUGESTÃO: a data do tm e da RSSSF '
     'quando as duas concordam (regra "2 fontes contra 1", como na blr-1); fonte: ' + TM + '1998 e ' + R + 'oekr99.html; mexer '
     'em: coleta/ukr-1/importar.py, CORRIGE_OGOL (vazio) ou uma leitura das rodadas da RSSSF (rodadas_rsssf da blr-1)',
     TM + '<ano> ; ' + R + 'oekr96.html ... oekr06.html ; ' + R + 'oekr2025.html', 'media', 'coleta-europa', 'aberto'),
    ('UKR1-006', 'C jogos (tribunal)', '2012/13', 'Zorya Luhansk; Dnipro',
     'Zorya 3-0 Dnipro (20/10/2012) como jogo normal; a observação diz "placar da matriz da Wikipédia; o ogol dá 3-2"',
     'RSSSF 2012/13: "Zorja Luhans\'k awd Dnipro Dnipropetrovs\'k [awarded 3-0; Dnipro due to fielding 8 foreign players]"; o '
     'transfermarkt dá 3-2 (o placar de campo) | SUGESTÃO: resultado_especial "awd" (3-0 dado ao Zorya) e a observação "3-2 '
     'em campo; o Dnipro escalou 8 estrangeiros"; fonte: ' + R + 'oekr2013.html; mexer em: coleta/ukr-1/importar.py, DECIDIDOS',
     R + 'oekr2013.html', 'media', 'coleta-europa', 'aberto'),
    ('UKR1-007', 'C mando (fontes divididas)', '2009/10; 2014/15', 'Shakhtar Donetsk x Zorya Luhansk; Mariupol x Volyn, Chornomorets, Dynamo',
     'mando dos 8 jogos como o ogol e as matrizes en e uk: 2009/10 Shakhtar 3-1 Zorya (31/08/2009) e Zorya 0-2 Shakhtar '
     '(20/03/2010); 2014/15 Mariupol 1-2 Volyn (26/07), 3-3 Chornomorets (04/08), 1-4 Dynamo (17/08) e a volta',
     'transfermarkt e RSSSF, com as datas, dão o outro mando nos dois jogos de cada par (2009/10 Zorya 1-3 Shakhtar em 31/08 '
     'e Shakhtar 2-0 Zorya em 20/03; 2014/15 Volyn 2-1 Illichivets em 26/07 ...). Em 2014 o Illichivets trocou jogos de casa '
     'por causa da guerra | SUGESTÃO: não mexer sem uma 4ª fonte (site da UPL ou dos clubes); se ela confirmar o tm e a '
     'RSSSF, inverter o mando dos 8 jogos; fonte: ' + TM + '2009 e 2014; ' + R + 'oekr2010.html, oekr2015.html; mexer em: '
     'coleta/ukr-1/importar.py, CORRIGE_MANDO',
     TM + '2009 ; ' + TM + '2014 ; ' + R + 'oekr2010.html ; ' + R + 'oekr2015.html', 'baixa', 'coleta-europa', 'aberto'),
    ('UKR1-008', 'C datas (fonte nova)', '2013/14', 'Arsenal Kyiv',
     'os 14 jogos anulados do Arsenal Kyiv sem data ("o ogol não os tem")',
     'o transfermarkt tem os 14, com a data e o placar de campo igual ao da observação (ex.: Dnipro 3-0 Arsenal 13/07/2013, '
     'Arsenal 0-2 Dynamo 20/10/2013) | SUGESTÃO: a data do tm nos 14; fonte: ' + TM + '2013; mexer em: coleta/ukr-1/importar.py '
     '(os n/p do Arsenal, EXCLUIDO)', TM + '2013', 'baixa', 'coleta-europa', 'aberto'),
    ('UKR1-009', 'A edição sem campeão (nota)', '2021/22', '',
     'edicoes.csv de 2021/22 sem observação (campeão e vice vazios, como manda a D-31, mas a edição não diz por quê; a nota '
     'só está no relatório e na linha do Desna e do Mariupol)',
     'RSSSF 2021/22: "Table at abandonment"; uk: "Чемпіон: не визначено" | SUGESTÃO: observação da edição "interrompida '
     'depois da 18ª rodada pela invasão russa (24/02/2022): sem campeão e sem rebaixamento" (D-31: "só a nota da edição"), como '
     'o SEM_CAMPEAO da blr-1; fonte: ' + R + 'oekr2022.html; mexer em: coleta/ukr-1/importar.py (texto de EXPLICACOES["2021/22"] '
     'também no edicoes.csv)', R + 'oekr2022.html', 'baixa', 'coleta-europa', 'aberto'),
    ('UKR1-010', 'E clubes (cidade da época)', '2014/15 a 2025/26', 'Shakhtar Donetsk; Zorya Luhansk; Olimpik Donetsk; Stal Kamianske',
     'um cadastro só para cada clube (certo pela D-29 a 1), com a cidade de origem e sem a cidade em que jogou depois de 2014',
     'RSSSF 2015/16 e 2020/21: "Due to on going conflict in the Donbass region teams from that area are based in different '
     'cites: Shakhtar Donetsk - Arena Lviv, Lviv / Metallist Stadium, Kharkiv; Olimpik Donetsk - Bannikov Stadium, Kyiv; Zorya '
     'Luhansk - Slavutych-Arena, Zaporizhzhja; Stal\' Dniprodzerzhins\'k - Meteor Stadium, Dnipropetrovs\'k" | SUGESTÃO: a '
     'cidade de cada época na observação do clube (D-29 a 1); fonte: ' + R + 'oekr2016.html, oekr2021.html, oekr2022.html; '
     'mexer em: coleta/comum-europa/clubes_ukr.py (observação do clube)',
     R + 'oekr2016.html ; ' + R + 'oekr2021.html', 'baixa', 'coleta-europa', 'aberto'),
    ('UKR1-011', 'E clubes (identidade)', '2022/23 a 2025/26', 'Karpaty Lviv; Metalist Kharkiv; Obolon Kyiv',
     'três clubes refundados no mesmo cadastro do antigo, porque o artigo da Wikipédia en é um só (identidade 1): o Karpaty de '
     '2024/25 e 2025/26 com o de 1992 a 2019/20; o Metalist de 2022/23 (fundado em 2019) com o de 1925 (até 2015/16); o Obolon '
     'de 2024/25 e 2025/26 (o ex-Obolon-Brovar, de 2013; outro código no ogol, 84680) com o de 2002/03 a 2011/12 (código 2158)',
     'a Wikipédia uk (a língua do país) tem artigos separados: "Карпати (Львів, 2020)", "Металіст (футбольний клуб, 2019)" e '
     '"Оболонь (футбольний клуб, 2013)" x "Оболонь (футбольний клуб, 1992)" (links das tabelas das temporadas); a D-29 a 2 diz '
     'que refundação é outro clube | SUGESTÃO: pergunta UKR1-D1 (rec.: separar os três); fonte: ' + UK + 'Карпати_(Львів,_2020) ; ' +
     UK + 'Металіст_(футбольний_клуб,_2019) ; ' + UK + 'Оболонь_(футбольний_клуб,_2013); mexer em: '
     'coleta/comum-europa/clubes_ukr.py (CLUBES, LINKS, OGOL e a regra por temporada) e a urs-1 não muda',
     UK + 'Карпати_(Львів,_2020) ; ' + UK + 'Оболонь_(футбольний_клуб,_1992)', 'media', 'coleta-europa', 'aberto'),
    ('UKR1-012', 'F banco (hora)', 'todas', '',
     'o banco local tem a ukr-1 igual ao pacote em edições, jogos (data, clubes, placar), classificação e clubes, mas com a '
     'hora antiga (de Brasília): 4.740 jogos com a hora diferente da do pacote 3890fc58',
     'docs/coleta/pedidos-europa.md, "Pendências da Europa, hora local (PE-T1) — 24/12/2026": a hora passou a ser a local e os '
     'pacotes "pedem recarga" | SUGESTÃO: recarregar a ukr-1 no banco (revisao/UKR1/pacote_banco.py confere); mexer em: '
     'futebol/carregar_pacotes.py (só a recarga)', 'revisao/UKR1/pacote_banco.txt', 'baixa', 'banco-painel', 'aberto'),
    ('UKR1-013', 'A campeões e vices', 'todas', '',
     '34 campeões e 34 vices (2021/22 sem os dois)',
     'iguais aos do quadro e da tabela das 35 páginas de temporada da Wikipédia uk (fonte que a coleta não usou); 2025/26 '
     'também pela tabela recalculada com os jogos do transfermarkt (Shakhtar 72, LNZ 60)', UK + "Чемпіонат_України_з_футболу_2025—2026:_Прем'єр-ліга",
     'baixa', 'coleta-europa', 'nao-e-erro'),
    ('UKR1-014', 'D artilheiros', 'todas', '',
     '35 artilheiros (38 linhas) de uma fonte só (a lista da Wikipédia en)',
     'iguais aos da tabela "Найкращі бомбардири" da Wikipédia uk (e às páginas de 2021/22 e 2025/26): a D-75 fica atendida '
     '(revisao/UKR1/artilheiros.txt)', UK + 'Чемпіонат_України_з_футболу', 'baixa', 'coleta-europa', 'nao-e-erro'),
]
with open(sys.argv[1] + '/achados_UKR1.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for i, item, ed, cl, painel, fonte_diz, fonte, grav, quem, sit in L:
        w.writerow([i, 'ukr-1', item, ed, cl, painel, fonte_diz, fonte, grav, quem, sit])
print(len(L))
