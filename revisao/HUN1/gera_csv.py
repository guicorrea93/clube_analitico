"""Revisão HUN1: gera SCRATCH/achados_HUN1.csv. Uso: python -I revisao/HUN1/gera_csv.py <SCRATCH>"""
import csv, sys, os
from collections import Counter

MF = 'https://www.magyarfutball.hu/hu/bajnoki-vegeredmeny/'
R = 'https://www.rsssf.org/tablesh/'
W = 'https://en.wikipedia.org/wiki/'
HU = 'https://hu.wikipedia.org/wiki/'
TM = 'https://www.transfermarkt.com/nemzeti-bajnoksag/gesamtspielplan/wettbewerb/UNG1/saison_id/'
L = []


def a(item, ed, clube, painel, fonte, url, grav, quem='coleta-europa', sit='aberto'):
    L.append([f'HUN1-{len(L) + 1:03d}', 'hun-1', item, ed, clube, painel, fonte, url, grav, quem, sit])


a('B classificação (fases)', '1945/46', 'Újpest; Zuglói MADISZ (Zuglói AC / Zuglói SE)',
  '29 clubes; os 20 dos grupos finais com 36 jogos (1ª fase + grupo final somados) e os pontos do grupo final com ajuste negativo (Újpest 36 j, 32 V, 184-42, 31 pts, ajuste -36); "Zuglói MADISZ" vira dois clubes: Zuglói AC (21º, 26 j da 1ª fase) e Zuglói SE (16º, 10 j do grupo de rebaixamento, ajuste +7)',
  'Tabelas publicadas (Wikipédia e RSSSF, já em tabelas_publicadas.csv): grupo do título com 18 j (resultados da 1ª fase entre clubes do mesmo grupo + 10 novos): Újpest 18 j 14-3-1 71-23 31, Vasas 24, Csepel 20...; grupo de rebaixamento: Soroksár 22, Dorog 21...; Zuglói MADISZ (10º do Leste) é o mesmo time no grupo de rebaixamento: 28 clubes | SUGESTÃO: classificação = grupo do título (1º-10º) e grupo de rebaixamento (11º-20º) com os números publicados (18 j), depois 11º-14º de cada grupo da 1ª fase (21º-28º); um cadastro só para "Zuglói MADISZ" (o de 1945, Zuglói SE; ver decisão); sem ajustes de -13 a -36; fonte: ' + W + '1945–46_Nemzeti_Bajnokság_I ; ' + R + 'honghist1940.html#46 ; ' + MF + '339 ; mexer em: coleta/hun-1/importar.py, liga_wiki_fases (1945/46) e o cálculo de "oficial"/aj; coleta/comum-europa/clubes_hun.py (link "Zuglói MADISZ" de 1945/46)',
  W + '1945–46_Nemzeti_Bajnokság_I ; ' + R + 'honghist1940.html#46', 'alta')
a('B classificação (fases)', '2000/01', 'Ferencváros; Dunaújváros FC; Győri ETO; Újpest',
  'Soma das duas fases (36 jogos) com o bônus: Ferencváros campeão com 69 pts e Dunaújváros FC 2º com 75; 4º Újpest e 5º Győri ETO; Győri ETO 58 acima do MTK 62',
  'Tabela final oficial = 2ª fase (12 clubes, 22 j) com o bônus da 1ª fase: Ferencváros 48, Dunaferr 46, Vasas 40, Győri ETO 40 (4º), Újpest 40 (5º), MTK 35, Kispest-Honvéd 34, Videoton 31, Sopron 30, ZTE 29, Debrecen 24, Tatabánya 12; magyarfutball: "caíram em campo Debrecen e Tatabánya; o Debrecen ficou com a licença do BKV Előre" | SUGESTÃO: 1º-12º pela tabela da 2ª fase (22 j + bônus em ajuste_pontos, como bônus e não punição); 13º-16º pela 1ª fase; fonte: ' + MF + '160 ; ' + W + '2000–01_Nemzeti_Bajnokság_I ; mexer em: coleta/hun-1/importar.py, liga_wiki_fases ("Segunda fase")',
  MF + '160 ; ' + W + '2000–01_Nemzeti_Bajnokság_I', 'alta')
