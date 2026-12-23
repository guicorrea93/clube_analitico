"""Revisão SOLC/FIJC/NCLC/TAHC (23/12/2026): grava os achados da 1ª revisão das copas sol-copa, fij-copa, ncl-copa e
tah-copa em SCRATCH/RC6/achados_<PREFIXO>.csv. Uso (raiz): python -I revisao/FIJC/gera_csv.py <SCRATCH>/RC6"""
import csv, sys

OUT = sys.argv[1]
CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
       'quem_corrige', 'situacao']
R = 'https://www.rsssf.org/'
A = {}

A['SOLC'] = [
    ('sol-copa', 'A quartas (ida e volta)', '2012', 'KOSSA; Koloale',
     'pacote: quartas de 2012 Koloale 1-4 KOSSA (05/08) e KOSSA 0-3 Koloale (08/08), agregado 4-4; o KOSSA joga a semifinal, '
     'mas nenhum dos dois jogos tem observação (os outros dois confrontos decididos no agregado/gols fora, 2011 Western United x '
     'Malaita Kingz e 2012 Real Kakamora x Malaita Kingz, têm)',
     'RSSSF solom2012 (linhas 41 e 49): 1-4 e 0-3; o KOSSA passou pelos gols fora (4 x 3 fora de casa), o mesmo critério '
     'deduzido em 2011 | SUGESTÃO: observação no jogo de volta "1-4 e 0-3 (4-4): o KOSSA passou pelos gols fora"; fonte: '
     + R + 'tabless/solom2012.html ; mexer em: coleta/sol-copa/importar.py (dicionário de observações dos confrontos, linhas 43-44)',
     R + 'tabless/solom2012.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('sol-copa', 'A final e semifinais', '2011', 'Solomon Warriors; Koloale',
     'pacote: final 05/06/2011 Solomon Warriors 1-1 Koloale, prorrogação, 4-2 nos pênaltis; semifinais Koloale 2-0 KOSSA (01/06) '
     'e Solomon Warriors 5-1 Western United (02/06)',
     'OFC 07/06/2011 (archives-12103): "Sunday\'s championship final" 1-1 depois da prorrogação, Warriors nos pênaltis (Huia '
     'defendeu as cobranças de Bule e Nawo); OFC 03/06/2011 (archives-12307): Warriors 5-1 Western United na quinta e Koloale 2-0 '
     'Kossa "a day earlier". Bate (fonte que a coleta não usou)',
     'https://www.oceaniafootball.com/archives-12103 ; https://oceaniafootball.com/archives-12307', 'baixa', 'coleta-oceania',
     'nao-e-erro'),
]

