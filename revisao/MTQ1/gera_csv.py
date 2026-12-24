"""Revisão MTQ1 (24/12/2026): grava os achados da 1ª revisão da mtq-1 no CSV do formato da revisão.
Uso (raiz): python -I revisao/MTQ1/gera_csv.py <SCRATCH>/RC6/achados_MTQ1.csv"""
import csv
import sys

H = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
R = 'https://www.rsssf.org/tablesm/'
F = 'https://www.rsssf.org/tablesf/'
WF = 'https://fr.wikipedia.org/wiki/'
A = [
    ('B rebaixados (faltam: linha de corte)', '1951/52; 1955/56; 1956/57; 1958/59 a 1968/69; 1970/71 a 1978/79',
     '62 clubes (lista em revisao/MTQ1/linha_corte_faltam.txt; ex.: 1968/69 Good Luck e US Robert; 1975/76 Good Luck, '
     'Club Franciscain, Club Colonial e Renouveau)',
     'pacote fb33efef: nenhum rebaixado de 1951/52 a 1999/00 (a marca só sai da palavra "Relegated"); os 62 clubes que estão '
     'abaixo da linha tracejada da tabela publicada ficam sem a marca',
     'RSSSF martinpre61 e martin79: as tabelas finais têm a linha "-----" de corte (ex.: 1968/69: "8.Stade Spiritain 18 32 / '
     '---- / 9.Good Luck 18 31 / 10.US Robert 18 23"; de 1976/77 a 1978/79 dois grupos com a linha depois do 8º). Nenhum dos 62 '
     'joga a 1ª divisão no ano seguinte do pacote, e o número que sai bate com os promovidos da página ("Promoted: Essor, Good '
     'Luck and Eclair", "SC Lamentinois and Samaritaine promoted"). A exceção é 1954/55 (linha depois do 5º; os 3 de baixo '
     'jogam 1955/56), que fica de fora; 1979/80 também (1980/81 só tem o campeão). Precedentes: ATG1-001 (antig03, os 4 abaixo '
     'da linha caem) e BOT1-001 (bots01, bots92). Script: revisao/MTQ1/linha_corte.py | SUGESTÃO: marcar "rebaixado" nos 62, '
     'com a nota "abaixo da linha de corte da tabela da RSSSF; não joga a temporada seguinte"; fonte: ' + R + 'martinpre61.html , '
     + R + 'martin79.html ; mexer em: coleta/mtq-1/importar.py (_tabela_pagina: ler a linha tracejada) ou '
     'coleta/mtq-1/explicacoes.py (REBAIXADOS_OUTRAS_FONTES com a lista) e, no código comum, '
     'coleta/comum-concacaf/classificacao_comum.py (rebaixados_do_ano: linha de corte + ausente no ano seguinte, como no ATG1-001)',
     R + 'martinpre61.html ; ' + R + 'martin79.html', 'alta', 'coleta-concacaf', 'aberto'),
    ('B rebaixados (a mais)', '2012/13', 'CS Bélimois; US Marinoise',
     'pacote: CS Bélimois (11º) e US Marinoise (12º) marcados "rebaixado"; os dois jogam a 2013/14 do pacote',
     'RSSSF frant2013 (Martinica, 2ª versão da tabela, no fim da página): "11.CS Bélimois ... 53 / 12.US Marinoise ... 50" sem '
     '"Relegated" e a nota "it was decided to keep 14 clubs in the league; therefore, Bélimois and Marinoise were not '
     'relegated". A 1ª versão (a que o pacote leu) ainda tinha "Relegated" e "the league may remain with 14 clubs". Wikipédia '
     'fr 2012-2013 (Tableau d\'honneur): relégués só Étoile Basse-Pointe e Assaut | SUGESTÃO: tirar a marca dos dois, com a '
     'nota "não rebaixados: a liga ficou com 14 clubes"; fonte: ' + F + 'frant2013.html#mart , '
     + WF + 'Championnat_de_la_Martinique_de_football_2012-2013 ; mexer em: coleta/mtq-1/explicacoes.py (NAO_REBAIXADOS) e, '
     'no comum, coleta/comum-concacaf/classificacao_comum.py (_REL_NEGADO: acrescentar "not relegated", "remain(ed) with N '
     'clubs", "keep N clubs")',
     F + 'frant2013.html ; ' + WF + 'Championnat_de_la_Martinique_de_football_2012-2013', 'alta', 'coleta-concacaf', 'aberto'),
    ('A vice / B classificação (D-02)', '1947', 'Good Luck; Assaut; Club Franciscain',
     'pacote: vice Good Luck (2º do Groupe Centre); Assaut e Club Franciscain fora da classificação (os 6 clubes são todos do '
     'Groupe Centre)',
     'RSSSF martinpre61, bloco de 1947: "Final Ranking 1.Aigle Sportif 2.Good Luck 3.Intrépide ..." é a do Groupe Centre; o '
     'título saiu do "Championship play-off: Aigle Sportif champions; Other participants: Assaut, Club Franciscain" (campeões '
     'dos grupos Nord e Sud). O Good Luck não jogou o play-off. Pela D-02 (fase alcançada), o 2º e o 3º são Assaut e Club '
     'Franciscain, sem ordem conhecida (a página não dá os jogos). Nos outros anos do play-off (1946, 1948, 1949, 1949/50 e '
     '1950/51) o vice é o 2º do play-off, como deve | SUGESTÃO: vice vazio (como na D-31 b: vice não definido) com a nota "o '
     'play-off teve Aigle Sportif, Assaut e Club Franciscain, sem os resultados"; Assaut e Club Franciscain logo abaixo do '
     'campeão, sem ordem, e depois Good Luck e os outros do Groupe Centre; fonte: ' + R + 'martinpre61.html ; mexer em: '
     'coleta/mtq-1/importar.py (a classificação de 1947 em _tabela_pagina / EXTRAS)',
     R + 'martinpre61.html', 'alta', 'coleta-concacaf', 'aberto'),
    ('A campeão (edição sem campeão x 2ª fonte)', '1983; 1986/87', 'RC Rivière-Pilote; Excelsior (Martinica)',
     'pacote: 1983 e 1986/87 com o campeão desconhecido (lista da RSSSF: "not known"); RC Rivière-Pilote com 4 títulos e '
     'Excelsior com 2',
     'Wikipédia fr (Palmarès e Bilan par club): "1983 : Racing Club de Rivière-Pilote" (5 títulos: 1982, 1983, 2008, 2010 e '
     '2012) e "1987 : Excelsior" (3 títulos: 1987, 1988 e 1989). Os artigos do RC Rivière-Pilote na fr (infobox: 5) e na en '
     '("1982, 1983, 2008, 2010, 2012") e o RC Rivière-Pilote entre os inscritos da Copa dos Campeões CONCACAF de 1984 dizem o '
     'mesmo; o ogol (calendários da coleta) também dá RC Rivière-Pilote e Excelsior, mas parece copiar a fr. A RSSSF não tem '
     'certeza nem do ano do título que dá ("1982 [1981/82 or 1982/83?]"). Ver MTQ1-D1 | SUGESTÃO: decisão MTQ1-D1 '
     '(recomendação: manter desconhecido e escrever a alternativa na observação das duas edições); fonte: '
     + WF + 'Championnat_de_Martinique_de_football , https://en.wikipedia.org/wiki/RC_Rivi%C3%A8re-Pilote ; mexer em: '
     'coleta/mtq-1/explicacoes.py (texto da edição)',
     WF + 'Championnat_de_Martinique_de_football ; ' + WF + 'Racing_Club_de_Rivi%C3%A8re-Pilote ; '
     'https://en.wikipedia.org/wiki/1984_CONCACAF_Champions%27_Cup ; ' + R + 'martinchamp.html', 'media', 'coleta-concacaf',
     'aberto'),
    ('C mando (ogol)', '2011/12; 2012/13; 2013/14',
     'RC Rivière-Pilote x Golden Lion; Golden Star x Aiglon du Lamentin; RC Rivière-Pilote x US Robert; RC Rivière-Pilote x '
     'Good Luck; US Marinoise x Golden Lion',
     'pacote (= página): 2011/12 r7 RC Rivière-Pilote 1-0 Golden Lion e r20 RC Rivière-Pilote 0-0 Golden Lion (mesmo mando 2x); '
     '2012/13 r8 Golden Star 1-2 Aiglon e r21 Golden Star 2-1 Aiglon (2x); 2013/14 r4 RC Rivière-Pilote 2-1 US Robert e r17 de '
     'novo (2x); 2012/13 r3 RC Rivière-Pilote 1-1 Good Luck e r16 Good Luck 0-0 RC Rivière-Pilote; 2013/14 r2 US Marinoise 0-3 '
     'Golden Lion e r15 Golden Lion 1-0 US Marinoise',
     'ogol (cache da coleta, só usado para os escudos): os jogos de 23/10/2011, 05/01/2013 e 04/12/2013 são Golden Lion x RC '
     'Rivière-Pilote, Aiglon x Golden Star e US Robert x RC Rivière-Pilote, o que desfaz os 3 mandos repetidos; nos pares RC '
     'Rivière-Pilote/Good Luck (2012/13) e US Marinoise/Golden Lion (2013/14) o mando está invertido nos dois turnos. O placar '
     'é igual nos 7. Script revisao/MTQ1/ogol_x_pacote.py (linhas "mando" da saída). Dos 22 mandos repetidos em fase de liga '
     '(revisao/MTQ1/mandos.txt), 7 são jogos anulados e refeitos (certos), 3 são estes e os outros 12 (1948, 1949, 1960/61, '
     '2005/06 x5, 2006/07 x2, 2009/10 e 2010/11) não têm 2ª fonte; em 1948 o "Club Colonial 2-1 Aigle Sportif" do Groupe Centre aparece duas vezes, provável repetição da página | '
     'SUGESTÃO: trocar o mando nos 7 jogos pelo ogol, com a nota "mando pelo ogol; a RSSSF dá o inverso"; deixar os outros; '
     'fonte: https://www.ogol.com.br/jogo/2011-10-23-golden-lion-riviere-pilote/2025066 , '
     'https://www.ogol.com.br/jogo/2013-01-05-aiglon-golden-star/2513278 , '
     'https://www.ogol.com.br/jogo/2013-12-04-us-robert-riviere-pilote/3287608 ; mexer em: coleta/mtq-1/explicacoes.py (CORRIGE)',
     'https://www.ogol.com.br/jogo/2013-12-04-us-robert-riviere-pilote/3287608 ; ' + F + 'frant2014.html', 'media',
     'coleta-concacaf', 'aberto'),
    ('C placar (ogol)', '2011/12; 2012/13; 2013/14; 2014/15; 2023/24',
     'Essor-Préchotain; Aiglon du Lamentin; US Marinoise; US Riveraine',
     'pacote (= RSSSF): 2011/12 Club Colonial 3-2 Essor, Essor 1-2 Etoile de Basse-Pointe, Golden Star 1-1 Essor e US '
     'Diamantinoise 2-0 Essor; 2012/13 Aiglon 3-0 Good Luck; 2013/14 US Marinoise 4-2 Essor; 2014/15 Aiglon 4-2 Samaritaine; '
     '2023/24 US Riveraine 1-0 Club Péléen',
     'ogol: 4-2, 1-0, 1-0, 3-0; 3-1; 4-0; 4-1; 6-1. Dos 1.106 jogos casados (2011/12 a 2014/15, 2017/18 e 2021/22 a 2023/24), '
     '1.095 têm o mesmo placar; dos 11 diferentes, 3 são W.O. que o ogol mostra com o placar de campo (2023/24) e 8 são estes. '
     'A tabela da RSSSF fecha com os placares da RSSSF (a Wikipédia fr copia a RSSSF), então não há 3ª fonte | SUGESTÃO: manter '
     'a RSSSF e escrever na observação "o ogol dá X"; procurar a 3ª fonte na Ligue de Football de la Martinique '
     '(liguefoot-martinique.fff.fr) ou no France-Antilles; fonte: '
     'https://www.ogol.com.br/jogo/2011-08-27-club-colonial-essor-prechotain/2025023 , '
     'https://www.ogol.com.br/jogo/2024-04-13-us-riveraine-club-peleen/10302917 ; mexer em: coleta/mtq-1/explicacoes.py '
     '(EXPLICACOES)',
     'https://www.ogol.com.br/jogo/2011-08-27-club-colonial-essor-prechotain/2025023 ; ' + F + 'frant2012.html ; '
     + F + 'frant2024.html', 'media', 'coleta-concacaf', 'aberto'),
    ('D artilheiros (D-75)', '1991/92', 'Aiglon du Lamentin',
     'pacote: artilheiro de 1991/92 Eric Jean Luis (Aiglon), 16 gols, só da RSSSF (martin92, "Topscorer")',
     'D-75: artilheiro só com duas fontes que se conferem. Os outros 4 anos têm a 2ª fonte e batem: Wikipédia fr (infobox '
     '"meilleur buteur") 2005/06 Patrick Louis 25, 2007/08 Patrick Louis 18, 2008/09 Patrick Louis e Léonel Palméro 19 e '
     '2021/22 Kévin Parsemain 19. Para 1991/92 não há 2ª fonte (as páginas de temporada da Wikipédia começam em 2000/01) | '
     'SUGESTÃO: tirar o artilheiro de 1991/92 até uma 2ª fonte; fonte: ' + R + 'martin92.html , '
     + WF + 'Championnat_de_la_Martinique_de_football_2005-2006 ; mexer em: coleta/mtq-1/importar.py (artilheiros das linhas '
     '"Topscorer")',
     R + 'martin92.html ; ' + WF + 'Championnat_de_la_Martinique_de_football_2008-2009', 'media', 'coleta-concacaf',
     'aberto'),
    ('B fases (grupos fundidos)', '1946; 1947; 1948; 1949; 1949/50', '',
     'pacote: os "Known results" dos três grupos (Nord, Sud e Centre) estão numa fase só ("Primeira fase", tipo liga, sem '
     'grupo; em 1947 "Fase única" e sem o play-off); em 1948 são 39 jogos de 3 grupos na mesma "liga"',
     'RSSSF martinpre61: cada ano de 1946 a 1950/51 tem "Groupe Nord", "Groupe Sud" e "Groupe Centre" com os resultados '
     'conhecidos e o "Championship play-off" dos campeões dos grupos (ex.: o bloco de 1948) | SUGESTÃO: "Primeira fase" do tipo '
     'grupos, com o grupo (Nord, Sud ou Centre) em cada jogo, e em 1947 a fase do play-off (sem jogos, com a nota); fonte: '
     + R + 'martinpre61.html ; mexer em: coleta/mtq-1/importar.py (os trechos de 1946 a 1950/51) e fases.csv',
     R + 'martinpre61.html', 'media', 'coleta-concacaf', 'aberto'),
    ('C datas (intervalo, decisão de 23/12)', '1999/00 a 2025/26 (cerca de 116 linhas de data)', '',
     'pacote: os jogos das linhas de data com dois dias ou intervalo ("[Jan 25,26]", "[Oct 4-6]", "[Dec/Jan]") estão sem data e '
     'sem observação (947 jogos sem data têm a observação vazia); nenhum jogo tem "data entre"',
     'Decisão do Guilherme de 23/12 (docs/coleta/pedidos-concacaf.md, "Pendências da revisão", item 1): nas 41 ligas, o jogo '
     'fica sem data e com "data entre dd/mm/aaaa e dd/mm/aaaa (a página dá só o intervalo)" na observação. Ex.: martin03, '
     '2002/03, rodada 13 "[Jan 25,26]". O pacote da mtq-1 não foi refeito depois de 56be6d25 e o leitor é o da liga '
     '(coleta/mtq-1/ler_rsssf.py). Contagem: revisao/MTQ1/datas_intervalo.py | SUGESTÃO: pôr a observação "data entre ..." '
     'nesses jogos; fonte: ' + R + 'martin03.html ; mexer em: coleta/mtq-1/ler_rsssf.py (a leitura da linha de data) ou usar '
     'a do coleta/comum-concacaf/rsssf_concacaf.py',
     R + 'martin03.html ; ' + R + 'martin02.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('B pontuação e textos', '1919 a 1945 e 1980/81 a 1998/99 (edições sem tabela); 1919; 1986/87; 1991/92; 1992/93',
     'RC Arlésien; Espoir de Sainte-Luce',
     'pacote: pontuação 3-2-1 preenchida nas edições sem tabela e sem jogos (a ficha diz "Pontos por vitória: 1919 a 1969/70: '
     '3"; a glp-1 deixa vazio nesses casos); 1919 com num_clubes 1 (a página: "3 clubs"); a observação de 1986/87 diz "só o '
     'campeão ..." e "campeão desconhecido"; 1991/92 RC Arlésien com ajuste +2 "punição/bônus de pontos"',
     'RSSSF martin92: "7.RC Arlesian 26 10 4 10 25-34 50" (10+4+10 = 24 jogos em 26: é a linha da página que não fecha, não um '
     'bônus); martin93: "6.Espoirs 25 11 4 11" (26 em 25); martinpre61: 1919 "3 clubs" | SUGESTÃO: pontuação vazia onde não há '
     'tabela nem jogos; num_clubes 3 em 1919; observação de 1986/87 só com "campeão desconhecido"; 1991/92 sem ajuste e com a '
     'nota "a linha da página soma 24 jogos em 26" (e em 1992/93 "26 em 25"); fonte: ' + R + 'martin92.html , '
     + R + 'martin93.html ; mexer em: coleta/mtq-1/edicoes.py (pontuação) e coleta/mtq-1/explicacoes.py',
     R + 'martin92.html ; ' + R + 'martin93.html', 'baixa', 'coleta-concacaf', 'aberto'),
    ('A campeões e vices (2ª fonte)', 'todas (108)', '',
     'pacote: 105 campeões, 1934 anulado, 1983 e 1986/87 desconhecidos',
     'Wikipédia fr (Palmarès): 104 de 104 iguais nos anos em que as duas dão campeão (a fr dá campeão também em 1983 e 1987: '
     'MTQ1-004); 1934 "Pas de championnat"; contagem por clube igual (Franciscain 20, Colonial 19, Golden Star 16...). ogol '
     '(vencedor de cada calendário, revisao/MTQ1/ogol_vencedores.txt): de 1919 a 1981, 60 de 60 iguais; depois o ogol segue a '
     'fr. Wikipédia en: cópia da RSSSF. Páginas de temporada da Wikipédia fr (2000/01 a 2024/25, 24 páginas; '
     'revisao/MTQ1/wiki_tabelas.txt): campeão 24 de 24 e vice 22 de 22 nas temporadas de liga única. Vices de 1919 a 1999/00: '
     'só a RSSSF | SUGESTÃO: nada',
     WF + 'Championnat_de_Martinique_de_football ; https://en.wikipedia.org/wiki/Martinique_Championnat_National', 'baixa',
     'coleta-concacaf', 'nao-e-erro'),
    ('A edição anulada', '1934', 'Intrépide',
     'pacote: 1934 sem campeão, sem vice, sem classificação e sem jogos; observação "campeonato anulado com o Intrépide na '
     'frente"',
     'RSSSF martinchamp "annulled" e martinpre61 "Championship annulled with Intrépide leading the Fort-de-France '
     'championship"; Wikipédia fr "Pas de championnat"; Wikipédia en "The league was not held"; ogol sem vencedor em 1934. As '
     'fontes discordam só no motivo (anulado x não disputado); nenhuma dá título | SUGESTÃO: nada (D-31: sem vice)',
     WF + 'Championnat_de_Martinique_de_football ; ' + R + 'martinpre61.html', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
    ('C jogos e tabelas (ogol, rebaixados, 1996/97)', '2011/12 a 2025/26; 1996/97', '',
     'pacote: jogos de 2011/12 a 2023/24; rebaixados de 2000/01 em diante; 1996/97 com a pontuação 4-2-1 presumida',
     'ogol: 1.106 jogos casados, 1.095 com o mesmo placar (os outros em MTQ1-006 e 3 W.O.); tabelas calculadas com o ogol '
     'iguais às do pacote em 2012/13 e 2013/14 (1 ou 2 gols de diferença em 3 clubes) e com o mesmo campeão, vice e rebaixados '
     'em 2011/12 e de 2023/24 a 2025/26 (revisao/MTQ1/ogol_tabelas.txt). Rebaixados x Wikipédia fr (Tableau d\'honneur, '
     '2000/01 a 2024/25): iguais em todas, menos 2012/13 (MTQ1-002). 1996/97: só a pontuação 4-2-1 fecha com os jogos '
     'conhecidos e os pontos publicados (o Club Franciscain com 72 pontos em 22 jogos é impossível com 3-2-1) | SUGESTÃO: nada',
     'https://www.ogol.com.br/competicao/liga-martinica ; ' + R + 'martinguad97.html', 'baixa', 'coleta-concacaf',
     'nao-e-erro'),
    ('E clubes (identidade e homônimos)', 'todas', 'Intrépide; Racing Club (Martinica); os 6 de Guadalupe de 1996/97',
     'pacote: 65 clubes; Intrépide (Fort-de-France) sem sufixo; Racing Club (Martinica) separado do RC Rivière-Pilote; os 6 '
     'clubes de Guadalupe com o país GLP',
     'Nenhum nome colide com o banco nem com outro pacote, menos os 12 clubes de 1996/97, que são os mesmos da glp-1 (mesmo '
     'nome, país, cidade e região nos dois clubes.csv; revisao/MTQ1/clubes_e_gols.txt). O Intrépide de Guadalupe é "Intrépide '
     '(Guadalupe)" (Sainte-Anne, só 2000/01 na glp-1): não junta. O RC Rivière-Pilote foi fundado em 1961 (Wikipédia fr e en), '
     'então não é o Racing Club de Fort-de-France de 1949 a 1952/53. Os clubes da Martinica não estão em nenhuma competição do '
     'banco | SUGESTÃO: nada',
     WF + 'Racing_Club_de_Rivi%C3%A8re-Pilote', 'baixa', 'coleta-concacaf', 'nao-e-erro'),
]
w = csv.writer(open(sys.argv[1], 'w', encoding='utf-8', newline=''))
w.writerow(H)
for i, a in enumerate(A, 1):
    w.writerow([f'MTQ1-{i:03d}', 'mtq-1', *a])
print(len(A), 'achados')