a('B/C grupo de rebaixamento ausente', '2001/02; 2002/03; 2003/04', 'Honvéd; Sopron; Debrecen; Győri ETO; Békéscsaba; Dunaújváros FC',
  'O grupo de rebaixamento (só clubes da 1ª divisão) ficou fora: 15 jogos em 2001/02 e 30 em 2002/03 e em 2003/04 (o relatório da coleta diz "grupo com a 2ª divisão"); 7º-12º só com a fase regular (33 ou 22 j). 2001/02: 7º Sopron, 8º Győri ETO, 9º Honvéd, 10º Debrecen. 2002/03: 10º Dunaújváros FC (R), 12º Békéscsaba',
  'RSSSF "Relegation Playoff" (6 clubes da NB I): 2001/02 7º Kispest-Honvéd 38 j 47, 8º Sopron 44, 9º Debrecen 44, 10º Győri ETO 44, 11º Haladás 40, 12º Vasas 32; 2002/03 7º ZTE 32 j 53, 8º Videoton 40, 9º Sopron 36, 10º Békéscsaba 32, 11º Honvéd 29, 12º Dunaferr 20; 2003/04 7º Pécs 32 j 40 ... 12º Haladás 23. O transfermarkt tem os 192 jogos (162 + 30) | SUGESTÃO: trazer o grupo como fase "Grupo de rebaixamento" (75 jogos: matriz da Wikipédia + datas do ogol/transfermarkt) e a classificação 7º-12º pela tabela publicada; fonte: ' + R + 'hong02.html ; ' + R + 'hong03.html ; ' + R + 'hong04.html ; ' + TM + '2002 ; mexer em: coleta/hun-1/importar.py, liga_ogol (a "sobra" de 30 jogos) e liga_wiki_fases (2001/02)',
  R + 'hong02.html ; ' + R + 'hong03.html ; ' + R + 'hong04.html ; ' + MF + '21', 'alta')
a('A/B rebaixados', '1902; 1904; 1905; 1920/21; 1925/26; 1938/39; 1939/40; 1945; 1946/47; 1948/49; 1949/50; 1953; 1973/74; 1976/77; 1998/99; 2003/04',
  'BTC; Postás; Zuglói AC (VII. Kerületi SC); Phöbus; MTK; Szentlőrinci AC; Gamma FC; Szegedi Honvéd; Vörös Meteor; Szegedi EOL; Gázszer; Siófok',
  '"rebaixado" para quem só não está na temporada seguinte (o defeito "rebaixado = ausente no ano seguinte"): 1904 BTC (3º), 1905 Postás (2º), 1920/21 Zuglói AC (6º), 1938/39 Phöbus (8º), 1939/40 MTK (2º), 1948/49 Szentlőrinci AC (6º), 1949/50 Gamma FC (8º), 1953 Szegedi Honvéd (8º), 1973/74 Vörös Meteor (14º), 1976/77 Szegedi EOL (12º), 1998/99 Gázszer (11º), 2003/04 Siófok (4º); a confirmar: 1902 Budapesti SC, 1925/26 BEAC, 1945 MÁVAG/Ganz-MÁVAG/Nemzeti SC, 1946/47 Dorog e Soroksár',
  'magyarfutball (notas das tabelas): 1905 "o BTC não se inscreveu"; 1939/40 Hungária (MTK) sem a marca (dissolvido pelas leis de 1940); 1948/49 "Szentlőrinci AC beolvadt a Postás SE-be"; 1949/50 "Teherfuvar funde-se com o Előre"; 1953 "Szegedi Honvéd extinto em 22/12/1953, vaga ao Szegedi Haladás"; 1974/75 "Vörös Meteor funde-se com o MTK no meio do ano" (jogou 1974/75); 1999/00 "o Gázszer vendeu a vaga ao Pécsi MFC depois da 17ª rodada" (jogou 1999/00); RSSSF 2003/04 "Balaton FC funde-se com o Diósgyőri VTK e vai para Miskolc"; 1920/21 e 1976/77: o mesmo clube com dois cadastros (HUN1-005) | SUGESTÃO: tirar a marca e pôr em NAO_REBAIXADOS com o motivo (D-18: "não caiu: ..."); os "a confirmar" pela Wikipédia húngara da temporada; fonte: ' + MF + '92 ; ' + MF + '50 ; ' + MF + '38 ; ' + MF + '76 ; ' + MF + '74 ; ' + MF + '60 ; ' + MF + '19 ; ' + R + 'hong04.html ; mexer em: coleta/hun-1/importar.py, NAO_REBAIXADOS',
  MF + '92 ; ' + MF + '38 ; ' + MF + '76 ; ' + MF + '60 ; ' + MF + '19 ; ' + R + 'hong04.html', 'alta')