A['FIJC'] = [
    ('fij-copa', 'C W.O. (vitória sem placar)', '1991; 2011', 'Ba FC; Nasinu; Labasa; Navua; Lautoka',
     'pacote: 3 jogos com resultado_especial "wo" que a RSSSF dá só como vitória sem placar ("bt"/"lt"): 1991 semifinal Ba FC x '
     'Nasinu; 2011 grupos Navua x Labasa (10/06); 2011 semifinal Labasa x Lautoka (13/06). O site mostra "W.O." (D-36) num jogo '
     'que foi disputado',
     'RSSSF fiji91 ("Ba bt Nasinu"), fiji2011 (linhas 197 e 235): bt/lt = venceu, placar desconhecido, não W.O. É o CIV1-014 / '
     'LCA1-007 | SUGESTÃO: código próprio de "vitória sem placar" (o mesmo conserto pedido no LCA1-007), sem "W.O."; fonte: '
     + R + 'tablesf/fiji2011.html ; mexer em: coleta/fij-copa/importar.py (ramo "bt"/"lt", linha ~122) e o mesmo ramo em '
     'coleta/ncl-copa e tah-copa/importar.py',
     R + 'tablesf/fiji91.html ; ' + R + 'tablesf/fiji2011.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('fij-copa', 'C datas (semifinal e final no mesmo dia)', '2000; 2002-2012', 'vários',
     'pacote: de 2000 a 2012 (menos 2001, sem datas) as duas semifinais e a final têm a mesma data (ex.: 2004-06-14 Ba FC 1-1 '
     'Nadi, 5-3 pen., Suva 1-0 Rewa e a final Ba FC 2-0 Suva; 2012-05-20; 2003-06-02); os dois finalistas jogam 2 vezes no '
     'mesmo dia. Desde 2013 a final é no dia seguinte (ou semanas depois)',
     'É o que a RSSSF escreve ("Semifinals [Jun 14]" / "Final [Jun 14]" em fiji04; o mesmo em fiji00, 02 a 12); nenhuma fonte '
     'independente confirmou (FBC, Fiji Times e Fiji Sun dão os placares, mas não achei as datas; fiji03 diz "May 30-Jun 9" no '
     'título e põe a final em 2 de junho) | SUGESTÃO: conferir 2 ou 3 anos na imprensa (fijitimes.com.fj, fbcnews.com.fj, '
     'fijivillage) antes de mexer; se a final for no dia seguinte, corrigir em coleta/fij-copa/importar.py (CORRECOES de data); '
     'até lá fica como a fonte',
     R + 'tablesf/fiji04.html ; ' + R + 'tablesf/fiji03.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('fij-copa', 'A título dividido (D-07)', '1997', 'Ba FC; Labasa',
     'pacote: edição 1997 com campeão Ba FC, co_campeao Labasa, vice vazio; classificação com os dois "campeao" (1º e 2º) e '
     'ninguém "vice"; final 1997-06-01 Ba FC 0-0 Labasa, "título e prêmio divididos"',
     'Wikipédia de ("Ba FC + Labasa FC", "geteilter Titel") e fr ("titre partagé"), fontes que a coleta não usou, mais as 4 da '
     'coleta (fiji97, fijicuphist, Wikipédia en, Fijivillage 2013). Segue a D-07 (dois campeões, como o Paulista 1973) e o plano de '
     'coleta (co_campeao), sem o "vice para o 3º" do RC5-005/006. A escolha entre isto e "sem campeão" (como a Oceania fez em '
     'outras três) está em FIJC-D1',
     'https://de.wikipedia.org/wiki/Fidschianischer_Fu%C3%9Fballpokal ; https://fr.wikipedia.org/wiki/Coupe_des_Fidji_de_football',
     'baixa', 'coleta-oceania', 'nao-e-erro'),
    ('fij-copa', 'A vice', '2004', 'Suva; Navua',
     'pacote: final 2004-06-14 Ba FC 2-0 Suva (vice Suva)',
     'Wikipédia fr dá "Ba FC 2-0 Navua FC"; a Wikipédia de e a RSSSF fiji04 dão Suva, e o Suva venceu o Rewa na semifinal '
     '(o Navua não chegou à semifinal). Fica Suva (2 fontes e o chaveamento)',
     'https://fr.wikipedia.org/wiki/Coupe_des_Fidji_de_football ; https://de.wikipedia.org/wiki/Fidschianischer_Fu%C3%9Fballpokal',
     'baixa', 'coleta-oceania', 'nao-e-erro'),
]

