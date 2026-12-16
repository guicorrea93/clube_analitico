"""Revisão CRO1: grava <pasta>/achados_CRO1.csv. Uso (raiz): python -I revisao/CRO1/gera_csv.py <pasta RC6 do scratchpad>"""
import csv
import sys

H = 'https://hnl.hr/povijest/rezultati-i-poretci/?sid='
HR = 'https://hr.wikipedia.org/wiki/1._HNL_'
TM = 'https://www.transfermarkt.com/1-hnl/gesamtspielplan/wettbewerb/KR1/saison_id/'
L = [
    ('B classificação (temporadas com fases)', '1995/96; 1997/98; 1998/99', 'todos',
     'classificação final mistura as fases: J/V/E/D/GP/GC somam fase regular + grupo final (32 ou 36 jogos) e os pontos são '
     'os do grupo final, com ajuste_pontos de -8 a -42 (1995/96 Dinamo Zagreb 32 j, 26 pts, ajuste -42; 1997/98 Dinamo 32 j, '
     '49 pts, -24; 1998/99 Dinamo 32 j, 45 pts, -26). No painel local aparece "26 (-42)" como se fosse punição (print '
     'SCRATCH/RC6/CRO1/c9596.png)',
     'a tabela oficial publicada da última fase é a do grupo: 1995/96 Liga za prvaka (Croatia 10 j 7-0-3 28-14 26 pts) e '
     'Liga za "A" (Šibenik 14 j 8-0-6 19-15 28...); 1997/98 Liga za prvaka (Croatia 10 j 7-3-0 28-10 49) e Liga za ostanak; '
     '1998/99 idem (Croatia 10 j 5-3-2 11-6 45). Mesmo caso do HUN1-001; regra D-74 A (tabela publicada da última fase) | '
     'SUGESTÃO: nas 3 temporadas (METADE), classificação final = tabelas da última fase (grupo do título, depois grupo de '
     'rebaixamento / Liga za "A"), com J/V/E/D/GP/GC só dos jogos do grupo e o bônus como ajuste POSITIVO (1995/96: 5 a 1 no '
     'grupo do título, 7 a 1 na Liga za "A", 1 aos dois da liga B; 1997/98 e 1998/99: metade dos pontos da fase regular, '
     'arredondada para cima, ex. Croatia +25 em 1997/98 e +27 em 1998/99), observação "pontos levados da fase regular" (não '
     '"punição"); posições e pontos não mudam (já batem com a oficial); fonte: ' + H + '5 , ' + H + '7 , ' + H + '8 , ' + HR +
     '1997./98. ; mexer em: coleta/cro-1/importar.py, montagem de classificacao_final (laço "for pos, c in enumerate(ordem, '
     '1)", ~l.1283: numeros[c] e aj = oficial[c] - p quando t in METADE)',
     H + '5 ; ' + H + '7 ; ' + H + '8', 'alta'),
    ('B classificação (desempate)', '2005/06; 2009/10; 2010/11; 2011/12', 'NK Zagreb; Cibalia; Karlovac; Osijek; Šibenik',
     'empatados em pontos ordenados pelo saldo geral (como a Wikipédia en e a RSSSF): 2005/06 9º Cibalia, 10º NK Zagreb (37); '
     '2009/10 5º Osijek, 6º Karlovac (47); 2010/11 12º Šibenik, 13º NK Zagreb (35); 2011/12 5º Cibalia, 6º NK Zagreb (45). '
     'fases.csv dá "pontos, saldo de gols" e o relatório diz que "nas outras posições vale o saldo de gols"',
     'a tabela oficial da liga (hnl.hr) e a Wikipédia hr (que cita a hnl.hr) põem pelo confronto direto: 2005/06 9º NK Zagreb, '
     '10º Cibalia (confronto 5-5 pts, 3-3, NK Zagreb 2 gols fora x 0); 2009/10 5º Karlovac (confronto 6-0), 6º Osijek; 2010/11 '
     '12º NK Zagreb (4-1), 13º Šibenik; 2011/12 5º NK Zagreb (4-1), 6º Cibalia. Nas outras 44 igualdades a ordem oficial não '
     'segue uma regra só (revisao/CRO1/desempate.txt: 11 só confronto, 10 só saldo, 27 os dois) | SUGESTÃO: nas 4 temporadas, '
     'a ordem da tabela oficial da hnl.hr (= Wikipédia hr), critério "pontos, confronto direto, saldo de gols"; tirar do '
     'relatório de 2009/10 a frase "nas outras posições vale o saldo de gols"; fonte: ' + H + '15 , ' + H + '19 , ' + H +
     '20 , ' + H + '21 ; mexer em: coleta/cro-1/importar.py, dicionário novo de ordem oficial por temporada (ex.: '
     'ORDEM_OFICIAL = {"2009/10": [..., "Karlovac", "Osijek", ...]}) aplicado depois de ordenar(); e EXPLICACOES["2009/10"]',
     H + '15 ; ' + H + '19 ; ' + H + '20 ; ' + H + '21 ; ' + HR + '2009./10.', 'alta'),
    ('C jogos (placar)', '1992/93', 'Cibalia; Varaždin',
     '1992-09-13 Cibalia 2-1 Varaždin (4ª rodada) e 1993-03-28 Varaždin 2-2 Cibalia (19ª), do ogol (8673388, 8673503); o '
     'relatório só anota que a matriz da Wikipédia discorda (as tabelas não decidem: mesmos pontos e gols)',
     'hnl.hr: 13.09.1992 Cibalia 2:2 Varteks e 28.03.1993 Varteks 1:2 Cibalia; a Wikipédia hr (4. kolo e 19. kolo) e a matriz '
     'da Wikipédia en dizem o mesmo (3 fontes contra o ogol) | SUGESTÃO: 1992-09-13 Cibalia 2-2 Varaždin; 1993-03-28 Varaždin '
     '1-2 Cibalia; fonte: ' + H + '2 ; mexer em: coleta/cro-1/importar.py, CORRIGE_OGOL (ids 8673388 e 8673503)',
     H + '2 ; ' + HR + '1992./93.', 'media'),
    ('C jogos (mando)', '1995/96', 'Dinamo Zagreb; Cibalia',
     '1995-08-18 Cibalia 0-3 Dinamo Zagreb (2ª rodada) e 1995-11-05 Dinamo Zagreb 2-2 Cibalia (13ª): mando do ogol e da '
     'RSSSF (decisão da coleta em EXPLICACOES["1995/96"]: o jogo de agosto foi em Zagreb e o de novembro em Vinkovci)',
     'a liga (hnl.hr) e a Wikipédia hr dão 20.08.1995 Croatia 3:0 Cibalia (2. kolo) e 05.11.1995 Cibalia 2:2 Croatia (13. '
     'kolo); a matriz da Wikipédia en também. Regra da coleta Europa vinda da hun-1 (HUN1-007): mando invertido com o mesmo '
     'placar fica com a matriz contra o ogol; aqui a fonte oficial confirma | SUGESTÃO: Dinamo Zagreb 3-0 Cibalia (agosto) e '
     'Cibalia 2-2 Dinamo Zagreb (05/11), com a observação "mando nominal do Cibalia na RSSSF"; a data de agosto: ogol 18/08, '
     'hnl.hr e hr 20/08 (data da rodada), sem 3ª fonte; fonte: ' + H + '5 ; mexer em: coleta/cro-1/importar.py, '
     'EXPLICACOES["1995/96"] e correção de mando (ids do ogol 8672605 e 8672672). Pergunta CRO1-D2',
     H + '5 ; ' + HR + '1995./96.', 'media'),
    ('C jogos (mando e data trocados)', '2009/10', 'Lokomotiva Zagreb; Varaždin',
     '2009-08-08 (3ª rodada) Lokomotiva Zagreb 2-0 Varaždin ("placar da matriz da Wikipédia; o ogol dá 1-2") e 2010-02-25 '
     '(18ª) Varaždin 2-1 Lokomotiva Zagreb: os placares de cada mando estão certos, mas cada um está na data e na rodada do '
     'outro jogo',
     'hnl.hr, transfermarkt e Wikipédia hr: 08.08.2009 (3. kolo) Varteks 2:1 Lokomotiva; 25.02.2010 (transfermarkt; hnl.hr '
     '27.02, data da rodada) (18. kolo) Lokomotiva 2:0 Varteks. O ogol tinha o mando invertido (Lokomotiva 1-2 Varaždin = '
     'Varaždin 2-1 Lokomotiva); a correção trocou o placar em vez do mando | SUGESTÃO: 2009-08-08 Varaždin 2-1 Lokomotiva '
     'Zagreb (rodada 3); 2010-02-25 Lokomotiva Zagreb 2-0 Varaždin (rodada 18); no código, antes de trocar o placar pelo da '
     'matriz, testar o par invertido com o mesmo placar (HUN1-007); fonte: ' + H + '19 , ' + TM + '2009 ; mexer em: '
     'coleta/cro-1/importar.py, bloco "ogol x matriz da Wikipédia" (~l.880-946) e CORRIGE_OGOL (ids 836103 e 836223)',
     H + '19 ; ' + TM + '2009', 'media'),
    ('C jogos (datas)', '2005/06 a 2025/26', 'vários (17 jogos)',
     'datas do ogol: 2005/06 Inter Zaprešić x Istra 1961 2006-04-14, Inter Zaprešić x NK Zagreb 2006-04-21; 2008/09 Rijeka x '
     'Dinamo Zagreb 2008-10-26; 2011/12 Varaždin x Istra 1961 e Šibenik x Zadar 2011-08-21; 2013/14 Slaven Belupo x Osijek e '
     'Rijeka x Zadar 2014-04-16; 2017/18 Cibalia x Istra 1961 2017-11-07, Rudeš x Istra 1961 2018-03-31, Osijek x Slaven '
     'Belupo 2018-03-31, Rudeš x Hajduk Split 2018-05-05, Lokomotiva x Dinamo 2018-05-09; 2018/19 Inter Zaprešić x Rudeš '
     '2018-09-01, Slaven Belupo x Lokomotiva 2018-09-15, Lokomotiva x Slaven Belupo 2018-12-01; 2019/20 Osijek x Varaždin '
     '(2012) 2019-09-14; 2025/26 Varaždin (2012) x Gorica 2025-08-02',
     'transfermarkt e hnl.hr concordam entre si: 2006-04-15, 2006-04-22; 2008-11-19 (transfermarkt e RSSSF; a hnl.hr dá a '
     'data da rodada); 2011-08-20 (2); 2014-04-15 (2); 2017-11-04, 2018-03-29, 2018-03-30, 2018-05-06, 2018-05-08; '
     '2018-08-31, 2018-09-16, 2018-11-30; 2019-09-15; 2025-08-04. Em vários a RSSSF da coleta também (o relatório lista '
     '"datas do ogol diferentes da RSSSF; ficam as do ogol"). Lista: revisao/CRO1/comparar_tm.txt | SUGESTÃO: as 17 datas '
     'acima; a data do ogol só fica quando uma 2ª fonte concorda; fonte: ' + TM + '<ano> e ' + H + '<n> ; mexer em: '
     'coleta/cro-1/importar.py, CORRIGE_OGOL (pelo id do ogol) ou regra de 2 contra 1 no bloco das datas da RSSSF',
     TM + '2017 ; ' + H + '27 ; revisao/CRO1/comparar_tm.txt', 'media'),
    ('C jogos (datas, pendência da coleta)', '1995/96',
     'Rijeka; Marsonia; Cibalia; Inter Zaprešić; Segesta; Šibenik; Suhopolje; Istra',
     'as rodadas 8 e 9 do play-off da liga A ("Grupo de rebaixamento") têm a mesma data, 1996-04-28 (8 avisos "clube 2 jogos '
     'no mesmo dia" na varredura); a coleta deixou aberto sem 3ª fonte',
     'hnl.hr: 8. kolo da Liga za "A" em 24.04.1996 (Rijeka 2:1 Marsonia, Cibalia 0:0 Inker, Segesta 2:1 Šibenik, Mladost 127 '
     '3:1 Istra) e 9. kolo em 28.04.1996; a Wikipédia hr dá a 8ª em 23.04.1996 e a 9ª em 28.04 | SUGESTÃO: os 4 jogos da 8ª '
     'rodada em 1996-04-24 (oficial), observação "Wikipédia hr: 23/04"; fonte: ' + H + '5 , ' + HR + '1995./96. ; mexer em: '
     'coleta/cro-1/importar.py, EXPLICACOES["1995/96"] e CORRIGE_OGOL (os 4 ids)',
     H + '5', 'media'),
    ('C jogos (rodada)', '2016/17; 2023/24; 2024/25; 2025/26',
     'Cibalia/Istra 1961; Osijek/Rudeš; Lokomotiva/Šibenik; Gorica/Hajduk/Vukovar 1991/Varaždin (2012)',
     'rodada trocada entre dois jogos do mesmo par em 12 jogos: 2016/17 Cibalia x Istra 1961 (2017-03-12) rodada 33 e Istra x '
     'Cibalia (2017-05-12) 24; 2023/24 Osijek x Rudeš (2024-01-27) 29 e Rudeš x Osijek (2024-04-05) 20; 2024/25 Lokomotiva x '
     'Šibenik (2024-08-23) 13 e Šibenik x Lokomotiva (2024-11-08) 4; 2025/26 Hajduk x Gorica (2025-08-10) 11, Gorica x Hajduk '
     '(2025-10-24) 2, Vukovar 1991 x Gorica (2025-08-22) 13, Gorica x Vukovar (2025-11-07) 4, Gorica x Varaždin (2026-01-26) '
     '28, Varaždin x Gorica (2026-04-03) 19. A classificação rodada a rodada conta o jogo na rodada errada',
     'transfermarkt (rodada de cada jogo) e a ordem das datas da hnl.hr: rodadas 24 e 33; 20 e 29; 4 e 13; 2 e 11, 4 e 13, 19 '
     'e 28 (o oposto do pacote). São jogos em que os clubes inverteram o mando do calendário; o ogol guarda a rodada do '
     'calendário original. Nos outros 6.178 jogos com referência a rodada bate | SUGESTÃO: rodada pelo transfermarkt (ordem '
     'das datas) nesses 12; fonte: ' + TM + '2025 ; mexer em: coleta/cro-1/importar.py, carregar_ogol (rodada) ou '
     'CORRIGE_OGOL com a rodada. Lista: revisao/CRO1/rodadas.txt',
     TM + '2025 ; revisao/CRO1/rodadas.txt', 'baixa'),
    ('D artilheiros', '2012/13', 'Rijeka (Leon Benko)', 'Leon Benko 19 gols (RSSSF, kroatops)',
     'Wikipédia en ("Leon Benko (18 goals)"), Wikipédia hr ("18 golova") e transfermarkt (18 gols em 30 jogos): 18 | '
     'SUGESTÃO: 18; fonte: https://www.transfermarkt.com/1-hnl/torschuetzenliste/wettbewerb/KR1/saison_id/2012 ; mexer em: '
     'coleta/cro-1/importar.py, artilheiros() (correção por temporada, com a fonte)',
     'https://www.transfermarkt.com/1-hnl/torschuetzenliste/wettbewerb/KR1/saison_id/2012 ; ' + HR + '2012./13.', 'media'),
    ('D artilheiros', '1997/98', 'NK Zagreb (Mate Baturina)', 'Mate Baturina 18 gols (RSSSF)',
     'Wikipédia en: "Mate Baturina (19)"; a Wikipédia hr não traz o artilheiro dessa temporada e o transfermarkt não tem a liga '
     'antes de 2004/05 | SUGESTÃO: confirmar com uma 3ª fonte (almanaque da HNS; hrnogomet.com não respondeu em 16/12); até '
     'lá, observação "Wikipédia en: 19"; mexer em: coleta/cro-1/importar.py, artilheiros()',
     'https://en.wikipedia.org/wiki/1997%E2%80%9398_Prva_HNL', 'baixa'),
    ('D artilheiros (nomes)', 'todas', 'vários',
     'nomes sem acento, da RSSSF: Goran Vlaovic, Robert Spehar, Igor Cvitanovic, Josko Popovic, Tomo Sokota, Ivica Olic, Ivan '
     'Bosnjak, Zelimir Terkes, Mario Mandzukic, Ivan Krstanovic, Fatos Beciraj, Duje Cop, Andrej Kramaric, Marko Futacs, Mijo '
     'Caktas, Antonio Mirko Colak, Mirko Maric, Ramon Mierez, Eduardo Da Silva, El Arabi Soudani',
     'Wikipédias hr e en: Goran Vlaović, Robert Špehar, Igor Cvitanović, Joško Popović, Tomislav Šokota, Ivica Olić, Ivan '
     'Bošnjak, Želimir Terkeš, Mario Mandžukić, Ivan Krstanović, Fatos Bećiraj, Duje Čop, Andrej Kramarić, Márkó Futács, Mijo '
     'Caktaš, Antonio-Mirko Čolak, Mirko Marić, Ramón Miérez, Eduardo da Silva, El Arabi Hilal Soudani | SUGESTÃO: grafia da '
     'Wikipédia (caixa "league topscorer" da en, já baixada pela coleta); mexer em: coleta/cro-1/importar.py, artilheiros() '
     '(dicionário de grafias)',
     'data/coleta/cro-1/wikipedia/ (caixa "league topscorer"); Wikipédia hr ("najbolji strijelac")', 'baixa'),
    ('B classificação (clube excluído)', '2011/12', 'Varaždin',
     '16º Varaždin 30 j, 2-3-25, 16-70, 8 pts (os 8 jogos dados 3-0 aos adversários contam para ele, como na RSSSF); a '
     'observação não diz que a tabela oficial é outra',
     'hnl.hr e Wikipédia hr: "VARAŽDIN (-1) *" 24 j, 2-3-19, 16-52, 8 pts (só os jogados; os 3-0 contam só para os '
     'adversários) | SUGESTÃO: manter os 30 jogos (fecham com os jogos do pacote) e pôr na observação "tabela oficial: 24 j, '
     '2-3-19, 16-52 (os 8 jogos dados 3-0 só contam para os adversários)"; ou seguir a oficial (pergunta CRO1-D1); fonte: ' + H +
     '21 ; mexer em: coleta/cro-1/importar.py, EXPLICACOES["2011/12"] / observação da linha',
     H + '21', 'baixa'),
    ('F painel (local)', 'todas', '',
     'aba História, cartão "7.010 JOGOS em 34 edições com jogos" (painel/dados/cro-1.js local, gerado em 16/12 09:15; a cro-1 '
     'ainda não está no site). Print SCRATCH/RC6/CRO1/hist.png',
     'as 35 edições têm jogos (pacote e banco: 7.010 em 35). Causa provável: 1992 (ano civil) e 1992/93 têm o mesmo "ano" '
     '1992 no ED do painel e o cartão conta anos distintos | SUGESTÃO: contar edições pelo id da temporada, não pelo ano; '
     'mexer em: painel/index.html (cartão de jogos da História) ou o gerador de painel/dados (campo ano)',
     'painel/dados/cro-1.js (ED: 1992 com t=null e 1992/93, os dois com ano 1992)', 'baixa'),
    ('A edições e títulos', 'todas', '', '35 campeões e 35 vices',
     'iguais à lista oficial da liga (hnl.hr/povijest/pobjednici, "Pobjednik / Viceprvak" de 1992 a 2026) e ao 1º e 2º das '
     '35 tabelas oficiais da hnl.hr | SUGESTÃO: nada a mudar',
     'https://hnl.hr/povijest/pobjednici/', 'baixa', 'nao-e-erro'),
    ('B rebaixados', 'todas', '',
     '55 rebaixados (situacao), inclusive 1996/97 com 6 (11º a 13º perderam a qualificação, 14º a 16º diretos) e 1992, '
     '1992/93, 1995/96, 2000/01 e 2008/09 sem rebaixado',
     'iguais à caixa da Wikipédia hr ("degradirani") nas 35 temporadas; motivos conferidos (qualificações perdidas; 2016/17 '
     'RNK Split e 2017/18 Cibalia últimos e sem licença; 2011/12 Varaždin excluído) | SUGESTÃO: nada a mudar',
     HR + '1996./97. (e as outras temporadas); revisao/CRO1/rebaixados.txt', 'baixa', 'nao-e-erro'),
    ('B punições', '2024/25', 'Šibenik', 'Šibenik 30 pts, sem punição',
     'a Wikipédia hr cita a punição de 2 pontos de 05/05/2025 e a devolução depois do recurso ("vraćena su dva boda"); a '
     'tabela oficial da hnl.hr dá 30 pts. As 5 punições do pacote (2006/07, 2008/09, 2011/12 x2, 2014/15) batem com a hnl.hr '
     'e a hr | SUGESTÃO: nada a mudar',
     'https://hr.wikipedia.org/wiki/HNL_2024./25. ; ' + H + '34', 'baixa', 'nao-e-erro'),
    ('E clubes (identidade)', 'várias', "Istra x Istra 1961; Čakovec x Međimurje; Vukovar '91 x Vukovar 1991; Suhopolje",
     "Istra (1992-1999/00) separado do Istra 1961 (Pula 1856, Pula Staro Češko); Čakovec (2000/01-2001/02) separado do "
     "Međimurje; Vukovar '91 separado do Vukovar 1991; Mladost 127 com o nome \"Suhopolje\"; Dinamo = HAŠK Građanski = "
     "Croatia; Varteks = Varaždin (1931-2015), separado do Varaždin (2012)",
     'Wikipédia en: "NK Istra is not the same club as NK Istra 1961"; NK Čakovec "folded in 2014", o Međimurje existia ao mesmo '
     "tempo; Vukovar '91 \"was\" e Vukovar 1991 é outro clube; \"In 2001, the club changed name from NK Mladost 127 to HNK "
     'Suhopolje" (mesmo clube, nome atual, como Varteks/Varaždin e Zadarkomerc/Zadar). De acordo com a D-29 a | SUGESTÃO: '
     'nada a mudar',
     'https://en.wikipedia.org/wiki/NK_Istra_1961 ; https://en.wikipedia.org/wiki/NK_%C4%8Cakovec ; '
     'https://en.wikipedia.org/wiki/HNK_Suhopolje', 'baixa', 'nao-e-erro'),
    ('C jogos (placares)', '2005/06; 2017/18; 2019/20', '',
     'placares do pacote em 2006-05-10 (Hajduk 4-1 Kamen Ingrad, Osijek 0-2 Rijeka, Cibalia 2-1 NK Zagreb, Slaven Belupo 2-2 '
     'Istra 1961); 2017/18 Slaven Belupo x Lokomotiva só com o jogo de 18/12/2017; 2019/20 Inter Zaprešić x Lokomotiva só com '
     'o de 25/08/2019',
     'o transfermarkt dá outros placares em 2006-05-10, mas a hnl.hr confirma os do pacote (erro do transfermarkt); a hnl.hr '
     'lista também os jogos interrompidos e repetidos de 15/12/2017 (0:0) e 24/08/2019 (0:0), que ficam fora com razão | '
     'SUGESTÃO: nada a mudar',
     H + '15 ; ' + TM + '2005', 'baixa', 'nao-e-erro'),
]

out = sys.argv[1] + '/achados_CRO1.csv'
with open(out, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow('id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'
               .split(','))
    for i, x in enumerate(L, 1):
        item, ed, cl, pn, fo, fonte, grav = x[:7]
        sit = x[7] if len(x) > 7 else 'aberto'
        quem = 'banco-painel' if item.startswith('F ') else 'coleta-europa'
        w.writerow([f'CRO1-{i:03d}', 'cro-1', item, ed, cl, pn, fo, fonte, grav, quem, sit])
print(out, len(L))
