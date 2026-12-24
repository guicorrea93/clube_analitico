"""Revisão GUF1 (24/12/2026): grava SCRATCH/RC6/achados_GUF1.csv (1ª revisão da guf-1, pacote 56be6d25).
Uso (raiz): python -I revisao/GUF1/gera_csv.py <SCRATCH>"""
import csv, sys

SCRATCH = sys.argv[1]
CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade', 'quem_corrige', 'situacao']
R = 'https://www.rsssf.org/tablesf/'
WFR = 'https://fr.wikipedia.org/wiki/Championnat_de_Guyane_de_football'
WEN = 'https://en.wikipedia.org/wiki/French_Guiana_R%C3%A9gional_1'
L = [
    ('B rebaixados', '2001/02', 'US Macouria',
     'a edição tem só o campeão (AJ Saint-Georges); nenhum rebaixado',
     'a página da temporada diz "Champions: AJ Saint-Georges. No further data available. Relegated: US Macouria. Promoted: EF Iracoubo" (linhas 11-13); o US Macouria não joga 2002/03 e volta em 2003/04 ("Promoted: ASC Remire and US Macouria", frguy03) | SUGESTÃO: US Macouria na lista de baixo (D-38) com a marca de rebaixado, como a D-134 mandou para os rebaixados fora da classificação parcial da lca-1; fonte: ' + R + 'frguy02.html ; mexer em: coleta/guf-1/explicacoes.py REBAIXADOS_OUTRAS_FONTES["2001/02"] e importar.py (linha fora da classificação, como na lca-1)',
     R + 'frguy02.html', 'alta', 'coleta-concacaf', 'aberto'),
    ('C jogos (fonte nova)', '2024/25 (e 2020/21)', '-',
     'a 2024/25 tem só a tabela da RSSSF (16 rodadas; as 10 últimas canceladas), nenhum jogo; a 2020/21 (abandonada) só as tabelas dos dois grupos na parada',
     'o ogol (cache da coleta, data/cache/ogol-guf-1/189053.json, baixado só para os escudos) tem os 112 jogos das rodadas 1 a 16 da 2024/25 com placar (as rodadas 17 a 26 vêm "ANU"); a soma dá a tabela da RSSSF em vitórias, empates e derrotas em 9 dos 14 clubes, e exata em 2 (ASC Le Geldar, ASU Grand Santi); as diferenças maiores são de clubes com pontos tirados e W.O. dados pela liga (SC Kouroucien -13, USC Montsinery -4), que o ogol mostra com o placar de campo. Na 2020/21, 60 jogos com placar, 8 de 15 linhas exatas. Nas temporadas que o ogol tem e o pacote também, 580 de 599 placares iguais | SUGESTÃO: ver GUF1-D2 (importar os 112 jogos com fonte "ogol", a tabela da RSSSF continua a classificação, e os jogos dados pela liga com a observação); fonte: https://www.ogol.com.br/jogo/2025-06-29-grand-santi-sc-kourou/10787112 (e os outros do 189053.json); mexer em: coleta/guf-1/outras_fontes.py e importar.py',
     'data/cache/ogol-guf-1/189053.json ; data/cache/ogol-guf-1/150135.json ; revisao/GUF1/ogol_tabelas.txt', 'media', 'coleta-concacaf', 'aberto'),
    ('E clubes (identidade e nome)', '1994/95 a 2000/01; 2008/09 a 2016/17', 'AS Jahouvey; AOJ Mana',
     'dois clubes: "AS Jahouvey" (ASJ Mana, campeão de 1994/95 e 1997/98, e o "Mana" de 1990/91 e 1992/93) e "AOJ Mana" (o "Mana" de 2005 em diante)',
     'o nome certo é Javouhey (a aldeia de Javouhey, em Mana): Wikipédia fr e en ("AS Javouhey", "AS Javouhey Mana"), Soccerway ("AS Javouhey Mana") e ogol ("AO Javouhey de Mana"); "Jahouvey" é a grafia da RSSSF. E a Wikipédia fr trata os dois como um clube só: o artigo se chama "Association omnisports Javouhey de Mana" (= AOJ Mana) e dá a ele os dois títulos do AS Javouhey (1994/95 e 1997/98); o ogol dá ao AOJ Mana de 2011/12 o nome "AO Javouhey de Mana" (equipe 63594) | SUGESTÃO: nome de exibição "AS Javouhey" (a grafia "Jahouvey" fica em nomes_fonte); juntar ou não os dois é a GUF1-D1; fonte: https://fr.wikipedia.org/wiki/AS_Javouhey , ' + WEN + ' ; mexer em: coleta/guf-1/clubes_guf.py (REGRAS de "jahouvey" e "mana")',
     'https://fr.wikipedia.org/wiki/AS_Javouhey ; data/cache/ogol-guf-1/27605.json', 'media', 'coleta-concacaf', 'aberto'),
    ('A edições (texto)', '1962/63 a 1995/96 (30 edições), 1985/86, 1988/89, 1990/91, 2000/01, 2001/02', '-',
     'edicoes.csv: num_clubes 0 em todas as edições sem jogos, também nas que têm a tabela inteira (1985/86, 1990/91 e 2000/01 com 12 clubes; 1988/89 com os 6 primeiros); formato "sem jogos (só a tabela final)" nas 28 edições que só têm o campeão (e nas 2 com campeão e vice), que não têm tabela nenhuma',
     'a classificacao_final.csv tem 12 clubes em 1985/86, 1990/91 e 2000/01 (as páginas frguy86, frguy91 e frguy01 dão a tabela inteira) | SUGESTÃO: num_clubes 12 nas três (e vazio, não 0, onde não se sabe); formato "sem jogos (só o campeão)" ou "(só o campeão e o vice)" nas edições sem tabela; fonte: ' + R + 'frguy86.html , frguy91.html , frguy01.html ; mexer em: coleta/guf-1/importar.py (num_clubes e formato() da edição)',
     'data/coleta/guf-1/pacote/edicoes.csv ; revisao/GUF1/varredura.txt', 'baixa', 'coleta-concacaf', 'aberto'),
    ('D artilheiros', '2004/05; 2006/07', 'Ambel Difou; Martin Cleberson; Endson Udson; Jose Santos da Silva; Clerency Quincy; Yemounou Quincy; Anson Udson',
     '9 linhas de artilheiro, todas da RSSSF: o 1º de cada ano e mais 4 em 2004/05 e 2 em 2006/07',
     'a Wikipédia en (Top goalscorers) confirma só o 1º de cada ano: 2004/05 Saint-Ange Golitin (Saint-Georges) 20, 2005/06 Guy Diagne (Le Geldar) 23 e 2006/07 Anson "Hudson" (Macouria) 19 (a RSSSF escreve "Udson"); do 2º para baixo há uma fonte só; 2022/23 a 2024/25 a Wikipédia dá Charlot 17, Soga 32 e Haabo 25, sem 2ª fonte (certo ficarem fora) | SUGESTÃO: deixar só os três primeiros (D-75), com a grafia "Anson Hudson" e o "Udson" da RSSSF na fonte; fonte: ' + WEN + '#Top_goalscorers ; mexer em: coleta/guf-1/importar.py (leitura dos "Topscorers")',
     WEN + ' ; ' + R + 'frguy05.html , frguy06.html , frguy07.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('E clubes (cidade)', 'todas', 'ASC Agouado; ASC Karib; ASC Ouest; Loyola OC; Dynamo de Soula; Cosma Foot',
     '10 dos 46 clubes sem cidade',
     'a Wikipédia en (Clubs, 2022/23) dá Agouado = Apatou, Karib = Cayenne, Ouest = Saint-Laurent-du-Maroni, Loyola = Rémire-Montjoly, Dynamo de Soula = Macouria; a fr de 2016/17 dá Cosma Foot = Saint-Laurent-du-Maroni | SUGESTÃO: preencher as 6 cidades; fonte: ' + WEN + '#Clubs , https://fr.wikipedia.org/wiki/Championnat_de_Guyane_de_football_2016-2017 ; mexer em: coleta/guf-1/clubes_guf.py (cidades)',
     WEN, 'baixa', 'coleta-concacaf', 'aberto'),
    ('A títulos e vices', 'todas (63)', '-',
     '61 campeões e 2 edições sem campeão (2020/21 e 2021/22, sem vice: D-31); 33 vices',
     'campeões: Wikipédia en ("Previous winners") 63 de 63 iguais, inclusive as duas abandonadas; Wikipédia fr (Palmarès) 62 de 62 (1986/87 ela dá "Classement inconnu"; a en dá o ASL Le Sport Guyanais, como o pacote); a fr cita para 2020/21 e 2021/22 o relevé de décisions da Ligue de football de la Guyane (21/05/2021) e o PV da comissão de 17/05/2022 ("titre non décerné"). Vices: a fr dá 31, e 30 são iguais; em 1996/97 ela repete "US Sinnamary" como vice (erro de digitação; o pacote dá o Geldar, 2º da tabela que a página diz estar errada, decisão de 23/12); os vices de 1985/86 e 1988/89 só a RSSSF tem. "EF Miracoubo" (1998/99) = EF Iracoubo. Os pontos que a coleta pediu (1996/97 e 1998/99, ordem pelos pontos finais entre colchetes) seguem a página',
     WFR + ' ; ' + WEN, 'baixa', 'coleta-concacaf', 'nao-e-erro'),
    ('B rebaixados', '1996/97 a 2024/25 (25 edições)', '-',
     '56 rebaixados marcados',
     'conferidos com as linhas "Relegated", as notas e as repescagens de todas as páginas: iguais, inclusive os desfeitos em nota (2009/10: o AS Oyapock no lugar do Olympique, "eventually Oyapock were relegated instead of Olympique"; 2015/16: o Iracoubo cai e o Cosma fica), os da repescagem (2012/13 ASC Black Stars, "Grand Santi promoted, Black Stars relegated"; 2013/14 AJ Saint-Georges; 2024/25 SC Kouroucien), 2005/06 (só o Olympique; o Iracoubo e o Saint-Georges salvos pela ampliação) e os 7 da 2022/23 nos dois grupos. 2020/21 "no relegation" e 2021/22 abandonada, sem rebaixado. Só falta o de 2001/02 (GUF1-001). O 56be6d25 não mudou a classificação da guf-1 (só 3 observações de jogo ficaram inteiras e o clubes.csv ganhou os nomes do ogol)',
     'revisao/GUF1/rebaixados.py ; revisao/GUF1/continuidade.txt ; revisao/GUF1/regressao_56be6d25.txt', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
    ('B/C tabelas e jogos', '2011/12, 2016/17 a 2023/24', '-',
     'tabelas e jogos da RSSSF; pontuação 4-2-1 desde 1996/97',
     'Wikipédia fr (páginas de temporada): 2016/17 12/12 e 2018/19 12/12 linhas iguais; 2022/23 os números de 17 dos 19 clubes iguais, e o campeão e o vice somam a final (a posição do pacote é a da D-02, juntando os dois grupos); a fr confirma a pontuação 4-2-1. ogol: 599 jogos casados, 580 placares iguais; das 13 diferenças, 6 são jogos dados pela liga (o ogol mostra o placar de campo: 2021/22 Oyapock x Saint-Georges, 2023/24 cinco) e 7 são de 2011/12 sem 3ª fonte (a tabela da RSSSF fecha com os jogos dela). Datas: 2021/22 a 2023/24, 97% no mesmo dia; 2011/12, 84 de 106. Os quatro jogos com derrota dada aos dois (2014/15 e 2022/23) estão com a observação e a tabela conta as duas derrotas. A varredura (com a pontuação 4-2-1) não acha pontos errados; o "clube com 2 jogos no dia" de 1999/00 é da página',
     'revisao/GUF1/wiki_fr_tabelas.txt ; revisao/GUF1/comparar_ogol.txt ; revisao/GUF1/comparar_ogol_10dias.txt ; revisao/GUF1/varredura.txt', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
    ('E clubes (homônimos)', 'todas', 'Racing Club (Guiana Francesa); Red Star (Guiana Francesa); CSC de Cayenne; AS Oyapock; FC Oyapock',
     '46 clubes; Racing Club e Red Star com o país; o CSC de Cayenne tem a grafia "Club Colonial"',
     'nenhum nome de exibição colide com o banco nem com glp-1, mtq-1 ou outro pacote; o teste de carga passa ("guf-1: 63 edições, 3113 jogos, 46 clubes novos -> OK"). O "Club Colonial" da Martinica (mtq-1) é outro clube e só divide a grafia, e o carregador casa pelo nome de exibição. AS Oyapock (2005/06 a 2011/12) x FC Oyapock (2018/19 em diante): o ogol usa a mesma equipe ("Oyapock", 63593) nos dois períodos, mas não há outra fonte da continuidade; pela regra do Pas Hamedan ficam separados. AS Sinnamary (1985/86) x US Sinnamary (fundado em 1952, Wikipédia fr): sem fonte que os ligue, ficam separados',
     'revisao/GUF1/homonimos.txt ; data/cache/ogol-guf-1/27605.json e 139337.json ; https://fr.wikipedia.org/wiki/Union_sportive_de_Sinnamary', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
]
with open(f'{SCRATCH}/RC6/achados_GUF1.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for i, (item, ed, cl, pa, fo, fonte, g, q, s) in enumerate(L, 1):
        w.writerow([f'GUF1-{i:03d}', 'guf-1', item, ed, cl, pa, fo, fonte, g, q, s])
print(len(L), 'achados')
