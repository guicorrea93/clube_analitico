"""Revisão MTN1 (16/12/2026): grava os achados da primeira revisão da mtn-1 (coleta África, commit eed56045) em
<SCRATCH>/RC6/achados_MTN1.csv. Uso (raiz): python -I revisao/MTN1/gravar_achados.py <SCRATCH>"""
import csv, os, sys

SCRATCH = sys.argv[1]
RS = 'https://www.rsssf.org/tablesm/'
FR = 'https://fr.wikipedia.org/wiki/Championnat_de_Mauritanie_de_football'
FRT = 'https://fr.wikipedia.org/wiki/Championnat_de_Mauritanie_de_football_'
EN = 'https://en.wikipedia.org/wiki/Super_D1'
SW = 'https://www.soccerway.com/mauritania/ligue-1-'
C = 'mtn-1'
Q = 'coleta-africa'
BP = 'banco-painel'
IMP = 'coleta/mtn-1/importar.py'
LR = 'coleta/mtn-1/ler_rsssf.py'
EX = 'coleta/mtn-1/explicacoes.py'
AU = 'coleta/mtn-1/autores.py'
CL = 'coleta/mtn-1/clubes_mtn.py'
ED = 'coleta/mtn-1/edicoes.py'
COM = 'coleta/comum-africa/rsssf_africa.py'

