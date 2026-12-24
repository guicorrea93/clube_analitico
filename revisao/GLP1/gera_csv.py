"""Revisão GLP1 (24/12/2026): grava os achados da 1ª revisão da glp-1 no CSV do formato da revisão.
Uso (raiz): python -I revisao/GLP1/gera_csv.py <SCRATCH>/RC6/achados_GLP1.csv"""
import csv
import sys

H = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
R = 'https://www.rsssf.org/tablesg/'
F = 'https://www.rsssf.org/tablesf/'
M = 'https://www.rsssf.org/tablesm/'
WF = 'https://fr.wikipedia.org/wiki/'
A = [
    ('B rebaixados (a mais)', '2012/13', 'La Gauloise de Basse-Terre',
     'pacote 56be6d25: La Gauloise de Basse-Terre 3ª colocada (26 J, 71 pts) marcada "rebaixado"; joga a 2013/14 do pacote',
     'RSSSF frant2013, Guadalupe: "3.Gauloise (Basse-Terre) 26 12 9 5 40-29 71" sem "Relegated"; caem só Stade Lamentinois, '
     'Evolucas e Phare. O "Relegated" lido é o de "13.Gauloise (Trinité) 26 4 6 16 29-53 44 Relegated", da Promotion d\'Honneur '
     'Régionale 2012/13 da MARTINICA, mais abaixo na mesma página: o rebaixados_do_ano lê "o resto da página até o título da 2ª '
     'divisão" e, nas páginas frantAAAA (Guadalupe, Martinica, Guiana e Saint-Martin juntas), passa da seção de Guadalupe. A '
     'Wikipédia fr 2012-2013 (Tableau d\'honneur) e a en ("Relegated in 2012/13: Evolucas, Phare du Canal, Stade Lamentinois") '
     'dizem o mesmo. Nas outras temporadas de 2009/10 em diante os rebaixados batem com a tabela ou com as notas '
     '(revisao/GLP1/rebaixados_tabela.py) | SUGESTÃO: tirar a marca (nota nenhuma); no código, parar a busca no fim da seção do '
     'território (o próximo título de território ou "Cup Tournaments"); fonte: ' + F + 'frant2013.html , '
     + WF + 'Championnat_de_Guadeloupe_de_football_2012-2013 ; mexer em: coleta/glp-1/explicacoes.py (NAO_REBAIXADOS) e '
     'coleta/comum-concacaf/classificacao_comum.py (rebaixados_do_ano, o fim2 da última edição da página)',
     F + 'frant2013.html ; https://en.wikipedia.org/wiki/Guadeloupe_Division_of_Honor', 'alta', 'coleta-concacaf', 'aberto'),
    ('D artilheiros (D-75)', '2002/03; 2003/04; 2005/06', 'Racing Club (Guadalupe); AS Gosier; JS Vieux-Habitants...',
     'pacote: 18 linhas de artilheiro (8 em 2002/03, 5 em 2003/04, 5 em 2005/06), só da RSSSF (guad03, guad04 e guad06, "Top '
     'Scorers"/"Topscorers")',
     'D-75: artilheiro só com duas fontes que se conferem. A Wikipédia fr só tem páginas de temporada de 2008/09 em diante (e sem '
     'artilheiro); a en não tem; o ogol não tem esses anos. Nenhuma 2ª fonte achada | SUGESTÃO: tirar as 18 linhas até uma 2ª '
     'fonte (ou guardar só o 1º de cada ano com a nota "só a RSSSF", se o Guilherme preferir); fonte: ' + R + 'guad03.html , '
     + R + 'guad04.html , ' + R + 'guad06.html ; mexer em: coleta/glp-1/importar.py (TOPS)',
     R + 'guad03.html ; ' + R + 'guad04.html ; ' + R + 'guad06.html', 'media', 'coleta-concacaf', 'aberto'),
    ('B 1996/97 (liga conjunta das Antilhas)', '1996/97',
     'Aiglon du Lamentin, Club Franciscain, CS Vauclinois, RC Rivière-Pilote, Rapid Club Lorrain, US Robert; Red Star (Guadalupe)',
     'pacote: os 107 jogos da liga conjunta (iguais, um a um, aos da mtq-1: data, mando, placar e rodada), com 24 jogos entre '
     'dois clubes da Martinica, 60 entre Guadalupe e Martinica e 23 entre dois de Guadalupe; classificação com os 6 de '
     'Guadalupe (Etoile campeão, 3º na conjunta; Red Star vice, 4º); num_clubes 12',
     'RSSSF guadchamp nota [*2]: "Etoile (Morne-á-l\'Eau) finished highest (3rd) of the Guadeloupe clubs in the combined league '
     'with Martinique" (só o campeão; a lista não dá vice); martinguad97: a tabela conjunta "1.Club Franciscain 72 ... 3.Etoile '
     '61 4.Red Star 57"; Wikipédia fr (Palmarès) e ogol: Étoile 1996-97. O escopo A (23/12) diz "os 6 da Martinica entram como '
     'adversários": os 24 jogos Martinica x Martinica não têm adversário de Guadalupe e já estão na mtq-1, então ficam '
     'contados nas duas competições. Ver GLP1-D1 | SUGESTÃO: decisão GLP1-D1 (recomendação: só os 83 jogos com clube de '
     'Guadalupe na glp-1; vice Red Star com a nota "2º clube de Guadalupe, 4º na tabela conjunta"; num_clubes 6); fonte: '
     + R + 'guadchamp.html , ' + M + 'martinguad97.html ; mexer em: coleta/glp-1/importar.py (SO_DO_PAIS, também nos jogos)',
     R + 'guadchamp.html ; ' + M + 'martinguad97.html', 'media', 'coleta-concacaf', 'aberto'),
    ('C observação (nota de várias linhas no jogo errado)', '2001/02; 2010/11',
     'AJCS x Etoile de Morne-à-l\'Eau; AJCS x AS Gosier; Amical Club x Juventus (Guadalupe); Red Star (Guadalupe) x CS Moulien',
     'pacote: AJCS 0-4 Etoile (09/09/2001) com a observação "possibly Frégate dns]"; AJCS 0-0 AS Gosier (05/05/2002) com '
     '"knowingly played a suspended player]"; Amical Club 2-0 Juventus (30/04/2011) com "after Evolucas players"; Red Star 0-1 '
     'CS Moulien com "attacked referee]"; os jogos de cima ficam com a nota cortada ("originally reported 0-0:", "awarded 0-3, '
     'originally 2-2; Arsenal", "awarded 3-0; abandoned")',
     'RSSSF guad02 (rodada 1 e rodada 22) e frant2011 (30/04/2011): a nota entre colchetes do jogo de cima continua na linha de '
     'baixo, recuada na coluna da direita ("Gosier awd Frégate [awarded 3-0; originally reported 0-0: / possibly Frégate dns]"; '
     '"Arsenal awd Etoile [awarded 0-3, originally 2-2; Arsenal / knowingly played a suspended player]"; "JSVH awd Evolucas '
     '[awarded 3-0; abandoned / after Evolucas players / attacked referee]"). É o defeito GUY1-003, consertado no '
     'rsssf_concacaf.py em 56be6d25, mas a glp-1 tem leitor próprio | SUGESTÃO: juntar os pedaços à nota do jogo de cima e '
     'limpar a observação dos 4 jogos; fonte: ' + R + 'guad02.html , ' + F + 'frant2011.html ; mexer em: '
     'coleta/glp-1/ler_rsssf.py (nota recuada de várias linhas, como no rsssf_concacaf.py)',
     R + 'guad02.html ; ' + F + 'frant2011.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('C datas (intervalo, decisão de 23/12)', '1999/00 a 2023/24 (cerca de 58 linhas de data)', '',
     'pacote: os jogos das linhas de data com dois dias ou intervalo ("[Sep 14,15]", "[Apr 4-6]", "[Dec 13-15]") estão sem data '
     'e sem observação (461 jogos sem data têm a observação vazia); nenhum jogo tem "data entre"',
     'Decisão do Guilherme de 23/12 (docs/coleta/pedidos-concacaf.md, "Pendências da revisão", item 1): nas 41 ligas, o jogo '
     'fica sem data e com "data entre dd/mm/aaaa e dd/mm/aaaa (a página dá só o intervalo)" na observação. Ex.: guad03 "[Apr '
     '4-6]". A glp-1 tem leitor próprio (coleta/glp-1/ler_rsssf.py); contagem: revisao/GLP1/datas_intervalo.py | SUGESTÃO: pôr '
     'a observação "data entre ..." nesses jogos; fonte: ' + R + 'guad03.html ; mexer em: coleta/glp-1/ler_rsssf.py',
     R + 'guad03.html ; ' + R + 'guad02.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('E nomes do ogol / clube excluído', '2015/16 a 2024/25', 'USR; AS Le Moule; US Cambrefort',
     'pacote: o "USR Sainte-Rose" e o "AS Moulienne" do ogol ficaram sem clube (a coleta escreveu que "nada liga" a um clube do '
     'pacote); 2024/25: o US Cambrefort, excluído, não aparece na classificação nem na observação da edição',
     'O ogol tem o "USR Sainte-Rose" nos calendários de 2017/18, 2018/19 e 2021/22 (o campeão de 2015/16 e 2016/17 na página '
     'do ogol) e o "AS Moulienne" com 26 jogos em 2024/25: são o USR (Sainte-Rose; Wikipédia fr "Unité sainte rosienne") e o '
     'AS Le Moule (9º da tabela de 2024/25). Com os dois nomes, 50 jogos a mais casam com o ogol e todos têm o mesmo placar '
     '(revisao/GLP1/ogol_x_pacote.py). RSSSF frant2025: "-.US Cambrefort excluded"; o ogol tem os jogos dele em 2024/25 | '
     'SUGESTÃO: "USR Sainte-Rose" -> USR e "AS Moulienne" -> AS Le Moule no nomes_ogol.py (escudos); na observação de '
     '2024/25: "o US Cambrefort foi excluído (a página não dá os números)"; fonte: '
     'https://www.ogol.com.br/jogo/2018-09-16-usr-sainte-rose-la-gauloise/7205607 , ' + F + 'frant2025.html ; mexer em: '
     'coleta/comum-concacaf/nomes_ogol.py e coleta/glp-1/explicacoes.py',
     'https://www.ogol.com.br/jogo/2018-09-16-usr-sainte-rose-la-gauloise/7205607 ; ' + F + 'frant2025.html', 'baixa',
     'coleta-concacaf', 'aberto'),
    ('A textos da competição e das edições', '1945/46; 1987/88 em diante; 1996/97', '',
     'pacote: a observação da competição diz "Pontuação de 4 pontos por vitória, 2 por empate e 1 por derrota" (vale só de '
     '1987/88 em diante); 1945/46 com "só o campeão (lista da RSSSF ...)" e "campeão desconhecido" juntos; a ficha diz "1944/45 e '
     '1945/46: dois grupos e uma final"',
     'RSSSF guad45: "Championship played by 12 teams (6 in 2 groups)" só em 1944/45; guad47: "first season played in single '
     'group (before there were separate leagues for Grande-Terre and Basse-Terre)"; não há página de 1945/46, só a lista '
     '("unknown [CS Moulien finished 4th]") | SUGESTÃO: "pontuação 4-2-1 de 1987/88 em diante"; 1945/46 só "campeão '
     'desconhecido; CS Moulien 4º (lista da RSSSF)", sem dizer o formato; fonte: ' + R + 'guad45.html , ' + R + 'guad47.html ; '
     'mexer em: coleta/glp-1/importar.py (observação da competição) e coleta/glp-1/edicoes.py',
     R + 'guad45.html ; ' + R + 'guad47.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('A campeões (2ª fonte)', 'todas (88)', '',
     'pacote: 86 campeões da lista da RSSSF; 1945/46 e 1958/59 sem campeão',
     'Wikipédia fr (Palmarès, de 1951/52 em diante): 69 de 72 iguais; diverge em 1983/84 (fr: CS Moulien; pacote: JS '
     'Capesterre), 1984/85 (fr: Siroco; pacote: CS Moulien) e 1993/94 (fr: Jeunesse de Trois-Rivières; pacote: CS Moulien), e '
     'dá "inconnu" em 1957/58, 1958/59 e 1960/61. Nos 3 anos a RSSSF tem mais apoio: o ogol (vencedor de cada calendário) dá JS '
     'Capesterre, CS Moulien e CS Moulien; na Copa dos Campeões CONCACAF de 1985 entraram JS Capesterre e Moulien (nenhum '
     'Siroco) e na de 1995 o Moulien; o artigo do CS Moulien na fr conta 1985 e não 1984 (e não lista 1993/94); o da en conta 1983-84, 1984-85 e 1993-94. ogol: 69 de '
     '70 iguais (só 1951/52: ogol Arsenal, RSSSF e fr Red Star). Wikipédia en: cópia antiga da RSSSF. 1937 a 1950/51: só a '
     'RSSSF (e a cópia da en) | SUGESTÃO: nada',
     WF + 'Championnat_de_Guadeloupe_de_football ; https://en.wikipedia.org/wiki/1985_CONCACAF_Champions%27_Cup ; '
     'https://en.wikipedia.org/wiki/1995_CONCACAF_Champions%27_Cup ; ' + WF + 'Club_sportif_moulien', 'baixa',
     'coleta-concacaf', 'nao-e-erro'),
    ('A edições sem campeão (D-31)', '1945/46; 1958/59', 'CS Moulien',
     'pacote: 1945/46 sem campeão e sem vice, só o CS Moulien em 4º; 1958/59 sem campeão e sem classificação',
     'RSSSF guadchamp: "1945/46 unknown [CS Moulien finished 4th]" e "1958/59 unknown"; Wikipédia fr "De 1957 à 1959 : '
     'Inconnu"; Wikipédia en "1945–46: unknown", "1958–59: unknown"; o ogol não tem as duas edições. Nenhuma fonte dá campeão; '
     'sem vice, como manda a D-31 | SUGESTÃO: nada (o texto da observação de 1945/46 está no GLP1-007)',
     R + 'guadchamp.html ; ' + WF + 'Championnat_de_Guadeloupe_de_football', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
    ('E clubes (Intrépide e homônimos)', 'todas', 'Intrépide (Guadalupe); Etoile de Morne-à-l\'Eau; La Gauloise de Basse-Terre; '
     'Racing Club, Red Star, Arsenal, Juventus, Zénith e AS Dragon (Guadalupe)',
     'pacote: 58 clubes; o Intrépide de Sainte-Anne (2000/01, "Intrepide Ste A") é "Intrépide (Guadalupe)"; o da Martinica '
     '(Fort-de-France) é "Intrépide" na mtq-1',
     'Clubes diferentes (cidades diferentes, nenhuma fonte os liga) e nomes diferentes: não juntam. Nenhum nome da glp-1 colide '
     'com o banco (o banco tem "AS Dragon" do Taiti, "Red Star" da França e "Arsenal" da Inglaterra: a glp-1 usa o sufixo) nem com '
     'outro pacote, menos os 12 de 1996/97, iguais aos da mtq-1 em nome, país, cidade e região (revisao/GLP1/clubes_e_gols.txt). '
     'As identidades presumidas não têm prova contra; o ogol confirma USR = "USR Sainte-Rose" (GLP1-006) | SUGESTÃO: nada',
     R + 'guad01.html', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
    ('C jogos e tabelas (ogol, rebaixados)', '2017/18 a 2025/26; 2009/10 a 2021/22', '',
     'pacote: jogos de 2017/18 a 2022/23 e as tabelas e os rebaixados de 2009/10 em diante',
     'ogol: 517 jogos casados (com os dois nomes do GLP1-006), 517 com o mesmo placar e o mesmo mando; tabelas calculadas com o '
     'ogol iguais às do pacote, clube a clube, em 2017/18 e 2018/19, e nos 8 da Poule haute de 2022/23 '
     '(revisao/GLP1/ogol_tabelas.txt). Rebaixados x Wikipédia fr/en (2012/13 a 2021/22): iguais, menos 2012/13 (GLP1-001). As '
     'datas a mais de 10 dias do ogol (2017/18 r3, 2018/19 r1 e r21) são jogos adiados: o ogol põe a data da rodada | '
     'SUGESTÃO: nada',
     'https://www.ogol.com.br/jogo/2018-09-16-cs-moulien-as-gosier/7205602 ; ' + F + 'frant2019.html', 'baixa',
     'coleta-concacaf', 'nao-e-erro'),
]
w = csv.writer(open(sys.argv[1], 'w', encoding='utf-8', newline=''))
w.writerow(H)
for i, a in enumerate(A, 1):
    w.writerow([f'GLP1-{i:03d}', 'glp-1', *a])
print(len(A), 'achados')