a('E identidade', '1920/21-1921/22; 1945/46; 1975/76-1976/77', 'VII. Kerületi SC / Zuglói AC; Zuglói MADISZ; Szegedi EOL / Szegedi EAC',
  'O mesmo time com dois cadastros: "VII. Kerület" é Zuglói AC em 1920/21 e VII. Kerületi SC em 1921/22; "SZEOL" é Szegedi EOL em 1975/76-1976/77 e Szegedi EAC em 1970-1973/74 e 1977/78-1984/85; "Zuglói MADISZ" é Zuglói AC na 1ª fase de 1945/46 e Zuglói SE no grupo de rebaixamento',
  'magyarfutball: 1920/21 "VII. Kerületi SC" (sem marca de queda); 1922/23 "em 21/07/1923 o Zuglói AC funde-se com o VII. kerületi SC"; 1975/76-1983/84 "Szegedi EOL AK" o mesmo clube; RSSSF usa "SZEOL" de 1970/71 a 1977/78 | SUGESTÃO: um cadastro por time: VII. Kerületi SC em 1920/21 e 1921/22; Szegedi EOL = Szegedi EAC (SZEOL); Zuglói MADISZ = Zuglói SE; efeito: somem os rebaixados falsos de 1920/21 e 1976/77 (HUN1-004); fonte: ' + MF + '333 ; ' + MF + '335 ; ' + MF + '42 ; mexer em: coleta/comum-europa/clubes_hun.py (PADROES e links da Wikipédia por temporada)',
  MF + '333 ; ' + MF + '335 ; ' + MF + '42 ; ' + R + 'honghist1970.html', 'media')
a('C clube trocado na matriz', '1910/11; 1916/17', '33 FC / Újpest; BAK / Magyar AC',
  'Os jogos de dois clubes estão trocados (a tabela calculada de um é exatamente a publicada do outro): 1910/11 jogos dão 33 FC 2-4-12 23-51 e Újpest 4-5-9 18-37; 1916/17 jogos dão BAK 7-4-11 47-53 e MAC 8-2-12 31-52 (a classificação ficou com os números publicados)',
  'Wikipédia, RSSSF e magyarfutball: 1910/11 33 FC 4-5-9 18-37 (11 pts, -2) e Újpest 2-4-12 23-51 (8); 1916/17 BAK 8-2-12 31-52 e MAC 7-4-11 47-53 | SUGESTÃO: trocar 33 FC <-> Újpest nos 34 jogos de 1910/11 e BAK <-> MAC nos 42 de 1916/17 (as tabelas passam a fechar); fonte: ' + MF + '190 ; ' + MF + '329 ; ' + R + 'honghist1910.html ; mexer em: coleta/hun-1/importar.py (correção de nomes da matriz por temporada)',
  MF + '190 ; ' + MF + '329 ; ' + W + '1910–11_Nemzeti_Bajnokság_I', 'media')
a('C mando trocado (ogol)', '2006/07; 2009/10; 2010/11; 2014/15; 2023/24',
  'REAC; Honvéd; Zalaegerszeg; Debrecen; Szolnoki MÁV; Kecskemét; Pápa; Puskás Akadémia; Videoton; Dunaújváros PASE; Nyíregyháza; Kisvárda',
  '9 jogos com mandante e visitante invertidos (o mesmo mando duas vezes no par): 2006/07 Honvéd x REAC 4-3 (10/09/2006) e REAC x Honvéd 1-2 (10/03/2007); 2009/10 Zalaegerszeg 3-5 Debrecen (29/11/2009); 2010/11 Debrecen x Szolnoki MÁV 2-1 e Szolnoki MÁV x Debrecen 0-4; 2014/15 Kecskemét 2-3 Pápa (09/08), Puskás 0-3 Videoton (30/08), Dunaújváros PASE 0-0 Nyíregyháza (13/09); 2023/24 Videoton 1-2 Kisvárda (07/02/2024)',
  'transfermarkt, RSSSF e matriz da Wikipédia concordam: REAC 3-4 Honvéd (10/09/2006), Honvéd 2-1 REAC (10/03/2007); Debrecen 5-3 ZTE; Debrecen 4-0 Szolnok (07/11/2010), Szolnok 1-2 Debrecen (10/05/2011); Pápa 3-2 Kecskemét; Videoton 3-0 Puskás; Nyíregyháza 0-0 Dunaújváros; Kisvárda 1-2 Fehérvár (07/02/2024), o que fecha 2023/24 com as 3 tabelas (Videoton 54, Kisvárda 31; hoje 51 e 34) | SUGESTÃO: inverter o mando dos 9; regra: quando a matriz da Wikipédia tem o par invertido com o mesmo placar, vale a matriz; fonte: ' + TM + '2023 ; ' + R + 'hong2024.html ; ' + R + 'hong07.html ; ' + R + 'hong2010.html ; ' + R + 'hong2011.html ; ' + R + 'hong2015.html ; mexer em: coleta/hun-1/importar.py, liga_ogol (hoje só anota "placar diferente na matriz")',
  TM + '2023 ; ' + R + 'hong2024.html ; ' + R + 'hong2015.html', 'media')
