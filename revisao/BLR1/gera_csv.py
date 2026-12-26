"""Revisão BLR1: grava SCRATCH/RC6/achados_BLR1.csv (1ª revisão da blr-1, 25/12/2026). Uso (raiz): python -I revisao/BLR1/gera_csv.py <SCRATCH/RC6>"""
import csv, sys
CAB = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
R = 'https://www.rsssf.org/tablesw/'
RU = 'https://ru.wikipedia.org/wiki/'
TM = 'https://www.transfermarkt.com/vysheyshaya-liga/gesamtspielplan/wettbewerb/WER1/saison_id/'
L = [
    ('BLR1-001', 'C datas', '2005 a 2026 (38 em 2025)', '(64 jogos)',
     'datas do ogol que o transfermarkt e a RSSSF desmentem com a mesma outra data: 21 com 2 dias ou mais (2008 3, 2016 2, '
     '2024 1, 2025 15) e 43 com 1 dia (2025 23, 2016 5, 2013 6...). Ex.: 2024 Arsenal Dzerzhinsk x Dinamo Minsk em 24/10 '
     '(jogado em 01/06); 2025 Torpedo-BelAZ x Gomel e Neman x Dinamo Minsk em 03/08 e 15/08 (jogados em 29/10); 2008 Savit x '
     'BATE em 30/09 (12/11). Também 2015 BATE x Belshina: o pacote põe o jogo de 10/05 na casa do BATE e o de 31/08 na do '
     'Belshina; o tm e a RSSSF, o contrário (os dois 1-0 para o BATE)',
     'transfermarkt e as rodadas da RSSSF (que o importador já lê, mas só usa para desfazer dois jogos no mesmo dia): lista em '
     'revisao/BLR1/datas_erradas.txt; a RSSSF fica com o pacote em 9 dos 40 casos de 2+ dias e o tm erra esses | SUGESTÃO: a '
     'data da RSSSF quando o tm concorda (regra "2 fontes contra 1"); fonte: ' + TM + '2024 (= 2025) e ' + R + 'witr2025.html; '
     'mexer em: coleta/blr-1/importar.py, o voto das rodadas da RSSSF (casar_rsssf / CORRIGE_OGOL)',
     TM + '<ano-1> ; ' + R + 'witr2025.html', 'media', 'coleta-europa', 'aberto'),
    ('BLR1-002', 'C datas (fonte nova)', '1992 a 1998', '(1.336 jogos)',
     'sem data: 1.576 jogos de 1992 a 1998 (1992 120, 1992/93 272, 1993/94 240, 1994/95 240, 1995 120, 1996 240, 1997 197, '
     '1998 147; os outros 31 sem data são W.O. sem jogo); a ficha diz que não há fonte',
     'o transfermarkt tem a data de todos os jogos de 1992, 1992/93, 1993/94, 1995, 1996, 1997 e 1998 (1.336 dos que faltam; '
     'só 1994/95 não tem página) e todos os placares iguais aos do pacote (menos 1992 Starye Dorogi 2-0 Rechitsa, 0-0 no tm, '
     'que não fecha com as tabelas); nas 106 datas de 1997 e 1998 que o pacote já tem (da RSSSF), o tm bate em 89 | '
     'SUGESTÃO: importar a data do tm de 1992 a 1998 (saison_id = ano - 1; 1992/93 = 1992, 1993/94 = 1993, o outono de 1995 = '
     '1994), conferindo com a RSSSF onde ela tem; fonte: ' + TM + '1991 ... 1997; mexer em: coleta/blr-1/importar.py (nova '
     'fonte de datas, como o leitor do transfermarkt da coleta Europa)', TM + '1991 ; ' + TM + '1996', 'baixa', 'coleta-europa', 'aberto'),
    ('BLR1-003', 'D artilheiros', '1992/93; 1999; 2026', 'Romashchenko; Stripeikis',
     'artilheiros de uma fonte só (RSSSF witrtops): 1992/93 só Sergey Baranovsky (19); 1999 Valery Stripeikis 21; 2026 sem '
     'artilheiro (a lista da RSSSF vai até 2025)',
     'Wikipédia ru (quadro das temporadas): 1992/93 "Сергей Барановский (Динамо Минск), Мирослав Ромащенко (Ведрич Речица / '
     'Днепр Могилёв) (по 19 мячей)"; 1999 Стрипейкис 22; as outras 32 temporadas iguais | SUGESTÃO: 1992/93 e 1999 com uma 3ª '
     'fonte (D-75; o football.by ou o transfermarkt); 2026 pela página witr2026 da RSSSF e mais uma fonte; fonte: ' + RU +
     'Чемпионат_Белоруссии_по_футболу_1992/1993 ; ' + RU + 'Чемпионат_Белоруссии_по_футболу_1999; mexer em: coleta/blr-1/importar.py '
     '(ARTILHEIRO_CERTO / ARTILHEIRO_DIVERGE)', RU + 'Чемпионат_Белоруссии_по_футболу_1992/1993', 'baixa', 'coleta-europa', 'aberto'),
    ('BLR1-004', 'E clubes (nome da época)', 'todas', '(16 clubes)',
     'nenhum nome da época (D-03): o EPOCAS do importador está vazio, e o painel mostraria "Vitebsk" em 1992 (era o KIM), '
     '"Slavia Mozyr" em 1995-1997 (MPKC), "Partizan Minsk" em 2004-2009 (MTZ-RIPO), "SKA-1938 Minsk" em 2002-2005 (Zvezda-BGU) e '
     '2019-2023 (Energetik-BGU), "Dnepr Mogilev" em 1998-2005 (Dnepr-Transmash), "Belshina" em 1993/94-1995 (Shinnik), '
     '"SKVICh Minsk" em 2003-2008 (Lokomotiv Minsk), "Mikashevichi" (Granit), "Football Center Brest" (Rukh), "Rechitsa" '
     '(Vedrich), "Bobruisk" (Traktor, Fandok), "Dinamo-93" (Belarus Minsk em 1992/93), "Neman Grodno" (Khimik em 1992), '
     '"Torpedo Minsk" (Torpedo-MAZ, Torpedo-SKA), "Dynamo Brest" (Dinamo Brest até 2018)',
     'os próprios nomes_fonte do clubes.csv (wikipedia:<nome>:<anos>) e as tabelas da Wikipédia ru; a ukr-1 tem 13 entradas '
     '"epoca:" | SUGESTÃO: preencher EPOCAS com os nomes das tabelas da Wikipédia de cada temporada; mexer em: '
     'coleta/blr-1/importar.py, EPOCAS (linha ~349)', 'data/coleta/blr-1/pacote/clubes.csv', 'baixa', 'coleta-europa', 'aberto'),
    ('BLR1-005', 'E clubes (identidade)', '2018; 2019; 2022 a 2026', 'Dnepr Mogilev; Dnyapro Mogilev',
     'o clube de Mogilev em dois cadastros: "Dnepr Mogilev" de 1992 a 2018 e de novo em 2022, 2024 e 2026, e "Dnyapro Mogilev" só '
     'em 2019 (depois da fusão com o Luch Minsk); o Dnepr de 2018 (16º) fica "não caiu" por causa da fusão',
     'RSSSF 2018: "in March 2019, Luch Minsk merged with Dnyapro Mahilyou into Dnyapro Mahilyou, thus enabling the Mahilyou '
     'club to remain at the top level" (o clube de Mogilev continua; "Dniapro" é o nome bielorrusso do Dnepr); a Wikipédia ru '
     'tem três artigos: "Днепр (футбольный клуб, Могилёв)" até 2018, "Дняпро (футбольный клуб, Могилёв)" em 2019 e 2020 e '
     '"Днепр-Могилёв" em 2022-2025; a en tem dois, e o pacote liga 2022+ ao de 1960 e separa só 2019 | SUGESTÃO: pergunta '
     'BLR1-D1 (rec.: um cadastro só, pela D-29 a 4); fonte: ' + R + 'witr2018.html ; ' + RU + 'Дняпро_(футбольный_клуб,_Могилёв); '
     'mexer em: coleta/comum-europa/clubes_blr.py (a regra de 2019 que troca Dnepr por Dnyapro, linhas ~178-186)',
     R + 'witr2018.html ; ' + RU + 'Днепр-Могилёв', 'media', 'coleta-europa', 'aberto'),
    ('BLR1-006', 'C mando (fontes divididas)', '2006', 'Partizan Minsk x Neman Grodno',
     'Partizan 3-0 Neman (28/05/2006) e Neman 2-0 Partizan (16/09/2006), como o ogol e a matriz en',
     'transfermarkt e RSSSF, com as datas: Partizan 0-2 Neman em 28/05 e Neman 0-3 Partizan em 17/09 (a coleta já anotou a '
     'RSSSF); a tabela não muda | SUGESTÃO: só com uma 4ª fonte (football.by); fonte: ' + TM + '2005 ; ' + R + 'witr06.html; '
     'mexer em: coleta/blr-1/importar.py, MANDO_RSSSF', TM + '2005 ; ' + R + 'witr06.html', 'baixa', 'coleta-europa', 'aberto'),
    ('BLR1-007', 'A campeões e vices', 'todas', '',
     '35 campeões e 35 vices (2022 sem os dois)',
     'iguais aos do quadro das 35 páginas da Wikipédia ru (fonte que a coleta não usou): 2022 "не определён" nos dois; 2026 (a '
     'ru não tem a página) pela tabela recalculada com os jogos do transfermarkt (ML Vitebsk 68, Dinamo Minsk 67)',
     RU + 'Чемпионат_Белоруссии_по_футболу', 'baixa', 'coleta-europa', 'nao-e-erro'),
    ('BLR1-008', 'B classificação', '1992 a 2025', '',
     '37 tabelas da Wikipédia ru casadas pelos números com a classificação do pacote: 26 idênticas',
     'as outras 11 são da ru: 1995 FC Bobruisk 6-64 (pacote e RSSSF 6-54), 2014 BATE 64-21 (68-21), 2023 BATE e Shakhtyor (a '
     'RSSSF dá 49-32 e 50-40, como o pacote), 2020 Slutsk e Smolevichi com 29 jogos (a ru não conta o W.O.), 2022 a '
     'ru conta o 4-1 de campo; 1998 ela mostra o Dinamo-93; 2019 Neman 9º e Minsk 10º (a RSSSF e a en dão Minsk 9º, como o '
     'pacote) | SUGESTÃO: nada (revisao/BLR1/comparar_ruwiki.txt)', RU + 'Чемпионат_Белоруссии_по_футболу_2019',
     'baixa', 'coleta-europa', 'nao-e-erro'),
]
with open(sys.argv[1] + '/achados_BLR1.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for i, item, ed, cl, painel, fonte_diz, fonte, grav, quem, sit in L:
        w.writerow([i, 'blr-1', item, ed, cl, painel, fonte_diz, fonte, grav, quem, sit])
print(len(L))
