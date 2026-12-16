"""Revisão CGO1 (16/12/2026): grava os achados da primeira revisão da cgo-1 (coleta África, commit d85d18d2) em
<SCRATCH>/RC6/achados_CGO1.csv. Uso (raiz): python -I revisao/CGO1/gravar_achados.py <SCRATCH>"""
import csv, os, sys

SCRATCH = sys.argv[1]
RS = 'https://www.rsssf.org/tablesk/'
FR = 'https://fr.wikipedia.org/wiki/Championnat_du_Congo_de_football_'
EN = 'https://en.wikipedia.org/wiki/Congo_Ligue_1'
SW = 'https://www.soccerway.com/republic-of-the-congo/ligue-1-'
C = 'cgo-1'
Q = 'coleta-africa'
IMP = 'coleta/cgo-1/importar.py'
ED = 'coleta/cgo-1/edicoes.py'
CL = 'coleta/cgo-1/clubes_cgo.py'
COM = 'coleta/comum-africa/rsssf_africa.py'

# (item, edição, clube, o_que_esta_no_painel, o_que_a_fonte_diz, fonte, gravidade, quem_corrige, situacao)
A = [
    # 001
    ('A vice', '2005', 'Saint Michel de Ouenzé; Diables Noirs; Club 57; AS Police de Brazzaville',
     'vice Saint Michel de Ouenzé (o finalista que o código pôs em 2º pela "fase alcançada"); Diables Noirs 3º, Club 57 4º',
     'kong05 l.86-92: "Final [Oct 2] SMO abd Diables Noirs [abandoned at 2-2 in 87\' after riots]" + "NB: both finalists '
     'declared losers of the match after both sets of supporters had engaged in major crowd disturbances. Title awarded to '
     'AS Police who had won the third place match" (l.84: "AS Police 0-0 Club 57 [4-3 pen]"). A lista kongchamp.html dá '
     '"2005 AS Police [after disqualification of finalists]" SEM vice; a Wikipédia en também só o campeão. O vice SMO não '
     'tem fonte | SUGESTÃO: decisão D-CGO1-1 (rec. A: sem vice, como a lista; SMO e Diables Noirs com a nota "finalistas '
     'desclassificados" e o Club 57 depois do AS Police); fonte: ' + RS + 'kong05.html ; mexer em: ' + IMP +
     ' (ORDEM_FINAL["2005"] e o vice de importar.py l.451, que hoje é o 2º da classificação calculada)',
     RS + 'kong05.html', 'alta', Q, 'aberto'),
    # 002
    ('B classificação (clube que falta)', '2011; 2012', 'Ajax de Ouenzé',
     '2011 com 23 clubes e 2012 com 27: falta o Ajax de Ouenzé (3º da Poule de Brazzaville em 2011, 8º em 2012); a ordem '
     'dos outros eliminados anda uma casa',
     'kong2011 l.25 " 3 Ajax de Ouenzé  22 9 10 3 26-19 37" e kong2012 l.30 " 8 Ajax de Ouenzé  26 10 6 10 20-24 36 '
     'Excluded": a posição sem o ponto ("3 " e não "3.") não casa com o leitor da tabela (_LINHA_TAB exige "\\d+[.)]"); são '
     'as duas únicas linhas assim nas 46 páginas. A Wikipédia fr tem o Ajax nas duas (24 e 28 clubes) | SUGESTÃO: Ajax de '
     'Ouenzé 22 9 10 3 26-19 37 (2011) e 26 10 6 10 20-24 36 (2012), na ordem da D-02; fonte: ' + RS + 'kong2011.html , '
     + RS + 'kong2012.html , ' + FR + '2011 ; mexer em: ' + COM + ' (_LINHA_TAB: aceitar "N " sem ponto) ou ' +
     'coleta/cgo-1/ler_rsssf.py (CONSERTA_TEXTO "3 Ajax" -> "3.Ajax")', RS + 'kong2011.html', 'alta', Q, 'aberto'),
    # 003
    ('B rebaixados (faltam)', '1984; 1986; 1989; 2010; 2012; 2013; 2017',
     'US Comirail; Telesport; AS Kronembourg; FC Bilombé; Saint Michel de Loukoléla; Ajax de Ouenzé; AS Police de '
     'Brazzaville; Arc-en-Ciel Morandzambé; V.Club Mokanda; Pigeon Vert; Olympic de Nkayi; JS Bougainvillées; ASICO Sport '
     'de Dolisie; Olympic Vision; FC Cuvette; FC Nathaly\'s',
     '16 rebaixados sem a marca (o código só marca quem a linha da tabela diz "Relegated"; perde quem perdeu a repescagem, '
     'os "Excluded" e o "Relegated" da 1ª fase): 1984 US Comirail; 1986 Telesport; 1989 AS Kronembourg; 2010 FC Bilombé; '
     '2012 os 10 "Excluded"; 2013 FC Cuvette; 2017 FC Nathaly\'s. Todos somem da edição seguinte. Herdado: é o LBY1-001',
     'kong84 l.20-25 "10.US Comirail Makabana ... Relegation Playoff" + "Léopard (Dolisie) beat US Comirail Makabana"; '
     'kong86 l.22 e l.30-31 "SUCO Nkayi beat Telesport"; kong89 l.70 e l.75-76 "Kotoko de Mfoa 1-1 2-1 Kronembourg"; '
     'kong2010 l.53 "10.FC Bilombé ... Relegated" (Poule de Pointe-Noire); kong2012 l.29-58 "Excluded" + "NB: all clubs '
     'except those marked Excluded admitted to 2013 championship"; kong2013 l.599 "NB: FC Cuvette relegated, V. Club Mokanda '
     'promoted"; kong2017 l.596 "Nico-Nicoyé avoided relegation in the playoff, FC Nathaly\'s were relegated". A Wikipédia fr '
     '(Tableau d\'honneur, relégués) confirma 1984, 1986, 1989, 2013 e 2017, e diz "dix clubs sont relégués" em 2012 | '
     'SUGESTÃO: marcar os 16 como rebaixado (lista em revisao/CGO1/rebaixados.txt); fonte: as páginas citadas e ' + FR +
     '1986 ; mexer em: ' + IMP + ' (situação "rebaixado": ler "Relegation Playoff" + resultado da repescagem, "Excluded", '
     'as notas "... relegated" e a tabela da 1ª fase) — o mesmo conserto do LBY1-001', RS + 'kong84.html', 'alta', Q,
     'aberto'),
    # 004
    ('B classificação (clubes da 2ª divisão)', '2015', 'Pigeon Vert; Tout Puissant Mystère',
     '2015 com 20 clubes: Pigeon Vert e Tout Puissant Mystère em 19º e 20º (0 jogos) e o "Pigeon Vert x TP Mystère" '
     '(13/12/2015, n/p) como jogo da rodada 17 da liga',
     'kong2015 l.354-359: "Promotion Playoff [Dec 13, 2015] Pigeon Vert n/p TP Mystère" + "Promoted: Pigeon Vert": é a '
     'repescagem de acesso entre clubes da 2ª divisão, depois do fim da liga; a tabela da liga (l.16-38) tem 18 clubes, como '
     'a Wikipédia fr (participants = 18). O _TRECHO["2015"] vai até a linha 367 (pega a repescagem e o "CAF Playoff"). '
     'Herdado: é o LBY1-004 (plano 2.2) | SUGESTÃO: 18 clubes; tirar o jogo e os dois clubes; fonte: ' + RS +
     'kong2015.html , ' + FR + '2015 ; mexer em: ' + ED + ' (_TRECHO["2015"] = ("kong2015", 16, 353))',
     RS + 'kong2015.html', 'alta', Q, 'aberto'),
    # 005
    ('B classificação', '2007', 'Club 57',
     'Club 57 em 14º, "calculada (fora das tabelas publicadas)", abaixo do ASDP d\'Oyo (13º, 0 pontos)',
     'kong07 l.84 " 3.Club 57  6 2 3 1 11- 4  9  [Brazzaville]": 3º do grupo 1 com 9 pontos. O leitor da tabela lê "Club" '
     'e toma o "57" como número (o nome com algarismo não casa), e a linha some da tabelas_publicadas (o grupo 1 tem 6 '
     'linhas para 7 clubes) | SUGESTÃO: Club 57 entre os eliminados da 1ª fase com 9 pontos (5º a 7º pela D-02, junto do '
     'Ajax, do Etoile e do Patronage); fonte: ' + RS + 'kong07.html ; mexer em: ' + COM + ' (_LINHA_TAB: nome com número, '
     'ex. "Club 57", "Club 57 Tourbillon") ou o dicionário de nomes da tabela em coleta/cgo-1/ler_rsssf.py',
     RS + 'kong07.html', 'media', Q, 'aberto'),
    # 006
    ('B classificação (tabela não lida)', '2015', 'JS Talangaï; Diables Noirs; Etoile du Congo de Brazzaville; Tongo FC; '
     'JS Poto-Poto; Nico-Nicoyé; FC Bilombé; CARA; CS La Mancha',
     'classificação "calculada (fora das tabelas publicadas)", pelos pontos dos jogos: 2º JS Talangaï 35, 3º Diables Noirs '
     '33, 4º Etoile 33; 12º CARA 19, 14º FC Bilombé 17; 2015 entre as "sem tabela para conferir"',
     'kong2015 l.16-38 "Halfway Table (May 14; based on known results)": a ordem é a dos pontos "[p:]" ("actual number of '
     'points (reportedly) obtained"): 2.Etoile 33, 3.JS Talangaï 35 [p:32], 4.Diables Noirs 33 [p:31], 7.Tongo 26 [p:27], '
     '10.Nico-Nicoyé [p:20], 12.FC Bilombé [p:19], 14.CARA [p:18], 15.La Mancha [p:18]; a Wikipédia fr 2015 usa os '
     'mesmos pontos (JS Talangaï 32, Diables 31). O "[p:NN]" impede a leitura da linha | SUGESTÃO: a ordem e os pontos '
     'publicados (o [p:] como pontos, com o ajuste), na conferência como tabela; fonte: ' + RS + 'kong2015.html , ' + FR +
     '2015 ; mexer em: ' + COM + ' (linha_tabela: aceitar "[p:NN]") ou coleta/cgo-1/ler_rsssf.py', RS + 'kong2015.html',
     'media', Q, 'aberto'),
    # 007
    ('C pontos por vitória', '1961 a 1991 (31 edições)', '',
     'pontos_vitoria = 3 (Edicao.sistema 3-1-0 para todas); o painel mostra "3 pontos por vitória" em 1979 (print '
     'SCRATCH/RC6/CGO1/cls1979.png)',
     'a Wikipédia fr de cada temporada de 1979 a 1991 diz "Victoire : 2 points"; a soma dos pontos publicados é 2 x jogos '
     'em 1980 e 1983 a 1991 (ex.: 1985 264 = 2 x 132) e fica abaixo do mínimo de 3 pontos em 1979 (298 < 312); de 2002 em '
     'diante a fr e as tabelas dão 3 (2002 Abeilles 3 vitórias 9 pontos). Antes de 1979 (playoffs) também era 2 | '
     'SUGESTÃO: 2-1-0 de 1961 a 1991 (1994 a 2001 sem tabela: 3 só onde houver prova); fonte: ' + FR + '1979 , ' + FR +
     '1991 ; mexer em: ' + ED + ' (Edicao.sistema = (2, 1, 0) até 1991)', FR + '1979', 'media', Q, 'aberto'),
    # 008
    ('E clube errado nos jogos', '2002', 'Patronage d\'Impfondo; Patronage Sainte-Anne; Jeunesse de Boko; ASJB',
     '3 jogos do grupo D com o "Patronage Sainte-Anne" (Brazzaville) e sem grupo: Inter Club d\'Ewo 0-5, Socobois 5-0, '
     'CS La Mancha 10-0; o Patronage d\'Impfondo na classificação sem jogos e a nota "faltam os jogos do Patronage '
     'd\'Impfondo"; "Jeunesse de Boko" (3 jogos) e "ASJB" (14º, sem jogos) em dois cadastros',
     'kong02 l.24, 34, 42 ("Inter dEvo 0-5 Patronage", "Socobois 5-0 Patronage", "La Mancha 10-0 Patronage") e a tabela do '
     'grupo D l.69 "3.Patronage de Impfondo 3 1 0 2 5-15 3" (5-0, 0-5 e 0-10 = 5-15: são os jogos dele); o Patronage '
     'Sainte-Anne não jogou a 2002 (não está em nenhum grupo). Grupo C l.63 "4.Jeunesse de Boko 3 0 0 3 2-22 0 [region '
     'Pool]" = "14. ASJB [Pool]" do Final Ranking (l.106) | SUGESTÃO: os 3 jogos com o Patronage d\'Impfondo (grupo D) e '
     'tirar a nota "faltam os jogos"; ASJB = Jeunesse de Boko (um cadastro só); fonte: ' + RS + 'kong02.html ; mexer em: '
     + ED + ' (_POR["2002"].nomes: "Patronage" -> "Patronage d\'Impfondo", "ASJB" -> "Jeunesse de Boko"; incompleta) e '
     + CL, RS + 'kong02.html', 'media', Q, 'aberto'),
    # 009
    ('E clube errado nos jogos', '2003', 'Inter Club de Ouesso; Inter Club de Brazzaville; Socobois',
     'Elecsport de Nkayi 0-0 "Inter Club de Brazzaville" (grupo A, sem grupo) e o Inter Club de Ouesso em 13º sem jogos: '
     'dois cadastros, 17 clubes; os 3 jogos do Socobois sem grupo e ele em 17º "calculada"',
     'kong03 l.13 "Elecsport 0-0 Inter" e a tabela do grupo A l.42 "3.Inter Club 1 0 1 0 0-0 1 [Ouesso]": é o Inter Club de '
     'Ouesso (o de Brazzaville não jogou a 2003); a Wikipédia fr 2003 põe "Inter Club Ouesso" no grupo A. Socobois: l.58 '
     '"4.Socobois 3 0 0 2 4-28 0 [Dolisie]" (a página erra o V+E+D; os jogos dão 0-0-3) | SUGESTÃO: o jogo com o Inter '
     'Club de Ouesso; 16 clubes; Socobois no grupo C com os números dos jogos; fonte: ' + RS + 'kong03.html , ' + FR +
     '2003 ; mexer em: ' + ED + ' (_POR["2003"].nomes: "Inter" -> "Inter Club de Ouesso") e o grupo dos jogos em ' + IMP,
     RS + 'kong03.html', 'media', Q, 'aberto'),
    # 010
    ('C grupos', '2008', '',
     'os jogos dos dois "Groupes" (Pointe-Noire e Brazzaville) com as mesmas letras: grupo B com 6 clubes (ASP, TP Zala, '
     'Régie + SMO, Cheminots, CARA de Djambala), C e D também; os 3 jogos da Poule A de Pointe-Noire (FC Bilombé, AC '
     'Léopards, CARA de Djambala) sem grupo; as tabelas depois do desempate do grupo B com a fase "Desempate do grupo"',
     'kong08 l.898-960: "Groupe 1 (Pointe-Noire)" Poules A-D e "Groupe 2 (Brazzaville)" Poules A-D, 8 poules de 2 a 3 '
     'clubes; l.917 "Pointe-Noire Poule B Playoff" é só ASP x TP Zala | SUGESTÃO: 8 grupos ("1A" a "1D" e "2A" a "2D", ou '
     '"Pointe-Noire A"...), num_grupos 8; as tabelas depois do playoff na "Primeira fase"; fonte: ' + RS + 'kong08.html ; '
     'mexer em: coleta/cgo-1/ler_rsssf.py (grupo = Groupe + Poule) e ' + ED + ' (_POR["2008"].fases)',
     RS + 'kong08.html', 'media', Q, 'aberto'),
    # 011
    ('C fase', '1991', 'Diables Noirs; Etoile du Congo de Brazzaville',
     'o Diables Noirs 2-1 Etoile du Congo de 22/06/1991 como fase "Final" (mata_mata, jogo único): no painel a disputa '
     'termina numa "Final"',
     'kong91 l.9-12 "Final Match [Jun 22] ... NB: this match, decisive for the championship (Etoile would have taken it '
     'with a draw) was postponed twice; it was Diables Noirs\' first league win over Etoile in 5 years": é um jogo da '
     'liga (a última rodada adiada), não uma final; a classificação é a "Final Standings" | SUGESTÃO: fase "Fase única" '
     '(liga), com a nota "jogo decisivo do título"; fonte: ' + RS + 'kong91.html ; mexer em: ' + ED +
     ' (_POR["1991"].fases ou o nome da fase "Final Match")', RS + 'kong91.html', 'media', Q, 'aberto'),
    # 012
    ('B classificação (clubes que não entraram)', '2025',
     'AS Cheminots de Pointe-Noire; AS Ponténégrine; Bana Nouvelle Génération; FC Kondzo; Kouilou Football Académie',
     '5 clubes em 22º a 26º com 0 jogos ("calculada (fora das tabelas publicadas)"), só pelos jogos "n/p" do calendário',
     'kong2025 l.46-51 e l.240-242: "FC Kondzo declined to enter", "Bana Nouvelle Génération declined to enter", "AS '
     'Cheminots declined to enter", "Kouilou Football Académie declined to enter", "AS Ponténégrine declined to enter"; '
     'l.221-227 "AS Cheminots refused to enter but were still being fixtured until the fourth round" | SUGESTÃO: 21 '
     'clubes (os das duas tabelas); os jogos "n/p" desses 5 ficam como estão (D-36) ou saem; fonte: ' + RS +
     'kong2025.html ; mexer em: ' + IMP + ' (classificacao: não pôr clube só com jogos não disputados)',
     RS + 'kong2025.html', 'media', Q, 'aberto'),
    # 013
    ('B classificação (D-74)', '2010', '',
     'classificação só com os 8 da "Deuxième Phase" (num_clubes 8) e a fase chamada "Primeira fase"; os eliminados da '
     '1ª fase (Poule de Brazzaville: Patronage, AS Kondzo, CARA, Etoile, Ajax, AS Police; Poule de Pointe-Noire: Munisport '
     '15, La Mancha 11, Cheminots 9, ASP 8, JSB 4, US Saint-Pierre 3, FC Bilombé 0) ficam de fora',
     'kong2010 l.18-62: "Première Phase" com as duas poules (a de Pointe-Noire com os pontos, a de Brazzaville com os 4 '
     'primeiros e "Other participants") + Dolisie (AC Léopards); l.64 "Deuxième Phase"; a Wikipédia fr 2010 diz '
     '"participants = 8 (phase finale)". Pela D-74, a fase final abre a tabela e os eliminados vêm pela 1ª fase | '
     'SUGESTÃO: fase "Segunda fase"; depois dos 8, os eliminados da Première Phase (Pointe-Noire 4º a 10º pelos pontos; '
     'Brazzaville sem números, na ordem da lista); fonte: ' + RS + 'kong2010.html ; mexer em: ' + ED +
     ' (_TRECHO["2010"], fases) e ' + IMP, RS + 'kong2010.html', 'media', Q, 'aberto'),
    # 014
    ('E identidade (renomeado)', '2008; 2009; 2010 a 2012', 'Tout Puissant Zala; Arc-en-Ciel Morandzambé',
     'dois cadastros: "Tout Puissant Zala" (2008, 2009) e "Arc-en-Ciel Morandzambé" (2010 a 2012)',
     'kong2010 l.25 "4.Arc-en-Ciel Morandzambé ... (ACM) [*]" e l.34 "[*] TP Zala were renamed Arc-en-Ciel '
     'Morandzambé": troca só de nome, na mesma cidade (Brazzaville). Pela D-29 a, é o mesmo clube | SUGESTÃO: um cadastro '
     '(Arc-en-Ciel Morandzambé), com "Tout Puissant Zala" como nome de época em 2008 e 2009; fonte: ' + RS +
     'kong2010.html ; mexer em: ' + CL + ' (REGRAS: TP Zala -> Arc-en-Ciel Morandzambé, com o nome da época)',
     RS + 'kong2010.html', 'media', Q, 'aberto'),
    # 015
    ('E identidade (decisão)', '2006 a 2025', 'AS Kondzo; FC Kondzo',
     'dois cadastros: AS Kondzo (2006 a 2012) e FC Kondzo (2013 em diante)',
     'a RSSSF usa os dois nomes na mesma temporada: kong2011 l.30 "8.AS Kondzo" (liga) e l.86 "CARA 0-0 FC Kondzo" (copa); '
     'kong2012 l.33 "11.AS Kondzo" e l.99 "CARA 3-2 FC Kondzo"; em 2012 o AS Kondzo não é "Excluded" (fica para 2013) e o '
     'único clube novo de 2013 é o FC Kondzo; a Wikipédia fr chama de "FC Kondzo" o da tabela de 2011 e 2012 e o promovido '
     'de 2009 (a RSSSF kong09 l.770: "Promoted: ... AS Kondzo"); o Soccerway tem um só "Kondzo" de 2011 a 2025 | '
     'SUGESTÃO: decisão D-CGO1-2 (rec. A: juntar, FC Kondzo, com "AS Kondzo" como nome de época); fonte: ' + RS +
     'kong2011.html , ' + RS + 'kong2012.html , ' + FR + '2011 , ' + SW + '2011/results/ ; mexer em: ' + CL,
     RS + 'kong2012.html', 'media', Q, 'aberto'),
    # 016
    ('E identidade (decisão)', '2003', 'Abeilles',
     'o "Abeilles" do grupo D de 2003 no cadastro do Abeilles de Pointe-Noire (vice de 1968 e 1969, 3º em 2002)',
     'kong03 l.65 "4.Abeilles 3 0 0 3 2-12 0 [Lékana]" (Plateaux), ao lado de clubes marcados pela cidade; em 2002 o "FC '
     'Abeilles" é "(Pointe Noire)" (kong02 l.48) e em 2002 o representante dos Plateaux é o "CARA Lékana (Djambala)"; a '
     'Wikipédia fr 2003 escreve "Abeilles Lékana" (Département des Plateaux) | SUGESTÃO: decisão D-CGO1-3 a (rec. A: '
     'clube à parte "Abeilles de Lékana"); fonte: ' + RS + 'kong03.html , ' + FR + '2003 ; mexer em: ' + ED +
     ' (_POR["2003"].nomes) e ' + CL, RS + 'kong03.html', 'baixa', Q, 'aberto'),
    # 017
    ('E identidade (decisão)', '1985 a 1991; 2003; 2005', 'Elecsport de Bouansa; Elecsport de Nkayi',
     'separados (como a coleta decidiu): Elecsport de Bouansa (1985 a 1991) e Elecsport de Nkayi (2003, 2005)',
     'a RSSSF dá a cidade Nkayi em 2003 (kong03 l.41 "2.Elecsport ... [Nkayi]") e 2005 (kong05 l.35 "Elec Sport de Nkayi '
     '[Bouenza]"), e Bouansa nos anos 1980 ("Elecsport Bouansa", kong84 l.22); a Wikipédia fr 2003 liga o de 2003 ao '
     '"Elecsport Bouansa" (sem fonte própria). Bouansa e Nkayi ficam no mesmo departamento (Bouenza), a ~20 km. Nenhuma '
     'fonte diz que é o mesmo clube | SUGESTÃO: decisão D-CGO1-3 b (rec. A: separados, como está); fonte: ' + RS +
     'kong03.html , ' + FR + '2003 ; mexer em: nada (se B, ' + CL + ')', RS + 'kong03.html', 'baixa', Q, 'aberto'),
    # 018
    ('E identidade (decisão)', '1989', 'Kotoko Mfoa; CS Kahounga',
     'Kotoko Mfoa em 4 jogos das rodadas 1 a 4 de 1989 e fora da classificação; CS Kahounga na classificação (9º) sem '
     'jogos',
     'kong89 l.30, 37, 48, 56 ("Kotoko de Mfoa 3-1 AS Cheminots", "AS Kronembourg 1-1 Kotoko de Mfoa"...) contra a tabela '
     'l.21 "9.Kahounga 22 19" (12 clubes, sem o Kotoko); o Kotoko caiu em 1988 (kong88 l.30) e voltou pela repescagem de '
     '1989 contra o Kronembourg (l.76); a Wikipédia fr 1989 lista o "Kahounga FC - Promu de D2" e não o Kotoko. A página se '
     'contradiz | SUGESTÃO: decisão D-CGO1-3 c (rec. A: os 4 jogos com o CS Kahounga, com a nota "a página escreve Kotoko '
     'de Mfoa"); fonte: ' + RS + 'kong89.html , ' + FR + '1989 ; mexer em: ' + ED + ' (Edicao.nomes de 1989)',
     RS + 'kong89.html', 'baixa', Q, 'aberto'),
    # 019
    ('C jogos que faltam (D-78/D-88)', '2011; 2012', '',
     '2011 e 2012 só com o playoff do título (5 jogos cada); as poules só com as tabelas',
     'o Soccerway tem 100 jogos das poules em 2011 e 102 em 2012 (feed da página de resultados), que o pacote não tem; nas '
     'temporadas que os dois têm (2013 a 2025) bateu 1.321 de 1.338 placares com o pacote (revisao/CGO1/sw_x_pacote.txt) | '
     'SUGESTÃO: importar os jogos das poules do Soccerway, conferidos com as tabelas da RSSSF que o pacote guarda, com a '
     'fonte no jogo e "jogos incompletos" onde faltar (D-78 e D-88); fonte: ' + SW + '2011/results/ , ' + SW +
     '2012/results/ ; mexer em: coleta/cgo-1/outras_fontes.py (nova fonte) e ' + IMP, SW + '2011/results/', 'baixa', Q,
     'aberto'),
    # 020
    ('B ordem dos eliminados (D-02)', '2010; 2011; 2012; 2025', '',
     'eliminados de grupos diferentes intercalados pela posição no grupo, não pelos pontos: 2010 4º V.Club 4 pts antes do '
     '5º Arc-en-Ciel 5; 2011 7º Etoile 33 antes do 8º Olympic Vision 34; 2012 6º Etoile 45 < 7º Munisport 49, 10º Inter 39 < '
     '11º V.Club 45; 2025 as duas zonas alternadas (2º V.Club 20 antes do 3º Inter 23)',
     'D-02 A (eliminados da mesma fase pela pontuação). Herdado: é o CIV1-019 / LBY1-016 (mesmo código) | SUGESTÃO: '
     'ordenar pelos pontos (depois saldo e gols pró) os eliminados de cada fase; fonte: varredura (revisao/CGO1/varredura.txt) '
     '; mexer em: ' + IMP + ' (classificacao: "clubes que faltam: das outras tabelas, pela posição no grupo e pelos '
     'pontos") — o mesmo conserto do CIV1-019', RS + 'kong2012.html', 'baixa', Q, 'aberto'),
    # 021
    ('C resultado especial', '2001; 2003; 2004; 2005; 2007; 2009; 2015; 2018', '',
     '16 jogos com "bt"/"lt" (vencedor conhecido, placar não) gravados com resultado_especial "wo": no painel aparecem como '
     'W.O. (D-36), ex. 2003 Diables Noirs x Abeilles, 2005 os 7 "Inferred Results", 2009 V.Club x Inter Club de Nkayi',
     'kong03 l.30 "Diables bt Abeilles" e l.66 "NB: w/o goals Diables-Abeilles" ("without goals": placar não conhecido, não '
     'W.O.); kong05 l.20-27 "Inferred Results ... bt"; a observação do próprio pacote diz "vitória ... sem placar conhecido". '
     'Herdado: é o CIV1-014 | SUGESTÃO: um resultado especial próprio de "vitória sem placar" (ou "awd" só quando a página '
     'diz W.O.), como o conserto do CIV1-014; fonte: ' + RS + 'kong03.html , ' + RS + 'kong05.html ; mexer em: ' + COM +
     ' (so_vencedor) e ' + IMP, RS + 'kong05.html', 'baixa', Q, 'aberto'),
    # 022
    ('D autores e notas no texto dos gols', '2002; 2003; 2005; 2008; 2009; 2013; 2018', '',
     'gols_texto com o que não é gol e autores que não entraram: 2008 Final CARA 2-1 FC Bilombé com a escalação no texto e '
     '0 autores; 2009 "Botalé 26, Mandé 48" (1-1) e "Rudy Guelord Bhebey Ndey 28" (2-3) sem autores; "datas unknown, before '
     'Nov 7" (2002 Union Sport x Olympic), "Sep ?" (2003 SMO x Socobois), "at complexe sportif Alphonse Massamba-Débat" '
     '(2005), "match also played for the Coupe du Cinquantenaire..." (2013 CARA x SMO), "tba" (2009), "*" (2018)',
     'kong08 l.981-990 (autores na l.982, escalação e árbitro depois); kong02 l.26 "[datas unknown, before Nov 7]" é '
     'cabeçalho de data; kong03 l.20 "[Sep ?]"; kong05 l.75 "[at complexe sportif Alphonse Massamba-Débat]". Herdado: RC5-122 / RC5-080 (nota no '
     'texto dos gols) | SUGESTÃO: só autores no gols_texto e no gols.csv (2008 Final: Ulrich Kapolongo de Souza 39, 86; Guy '
     'Mbala-Ngoma 43); local e notas na observação; fonte: ' + RS + 'kong08.html ; mexer em: ' + 'coleta/cgo-1/autores.py e '
     + COM, RS + 'kong08.html', 'baixa', Q, 'aberto'),
    # 023
    ('C rodada e data herdadas', '2001; 2002; 2003; 2007; 2008; 2010', '',
     'jogos de mata-mata com a rodada da 1ª fase (2001 rodada 5; 2003 rodada 1; 2007 rodada 7; 2008 rodada 3 no desempate, '
     'quartas, semis, 3º lugar e final; 2010 final rodada 3); 2002 AS Police 8-1 Régie e V.Club 6-1 Jeunesse de Boko com '
     'data 04/11',
     'kong03 l.68-86 e kong08 l.962-981: "Quarterfinals", "Semifinals", "Final" sem rodada; kong02 l.26 "[datas unknown, '
     'before Nov 7]" (a data desses 2 jogos não é conhecida). Herdado: LBY1-017 / RC5-083 (cabeçalho que não zera a data '
     'ou a rodada) e CIV1-012 | SUGESTÃO: rodada vazia no mata-mata; data vazia nos 2 jogos de 2002; fonte: ' + RS +
     'kong08.html , ' + RS + 'kong02.html ; mexer em: ' + COM + ' (cabeçalho de fase/data)', RS + 'kong02.html', 'baixa',
     Q, 'aberto'),
    # 024
    ('C placar, mando e data (sem 3ª fonte)', '2013 a 2025', '',
     'placares da RSSSF que o Soccerway dá diferente: 2013 Patronage 0-3 Etoile (SW 3-0) e FC Cuvette 1-0 Etoile (SW 0-1); 2017 FC Kondzo 2-2 CARA (SW 1-1); '
     '2022/23 Bana Nouvelle Génération 0-0 FC Kondzo (SW 2-4); 2025 V.Club 3-3 RCST (SW 3-0) e Inter Club de Pointe-Noire 2-1 '
     'ACJM (SW 1-2); 13 mandos invertidos; 103 datas diferentes (89 de 1 a 2 dias); 17 jogos com a data a mais de 4 dias ou sem data no pacote (ex.: 2017 Etoile '
     'x Nathaly\'s 02/08 no pacote, 02/07 no SW); 2014: 16 jogos do 2º turno sem data (o SW tem a data de 9)',
     'Soccerway, 2013 a 2025: 1.338 jogos casados, 1.321 placares iguais, 1.235 datas iguais; as diferenças de placar '
     '"also reported" a própria RSSSF registra (2014 4, 2016 2, 2013 1); as tabelas da RSSSF fecham com o pacote nessas '
     'temporadas | SUGESTÃO: manter a RSSSF (as tabelas fecham) e pôr a outra versão na observação; datas vazias de 2014 e '
     '2016 pelo Soccerway (D-61: preencher buraco, com a fonte no jogo); fonte: ' + SW + '2013/results/ (e as outras '
     'temporadas) ; lista em revisao/CGO1/sw_x_pacote.txt; mexer em: coleta/cgo-1/outras_fontes.py', SW + '2013/results/',
     'baixa', Q, 'aberto'),
    # 025
    ('D artilheiros (D-75)', '1979; 1980; 1982/83; 1983; 1984; 1985; 1986; 1990; 1991; 2002; 2008; 2009; 2016; 2017', '',
     '0 artilheiros (a ficha diz "nenhum conferido")',
     'a RSSSF tem "Topscorer(s)" e a Wikipédia fr (infobox "meilleur buteur") dá o mesmo jogador e os mesmos gols em 14 '
     'temporadas (revisao/CGO1/artilheiros.txt): ex. 1979 Gaspard Ngouété e Joseph Wamba 16; 1982/83 Daniel Ebomoua 21; '
     '2009 Éric Niemba 22; 2016 Rox Thoury Oyoh 22; 2017 Bercyl Obassi Ngatsongo 16. A fr parece copiar a RSSSF | '
     'SUGESTÃO: artilheiros dessas 14 pela D-75 (duas fontes que se conferem); as outras (1988, 2007, 2015, 2021/22) só com '
     'a RSSSF ficam de fora; fonte: ' + FR + '1982-1983 , ' + RS + 'kong83.html ; mexer em: ' + IMP + ' (artilheiros.csv)',
     FR + '2009', 'baixa', Q, 'aberto'),
    # 026
    ('D autores (grafia)', '2002 a 2012', 'Diables Noirs; AC Léopards de Dolisie; Etoile du Congo de Brazzaville; Saint '
     'Michel de Ouenzé; Patronage Sainte-Anne',
     'o mesmo jogador com 2 a 5 grafias no gols.csv e nos artilheiros por clube do painel: "Eric Niemba" (13) e "Éric '
     'Niemba" (5); "Rudy Guelord Bhebey Ndey" (7), "Rudy Guelor Bebhey Ndey", "Guelor Bebhey Ndey", "Rudy Guelord Bhebey"; '
     '"Dimi Mounkali" (5), "Dimitri Mounkali" (3), "Dimi Moukali"; "Ulrich Lépaye"/"Ulrich Lepaye"; "Losseni Komara"/'
     '"Losséni Koumara"; "Okiélé"/"Okiéli"/"Okielé"',
     'grafias da própria RSSSF (kong09, kong2010, kong2012), jogo a jogo | SUGESTÃO: uma grafia por jogador (a mais '
     'completa) num dicionário de jogadores; fonte: ' + RS + 'kong09.html ; mexer em: coleta/cgo-1/autores.py',
     RS + 'kong09.html', 'baixa', Q, 'aberto'),
    # 027
    ('B classificação (participantes conhecidos)', '1976; 2004; 2005; 2006', '',
     '1976 só com os 2 finalistas (a lista dá o 3º, AC Léopards de Dolisie); 2004 com 3 clubes (a página lista 8 '
     'participantes); 2006 com 9 (a página lista os 20 dos 4 grupos); 2005 com 18 (faltam FAC Sport de Makabana e Inter Club '
     'de Brazzaville, 0 pontos no grupo D) e a 1ª fase como "liga" (são 4 grupos)',
     'kongchamp.html "1976 Diables Noirs bt Vita Club Mokanda — AC Léopards de Dolisie" (3º); kong04 l.13-18; kong06 l.13-39; '
     'kong05 l.31-57 (grupos A-D, 5 clubes cada) | SUGESTÃO: 1976 com o 3º da lista (como 1967 a 1977/78); os '
     'participantes sem resultado no fim da tabela, sem números (D-37); 2005 com 4 grupos e os 20 clubes; fonte: ' + RS +
     'kong05.html , ' + RS + 'kong06.html ; mexer em: ' + IMP + ' e coleta/cgo-1/ler_rsssf.py (TERCEIROS, participantes)',
     RS + 'kong06.html', 'baixa', Q, 'aberto'),
    # 028
    ('E país (bandeira)', 'todas', '',
     'país novo CGO (Congo, CAF) no banco; no painel local "band": "" (não há painel/bandeiras/cg.png); a RD Congo tem cd.png',
     'país CGO criado pelo competicao.json; a cgo-1 ainda não está no site (/dados/cgo-1.js devolve a página inicial) | '
     'SUGESTÃO: pôr a bandeira cg.png (como o LBY1-021); mexer em: painel/bandeiras/ e o mapa de bandeiras do carregador',
     'https://clubeanalitico.pages.dev/dados/cgo-1.js', 'baixa', 'banco-painel', 'aberto'),
    # 029
    ('A escopo (registro)', '1961 a 2025', '',
     '53 edições (49 campeões; 1994, 2014, 2015 e 2025 sem campeão), escopo "aprovado pelo Guilherme em 16/12" só no '
     'COMECE-AQUI da coleta e no edicoes.py; 2025 com a nota "torneio ad hoc em duas zonas, abandonado, sem campeão"',
     'não há registro em docs/revisao/decisoes-guilherme.md (só a D-89, da Líbia) nem pedido em pedidos-africa.md. Os 53 '
     'rótulos são os do palmarès da Wikipédia fr (que dá 2025 "saison annulée") e da lista da RSSSF; os 4 sem campeão '
     'seguem a D-31 (sem vice, sem pódio). Mas kong2025 l.13-15: "tournament organised by the commission ad hoc installed '
     'by the ministry of sports; not recognised by the national FA, CAF or FIFA" — falta esse aviso (D-10) | SUGESTÃO: '
     'decisão D-CGO1-4 (rec. A: confirmar o escopo; 2025 fica como edição sem campeão com o aviso "não reconhecido pela '
     'FECOFOOT, CAF e FIFA"); registrar em decisoes-guilherme.md (agente principal); fonte: ' + RS + 'kong2025.html , '
     'https://fr.wikipedia.org/wiki/Championnat_du_Congo_de_football ; mexer em: ' + ED + ' (_POR["2025"].cancelada/obs)',
     RS + 'kongchamp.html', 'baixa', Q, 'nao-e-erro'),
]

os.makedirs(os.path.join(SCRATCH, 'RC6'), exist_ok=True)
with open(os.path.join(SCRATCH, 'RC6', 'achados_CGO1.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte',
                'gravidade', 'quem_corrige', 'situacao'])
    for i, (item, ed, clube, painel, fonte_diz, fonte, grav, qc, sit) in enumerate(A, 1):
        w.writerow([f'CGO1-{i:03d}', C, item, ed, clube, painel, fonte_diz, fonte, grav, qc, sit])
print(len(A), 'achados')