a('C datas (ogol)', '2004/05; 2007/08; 2008/09; 2013/14; 2015/16',
  'Pécsi MFC; MTK; Kecskemét; Ferencváros; Diósgyőr; Puskás Akadémia; Haladás; Újpest; Békéscsaba; Nyíregyháza; Győri ETO; Videoton',
  '2013/14: 4 jogos com data 26/07/2014, depois do fim da temporada (Pécsi MFC 1-0 MTK, Kecskemét 0-0 Ferencváros, Diósgyőr 2-3 Puskás, Haladás 1-0 Újpest); 2004/05 Békéscsaba x Nyíregyháza 12/03/2005; 2007/08 Nyíregyháza x Győri ETO 29/08/2007; 2008/09 Győri ETO x Haladás 29/04/2009; 2015/16 Békéscsaba x MTK 27/10/2015, Haladás x Videoton 28/10/2015, Békéscsaba x Újpest 12/04/2016',
  'transfermarkt (e RSSSF onde tem): 16/03, 23/03, 29/03 e 30/03/2014; 20/04/2005; 29/07/2007; 13/05/2009; 03/10/2015, 24/10/2015, 19/03/2016. Fora isso, 5.290 de 5.339 datas iguais ao transfermarkt (28 com 1 dia, jogo noturno) | SUGESTÃO: corrigir as 10 datas; fonte: ' + TM + '2013 ; ' + TM + '2015 ; ' + R + 'hong05.html ; ' + R + 'hong09.html ; ' + R + 'hong2016.html ; mexer em: coleta/hun-1/importar.py (correções de data do ogol)',
  TM + '2013 ; ' + R + 'hong2016.html ; revisao/HUN1/datas_3fontes.txt', 'media')
a('C placar da matriz (3ª fonte resolve)', '1936/37; 1947/48; 1952; 1967; 1991/92; 1992/93; 1993/94; 1996/97',
  'MTK; Soroksár; Elektromos; Debrecen; Szegedi Honvéd; Vasas; Diósgyőr; Salgótarján; BVSC; Honvéd; Békéscsaba; SFAC Sopron; Pécsi MFC; Győri ETO',
  'Placar da matriz (Wikipédia = RSSSF) que não fecha com as tabelas e ficou assim: 1936/37 MTK 0-0 Soroksár; 1947/48 Elektromos 2-1 Debrecen; 1952 Szegedi Honvéd 2-4 Vasas; 1967 Diósgyőr 1-1 Salgótarján; 1991/92 BVSC 1-0 Honvéd; 1992/93 BVSC 1-1 Békéscsaba; 1993/94 SFAC Sopron 2-0 Pécsi MFC; 1996/97 Békéscsaba 5-0 Győri ETO',
  'Wikipédia húngara (kereszttáblázat): MTK (Hungária) 10-0 Soroksár, Elektromos 2-2 Debrecen, Szegedi Honvéd 3-4 Vasas, Diósgyőr 1-0 Salgótarján; transfermarkt: BVSC 1-4 Honvéd (17/05/1992), BVSC 1-3 Békéscsaba (01/05/1993), SFAC 2-1 Pécsi MFC (13/11/1993), Békéscsaba 4-0 Győri ETO (17/08/1996); com eles os clubes fecham com as tabelas | SUGESTÃO: trocar os 8 placares; nas outras temporadas que não fecham (1905, 1932/33, 1938/39, 1942/43, 1943/44, 1972/73, 1985/86) buscar a matriz da Wikipédia húngara (~10 páginas); fonte: ' + HU + '1936–1937-es_magyar_labdarúgó-bajnokság_(első_osztály) ; ' + TM + '1991 ; mexer em: coleta/hun-1/importar.py (correções de placar por temporada)',
  HU + '1936–1937-es_magyar_labdarúgó-bajnokság_(első_osztály) ; ' + TM + '1991 ; revisao/HUN1/comparar_huwiki.txt', 'media')
