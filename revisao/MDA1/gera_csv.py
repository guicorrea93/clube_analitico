"""Revisão MDA1 (25/12/2026): grava os achados da 1ª revisão da mda-1 em <SCRATCH>/RC6/achados_MDA1.csv.
Uso (raiz): python -I revisao/MDA1/gera_csv.py <pasta_RC6_do_SCRATCH>"""
import csv, sys

S = sys.argv[1]
H = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
RU = 'https://ru.wikipedia.org/wiki/Чемпионат_Молдовы_по_футболу_'
TM = 'https://www.transfermarkt.com/super-liga/gesamtspielplan/wettbewerb/MO1N/saison_id/'
L = [
    ('MDA1-001', 'B classificação (D-74)', '2022/23; 2023/24; 2024/25; 2025/26', '6 clubes por temporada (24 linhas)',
     'pacote: o grupo do título (Faza 2) com J/V/E/D/GP/GC da Faza 1 + Faza 2 (24 ou 31 jogos) e os pontos só da Faza 2, '
     'com a diferença em ajuste_pontos negativo (ex.: 2022/23 Sheriff 24 j, 17-6-1, 39-9, 24 pts; 2025/26 Petrocub 31 j, '
     '64-17, 40 pts). ULTIMA_FASE está vazio no importador',
     'Wikipédia en e RSSSF (as duas tabelas que o pacote guarda): 2022/23 Sheriff 10 j, 7-3-0, 15-3, 24; 2025/26 Petrocub '
     '10 j, 8-1-1, 20-3, 40 (com o bônus da Faza 1). D-74 A: a tabela publicada da última fase; a arm-1 (de onde veio o '
     'importador) e o CRO1-001 já fazem assim | SUGESTÃO: ULTIMA_FASE das 4 temporadas = "Grupo do título", com os 10 jogos '
     'da Faza 2 e o bônus em ajuste_pontos positivo; os 7º e 8º com os números da Faza 1; lista em '
     'revisao/MDA1/classif_x_publicada.txt; fonte: https://en.wikipedia.org/wiki/2022–23_Moldovan_Super_Liga ; mexer em: '
     'coleta/mda-1/importar.py (ULTIMA_FASE e BONUS)',
     'https://en.wikipedia.org/wiki/2022–23_Moldovan_Super_Liga ; https://www.rsssf.org/tablesm/mold2023.html', 'alta',
     'coleta-europa', 'aberto'),
    ('MDA1-002', 'E clubes (identidade)', '2004/05; 2007/08', 'Rapid Ghidighici; Rapid Ghidighici (2005–2008)',
     'pacote: o Steaua Chișinău de 2004/05 (8º, rebaixado) está no "Rapid Ghidighici (2005–2008)", pelo redirecionamento da '
     'en ("Steaua Chișinău" -> FC Rapid Ghidighici (2005–2008)); o CSCA-Steaua de 2007/08 e o Victoria Cahul de 1996/97 e '
     '1997/98 estão no "Rapid Ghidighici"',
     'Wikipédia ru, Рапид (Гидигич, 1950): SKA Cahul 1950-1991, SKA-Victoria (Cahul) 1992-1998, ... «Стяуа» (Кишинёв) '
     '2003-2005, ... ЦСКА-Стяуа 2007-2008, ЦСКА-Рапид 2008-2011 "после слияния с ФК «Рапид» Гидигич", Rapid 2011-2014; ru, '
     'Рапид (Гидигич, 2005): "основан 2005", Divizia A em 2005/06. A tabela ru de 2004/05 liga o Steaua ao clube de 1950 | '
     'SUGESTÃO: decisão MDA1-D1; recomendação: Steaua 2004/05 no "Rapid Ghidighici" (o de 1950), com as cidades de cada '
     'época (Cahul, Chișinău, Ghidighici) na observação (D-29 a 1); fonte: '
     'https://ru.wikipedia.org/wiki/Рапид_(футбольный_клуб,_Гидигич,_1950) ; mexer em: coleta/comum-europa/clubes_mda.py '
     '(LINKS por temporada)',
     'https://ru.wikipedia.org/wiki/Рапид_(футбольный_клуб,_Гидигич,_1950) ; '
     'https://ru.wikipedia.org/wiki/Рапид_(футбольный_клуб,_Гидигич,_2005) ; ' + RU + '2004/2005', 'media',
     'coleta-europa', 'aberto'),
    ('MDA1-003', 'E clubes (nome e cidade)', '1992/93 a 1996/97', 'ULIM Chișinău',
     'pacote: cadastro "ULIM Chișinău", cidade Chișinău, para o clube que só jogou a liga como Codru Călărași (nomes_fonte: '
     'rsssf "Codru Calarasi" e wikipedia "Codru Călăraşi", 1992/93 a 1996/97; 3º em 1993/94)',
     'Wikipédia ru 1993/94: «Кодру» 3º; en "Codru Călărași" redireciona para ULIM Chișinău. avisos-do-painel.md seção 4: '
     'clube que só jogou com o outro nome fica com o nome da época já no cadastro | SUGESTÃO: cadastro "Codru Călărași", '
     'cidade Călărași (a chave pode seguir o link); mexer em: coleta/comum-europa/clubes_mda.py (CLUBES)',
     RU + '1993/1994 ; https://en.wikipedia.org/wiki/Codru_Călărași', 'baixa', 'coleta-europa', 'aberto'),
    ('MDA1-004', 'E clubes (nome da época)', '1992 a 2018', 'FC Tiraspol; FC Bălți; Petrocub Hîncești; outros',
     'pacote: nenhuma entrada "epoca:" no clubes.csv; o painel mostraria "FC Tiraspol" no título de 1996/97 e nos vices de '
     '1998/99 (Constructorul), "FC Bălți" nos 3ºs de 1994/95 e 2009/10 (Olimpia) e em 2014/15-2018 (Zaria), "Petrocub" em '
     '2001/02 (FC Hîncești), "Politehnica UTM" em 2000/01 (Haiduc-Sporting), "FC Tighina" (Dinamo Bender), "Unisport-Auto" '
     '(Amocom, Sportul), "Milsami" em 2009/10 (Viitorul)',
     'D-03 e avisos-do-painel.md, seção 4; a aze-1 da mesma coleta já tem 21 entradas | SUGESTÃO: entradas epoca: pelos '
     'nomes de nomes_fonte; mexer em: coleta/comum-europa/clubes_mda.py e coleta/mda-1/importar.py (como o clubes_aze.py)',
     'docs/revisao/avisos-do-painel.md (seção 4)', 'baixa', 'coleta-europa', 'aberto'),
    ('MDA1-005', 'A edições e títulos', '1992 a 2025/26', '',
     'pacote: 35 campeões (Sheriff 21, Zimbru 8, Milsami 2, Petrocub 2, FC Tiraspol 1, Dacia 1), 35 vices e os 3ºs',
     'Wikipédia ru (Чемпионат Молдавии по футболу, tabela de medalhistas): os 35 campeões, vices e 3ºs iguais, com os '
     'nomes de época (Тилигул, Конструкторул, Олимпия, Кодру) | conferido',
     'https://ru.wikipedia.org/wiki/Чемпионат_Молдавии_по_футболу', 'baixa', 'coleta-europa', 'nao-e-erro'),
    ('MDA1-006', 'E clubes (continuidade)', '1992 a 2025/26', 'Zimbru Chișinău; Dacia Chișinău; Dacia Buiucani',
     'pacote: Zimbru Chișinău com a chave da urs-1 (Burevestnik, Moldova, Nistru Kishinev); Dacia Chișinău (até 2017) e '
     'Dacia Buiucani (desde 2020/21) separados; clubes da Transnístria com país MDA e observação, como o escopo',
     'urs-1 (pacote): "Zimbru Chișinău" (MDA); ru e en: o Dacia Chișinău acabou em 2017/18 e o Dacia Buiucani é outro '
     'clube | conferido',
     'https://ru.wikipedia.org/wiki/Чемпионат_Молдавии_по_футболу', 'baixa', 'coleta-europa', 'nao-e-erro'),
]
w = csv.writer(open(S + '/achados_MDA1.csv', 'w', encoding='utf-8', newline=''))
w.writerow(H)
for r in L:
    w.writerow([r[0], 'mda-1'] + list(r[1:]))
print(len(L), 'achados')