A['NCLC'] = [
    ('ncl-copa', 'F observação da edição', '1991', 'AS Magenta',
     'pacote: edicoes.csv 1991 (campeão JS Baco, vice AS Magenta) com a observação "o campeão aparece como \'AS Magenta Le '
     'Nickel\' ... (a RSSSF conta o título para o Magenta)"',
     'RSSSF newcalcuphist: "1991 JS Baco 3-1 AS Magenta Le Nickel"; Wikipédia de e nl: "JS Baco 3:1 AS Magenta Le Nickel" '
     '(finalista). O Magenta Le Nickel é o VICE, e não há título dele a contar | SUGESTÃO: "o vice aparece como \'AS Magenta Le '
     'Nickel\', fusão temporária do AS Magenta e do AS Le Nickel (contado como AS Magenta)"; fonte: '
     + R + 'tablesn/newcalcuphist.html ; mexer em: coleta/ncl-copa/importar.py (OBS, linha 69)',
     R + 'tablesn/newcalcuphist.html ; https://nl.wikipedia.org/wiki/Beker_van_Nieuw-Caledoni%C3%AB', 'baixa', 'coleta-oceania',
     'aberto'),
    ('ncl-copa', 'E clube (cidade)', '1972; 1983', 'Croix Bleue',
     'pacote: clubes.csv (ncl-copa e ncl-1) "Croix Bleue", região Sud, cidade Nouméa (vice de 1972 e 1983; vice da ncl-1 de '
     '1975)',
     'RSSSF newcalcuphist: "Croix Bleue (Ponérihouen)" (1972 e 1983); Wikipédia de, nl e es: "CB Ponérihouen"; Les Nouvelles '
     'Calédoniennes, 12/08/2010 ("La légende de la Coupe"): "la Croix Bleue de Ponérihouen, encore battue 11 ans après une première '
     'finale perdue face à l\'ASLN Nouméa". A cidade Nouméa da ncl-1 não tem fonte (a newcalchamp só diz "Croix Bleue") | '
     'SUGESTÃO: cidade Ponérihouen, região Nord (o "ACB Poya", Amicale Croix Bleue, é outro clube); fonte: '
     + R + 'tablesn/newcalcuphist.html ; mexer em: coleta/ncl-1/clubes_ncl.py (CLUBES["Croix Bleue"], linha 32)',
     R + 'tablesn/newcalcuphist.html ; http://web.archive.org/web/20100818041828/http://www.lnc.nc/sports/football/229211-la-legende-de-la-coupe.html',
     'baixa', 'coleta-oceania', 'aberto'),
    ('ncl-copa', 'C data da final', '2010', 'AS Magenta; Gaïtcha FC',
     'pacote: final de 2010 AS Magenta 2-1 Gaïtcha FC sem data',
     'Les Nouvelles Calédoniennes, quinta 12/08/2010: "En s\'imposant samedi, Gaïtcha deviendrait le vingt-deuxième club '
     'vainqueur"; e no mesmo site, 16/08/2010 (segunda): "Samedi, Pierre Wajoka a remporté sa huitième Coupe de Calédonie" | '
     'SUGESTÃO: data 2010-08-14 (sábado), com a fonte LNC na observação; fonte: o arquivo da LNC acima; mexer em: '
     'coleta/ncl-copa/importar.py (dicionário de datas das finais, linha ~62, onde está o 1988)',
     'http://web.archive.org/web/20100818041828/http://www.lnc.nc/sports/football/229211-la-legende-de-la-coupe.html',
     'baixa', 'coleta-oceania', 'aberto'),
    ('ncl-copa', 'C W.O. (vitória sem placar)', '1999; 2001; 2002; 2003/04; 2011; 2012; 2013', 'vários (18 jogos)',
     'pacote: 17 jogos "wo" que a RSSSF dá como "bt"/"lt" (vitória sem placar): 1999 Gaïtcha x JS Tiéta; 2001 Pénélo-Cuaden x '
     'Magenta, JS Traput x CS Nékoué; 2002 Lössi x ASLN Kouaoua, CS Traput x USC Nouméa; 2011 as 4 quartas e as 2 semifinais; '
     '2012 Baco x Tiga, Grand Nord x Gaïtcha, Hienghène x ES Maréenne; 2013 Goa x Gaïtcha, SJB Nathalo x Boulouparis, '
     'Ponérihouen x Tiga; mais 2003/04 US Gélima x AS Poum como "awd" sem placar ("2-3 com dúvida"). O site mostra "W.O." (D-36) '
     'em 2 semifinais e 4 quartas de 2011 que foram disputadas',
     'RSSSF newcal2011 (linhas 278-288) e as outras páginas: bt/lt = venceu, placar desconhecido. É o CIV1-014 / LCA1-007 | '
     'SUGESTÃO: código próprio de "vitória sem placar", sem "W.O."; fonte: ' + R + 'tablesn/newcal2011.html ; mexer em: '
     'coleta/ncl-copa/importar.py (ramo bt/lt, linha ~102)',
     R + 'tablesn/newcal2011.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('ncl-copa', 'B classificação (edições só com a final)', '1954-1998', 'vários',
     'pacote: as 44 edições de 1954 a 1998 (só a final) não têm nenhuma linha na classificacao_final; a fij-copa, da mesma coleta, '
     'dá 2 linhas (campeão e vice) nas edições só com a final (1993-1996, 1998), e a própria ncl-copa dá 2 linhas em 2010 '
     '(também só com a final)',
     'Regra que a coleta diz usar (D-31): edição só com o campeão tem uma linha; com a final, campeão e vice | SUGESTÃO: '
     'gravar campeão (1º) e vice (2º) com a campanha da final, como a fij-copa; fonte: data/coleta/fij-copa/pacote/'
     'classificacao_final.csv (1993); mexer em: coleta/ncl-copa/importar.py (montagem da classificação: hoje só quando ano em '
     'L.TRECHOS)',
     'data/coleta/ncl-copa/pacote/classificacao_final.csv', 'baixa', 'coleta-oceania', 'aberto'),
    ('ncl-copa', 'C data da final (rastreio)', '1988', 'Wé-Luécilla; CA Saint-Louis',
     'pacote: final 1988-10-16 Wé-Luécilla 1-0 CA Saint-Louis, fonte "RSSSF (lista de finais)", fonte_id rsssf:newcalcuphist:0; '
     'a data veio da newcal88 (correção de 23/12) e o banco local (16/12) ainda está sem ela',
     'RSSSF newcal88 linha 11: "Final [Oct 16]" (domingo); nenhuma 2ª fonte com a data (Wikipédias de/nl/es e LNC só dão o '
     'placar 1-0, que bate) | SUGESTÃO: citar a newcal88 na fonte ou na observação do jogo ("data: RSSSF newcal88"); o banco '
     'só precisa da recarga já pedida; fonte: ' + R + 'tablesn/newcal88.html ; mexer em: coleta/ncl-copa/importar.py '
     '(dicionário de datas, linha 62)',
     R + 'tablesn/newcal88.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('ncl-copa', 'E identidade de clube', '2008/09', 'AS Wetr; AS Wet',
     'pacote: a ncl-copa põe o "ES Wetr" das oitavas de 2008/09 (14/02/2009, 0-5 Gaïtcha) no AS Wetr de Lifou; a ncl-2 põe os '
     'nomes "AS Wetr"/"Wetr" de 2009-2010 no AS Wet (zona Sul, sem cidade). Os dois pacotes da mesma coleta discordam sobre '
     'quem era o "Wetr" de 2009',
     'RSSSF newcal08 (linhas 803 e 826): "AS Wet [aka AS Wetr]" na Promotion d\'Honneur do Sul; Wikipédia de "Coupe de '
     'Calédonie 2009": "ES Wetr 0:5 FC Gaitcha". Nenhuma fonte liga o Wet/Wetr do Sul ao AS Wetr de Lifou (Super Ligue desde '
     '2013) | SUGESTÃO: usar a mesma regra nas duas (o "Wetr" de 2009 é o do Sul, como na ncl-2, pela nota "aka" da RSSSF) e '
     'manter Lifou à parte (caso Pas Hamedan); fonte: ' + R + 'tablesn/newcal08.html ; mexer em: coleta/ncl-copa/clubes_copa.py '
     '(regra de "ES Wetr"/"AS Wetr" por ano)',
     R + 'tablesn/newcal08.html ; https://de.wikipedia.org/wiki/Coupe_de_Cal%C3%A9donie_2009', 'baixa', 'coleta-oceania',
     'aberto'),
    ('ncl-copa', 'E clube (OC Hmeleck)', '2022; 2026', 'OC Hmeleck',
     'pacote: 4 jogos do OC Hmeleck (Nouméa) na copa: 2022 Baco 1-4 OC Hmeleck e Lössi 2-1 OC Hmeleck; 2026 OC Hmeleck 5-3 '
     'Emo Bélep e 0-2 Saint-Louis',
     'RSSSF newcal2022: o jogo de Lifou "OC Hmeleck 0-1 SJB Hnathalo" está na linha 333, nas eliminatórias (fora do trecho da '
     'copa, linhas 369-401); os de 2022 dizem "OC Hmeleck Nouméa". Em 2026 a página não diz a cidade, mas o de Nouméa está na '
     'ncl-2 de 2026. Confirma a nota de 23/12 da coleta: não era erro',
     R + 'tablesn/newcal2022.html', 'baixa', 'coleta-oceania', 'nao-e-erro'),
]