a('B números da classificação', '1936/37; 1970', 'MTK; Diósgyőr; Tatabánya',
  '1936/37 MTK 26 j 19-4-3 85-34 42 pts (números dos jogos): empatado com o Ferencváros (42) e com média de gols pior, mas campeão; 1970 grupo A: Diósgyőr 6-4-4 17-15 16 e Tatabánya 5-4-5 14-15 14 (números dos jogos)',
  'Wikipédia, RSSSF (a de 1936/37 diz 22 j, erro de digitação) e magyarfutball: Hungária 20-3-3 95-34 43 (1 ponto à frente do FTC); 1970 Diósgyőr 7-4-3 16-13 18, Tatabánya 4-4-6 15-17 12 | SUGESTÃO: usar os números publicados quando Wikipédia e magyarfutball concordam (não exigir a RSSSF); com o 10-0 do HUN1-009 a 1936/37 fecha sozinha; fonte: ' + MF + '85 ; ' + MF + '591 ; mexer em: coleta/hun-1/importar.py (publicados_liga e as tabelas de grupo de 1970)',
  MF + '85 ; ' + MF + '591', 'media')
a('B punições', '1971/72; 1983/84; 1994/95; 1998/99; 1999/00', 'Ferencváros; Honvéd; Nyíregyháza; Diósgyőr; SFAC Sopron; BVSC; Siófok',
  'Pontos pela Wikipédia: 1983/84 Honvéd 44 (sem os -5), Nyíregyháza 22, Diósgyőr 13; 1994/95 SFAC Sopron 28; 1998/99 BVSC 27; 1999/00 Siófok 28; 1971/72 Ferencváros 34 (-2)',
  'RSSSF e magyarfutball: 1983/84 Honvéd -5 (39; RSSSF 40) e os jogos Honvéd x Volán e Diósgyőr x Nyíregyháza anulados (0-0 sem pontos para ninguém): Nyíregyháza 23, Diósgyőr 12; 1994/95 Sopron -3 (25); 1998/99 BVSC -1 (26); 1999/00 Siófok -3 (25); 1971/72 Ferencváros 36 (sem dedução; só MTK e Vörös Meteor -2) | SUGESTÃO: aplicar as punições com a observação; em 1983/84 os 2 jogos anulados (0-0 sem pontos) entram com resultado_especial; posições não mudam; fonte: ' + MF + '35 ; ' + MF + '26 ; ' + MF + '20 ; ' + MF + '19 ; ' + MF + '41 ; ' + R + 'honghist1980.html ; mexer em: coleta/hun-1/importar.py (punição que a Wikipédia não tem e a RSSSF tem)',
  MF + '35 ; ' + MF + '26 ; ' + MF + '20 ; ' + MF + '19 ; ' + MF + '41', 'media')
a('B pontos dos pênaltis', '1988/89', 'Ferencváros; Győri ETO; Békéscsaba; Zalaegerszeg; Dunaújváros FC',
  'Ferencváros 60, Győri ETO 53, Békéscsaba 45, Zalaegerszeg 30, Dunaújváros FC 20 (nos três últimos o ponto dos pênaltis some: ajuste 0)',
  'Wikipédia e magyarfutball (vitória nos pênaltis vale 2, derrota 1): Ferencváros 59, Győri ETO 56, Békéscsaba 46, Zalaegerszeg 34, Dunaújváros 26 | SUGESTÃO: pontos oficiais; o código zera o bônus quando usa os números publicados (p, b = ..., 0), e FTC/Békéscsaba têm um desempate nos pênaltis com vencedor trocado na matriz; fonte: ' + MF + '31 ; ' + W + '1988–89_Nemzeti_Bajnokság_I ; mexer em: coleta/hun-1/importar.py (bloco "números da tabela publicada": manter o bônus)',
  MF + '31 ; ' + W + '1988–89_Nemzeti_Bajnokság_I', 'media')