# (item, edição, clube, o_que_esta_no_painel, o_que_a_fonte_diz, fonte, gravidade, quem_corrige, situacao)
A = [
    # 001
    ('B classificação', '2005', 'ASC Mauritel',
     'ASC Mauritel em 14º (19 7-10-2 21-13 31 pts), abaixo dos dois rebaixados, com a fonte "calculada (fora das tabelas '
     'publicadas)"; os do 7º ao 13º sobem uma posição (Entente 7º, Police 8º, Garde 9º, Air Mauritanie 10º, Armée 11º, '
     'SOCOGIM 12º e Delta 13º, rebaixados). A linha falta em tabelas_publicadas.csv (o 7º lugar some)',
     'maur05 l.24 e l.394: " 7. ASC Mauritel Mobile FC (Nouakchott)19  7 10  2 21-13 31" (o nome colado no número de jogos, '
     'como na de 2005/06, que a coleta consertou só em maur06 l.161). Única linha assim nas páginas da 1ª divisão '
     '(revisao/MTN1/linhas_tabela.py) | SUGESTÃO: 7 ASC Mauritel 19 7 10 2 21-13 31; 8 Entente 26; 9 Police 26; 10 Garde 20; '
     '11 Air Mauritanie 19; 12 Armée 17; 13 SOCOGIM 14 (rebaixado); 14 Delta 12 (rebaixado); fonte: ' + RS + 'maur05.html ; '
     'mexer em: ' + EX + ' (CONSERTA_TEXTO: ("maur05", 24) e ("maur05", 394) "(Nouakchott)19" -> "(Nouakchott) 19", como '
     'o ("maur06", 161)); de preferência no leitor comum (' + COM + ', _LINHA_TAB/linha_tabela: aceitar o número colado ao '
     'nome; família do CGO1-002)',
     RS + 'maur05.html', 'alta', Q, 'aberto'),
    # 002
    ('B rebaixados (LBY1-001)', '2004; 2020/21; 2001; 2005/06',
     'ASC Gendrim; Terrouzi FC; FC Sahel; SMCP; ASC SNIM; ACAS Teyarett; ASC Oasis d\'Atar',
     'rebaixados sem a marca: 2004 ASC Gendrim e Terrouzi FC fora da classificação (12 linhas; a página tem 14); 2020/21 '
     'FC Sahel 8º sem situação; 2001 (edição só com o campeão) SMCP e ASC SNIM sem registro; 2005/06 ACAS Teyarett e ASC '
     'Oasis d\'Atar (10º e 12º, play-down) sem situação. Nenhum deles joga a 1ª divisão no ano seguinte',
     'maur04 l.31-32 e l.372-373: "-. ASC Gendrim (Nouakchott) [forfeit] Relegated / -. Terrouzi FC (Rosso) [forfeit] '
     'Relegated" e l.34 "Terrouzi (and Gendrim also) withdrew from the league"; a tabela "based on known results" (l.354) '
     'tem o Gendrim em 13º (15 1-2-12 7-38 5); maur2021 l.525-526: "AS Garde Nationale apparently remained at the top level '
     'due to the exclusion or withdrawal of FC Sahel"; maur01 l.62: "SMCP (Nouadhibou) and ASC SNIM (Nouadhibou) were '
     'apparently relegated"; maur06 l.227-233: o "Play-down" parou na rodada 2 (Teyarett 2º, Oasis 4º) e maur07 l.15-27 '
     '("Participants") não tem nenhum dos dois. É o defeito de código comum LBY1-001 (o código só lê o "Relegated" da linha '
     'da tabela; revisao/MTN1/rebaixados.txt) | SUGESTÃO: 2004 Gendrim 13º e Terrouzi 14º, "rebaixado", com a nota da '
     'desistência (os números da linha, como a D-74, ou sem números, pela D-38); 2020/21 FC Sahel "rebaixado" (fora de '
     'campo), com a nota "excluído ou desistiu; o Garde Nationale ficou"; 2001: nota na edição ("SMCP e ASC SNIM '
     'apparently relegated"); 2005/06: nota "play-down incompleto; Teyarett e Oasis d\'Atar não voltam em 2006/07" (sem '
     'marca, a página não diz); fonte: ' + RS + 'maur04.html , ' + RS + 'maur2021.html , ' + RS + 'maur01.html ; mexer '
     'em: ' + COM + ' (rebaixados: linhas "-. ... Relegated" sem posição e notas "relegated") e ' + IMP + ' (SITUACAO_FIXA '
     'para 2004 e 2020/21, como a de 2003)',
     RS + 'maur04.html', 'alta', Q, 'aberto'),
    # 003
    ('B rebaixados (LBY1-002)', '2003', 'ASC Gendrim; ASC Kédia',
     'ASC Gendrim 12º marcado "rebaixado" (SITUACAO_FIXA), mas joga a 1ª divisão de 2004 (17 jogos no pacote). O ASC Kédia '
     '(8º, sem marca) é que não joga a 2004',
     'maur03 l.283-285: "Relegated: A: ASC Gendrim (Nouakchott); B: ASC Armée (Nouakchott)" (a tabela do grupo A é de antes '
     'do fim da 1ª fase: o lanterna é o Delta FC, l.32); maur04 l.31 e l.354: o Gendrim está na tabela da 1ª divisão de '
     '2004; o Kédia não aparece na 1ª de 2004 (só na copa, l.412-455). Sem nota de reintegração nas duas páginas. Mesmo '
     'caso do LBY1-002 e do BOT1-002 (marcado e joga a 1ª no ano seguinte) | SUGESTÃO: tirar a marca do Gendrim e pôr a '
     'observação "a página diz rebaixado, mas o clube joga a 1ª divisão de 2004" (como a D-140 A); o Armée continua '
     'rebaixado (não joga 2004); o Kédia sem marca, com a nota "não joga a 2004 (sem fonte do motivo)"; fonte: ' + RS +
     'maur03.html , ' + RS + 'maur04.html ; mexer em: ' + IMP + ' (SITUACAO_FIXA["2003"])',
     RS + 'maur03.html', 'alta', Q, 'aberto'),
    # 004
    ('E clubes (D-29 a)', '2002', 'AS Gendarmerie; ASC Gendrim',
     'dois cadastros: "AS Gendarmerie" (só 2002) e "ASC Gendrim" (2001 a 2004 e 2022/23 a 2025/26). Em 2002 os dois jogam '
     'a mesma liga: 11 clubes nos jogos de uma liga de 10',
     'maur04 l.38: "ASC Gendrim is Gendarmerie team"; maur02 l.97-98: "The league, which groups 10 sides"; maur02 l.27 '
     '"10. ASC Gendrim (Nouakchott)" (tabela da rodada 3) e l.48, 65, 80 "10. AS Gendarmerie" (rodadas 21, 25 e 27): é o '
     'mesmo clube em 10º. D-29 a (3): troca só de nome na mesma cidade = mesmo clube | SUGESTÃO: juntar o "AS '
     'Gendarmerie" ao ASC Gendrim (com "AS Gendarmerie" nos nomes de época); fonte: ' + RS + 'maur02.html , ' + RS +
     'maur04.html ; mexer em: ' + CL + ' (CLUBES: a regra ("AS Gendarmerie", r"(?:as )?gendarmerie$") passa a dar "ASC '
     'Gendrim")',
     RS + 'maur02.html', 'media', Q, 'aberto'),
    # 005
    ('E clubes (D-29 a)', '2011/12; 2012/13; 2013/14', 'FC Legwareb-Trarza; FC Trarza Nadi Sporting',
     'dois cadastros: FC Legwareb-Trarza (2011/12 e 2012/13, 8º em 2012/13, sem rebaixamento) e FC Trarza Nadi Sporting '
     '(2013/14, sem ter subido). A ficha diz "separados (sem fonte que os junte)"',
     'Wikipédia fr 2013-2014, lista de participantes (o wikitexto está no próprio cache da coleta, '
     'data/coleta/mtn-1/wikipedia/fr_2013-14.txt l.43): "Nadi Sporting Trarza<ref>Le FC Legwareb-Trarza change de nom '
     'durant l\'intersaison et devient le Nadi Sporting Trarza.</ref>"; maur2014 l.29-41 ("Participants"): os 12 que '
     'ficaram de 2012/13 e os 2 que subiram (ADK Moderne e Guemeul), com o "FC Trarza Nadi Sporting (Rosso)" no lugar do '
     'Legwareb-Trarza; o Soccerway usa o mesmo clube (id O4kAkFeh, "Trarza Nadi Sporting") em 2012-2013 e 2013-2014. D-29 a '
     '(3) | SUGESTÃO: um clube só (FC Trarza Nadi Sporting, com "FC Legwareb-Trarza" de 2011/12 e 2012/13 nos nomes de '
     'época); fonte: ' + FRT + '2013-2014 , ' + SW + '2012-2013/results/ ; mexer em: ' + CL + ' (CLUBES: as regras do '
     '"FC Legwareb-Trarza" passam a dar o mesmo clube; a docstring "ficaram separados")',
     FRT + '2013-2014', 'media', Q, 'aberto'),
    # 006
    ('C jogos', '2004', 'ASC SNIM; ASC Mauritel',
     'ASC SNIM 0-0 ASC Mauritel de 02/07/2004 gravado duas vezes (rodadas 16 e 18), com o mesmo mando; falta o jogo do '
     'outro turno (Mauritel x SNIM)',
     'maur04 l.240-242: "Moved Matches [Jul 2] ... SNIM 0-0 Mauritel" e l.255-257: "Round 18 [Jul 2] SNIM 0-0 Mauritel": '
     'o mesmo jogo listado duas vezes (varredura: "jogo repetido (mesma data)") | SUGESTÃO: um jogo só (o da rodada 16, '
     '"Moved Matches"); jogos esperados de 2004: 124; fonte: ' + RS + 'maur04.html ; mexer em: ' + EX + ' (CORRIGE: '
     'descartar ("2004", "maur04:257")) ou ' + LR + ' (jogo repetido na mesma data)',
     RS + 'maur04.html', 'media', Q, 'aberto'),
    # 007
    ('C datas (ano)', '2019/20', 'JAHE El Mina; FC Sahel; FC Nouadhibou',
     'JAHE El Mina 1-2 FC Nouadhibou em 15/09/2019 (rodada 7) e FC Sahel 0-2 FC Nouadhibou em 20/09/2019 (rodada 8): antes '
     'das rodadas 5 a 8, que são de outubro e novembro de 2019',
     'maur2020 l.115-125 e l.127-137: "Round 7 [Oct 23] ... [Sep 15] JAHE El Mina 1-2 FC Nouadhibou" e "Round 8 [Nov 2] ... '
     '[Sep 20] FC Sahel 0-2 FC Nouadhibou" (jogos adiados do FC Nouadhibou, jogados depois da parada da COVID); Soccerway '
     '2019-2020: os dois em 2020-09-15 e 2020-09-20 (revisao/MTN1/sw_x_pacote.txt, "DATA LONGE"). O acerta_anos põe '
     'setembro em 2019 porque a temporada começou em 30/08/2019 (família do RC5-121) | SUGESTÃO: 2020-09-15 e 2020-09-20; '
     'fonte: ' + SW + '2019-2020/results/ ; mexer em: ' + EX + ' (CORRIGE ("2019/20", "maur2020:125") e ("2019/20", '
     '"maur2020:137"): data) ou ' + LR + ' (datas: cabeçalho fora da ordem da rodada = ano seguinte)',
     SW + '2019-2020/results/', 'media', Q, 'aberto'),
    # 008
    ('C placar', '2024/25', 'FC Nzidane; AS Pompiers',
     'FC Nzidane 1-1 AS Pompiers (03/05/2025, rodada 27)',
     'ogol 2-2 (a coleta anotou: "placar diferente no ogol"), Soccerway 2-2 (2024-2025, Round 27) e a tabela da '
     'Wikipédia fr 2024-2025 (AS Pompiers 31-30, FC Nzidane 31-42: um gol a mais para cada um que a RSSSF, 30-29 e 30-41). '
     'Três fontes contra a RSSSF | SUGESTÃO: 2-2, com a nota "RSSSF 1-1"; a classificação (números da RSSSF) muda só nos '
     'gols: Pompiers 31-30, Nzidane 31-42 (posições iguais); fonte: ' + SW + '2024-2025/results/ , ' + FRT + '2024-2025 ; '
     'mexer em: ' + EX + ' (CORRIGE ("2024/25", "maur2025:410"): placar 2-2)',
     SW + '2024-2025/results/', 'media', Q, 'aberto'),
    # 009
    ('C placar', '2025/26', 'Kaédi FC; Nouakchott King\'s; ASC Police',
     'Kaédi FC 1-0 Nouakchott King\'s (10/01/2026, rodada 13); com ele o Kaédi é 11º (27 pts) e o ASC Police 12º (26)',
     'RSSSF e ogol 1-0; Soccerway 0-0 (2025-2026, Round 13) e a tabela da Wikipédia fr 2025-2026 (Kaédi 6-7-13 24-37 25 '
     'pts em 12º; King\'s 8-10-8 37-34 34), que só fecha com 0-0. Duas fontes contra duas | SUGESTÃO: como está (é a '
     'tabela da RSSSF), com a nota "Soccerway e Wikipédia fr: 0-0"; procurar uma 5ª fonte (ffrim.org, imprensa de '
     'Nouakchott) antes de mudar; fonte: ' + SW + '2025-2026/results/ , ' + FRT + '2025-2026 ; mexer em: ' + EX +
     ' (CORRIGE, só a nota)',
     SW + '2025-2026/results/', 'media', Q, 'aberto'),
    # 010
    ('C mando', '2009; 2017/18; 2018/19; 2019/20',
     'Chemal FC; FC Tevragh-Zeïne; ASAC Concorde; AS Armée Nationale; ASC Police; AS Garde Nationale; Nouakchott King\'s; '
     'JAHE El Mina; FC Nouadhibou; FC Ksar',
     'pares com o mesmo mandante nos dois turnos: 2009 Tevragh-Zeïne x Chemal; 2017/18 Concorde x Chemal; 2018/19 Police x '
     'Armée, Chemal x Tevragh-Zeïne, King\'s x Garde; 2019/20 Police x JAHE, Nouadhibou x Ksar',
     'Soccerway (2º turno): 2009-05-09 Chemal 1-0 Tevragh-Zeïne; 2018-04-14 Chemal 1-0 Concorde; 2019-01-27 Armée 1-2 '
     'Police, Tevragh-Zeïne 2-2 Chemal e Garde 1-1 King\'s (o mando do 2º jogo é o contrário do 1º). Em 2019/20 o Soccerway '
     'confirma o 2º jogo (Police 2-1 JAHE, Nouadhibou 1-0 Ksar): o invertido deve ser o do 1º turno (02/11/2019 e '
     '21/11/2019), sem 3ª fonte. O ogol copia o mando da RSSSF (revisao/MTN1/mando_repetido.txt) | SUGESTÃO: inverter o '
     'mando nos 5 jogos do 2º turno que o Soccerway dá (placar invertido junto) e anotar os dois de 2019/20; fonte: ' + SW +
     '2018-2019/results/ ; mexer em: ' + EX + ' (CORRIGE: mandante/visitante)',
     SW + '2018-2019/results/', 'baixa', Q, 'aberto'),
    # 011
    ('C jogos (Soccerway)', '2007/08 a 2025/26', '',
     'diferenças com o Soccerway (fonte nova) sem 3ª fonte: 5 placares (2011/12 Chemal 4-1 Kédia e Chemal 5-0 Police; '
     '2012/13 Police 0-4 Nouadhibou; 2015/16 Police 2-1 Kédia e Ksar 2-0 Police), 20 mandos invertidos (fora os do '
     'MTN1-010) e 87 datas de 1 a 4 dias (2007/08 SNIM 2-0 Trarza: 03/06 x 27/06/2008)',
     'Soccerway: 1.959 jogos do fim de cada temporada (2007/08, 2009, 2010, 2010/11 a 2025/26), 1.956 casados, 1.947 '
     'placares iguais, 1.869 datas iguais (revisao/MTN1/sw_x_pacote.txt). Soccerway 4-0, 3-0, 1-4, 2-0 e 2-1; as tabelas '
     'da Wikipédia fr dessas temporadas fecham com os placares da RSSSF (não é fonte independente: copia a RSSSF) | '
     'SUGESTÃO: nada até uma 3ª fonte; fonte: ' + SW + '2011-2012/results/ ; mexer em: nada',
     SW + '2011-2012/results/', 'baixa', Q, 'aberto'),
    # 012
    ('B ordem dos eliminados (CIV1-019)', '2003; 2005/06',
     'ASC Entente Sebkha; ASC Kédia; AS Garde Nationale; Terrouzi FC; ASC Mauritel; Chemal FC; ASAC Concorde; AS Armée '
     'Nationale; ASC Police',
     'eliminados da 1ª fase intercalados pela posição no grupo, não pelos pontos: 2003 7º Entente 15, 8º Kédia 10, 9º Garde '
     '15, 10º Terrouzi 7, 11º Mauritel 8 (varredura: "pontos fora de ordem"); 2005/06 5º Chemal 11, 6º Concorde 20, 7º '
     'Armée 10, 8º Police 9',
     'D-02 A: "depois os eliminados por fase alcançada e, dentro da mesma fase, pelos pontos da campanha toda"; tabelas '
     'maur03 l.23-43 e maur06 l.147-167. Herdado (CIV1-019) | SUGESTÃO: 2003: 7 Entente 15, 8 Garde 15, 9 Kédia 10, 10 '
     'Mauritel 8, 11 Terrouzi 7, 12 Gendrim 5, 13 Delta 3, 14 Armée 1; 2005/06: 5 Concorde 20, 6 Chemal 11, 7 Armée 10, 8 '
     'Police 9; fonte: ' + RS + 'maur03.html , ' + RS + 'maur06.html ; mexer em: ' + IMP + ' (classificacao: ordem do '
     '"resto"), o mesmo conserto do CIV1-019',
     RS + 'maur03.html', 'baixa', Q, 'aberto'),
    # 013
    ('D autores (GUI1-007)', '2005/06', 'Chemal FC',
     'Chemal FC 1-0 FC Ksar (28/01/2006): o gol do Chemal tem o autor "tba"',
     'maur06 l.117-119: "El Ahmedi 1-0 Ksar" e, na linha seguinte, "[tba]" (cabeçalho de data do jogo de baixo, "Armée --- '
     'Entente"), lido como autor. Herdado: é o GUI1-007 | SUGESTÃO: sem autor; fonte: ' + RS + 'maur06.html ; mexer em: '
     + AU + ' (não ler linha só com "[tba]"/marca de data como autor)',
     RS + 'maur06.html', 'baixa', Q, 'aberto'),
    # 014
    ('C resultado especial (CIV1-014)', '2003 a 2006/07', '',
     '19 jogos só com o vencedor ("bt"/"lt": 2003 3, 2004 3, 2005 6, 2005/06 3, 2006/07 4) gravados como "wo"',
     'as páginas dizem só quem ganhou ("w-l [bt]", "l-w [lt]"), não W.O. Herdado: é o CIV1-014 (GUI1-011) | SUGESTÃO: o '
     'resultado especial "vencedor sem placar" que sair do conserto do CIV1-014; fonte: ' + RS + 'maur05.html ; mexer em: '
     + COM + ' / ' + IMP + ' (especial)',
     RS + 'maur05.html', 'baixa', Q, 'aberto'),
    # 015
    ('A edições (números)', '1976-1999; 2000; 2001; 2002; 2004', '',
     'num_clubes = 1 nas edições só com o campeão, inclusive 1990, 1998 e 1999, que têm a lista dos clubes (1999: 11); 2000 '
     '= 2 (4 na fase final), 2001 = 1 (9 nos jogos), 2002 = 2 (liga de 10), 2004 = 12 (14 com os desistentes). Pontos por '
     'vitória = 3 de 1994 a 1999, sem fonte (a ficha diz 2-1-0 até 1993 e 3-1-0 desde 2000)',
     'maur99 l.13-26 (campeão e 10 "other top level clubs"); maur02 l.97 "groups 10 sides"; maur04 l.31-32. Mesmo caso do '
     'ZAM1-023 / GUI1-014 | SUGESTÃO: num_clubes pela página (1990, 1998, 1999, 2000 4, 2001 9, 2002 10, 2004 14) e '
     'pontos_vitoria vazio de 1994 a 1999; fonte: ' + RS + 'maur99.html ; mexer em: ' + ED + ' / ' + IMP + ' (num_clubes e '
     'pontos)',
     RS + 'maur99.html', 'baixa', Q, 'aberto'),
    # 016
    ('D artilheiros', '2003', 'FC Ksar',
     '2003: Baïla Diallo (FC Ksar) 18 gols como artilheiro da temporada',
     'maur03 l.277: "Top scorer (first stage): Bayla Diallo (ASC Ksar) 18 goals" (só a 1ª fase; a fase final teve mais 10 '
     'jogos); a Wikipédia en dá 18 sem dizer. Os outros 8 artilheiros conferem nas duas fontes (D-75) | SUGESTÃO: manter, '
     'com a observação "1ª fase"; fonte: ' + RS + 'maur03.html , ' + EN + ' ; mexer em: ' + IMP + ' (artilheiros: '
     'observação)',
     RS + 'maur03.html', 'baixa', Q, 'aberto'),
    # 017
    ('A notas das edições', '2005/06; 2010/11; 2015/16', 'ASC Air Mauritanie; FC Nouadhibou; Nouakchott King\'s; ASC '
     'Mauritel; ACAS Teyarett; ASC Guemeul',
     'sem nota do motivo do número de clubes: 2005/06 (12; o Air Mauritanie e o FC Nouadhibou desistiram), 2010/11 (9; '
     'três excluídos) e 2015/16 (13; o Guemeul desistiu)',
     'maur06 l.16: "NB: ASC Air Mauritanie (Nouakchott) and FC Nouadhibou withdrew."; maur2011 l.37-38: "NB: ASC Nasr, ASC '
     'Mauritel and ACAS de Teyarett excluded for failing to comply with regulations"; maur2016 l.65: "NB: FC Guemeul de '
     'Satara (Rosso) withdrew" | SUGESTÃO: as três notas na observação da edição; fonte: ' + RS + 'maur2011.html ; mexer em: '
     + ED + ' (observação da edição)',
     RS + 'maur2011.html', 'baixa', Q, 'aberto'),
    # 018
    ('E clubes (cidade)', '', 'FC Sahel; AMSME',
     'FC Sahel e AMSME sem cidade nem região (também ASC Dar El Barka, ASC Touldé, FC Nzidane e Gharmata, sem fonte)',
     'maur2019 l.567: "1.FC Sahel (Nouadhibou) ... Promoted"; maur07 l.26: "AMSME d El Mina (Sebkha) [promoted last '
     'season]" (El Mina, Nouakchott) | SUGESTÃO: FC Sahel: Nouadhibou (Dakhlet Nouadhibou); AMSME: Nouakchott; fonte: ' +
     RS + 'maur2019.html ; mexer em: ' + CL + ' (CLUBES: cidade)',
     RS + 'maur2019.html', 'baixa', Q, 'aberto'),
    # 019
    ('E clubes (identidade)', '2006/07-2009; 2011/12; 2013/14-2014/15; 2017/18-2025/26; 2019/20-2022/23; 1988; 2021/22-2025/26',
     'FC Trarza; FC Legwareb-Trarza; Trarza AC Médine; FC Trarza Nadi Sporting; ADK Moderne; Kaédi FC; Amicale Douanes; '
     'AS Douanes',
     'separados: FC Trarza (2006/07 a 2009) x FC Legwareb-Trarza (2011/12); Trarza AC Médine (2019/20 a 2022/23) x FC '
     'Trarza Nadi Sporting; ADK Moderne (Kaédi, 2013/14 e 2014/15) x Kaédi FC (2017/18 em diante); Amicale Douanes (1988) '
     'x AS Douanes (2021/22 em diante)',
     'pistas, sem fonte que diga "mudou de nome": o Soccerway usa o mesmo clube para FC Trarza 2009 e 2011-2012 (id '
     'QaV9tzgs) e para ADK Moderne e Kaédi FC (id ETK1WIMp, "Kaedi", 2013-2014 a 2025-2026); a Wikipédia en 2022-23 liga '
     'o "ASC Médine Trarza" ao artigo "ASC Trarza Nadi Sporting", um esboço que cita o Soccerway do FC Trarza (QaV9tzgs) e '
     'o do Nadi Sporting (O4kAkFeh) ao mesmo tempo (fonte confusa); maur99 l.24 "AS Amical Douanes" na 1ª de 1999. Pergunta '
     'MTN1-D2 | SUGESTÃO: ver MTN1-D2 (recomendação: como está, separados, até uma fonte); fonte: ' + SW +
     '2011-2012/results/ ; mexer em: ' + CL + ' (CLUBES), se o Guilherme juntar',
     SW + '2013-2014/results/', 'baixa', Q, 'aberto'),
    # 020
    ('F bandeira', '', '',
     'país novo MTN (Mauritânia, CAF, pais_id 102 no banco): sem painel/bandeiras/mr.png',
     'painel/bandeiras/ tem 74 bandeiras e não tem mr.png (como o GUI1-018 e o BOT1-014) | SUGESTÃO: pôr a bandeira da '
     'Mauritânia (mr.png); fonte: painel/bandeiras/ ; mexer em: painel/bandeiras/ (agente 1)',
     'painel/bandeiras/', 'baixa', BP, 'aberto'),
    # 021
    ('F pódio (convidados)', '2024/25', 'Al-Hilal de Omdurman; Al-Merreikh; FC Nouadhibou; Chemal FC',
     'classificação de 2024/25 com o Al-Hilal de Omdurman em 1º sem situação e o campeão FC Nouadhibou em 2º; vice Chemal '
     'FC em 3º; os dois clubes do Sudão (ids da sdn-1) passam a ter a mtn-1 nas competições deles',
     'recado de fim de coleta (pedidos-africa.md, mtn-1, item 4): "O painel não pode tirar o campeão da posição 1"; '
     'maurchamp l.72-74 ("FC Nouadhibou finished second behind Sudanese guest side Al-Hilal ... awarded the championship '
     'title"). A Wikipédia fr 2024-2025 dá a mesma tabela | SUGESTÃO: na carga e no painel, conferir Resumo, Pódio, '
     'Classificação e "campeão não é o 1º" (avisos-do-painel) e a página dos clubes do Sudão; esperar a MTN1-D1; fonte: ' +
     RS + 'maurchamp.html ; mexer em: painel (pódio e avisos) e carregador (agente 1)',
     RS + 'maurchamp.html', 'baixa', BP, 'aberto'),
    # 022
    ('A edições (convidados)', '2024/25', 'Al-Hilal de Omdurman; Al-Merreikh',
     'a ficha e o importar (FORA_DO_TITULO) dizem "decisão do Guilherme, 16/12, opção A" para os convidados de 2024/25',
     'não há registro em docs/revisao/decisoes-guilherme.md nem em docs/coleta/pedidos-africa.md (só no COMECE-AQUI da '
     'coleta e na ficha) | SUGESTÃO: pergunta MTN1-D1 (recomendação A: confirmar como está); fonte: ' + RS +
     'maur2025.html ; mexer em: nada, se A',
     RS + 'maur2025.html', 'baixa', Q, 'aberto'),
    # 023
    ('A campeões e escopo', '1976 a 2025/26', '',
     '47 edições, 47 campeões (lista da RSSSF), "escopo aprovado pelo Guilherme em 16/12" (sem registro em '
     'decisoes-guilherme.md)',
     '47 de 47 iguais à Wikipédia fr (Palmarès) e à en (Super D1), que seguem a RSSSF; o 1999 é "SDPA Rosso" nas duas '
     '(o mesmo clube, de Rosso, Trarza); 2ª fonte independente: o clube mauritano na Copa/Liga dos Campeões da CAF do ano seguinte (artigos da Wikipédia en, '
     'revisao/MTN1/caf.txt) é o campeão em 21 edições (1976-1979, 1981, 1982, 1984-1987, 1991-1993, 1995, 2002-2004, '
     '2005/06, 2010, 2012/13) e, em 2006 e 2008, o vice (El Ahmedi = Chemal FC de 2005, ASC SNIM de 2006/07); nenhuma '
     'contradiz o pacote. Fora 1980, 1989, 1996 e 1997 (sem campeonato nas três listas). É a D-44 A (lista da RSSSF) | SUGESTÃO: '
     'nada; fonte: ' + FR + ' , ' + EN + ' ; mexer em: nada',
     FR, 'baixa', Q, 'nao-e-erro'),
    # 024
    ('E clubes (identidade)', '', 'ASC SNIM; FC Tevragh-Zeïne; Chemal FC; Nouakchott King\'s; FC Ksar; ASC Police; AS '
     'Armée Nationale; AS Douanes; ASC Police; Al-Hilal de Omdurman; Al-Merreikh',
     'junções e separações da coleta',
     'certas pelas notas: maur2010 l.40 "ASC SNIM were renamed CF Cansado"; maur09 l.32 "FC Khaïry were renamed ASC '
     'Tevragh Zeïna"; maur2023 l.40 "ASC Tidjikja were renamed Chemal FC"; King\'s = NASR / Zem Zem (o Soccerway chama o '
     'Zem Zem de 2011-2012 de "Teyarett": os 16 jogos casam com os do King\'s, placares iguais; erro do Soccerway); FC '
     'Ksar = ASC Sonader Ksar (maurchamp l.83 "includes ASC Sonader Ksar"); Armée = ASFA (maur99 l.26). Nenhum nome '
     'colide com clube de outro país (revisao/MTN1/clubes_colisao.py): AS Douanes ≠ AS Douanes de Dakar e ASC Police ≠ ASC '
     'Police de Dakar (sen-1), AS Douanes de Sikasso e AS Police (mli-1); Al-Hilal e Al-Merreikh são os da sdn-1 | '
     'SUGESTÃO: nada; fonte: ' + RS + 'maur2010.html ; mexer em: nada',
     RS + 'maur2010.html', 'baixa', Q, 'nao-e-erro'),
    # 025
    ('B classificação e vices', '2006/07 a 2025/26', '',
     'classificações e vices de 2006/07 a 2025/26',
     'Wikipédia fr (artigos de temporada, "Foot classement"): 270 linhas em 20 temporadas, 264 iguais em pontos, J, V, E, '
     'D, GP e GC (revisao/MTN1/comparar_frwiki.txt); as 6 diferentes: 2020/21 Kédia (V+E+D ≠ J na fr), 2021/22 Chemal (GC '
     '31 x 21, os jogos fecham com 21), MTN1-008 e MTN1-009. Vices: 20 de 20 iguais (2024/25 com o convidado; '
     'revisao/MTN1/vices_frwiki.py). O leitor da coleta (wiki_tabelas.py) não lê "Foot classement": a "3ª fonte" fr não '
     'foi usada | SUGESTÃO: nada; fonte: ' + FRT + '2018-2019 ; mexer em: nada',
     FRT + '2018-2019', 'baixa', Q, 'nao-e-erro'),
]

os.makedirs(os.path.join(SCRATCH, 'RC6'), exist_ok=True)
with open(os.path.join(SCRATCH, 'RC6', 'achados_MTN1.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte',
                'gravidade', 'quem_corrige', 'situacao'])
    for i, (item, ed, clube, painel, fonte_diz, fonte, grav, qc, sit) in enumerate(A, 1):
        w.writerow([f'MTN1-{i:03d}', C, item, ed, clube, painel, fonte_diz, fonte, grav, qc, sit])
print(len(A), 'achados')