A['TAHC'] = [
    ('tah-copa', 'C datas (cabeçalho com intervalo)', '2005', 'AS Pirae; AS Tiare Anani; AS Tamarii Faa\'a; AS Tiare Tahiti; AS Tefana; AS Manu-Ura',
     'pacote: 4 jogos de volta com a data da ida: quartas AS Tiare Anani 2-3 AS Pirae e AS Tamarii Faa\'a 3-1 AS Tiare Tahiti em '
     '2005-02-25 (o mesmo dia da ida, o que a varredura acusa como jogo repetido e clube com 2 jogos no dia); semifinais AS Pirae '
     '1-1 AS Tiare Tahiti e AS Tefana 3-2 AS Manu-Ura (2-4 pen.) em 2005-04-24',
     'RSSSF tahiti05 linhas 173 e 189: "Second Legs [Apr 9-11]" e "Second Legs [May 6-8]": o leitor não aceita o intervalo e '
     'o jogo herda a data de cima (o mesmo defeito do RC5-048) | SUGESTÃO: data vazia com observação "entre 9 e 11/04/2005" e '
     '"entre 6 e 8/05/2005 (RSSSF)"; fonte: ' + R + 'tablest/tahiti05.html ; mexer em: coleta/tah-copa/ler.py (_DATA, linha 96, '
     'e a linha 137: cabeçalho de data que não casa deve zerar a data, não manter a anterior)',
     R + 'tablest/tahiti05.html', 'media', 'coleta-oceania', 'aberto'),
    ('tah-copa', 'A chaveamento (perdedor segue)', '2000', 'AS Pirae; Central Sport',
     'pacote: oitavas de 2000 "Central Sport 2-1 AS Pirae" e o AS Pirae na semifinal (3-1 Manu-Ura) e campeão (1-0 Vénus na '
     'final); o Central Sport, que venceu, não aparece mais. A observação de 2000 não fala disso (a de 2001, com o mesmo problema, '
     'fala)',
     'RSSSF tahiti00 linhas 105-111: "1/8 Final: Central Sport (Div 1) 2-1 AS Pirae" e "Cup Semifinals: Pirae 3-1 Manu Ura"; a '
     'Wikipédia es e en dão o Pirae campeão de 2000. A própria página se contradiz ("(Div 1)" pode indicar outro jogo) | '
     'SUGESTÃO: tirar o jogo das oitavas ou, se ficar, observação "a RSSSF põe o Pirae perdendo nas oitavas e jogando a '
     'semifinal (contradição da página)", como em 2001; fonte: ' + R + 'tablest/tahiti00.html ; mexer em: '
     'coleta/tah-copa/importar.py (OBS de 2000, linha 67, ou lista de jogos fora)',
     R + 'tablest/tahiti00.html', 'media', 'coleta-oceania', 'aberto'),
    ('tah-copa', 'E clube duplicado', '1969/70; 1970', 'ASPT; AS PTT',
     'pacote: "ASPT" como clube à parte (3 jogos: 1969/70 Z\'Alamort 3-1 ASPT; 1970 ASPT 5-4 Z\'Alamort e Excelsior 3-2 ASPT), '
     'sem cidade; a mesma copa junta "AS Postes" ao AS PTT (vice de 1968, campeão de 1985 e 1986)',
     'RSSSF tahiti69 linha 253 e tahiti70 linha 269: "[*] A.S.P.T. aka A.S. Postes"; a regra da própria coleta (clubes_copa.py, '
     'linha 5) diz "AS Postes" = AS PTT. Também apontado pelo agente da tah-2 (pedidos-oceania, recado da tah-2) | SUGESTÃO: '
     'regra (r"^a s p t$", "AS PTT", 1900, 2100) e tirar "ASPT" do EXTRA; fonte: ' + R + 'tablest/tahiti69.html ; mexer em: '
     'coleta/tah-copa/clubes_copa.py (EXTRA, linha 29; REGRAS, linha 44)',
     R + 'tablest/tahiti69.html ; ' + R + 'tablest/tahiti70.html', 'media', 'coleta-oceania', 'aberto'),
    ('tah-copa', 'C W.O. (vitória sem placar)', '1969/70; 1977; 1979; 1986; 1990; 1992; 1996; 2001-2014', 'vários (47 jogos)',
     'pacote: 47 jogos "wo" que a RSSSF dá como "bt"/"lt", entre eles 6 FINAIS (1977 e 1979 Central Sport x AS Pirae; 1986 AS PTT '
     'x AS Pirae; 1990 e 1992 AS Vénus x AS Pirae; 1996 AS Pirae x AS Dragon), 13 da 1ª fase de 2007 e as quartas de 2003. O '
     'site mostrará "W.O." (D-36) em finais que foram jogadas',
     'RSSSF tahiticuphist ("bt" nas finais), tahiti07 linhas 344-372; Wikipédia es: "venció a" nas mesmas finais (vitória, não '
     'W.O.). É o CIV1-014 / LCA1-007 | SUGESTÃO: código próprio de "vitória sem placar", sem "W.O."; fonte: '
     + R + 'tablest/tahiticuphist.html ; mexer em: coleta/tah-copa/importar.py (ramo bt/lt, linha 98)',
     R + 'tablest/tahiticuphist.html ; https://es.wikipedia.org/wiki/Copa_de_Tahit%C3%AD', 'media', 'coleta-oceania', 'aberto'),
    ('tah-copa', 'C datas (RSSSF x FTF)', '2016/17; 2019/20', 'AS Vénus; AS Tohiea; AS Tiare Tahiti; AS Pirae; Central Sport; AS Taravao AC; AS Jeunes Tahitiens; AS Mataiea; AS Tamarii Temanava; AS Dragon; AS Tefana',
     'pacote: as 6 datas em que RSSSF e FTF diferem ficam com a RSSSF: semifinais de 2016/17 em 2017-05-25; quartas de 2019/20 '
     'Vénus x Tohiea e Tiare Tahiti x Pirae em 2020-02-20, Central Sport x Taravao e Jeunes Tahitiens x Mataiea em 2020-02-24',
     'FTF (tps.ftf.pf, a organizadora): 24/05/2017, 19/02/2020 e 28/02/2020; Wikipédia en "Tahiti Cup" (hat-tricks): "Vénus '
     'Tohie\'a 10–0, 19 February 2020" (a 3ª fonte fica com a FTF) | SUGESTÃO: usar a data da FTF nos 6 jogos, com a da RSSSF '
     'na observação; fonte: https://en.wikipedia.org/wiki/Tahiti_Cup e data/coleta/tah-copa/ftf/ ; mexer em: '
     'coleta/tah-copa/importar.py (regra "vale a RSSSF" na conferência com a FTF)',
     'https://en.wikipedia.org/wiki/Tahiti_Cup ; data/coleta/tah-copa/ftf/2016-2017.html ; data/coleta/tah-copa/ftf/2019-2020.html',
     'baixa', 'coleta-oceania', 'aberto'),
    ('tah-copa', 'D nome de fase', '2016/17; 2017/18; 2018/19; 2019/20; 2021; 2023; 2024', 'vários',
     'pacote: a fase de 8 jogos (16 clubes) logo antes das quartas se chama "2ª fase" em 2016/17, 2017/18, 2019/20, 2021, 2023 e '
     '2024 e "1ª fase" em 2018/19, mas "Oitavas de final" em 2004, 2009, 2022, 2025 e 2026: a mesma fase com dois nomes',
     'FTF 2016-2017: "1/8 FINALE" (01 a 05/02/2017: Teva 1-13 Temanava etc.); Wikipédia en: "round of 16, season 2016–17" | '
     'SUGESTÃO: "Oitavas de final" sempre que a fase tiver 8 jogos e vier logo antes das quartas; fonte: '
     'data/coleta/tah-copa/ftf/2016-2017.html ; mexer em: coleta/tah-copa/ler.py (nomes das fases por TRECHOS) ou importar.py',
     'data/coleta/tah-copa/ftf/2016-2017.html ; https://en.wikipedia.org/wiki/Tahiti_Cup', 'baixa', 'coleta-oceania', 'aberto'),
    ('tah-copa', 'D autores (lixo)', '2005', 'AS Tiare Tahiti; AS Pirae',
     'pacote: semifinal (ida) 2005-04-24 AS Tiare Tahiti 2-3 AS Pirae com gols_texto "?, ?; ?, Walea Kalama (2)"',
     'RSSSF tahiti05 linha 187: "[?, ?; ?, Walea Kalama (2)]" (autores desconhecidos marcados com "?") | SUGESTÃO: gols_texto '
     '"Walea Kalama (2) (Pirae); outros autores desconhecidos" ou vazio; fonte: ' + R + 'tablest/tahiti05.html ; mexer em: '
     'coleta/tah-copa/ler.py (autores: descartar "?")',
     R + 'tablest/tahiti05.html', 'baixa', 'coleta-oceania', 'aberto'),
    ('tah-copa', 'B classificação (edições só com a final ou só com o campeão)', '1938-1998', 'vários',
     'pacote: 52 edições sem nenhuma linha na classificacao_final: 33 só com a final (1947-1998) e 19 só com o campeão (1938, '
     '1945, 1946, 1971-1976, 1978, 1980-1983, 1987, 1989, 1991, 1994, 1998); a fij-copa dá 2 linhas nas edições só com a final',
     'Regra que a coleta diz usar (D-31): edição só com o campeão tem uma linha só na classificação | SUGESTÃO: 1 linha (campeão) '
     'nas 19 só com o campeão e 2 (campeão e vice) nas 33 com a final, como a fij-copa; fonte: data/coleta/fij-copa/pacote/'
     'classificacao_final.csv ; mexer em: coleta/tah-copa/importar.py (montagem da classificação)',
     'data/coleta/tah-copa/pacote/classificacao_final.csv', 'baixa', 'coleta-oceania', 'aberto'),
    ('tah-copa', 'A vice', '2022', 'AS Dragon; AS Pirae',
     'pacote: final 2022-07-23 AS Dragon 0-2 AS Vénus (vice AS Dragon)',
     'Wikipédia es dá "Vénus 2-0 Pirae"; mas a FTF (21-22: "FINALE 23/07 AS DRAGON 0 - 2 AS VENUS") e a RSSSF dão o Dragon, e o '
     'Vénus eliminou o Pirae nas quartas (3-1, 09/06). Fica Dragon',
     'data/coleta/tah-copa/ftf/2021-2022.html ; https://es.wikipedia.org/wiki/Copa_de_Tahit%C3%AD', 'baixa', 'coleta-oceania',
     'nao-e-erro'),
    ('tah-copa', 'C placares (Wikipédia en x pacote)', '2016/17; 2018/19; 2023; 2025', 'vários',
     'pacote: AS Teva FC 1-13 AS Tamarii Temanava em 2017-02-04; AS Tamarii Punaruu 1-7 AS Tefana (2018-11-09); AS Samine 2-3 AS '
     'Tefana (2023-02-11); Team Faehiri 1-11 AS Tefana (2025-03-01)',
     'A tabela de hat-tricks da Wikipédia en dá 14/02/2017, 1-8, 2-7 e "Dragon" no lugar do Tefana; a FTF (calendários '
     '16-17, 18-19, 22-23, 24-25) dá o que está no pacote. Erro da Wikipédia',
     'https://en.wikipedia.org/wiki/Tahiti_Cup ; data/coleta/tah-copa/ftf/', 'baixa', 'coleta-oceania', 'nao-e-erro'),
]

for p, linhas in A.items():
    with open(f'{OUT}/achados_{p}.csv', 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(CAB)
        for i, l in enumerate(linhas, 1):
            w.writerow([f'{p}-{i:03d}'] + list(l))
    print(p, len(linhas))