a('B fase nacional dentro da tabela', '1908/09; 1922/23; 1923/24; 1924/25; 1925/26', 'Ferencváros; MTK; VSS Košice; Szombathelyi AK; Diósgyőr; Debrecen; Szegedi AK...',
  'Os jogos da fase nacional somam nos números da liga de Budapeste: 1908/09 Ferencváros 17 j 30 pts; 1922/23 MTK 23 j 39; 1923/24 MTK 24 j 43; 1924/25 MTK 26 j 45, Ferencváros 27 j 36; 1925/26 Ferencváros 24 j 37; os clubes do interior ficam em 13º-18º (10º em 1908/09) com 1 a 3 jogos. A ficha diz que a fase nacional "entra depois, fora da tabela"',
  'Wikipédia, RSSSF e magyarfutball (tabela da liga): 1908/09 FTC 16 j 28; 1922/23 MTK 22 j 37; 1923/24 MTK 22 j 40; 1924/25 MTK 22 j 38, FTC 22 j 30; 1925/26 FTC 22 j 33 | SUGESTÃO: números da liga só com a liga (como a ficha promete); a fase nacional como fases à parte (ver decisão); fonte: ' + MF + '188 ; ' + MF + '337 ; ' + MF + '338 ; mexer em: coleta/hun-1/importar.py (FASE_NACIONAL e o cálculo dos números)',
  MF + '188 ; ' + MF + '335 ; ' + MF + '336 ; ' + MF + '337 ; ' + MF + '338', 'media')
a('B posição', '1925/26', 'VAC (Vívó AC)', 'VAC 10º com 17 pts (rebaixado); Erzsébeti TC 11º, Törekvés 12º',
  'magyarfutball: "perdeu os pontos por irregularidades graves e foi posto em último": 10º Erzsébeti TC, 11º Törekvés, 12º VAC | SUGESTÃO: VAC em 12º com a observação; fonte: ' + MF + '338 ; mexer em: coleta/hun-1/importar.py (ordem oficial de 1925/26)',
  MF + '338', 'media')
a('C jogos anulados e vaga vendida', '1999/00', 'Szeged LC; Gázszer; Pécsi MFC',
  '291 jogos: os 19 do Szeged LC (excluído depois da 17ª rodada) são jogos normais, só com observação (um sem); Szeged LC na classificação com 0 jogos; os 17 jogos do Gázszer (rodadas 1 a 17) estão com o nome do Pécsi MFC',
  'magyarfutball: "o Szeged desistiu depois da 17ª rodada; os resultados foram apagados"; "o Gázszer vendeu a vaga ao Pécsi MFC depois da 17ª rodada"; o transfermarkt dá os 17 jogos ao Gázszer (ex.: 07/08/1999 Siófok 0-1 Gázszer). Tabela oficial: 17 clubes, 32 j (Pécsi Mecsek FC com os jogos dos dois) | SUGESTÃO: jogos do Szeged LC com resultado_especial "n/p" ou fora (não contam; hoje entram em recordes, como o 9-0 do Dunaújváros); Gázszer: ver decisão; fonte: ' + MF + '19 ; ' + TM + '1999 ; mexer em: coleta/hun-1/importar.py (EXCLUI_CLUBE e a matriz de 1999/00)',
  MF + '19 ; ' + TM + '1999', 'media')
a('C confrontos de colocação', '1970', 'Honvéd; MTK; Vasas; Csepel; Pécsi MFC; Diósgyőr; Tatabánya; Dunaújváros FC; Videoton; Haladás; Komló; Salgótarján; Győri ETO; Szegedi EAC',
  'O 2º jogo dos 7 confrontos de colocação tem o placar invertido (ex.: "Honvéd 1-3 MTK", "Dunaújváros FC 2-1 Tatabánya", "Haladás 1-3 Videoton"); a final sem data e com formato "jogo_unico" (2 jogos); na classificação só a final conta nos números (1º e 2º com 16 j, os outros com 14)',
  'Wikipédia 1970 "Other results": os dois jogos estão do ponto de vista do time 1 (agregado MTK 2-6 Honvéd = 1-3 e 1-3; Tatabánya 2-1 = 0-0 e 2-1 fora): Honvéd 3-1 MTK, Csepel 2-1 Vasas, Pécsi 5-3 Diósgyőr, Dunaújváros 1-2 Tatabánya, Haladás 3-1 Videoton, Salgótarján 2-1 Komló, Szegedi EAC 3-1 Győri ETO; final 06/06/1970 Újpest 3-2 FTC e 27/06/1970 FTC 1-1 Újpest | SUGESTÃO: inverter o placar dos 7 jogos de volta; datas da final; formato ida_volta; contar os confrontos do mesmo jeito para todos (ou nenhum); fonte: ' + W + '1970_Nemzeti_Bajnokság_I ; mexer em: coleta/hun-1/importar.py, mata_mata_wiki',
  W + '1970_Nemzeti_Bajnokság_I', 'media')
a('D artilheiro', '2007/08', 'Gábor Urbán / Róbert Waltner', 'Artilheiro "Gábor Urbán," (MTK), 11 gols (com a vírgula no nome)',
  'Wikipédia (en e hu): Róbert Waltner (Zalaegerszeg), 18 gols; a lista da RSSSF erra | SUGESTÃO: Róbert Waltner, Zalaegerszeg, 18; conferir a lista da RSSSF com a Wikipédia húngara em todas as temporadas; fonte: ' + W + '2007–08_Nemzeti_Bajnokság_I ; ' + HU + 'Magyar_labdarúgó-bajnokság_(első_osztály) ; mexer em: coleta/hun-1/importar.py, artilheiros (correção por temporada)',
  W + '2007–08_Nemzeti_Bajnokság_I ; ' + HU + 'Magyar_labdarúgó-bajnokság_(első_osztály)', 'media')
a('D artilheiros (texto e gols)', '1905; 1917/18; 1923/24; 1925/26; 1933/34; 1963', 'Jenő Károly; Alfréd Schaffer; József Jeszmás; József Takács II; Géza Toldi; Lajos Tichy',
  'Nomes quebrados: 1963 "fall Lajos Tichy", 1925/26 "József Takács Ii", 1923/24 "Jeszmaás"; gols da RSSSF: 1905 Károly 23, 1917/18 Schaffer 42, 1933/34 Toldi 24',
  'Wikipédia húngara: Jeszmás József; Takács II; Tichy Lajos; 1905 Károly 15, 1917/18 Schaffer 46, 1933/34 Toldi 27 (gols divergem entre RSSSF e hu, sem 3ª fonte) | SUGESTÃO: limpar os nomes (leitor da hongtops: "fall"/"spring" do rótulo e a vírgula); gols: manter a RSSSF com nota ou buscar 3ª fonte; fonte: ' + HU + 'Magyar_labdarúgó-bajnokság_(első_osztály) ; ' + R + 'hongtops.html ; mexer em: coleta/hun-1/importar.py, artilheiros',
  HU + 'Magyar_labdarúgó-bajnokság_(első_osztály) ; ' + R + 'hongtops.html', 'baixa')
a('B fontes divergem (um jogo ou um gol)', '1905; 1912/13; 1917/18; 1918/19; 1922/23', '33 FC; Ferencváros; Nemzeti SC; Magyar AC; Vasas; Újpest; Zuglói AC; MAFC',
  '1918/19 Újpest x Vasas 0-1 conta (Vasas 4º com 24 pts); 1905 33 FC 12 pts (tabela da Wikipédia); 1912/13 FTC 77-13, Nemzeti 19-68; 1917/18 FTC 42-22, MAC 26-69; 1922/23 Zuglói 20-32, MAFC 10-41',
  'magyarfutball: 1918/19 "não se jogaram FTC x MÁV, Vasas x MÁV, UTE x Vasas e Törekvés x BAK" (Vasas 5º com 22, TTC 4º); 1905 33 FC 10 pts (= jogos); 1912/13 77-14 e 19-67; 1917/18 41-22 e 26-68; 1922/23 20-31 e 10-42 | SUGESTÃO: nada sem 3ª fonte (Wikipédia húngara das temporadas); anotar na observação que as fontes divergem; fonte: ' + MF + '331 ; ' + MF + '92 ; mexer em: coleta/hun-1/importar.py (observação)',
  MF + '331 ; ' + MF + '92 ; ' + MF + '192 ; ' + MF + '330', 'baixa')
a('F textos (punição, ficha)', '1945/46; 1970/71; 1988/89; 2000/01; 2001/02', '',
  'edicoes.observacao e a ficha chamam de "punições" os bônus (1970/71 Újpest +8...; 2000/01 Ferencváros +4...) e os ajustes de fase (1945/46 -36...; 1988/89 pênaltis); 2001/02 diz "Dunaújváros FC -6 pontos", mas os pontos (59) não têm a dedução; ficha seção 3: "Temporadas com número de jogos diferente do turno e returno completo: nenhuma"',
  'Wikipédia ("bonus points") e RSSSF 2001/02 ("Dunaferr apparently had their 6 points reinstated"); há 5 temporadas com jogos a menos ou a mais (1905 71, 1918/19 129, 1971/72 238, 1983/84 238, 1999/00 291) | SUGESTÃO: "pontos de bônus" para valores positivos e nenhum texto de punição para ajuste de fase; 2001/02 "6 pontos devolvidos"; corrigir a checagem de jogos esperados; fonte: ' + W + '1970–71_Nemzeti_Bajnokság_I ; ' + R + 'hong02.html ; mexer em: coleta/hun-1/importar.py (texto de "punições") e coleta/comum-europa/documentar.py',
  W + '1970–71_Nemzeti_Bajnokság_I ; ' + R + 'hong02.html', 'baixa')
a('A/B rebaixados nos anos sem campeonato seguinte', '1943/44; 1955', 'Vasas; Szegedi VSE; Elektromos; BKV Előre; Győri ETO; Diósgyőr; Tungsram; Szolnoki Légierő',
  'Nenhum rebaixado em 1943/44 e 1955 (a seguinte, 1944 e 1956, ficou fora do escopo)',
  'magyarfutball marca em vermelho (não jogaram a 1ª divisão seguinte): 1943/44 Vasas, Szegedi VSE, Elektromos, BSzKRT; 1955 Győri Vasas, Diósgyőri Vasas, Vasas Izzó, Légierő | SUGESTÃO: conferir na Wikipédia húngara de 1944/45 e 1956 quem caiu em campo e marcar com observação; fonte: ' + MF + '80 ; ' + MF + '72 ; mexer em: coleta/hun-1/importar.py (ramo "a temporada seguinte não teve campeão")',
  MF + '80 ; ' + MF + '72', 'baixa')
a('C rodada trocada', '2020/21', 'Videoton; Diósgyőr', 'Videoton 1-3 Diósgyőr (20/02/2021) na rodada 33 e Diósgyőr 0-4 Videoton (09/05/2021) na rodada 22',
  'RSSSF: Fehérvár 1-3 Diósgyőr na rodada 22, Diósgyőr 0-4 Fehérvár na 33 (as datas do pacote estão certas); no total 15 de 4.766 rodadas diferem do transfermarkt | SUGESTÃO: trocar as rodadas; fonte: ' + R + 'hong2021.html ; mexer em: coleta/hun-1/importar.py (rodada do ogol)',
  R + 'hong2021.html', 'baixa')
a('A campeões, vices e 3º', 'todas (124)', '', 'Campeão, vice e 3º das 124 edições',
  'Iguais à Wikipédia húngara (Eddigi bajnokságok) nas 124 e ao 1º/2º do magyarfutball; títulos por clube iguais à RSSSF | conferido',
  HU + 'Magyar_labdarúgó-bajnokság_(első_osztály) ; revisao/HUN1/comparar_podio_artilheiros.txt', 'baixa', sit='nao-e-erro')
a('E identidade', '1952-2014/15', 'Dunaújváros FC; Dunaújváros PASE; Nagykanizsa',
  'Dunaújváros FC (1952, Dunaferr) separado do Dunaújváros PASE (2014/15); Nagykanizsa num cadastro (FC Nagykanizsa / Olajbányász)',
  'Wikipédia: Dunaújváros FC (1952) extinto e PASE fundado em 1998 (D-29 a: refundação = outro clube); magyarfutball 1949/50 "Zalai Olajmunkás = antigo Nagykanizsai MAORT" | conferido',
  W + 'Dunaújváros_FC_(1952) ; ' + MF + '76', 'baixa', sit='nao-e-erro')

saida = os.path.join(sys.argv[1], 'achados_HUN1.csv')
with open(saida, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow('id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(','))
    w.writerows(L)
print(len(L), Counter((r[8], r[10]) for r in L))
