"""Gera SCRATCH/achados_AFC.csv (revisão AFC: tan-1, ang-1, cod-1, sdn-1, mli-1). python -I revisao/AFC/gera_csv.py"""
import csv
from collections import Counter
SCR = r"C:/Users/GUILHE~1/AppData/Local/Temp/claude/c--Users-guilhermecorrea-Downloads-Gui-GitHub/a75361b9-f474-4b01-be59-ef64c90aa262/scratchpad"
LEITOR = ("coleta/comum-africa/rsssf_africa.py: _linha_de_data() passa a aceitar cabeçalho com texto depois da data ('[Mar 26, Lukala]', "
          "'[Jun 30 (postponed ...)]', '[May 9; inferred]') e com rótulo antes ('First leg [Mar 2]', 'Final [Mar 23, Estádio ...]', "
          "'Third Place Match [Sep 3, ...]'); e o ler_rsssf.py de cada liga")
ANOS = ("o ano da data pela janela da temporada (como coleta/alg-1/ler_rsssf.py _acerta_anos: data antes do 1º jogo da temporada vai "
        "para o ano seguinte), em coleta/comum-africa/rsssf_africa.py ler().fixa_data() ou no ler_rsssf.py de cada liga")
L = []


def a(*x):
    L.append(x)


# ---------------- tan-1
a("TAN1-001", "tan-1", "C datas (cabeçalho com texto)", "2001; 2003; 2004; 2005; 2007", "Simba; Young Africans; outros",
  "Jogos debaixo de cabeçalho de data com texto ficam com a data do cabeçalho anterior: 2001 Singida United 2-3 KJ977 Meru Warriors em 2001-04-26 e Nazareth 1-0 Maji Maji em 2001-04-29 (cabeçalho '[Apr 28, inferred]'); 2003 Kahama United 1-2 Simba em 2003-11-18 ('[Nov 17, inferred]'); 2004 Maji Maji 1-0 Polisi Dodoma em 2004-07-04 ('[Jul 3,4?]'); 2005 Tanzania Prisons 0-3 Young Africans em 2005-06-12 ('[Jun 14, moved from May 22]'); 2007 a FINAL Young Africans 1-1 Simba em 2007-07-04 ('Final [Jul 8, Jamhuri Stadium, Morogoro]') e Polisi Morogoro 1-1 Young Africans em 2007-05-03 ('[May 9; inferred]'). A varredura acha clubes com 2 a 4 jogos no mesmo dia em 1999, 2001 (39 casos), 2003 (Pallsons, Twiga Sports e Tanzania Prisons com 4 jogos em 2003-11-02), 2004, 2005 (Kagera Sugar e Ashanti United com 4 jogos em 2005-04-17) e 2007.",
  f"RSSSF tanz01/tanz03/tanz04/tanz05/tanz07 (os cabeçalhos citados) | SUGESTÃO: cada jogo com a data do seu cabeçalho (final de 2007: 2007-07-08); fonte: https://www.rsssf.org/tablest/tanz07.html ; mexer em: {LEITOR}; lista em revisao/AFC/datas_perdidas.py e revisao/AFC/mesmo_dia.py",
  "https://www.rsssf.org/tablest/tanz07.html", "media", "coleta-africa", "aberto")
a("TAN1-002", "tan-1", "B/C grupos e rodadas da 1ª fase", "2001", "Simba; Young Africans e outros",
  "Da rodada 12 em diante, 21 jogos estão no grupo trocado (jogos do grupo B marcados 'A', como Simba 5-0 Arusha FC em 2001-05-17 e Simba 2-2 Coastal Union em 2001-06-03; e do grupo A marcados 'B', como Reli Morogoro 0-3 Young Africans em 2001-07-03), todos com rodada 12. A lista de jogos por grupo mistura clubes dos dois grupos.",
  "RSSSF tanz01: as rodadas seguem 'Round N' com 'Group A'/'Group B' dentro de cada uma; a tabela publicada tem 11 clubes no A e 12 no B | SUGESTÃO: grupo pelo clube (GRUPO_PELA_TABELA, como no tun-1 e no mli-1) e a rodada de cada 'Round N'; fonte: https://www.rsssf.org/tablest/tanz01.html ; mexer em: coleta/tan-1/edicoes.py (2001) e coleta/tan-1/ler_rsssf.py",
  "https://www.rsssf.org/tablest/tanz01.html", "media", "coleta-africa", "aberto")
a("TAN1-003", "tan-1", "D artilheiros", "2002-2005; 2007/08; 2008/09", "—",
  "artilheiros.csv vazio: nenhuma edição tem artilheiro.",
  "As páginas da RSSSF tanz02, tanz03, tanz04, tanz05, tanz08 e tanz09 trazem 'Topscorer'; a Wikipédia fr tem a lista (1997, 2004 a 2023/24) | SUGESTÃO: preencher artilheiros.csv onde a fonte tem; fonte: https://www.rsssf.org/tablest/tanz08.html ; https://fr.wikipedia.org/wiki/Championnat_de_Tanzanie_de_football ; mexer em: coleta/tan-1/importar.py (artilheiros) e ler_rsssf.py",
  "https://fr.wikipedia.org/wiki/Championnat_de_Tanzanie_de_football", "baixa", "coleta-africa", "aberto")
a("TAN1-004", "tan-1", "A campeões (Ligi Kuu Bara x Union League)", "1982-2003", "—",
  "Campeão do continente (Tanzania Bara) em todos os anos; 62 campeões.",
  "A Wikipédia fr dá, de 1982 a 2003, o campeão da Union League (com Zanzibar: KMKM 1984, Malindi 1989 e 1992, Maji Maji 1985, 1986 e 1998, Pamba 1990, Prisons 1999); o pacote usa a coluna 'Mainland League' da RSSSF, como decidido no escopo. A contagem do pacote dá o 30º título do Young Africans em 2023/24 e o 22º do Simba em 2020/21, a conta da TFF e dos clubes | SUGESTÃO: nada (escopo aprovado em 25/11); fonte: https://www.rsssf.org/tablest/tanzchamp.html ; https://fr.wikipedia.org/wiki/Championnat_de_Tanzanie_de_football",
  "https://www.rsssf.org/tablest/tanzchamp.html", "baixa", "coleta-africa", "nao-e-erro")
# ---------------- ang-1
a("ANG1-001", "ang-1", "C datas (temporada que cruza o ano)", "1979", "1º de Agosto; Nacional de Benguela e outros",
  "O Girabola 1979 começou em 08/12/1979 e acabou em 23/03/1980, mas 72 jogos das rodadas 5 a 10 da 1ª fase estão em janeiro e fevereiro de 1979 (ex.: 1º de Agosto 3-2 Construção e Habitação em 1979-01-06) e a fase final, o jogo extra e a final (1º de Agosto 2-1 Nacional de Benguela) em 1979-02-10, com rodada 10. A varredura mostra o 1º de Agosto com 5 jogos em 1979-02-10.",
  "RSSSF ango79: 'Started on Dec 8 1979. Ended on Mar 23 1980'; semifinais 'First leg [Mar 2]', 'Second leg [Mar 9]', 'Replay match [Mar 16]', 'Final [Mar 23, Estádio Nacional da Cidadela]' | SUGESTÃO: jan-fev = 1980; fase final 1980-03-02 e 1980-03-09, jogo extra 1980-03-16, final 1980-03-23 (rodada vazia); fonte: https://www.rsssf.org/tablesa/ango79.html ; mexer em: coleta/ang-1/edicoes.py (1979: ano_fim 1980, a temporada continua '1979') e " + LEITOR,
  "https://www.rsssf.org/tablesa/ango79.html", "media", "coleta-africa", "aberto")
a("ANG1-002", "ang-1", "C datas (cabeçalho com texto; jogos refeitos)", "2008; 2022/23; 2010; 2023/24; 2024/25", "Petro do Huambo; Desportivo da Lunda Sul; FC Cabinda; Sporting de Cabinda",
  "2008: Petro do Huambo 0-2 1º de Agosto em 2008-06-29 (cabeçalho '[Jun 30 (postponed from Jun 29 due to bee invasion)]'); 2022/23: Desportivo da Lunda Sul 2-0 Sporting de Cabinda em 2023-02-05 ('[Mar 21 (rescheduled ...)]'). Jogos refeitos depois de abandonados ficam com a data do jogo abandonado (2010 FC Cabinda x Sagrada Esperança 2010-05-02; 2023/24 Sporting de Cabinda x 1º de Agosto 2024-04-14; 2024/25 Desportivo da Lunda Sul x Petro de Luanda 2025-02-08): a varredura os mostra como 'jogo repetido'.",
  f"RSSSF ango08 e ango2023 (cabeçalhos citados) | SUGESTÃO: data do cabeçalho (2008-06-30; 2023-03-21); jogo refeito com a data do ogol (ogol:1187493, 9830436, 10480035) quando for outra; fonte: https://www.rsssf.org/tablesa/ango08.html ; mexer em: {LEITOR}; coleta/ang-1/explicacoes.py CORRIGE (data) nos refeitos",
  "https://www.rsssf.org/tablesa/ango08.html", "media", "coleta-africa", "aberto")
a("ANG1-003", "ang-1", "E identidade (Desportivo da TAAG = ASA)", "1979-1991; 1992-2018", "Desportivo da TAAG; ASA de Luanda",
  "Dois clubes: 'Desportivo da TAAG' (1979-1991, vice em 1980 e 1981) e 'ASA de Luanda' (1992-2018, 3 títulos).",
  "RSSSF ango79, nota (6): 'Born as Atlético Sport Aviação, later renamed Desportivo da TAAG and in 1992 renamed again as Atlético Sport Aviação (aka ASA)'; a Wikipédia pt (Girabola, títulos por edição) põe 'Sport Aviação' como vice de 1980 e 1981. Mesma cidade, troca de nome | SUGESTÃO (decisão D-AFC-03): juntar no 'ASA de Luanda' (nome da época 'Desportivo da TAAG'); fonte: https://www.rsssf.org/tablesa/ango79.html ; https://pt.wikipedia.org/wiki/Girabola ; mexer em: coleta/ang-1/clubes_ang.py (REGRAS: 'taag' -> ASA de Luanda)",
  "https://www.rsssf.org/tablesa/ango79.html", "media", "coleta-africa", "aberto")
a("ANG1-004", "ang-1", "E identidade (Diabos Verdes = Leões de Luanda = Sporting de Luanda)", "1979-1980; 1981-1986; 1994-1995", "Diabos Verdes; Leões de Luanda; Sporting de Luanda",
  "Três clubes separados; o 'Diabos Verdes' está com cidade Huambo.",
  "RSSSF ango79, nota (7): 'Born as Sporting Clube de Luanda, in 1975 renamed Diabos Verdes, later Leões de Luanda and in 1990 renamed again as Sporting Clube de Luanda'; a lista de participantes diz 'Diabos Verdes (7) Luanda' | SUGESTÃO (decisão D-AFC-03): um clube só, 'Sporting de Luanda' (Luanda), com os nomes de época; fonte: https://www.rsssf.org/tablesa/ango79.html ; mexer em: coleta/ang-1/clubes_ang.py (CLUBES e REGRAS)",
  "https://www.rsssf.org/tablesa/ango79.html", "media", "coleta-africa", "aberto")
a("ANG1-005", "ang-1", "E identidade (Estrela Vermelha = Mambroa = Benfica do Huambo)", "1979; 1980-1988; 1989-1997", "Estrela Vermelha; Mambroa do Huambo; Benfica do Huambo",
  "Três clubes separados.",
  "RSSSF ango79, nota (8): 'Born as Sport Nova Lisboa e Benfica, in 1975 renamed Estrela Vermelha do Huambo, later renamed Mambroa SC and in 1990 renamed to Sport Huambo e Benfica'; a Wikipédia pt dá 'Benfica de Nova Lisboa' em 3º em 1980, 1981 e 1983, onde o pacote tem o Mambroa do Huambo | SUGESTÃO (decisão D-AFC-03): um clube só, 'Benfica do Huambo', com os nomes de época; fonte: https://www.rsssf.org/tablesa/ango79.html ; https://pt.wikipedia.org/wiki/Girabola ; mexer em: coleta/ang-1/clubes_ang.py",
  "https://www.rsssf.org/tablesa/ango79.html", "media", "coleta-africa", "aberto")
a("ANG1-006", "ang-1", "E identidade (Desportivo da Chela = Benfica do Lubango)", "1979-1987; 2001-2014", "Desportivo da Chela; Benfica do Lubango",
  "Dois clubes separados.",
  "RSSSF ango79, nota (4): 'Clube Desportivo da Chela ... later Benfica Petróleos do Lubango (aka Benfica do Lubango)' (a nota diz que nasceu como 'Benfica de Nova Lisboa', o que contradiz a nota (8); o pacote já guarda 'Sport Lubango e Benfica' como nome do Benfica do Lubango) | SUGESTÃO (decisão D-AFC-03): juntar no 'Benfica do Lubango' se o Guilherme aceitar a nota; fonte: https://www.rsssf.org/tablesa/ango79.html ; mexer em: coleta/ang-1/clubes_ang.py",
  "https://www.rsssf.org/tablesa/ango79.html", "media", "coleta-africa", "aberto")
a("ANG1-007", "ang-1", "E cidade errada", "1979", "Vitória AC; Luta; Diabos Negros; 14 de Abril; Construção e Habitação; Diabos Verdes",
  "Cidades no pacote: Vitória AC Luanda; Luta Luanda; Diabos Negros Saurimo (Lunda Sul); 14 de Abril Luanda; Construção e Habitação Luanda; Diabos Verdes Huambo.",
  "RSSSF ango79 (lista de participantes): Vitória Atlético Clube, Kuito (Bié); Luta Sport Clube, Cabinda; Diabos Negros, N'dalatando (Kwanza Norte); 14 de Abril, Luena (Moxico); Ministério da Construção e Habitação do Uíge, Uíge; Diabos Verdes, Luanda | SUGESTÃO: corrigir cidade e província; fonte: https://www.rsssf.org/tablesa/ango79.html ; mexer em: coleta/ang-1/clubes_ang.py (CLUBES/REGRAS, linhas 109 a 143)",
  "https://www.rsssf.org/tablesa/ango79.html", "baixa", "coleta-africa", "aberto")
a("ANG1-008", "ang-1", "D artilheiros", "1979-2025/26", "—",
  "artilheiros.csv vazio: nenhuma edição tem artilheiro.",
  "A Wikipédia pt (Girabola, 'Títulos por edição') traz o artilheiro e os gols de todas as edições de 1979 a 2025/26; a RSSSF tem 'Topscorer' em 40 páginas. Amostra: 1979 João Machado 18, 1980 Carlos Alves 29, 1999 Isaac 16, 2016 Gelson Dala 23, 2021/22 Tiago Azulão 21 batem nas duas | SUGESTÃO: preencher artilheiros.csv (RSSSF + pt); fonte: https://pt.wikipedia.org/wiki/Girabola ; mexer em: coleta/ang-1/importar.py (artilheiros) e ler_rsssf.py",
  "https://pt.wikipedia.org/wiki/Girabola", "baixa", "coleta-africa", "aberto")
a("ANG1-009", "ang-1", "B ordem entre empatados", "1994", "Progresso do Sambizanga; Independente do Tômbwa",
  "3º Progresso do Sambizanga e 4º Independente do Tômbwa, os dois com 25 pontos (saldo +8 e +4), como a RSSSF.",
  "Wikipédia pt (Girabola, títulos por edição): 3º Independente de Tômbua | SUGESTÃO: confirmar o critério de desempate de 1994 (D-19: regulamento da época); sem prova, fica a RSSSF; fonte: https://pt.wikipedia.org/wiki/Girabola ; mexer em: coleta/ang-1/importar.py (ordem), só com prova",
  "https://pt.wikipedia.org/wiki/Girabola", "baixa", "coleta-africa", "aberto")
a("ANG1-010", "ang-1", "C placares x Wikipédia en", "2003; 2008; 2016; 2021/22", "vários",
  "1.084 placares comparados (2003, 2008, 2012, 2016, 2021/22): 1.076 iguais e 8 diferentes (2003 Interclube 1-2 Petro do Huambo e Sporting de Cabinda 3-1 Ritondo; 2008 Petro do Huambo 1-1 Benfica do Lubango; 2016 4 de Abril 2-0 Porcelana, ASA 1-3 Interclube, 1º de Maio 1-0 Interclube, Sagrada 0-0 1º de Agosto; 2021/22 Sporting de Cabinda 2-1 Desportivo da Lunda Sul).",
  "Matrizes dos artigos de temporada da Wikipédia en (Module:Sports results) diferem nesses 8; nas 5 temporadas a tabela publicada da RSSSF fecha com os placares do pacote (conferencia.csv: 0 tabelas divergentes) | SUGESTÃO: nada (a matriz da Wikipédia erra); fonte: https://en.wikipedia.org/wiki/2016_Girabola",
  "revisao/AFC/wiki_matriz.py", "baixa", "coleta-africa", "nao-e-erro")
# ---------------- cod-1
a("COD1-001", "cod-1", "B/F grupos da 1ª fase ('DE')", "2015/16; 2016/17; 2017/18", "—",
  "As três zonas da 1ª fase (Est, Ouest, Centre-Sud) viraram um grupo só, 'DE', nos jogos e nas tabelas publicadas; o site diz em 'Como foi a disputa': 'Primeira fase · pontos corridos · turno e returno · 28 clubes · 222 jogos' (2015/16).",
  "RSSSF zaire2016: 'zone de développement Est | zone de développement Ouest | zone de développement Centre-Sud', cada uma com a sua tabela (8, 10 e 10 clubes) | SUGESTÃO: grupo = nome da zona ('Est', 'Ouest', 'Centre-Sud'); fonte: https://www.rsssf.org/tablesz/zaire2016.html ; mexer em: coleta/cod-1/ler_rsssf.py (título de grupo 'zone de développement X', que hoje vira 'DE') e coleta/comum-africa/rsssf_africa.py _GRUPO",
  "https://clubeanalitico.pages.dev/?c=cod-1#campeonato/resumo/2015/16", "media", "coleta-africa", "aberto")
a("COD1-002", "cod-1", "B/F fase 'Final' que é a eliminatória regional", "1998", "—",
  "Os 10 jogos do torneio regional de classificação estão na fase 'Final' (depois da 'Fase final'); o site mostra 'Final · mata-mata · ida e volta · 15 clubes · 10 jogos'. A varredura acusa 'Final com jogos demais'.",
  "RSSSF zaire98: 'Final Regional Qualification Tournament' (poules de Kinshasa, Bas-Congo, Lubumbashi...), antes do 'Quarterfinal Stage' | SUGESTÃO: fase 'Eliminatórias' (ordem 1), antes da 'Fase final'; fonte: https://www.rsssf.org/tablesz/zaire98.html ; mexer em: coleta/cod-1/edicoes.py (fases de 1998) ou ler_rsssf.py FASES (o padrão '^Final' pega 'Final Regional ...')",
  "https://clubeanalitico.pages.dev/?c=cod-1#campeonato/resumo/1998", "media", "coleta-africa", "aberto")
a("COD1-003", "cod-1", "B/C estrutura e datas", "2005/06", "TP Mazembe; SC Cilu; AS Dragons; DC Motema Pembe",
  "Os grupos A, B, C e 4 (março de 2006) e o torneio final de 6 clubes (abril a setembro) estão juntos em 'Primeira fase', grupo 'A' (55 jogos, 13 clubes). Entrou um jogo de outra competição: SC Cilu 1-1 AS Dragons (pên. 1-2), da qualificação da Coupe de l'Uniffac, com data 2005-09-16. Quatro jogos do torneio final estão em 2005 (2005-09-10 OC Bukavu Dawa 2-3 SC Cilu e TP Mazembe 3-2 AS Vita Club; 2005-09-16 SC Inter 1-3 Lupopo; 2005-09-19 AS Vita Club 0-2 Lupopo). SC Cilu 0-0 DC Motema Pembe e DC Motema Pembe 0-0 SC Cilu estão os dois em 2006-03-14.",
  "RSSSF zaire06: 'Group A (Kinshasa)', 'Group B (stade de la Kenya, Lubumbashi)', 'Group C (...)', 'Group 4 (...)', 'LINAFOOT Final Tournament 2006' (rodadas 1 a 10, de 30/04 a 16/09/2006); '[Mar 26, Lukala]' e '[Apr 5, Kinshasa]'; 'Coupe de l'Uniffac Qualification Match [Dec 27, stade Socol, Boma]' | SUGESTÃO: grupos A, B, C e 4 na 1ª fase, o torneio final como 'Fase final', setembro em 2006, Cilu x DCMP em 2006-03-26 e 2006-04-05, e o jogo da Uniffac fora; fonte: https://www.rsssf.org/tablesz/zaire06.html ; mexer em: coleta/cod-1/edicoes.py (_TRECHO e fases de 2005/06), ler_rsssf.py e " + LEITOR,
  "https://www.rsssf.org/tablesz/zaire06.html", "media", "coleta-africa", "aberto")
a("COD1-004", "cod-1", "B fases juntadas", "2010", "—",
  "A 'Qualifying Phase' (regional, sem grupo) e a 'Second Group Phase' (grupos A e B) estão na mesma fase 'Primeira fase' (73 jogos sem grupo e 24 com grupo; 22 tabelas regionais sem grupo); o site diz 'Primeira fase · 2 grupos · 84 jogos · 23 clubes'.",
  "RSSSF zaire2010: índice 'Qualifying Phase | Second Group Phase | Final Phase' | SUGESTÃO: 'Eliminatórias' (qualifying), 'Segunda fase' (grupos A e B) e 'Fase final'; fonte: https://www.rsssf.org/tablesz/zaire2010.html ; mexer em: coleta/cod-1/edicoes.py (linha 160: '^(... Qualifying Phase ...)' vira fase vazia, isto é, a 1ª fase)",
  "https://www.rsssf.org/tablesz/zaire2010.html", "media", "coleta-africa", "aberto")
a("COD1-005", "cod-1", "C datas (ano errado; cabeçalho com texto)", "1972/73; 1984; 2001; 2004; 2006/07; 2007/08; 2008/09", "AS Vita Club; TP Mazembe e outros",
  "Ano errado: 2006/07, 6 jogos da fase final em setembro de 2006 (ex.: AS Vita Club 0-1 DC Motema Pembe em 2006-09-16, rodada 10; a rodada 1 é de 2007-04-15); 2007/08, 12 jogos da rodada 12 da fase final em setembro de 2007 (ex.: DC Motema Pembe 3-2 TP Mazembe em 2007-09-27; a rodada 1 é de 2008-04-13). Cabeçalho com texto ignorado: 1972/73 final sem data ('First Leg [Mar 4, 1973]'); 1984 OC Muungano 3-1 Zaire Bank em 1984-09-02 ('[Sep 9, ?]'); 2001 TP Mazembe 0-0 IC Onatra em 2001-09-30 ('[Oct 11, Stade Tata Raphaël]'); 2004 CS Imana 0-1 AS Vita Club em 2004-05-25 ('[May 30 (postponed ...)]'); 2008/09 semifinais, final e 3º lugar todos em 2009-08-11 ('[Aug 21, Stade des Martyrs]', '[Aug 24, ...]', 'First Leg [Sep 3, ...]'): TP Mazembe e Lupopo com 5 jogos no mesmo dia.",
  f"RSSSF zaire07, zaire08, zaire72, zaire84, zaire01, zaire04 e zaire09 (cabeçalhos citados) | SUGESTÃO: datas do cabeçalho; setembro na metade de fim da temporada (2007, 2008); fonte: https://www.rsssf.org/tablesz/zaire09.html ; mexer em: {LEITOR}; e {ANOS}",
  "https://www.rsssf.org/tablesz/zaire09.html", "media", "coleta-africa", "aberto")
a("COD1-006", "ang-1; cod-1; sdn-1; mli-1", "F vice e pódio em edição sem campeão", "ang-1 2019/20; cod-1 1969, 1970, 2022/23; sdn-1 2022/23; mli-1 2017", "1º de Agosto; TP Mazembe; AS Vita Club; FC Saint-Eloi Lupopo; Al-Merreikh; USC Kita",
  "Site (ED e Pódio): vice '1º de Agosto' em 2019/20 (o pódio põe o Petro de Luanda no degrau '1º', logo abaixo do aviso 'Sem campeão'), 'TP Mazembe' em 1969, 'AS Vita Club' em 1970, 'FC Saint-Eloi Lupopo' em 2022/23 (cod-1), 'Al-Merreikh' em 2022/23 (sdn-1) e 'USC Kita' em 2017 (mli-1); o Pódio por clube conta esses vices. Pacote e banco: vice vazio.",
  "Mesmo defeito de RC4-018 e RC4-025 (o site tira o vice do 2º da classificação montada) | SUGESTÃO: edição sem campeão sem vice e sem 3º no ED e no Pódio; fonte: data/coleta/<slug>/pacote/edicoes.csv (vice vazio); mexer em: gerar_dashboard_v2.py (montagem de ED: posição 2 e 3 só com campeão)",
  "https://clubeanalitico.pages.dev/?c=ang-1#campeonato/resumo/2019/20", "media", "banco-painel", "aberto")
a("COD1-007", "cod-1", "A vice (cidade do clube)", "1971", "Tshipepele",
  "Vice de 1971: Tshipepele (Kananga), lido de 'FC Renaissance (Kananga)' da lista da RSSSF.",
  "Wikipédia fr (Coupe du Congo, palmarès): '1971 AS Vita Club 2-2 / 2-0 FC Renaissance (Kisangani)' | SUGESTÃO: procurar uma terceira fonte antes de mexer; se for o de Kisangani, é outro clube; fonte: https://fr.wikipedia.org/wiki/Coupe_de_r%C3%A9publique_d%C3%A9mocratique_du_Congo_de_football ; mexer em: coleta/cod-1/clubes_cod.py (regra do 'FC Renaissance (Kananga)')",
  "https://www.rsssf.org/tablesz/zairechamp.html", "baixa", "coleta-africa", "aberto")
a("COD1-008", "cod-1", "A campeões", "1964-2025/26", "—",
  "60 campeões e 3 edições sem campeão (1969, 1970, 2022/23).",
  "Wikipédia fr, campeonato (LINAFOOT 1990, 1991, 1998-2026) e Coupe du Congo (1964-1997): os 60 campeões batem, e os vices da era da copa também (31 de 32; 1971 em COD1-007) | SUGESTÃO: nada; fonte: https://fr.wikipedia.org/wiki/Championnat_de_r%C3%A9publique_d%C3%A9mocratique_du_Congo_de_football",
  "https://fr.wikipedia.org/wiki/Championnat_de_r%C3%A9publique_d%C3%A9mocratique_du_Congo_de_football", "baixa", "coleta-africa", "nao-e-erro")
a("COD1-009", "cod-1", "D artilheiros", "2000-2014/15", "—",
  "artilheiros.csv só com o cabeçalho (nenhum artilheiro).",
  "A RSSSF tem 'Topscorer' em 9 páginas (zaire00 a zaire09); a Wikipédia fr tem a lista de artilheiros de 2000 a 2014/15 (ex.: 2005 Tresor Mputu 22; 2012 Mbwana Samatta 23) | SUGESTÃO: preencher artilheiros.csv; fonte: https://fr.wikipedia.org/wiki/Championnat_de_r%C3%A9publique_d%C3%A9mocratique_du_Congo_de_football ; mexer em: coleta/cod-1/importar.py",
  "https://www.rsssf.org/tablesz/zaire05.html", "baixa", "coleta-africa", "aberto")
# ---------------- sdn-1
a("SDN1-001", "sdn-1", "A campeão 2026 (CAS)", "2026", "Al-Hilal de Omdurman; Al-Merreikh",
  "Campeão Al-Hilal de Omdurman (21 pontos, com o 0-1 de campo no clássico de 10/06); vice Al-Merreikh (18). Hoje está certo: é a decisão em vigor.",
  "O comitê de recursos da federação anulou em 09-10/11/2026 a decisão de julho que dava o jogo (2-0) e o título ao Al-Merreikh; o Al-Merreikh anunciou recurso ao CAS (Africa Soccer, 11/11/2026). A RSSSF parou em julho (Al-Merreikh 21, Al-Hilal 18) e a Wikipédia fr ainda dá o Al-Merreikh | SUGESTÃO (decisão D-AFC-01): manter o Al-Hilal até o CAS decidir; se o CAS der o jogo ao Al-Merreikh, voltar a correção; fonte: https://africasoccer.com/?p=655441 ; https://africasoccer.com/?p=655433 ; https://www.rsssf.org/tabless/soed2026.html ; mexer em: coleta/sdn-1/explicacoes.py (CORRIGE do clássico de 2026-06-10) e coleta/comum-africa/documentar.py (PENDENCIAS)",
  "https://africasoccer.com/?p=655441", "alta", "coleta-africa", "aberto")
a("SDN1-002", "sdn-1", "A vice faltando", "1965", "Al-Shati (Atbara)",
  "1965: campeão Al-Hilal de Omdurman, sem vice (1 clube); o relatório da coleta avisa 'clube da lista de campeões da RSSSF não reconhecido: Al-Shati (Atbara)'.",
  "RSSSF soedchamp: '1965 Al-Hilal (Omdurman) | Al-Shati (Atbara)' | SUGESTÃO: vice 'Al-Shati de Atbara' (clube novo, Atbara); fonte: https://www.rsssf.org/tabless/soedchamp.html ; mexer em: coleta/sdn-1/clubes_sdn.py (CLUBES/REGRAS: 'shati')",
  "https://www.rsssf.org/tabless/soedchamp.html", "media", "coleta-africa", "aberto")
a("SDN1-003", "sdn-1", "A campeões dos anos 1960-1970 e 1988", "1962; 1964-1975; 1977; 1978; 1988", "Al-Hilal de Omdurman; Al-Merreikh; Al-Mawrada; Burri",
  "Lista da RSSSF: Al-Hilal 1962, 1964-1967, 1974 (1) e 1988; Al-Mawrada 1968; Burri 1969; Al-Merreikh 1970-1973, 1974 (2), 1975, 1977, 1978. Títulos no painel até 2026: Al-Hilal 34, Al-Merreikh 23.",
  "As Wikipédias en, fr e ar divergem da RSSSF e entre si: fr = Al-Hilal 1965, 1966, 1969, 1973; Mourada 1967 e 1988; Burri 1968; 1971, 1975, 1976 e 1978-1980 anulados; ar = Al-Hilal 1965, 1967, 1970; 1966 e 1975-1977 sem campeonato; Mourada 1968 e 1988. As três dão Al-Mourada em 1988. Goal.com (07/10/2018) chama o título do Al-Hilal de 2018 (antes da perda de 6 pontos pela FIFA) de 27º; pela RSSSF seria o 31º | SUGESTÃO (decisão D-AFC-02): manter a RSSSF (a única com vice, ano a ano) e pôr um aviso na observação da competição; 1988 com nota; fonte: https://www.rsssf.org/tabless/soedchamp.html ; https://fr.wikipedia.org/wiki/Championnat_du_Soudan_de_football ; https://ar.wikipedia.org/wiki/%D8%A7%D9%84%D8%AF%D9%88%D8%B1%D9%8A_%D8%A7%D9%84%D8%B3%D9%88%D8%AF%D8%A7%D9%86%D9%8A_%D8%A7%D9%84%D9%85%D9%85%D8%AA%D8%A7%D8%B2 ; mexer em: coleta/sdn-1/edicoes.py (observação), só com a decisão",
  "https://www.rsssf.org/tabless/soedchamp.html", "alta", "coleta-africa", "aberto")
a("SDN1-004", "sdn-1", "C datas (ano errado; cabeçalho com texto)", "2000; 2020/21; 2025", "Al-Merreikh; Al-Hilal de Omdurman e outros",
  "2000: a rodada 1 é de 2000-10-25 e 55 jogos das rodadas 8 em diante estão em janeiro de 2000 (ex.: Al-Merreikh 2-1 Burri em 2000-01-12); 2020/21: a rodada 1 é de 2020-12-27 e 5 jogos estão em setembro de 2020, entre eles o clássico Al-Merreikh 1-2 Al-Hilal de Omdurman (2020-09-26, rodada 26); 2025: Al-Hilal de Omdurman 0-0 Al-Ahli de Wad Medani em 2025-07-10 (cabeçalho '[Jul 13, in Berber]').",
  f"RSSSF soed00 e soed2021 (rodadas em ordem; os jogos são do ano seguinte) e soed2025 | SUGESTÃO: jan-fev de 2000 -> 2001; set/2020 -> set/2021; 2025-07-13; fonte: https://www.rsssf.org/tabless/soed2021.html ; mexer em: {ANOS}; e {LEITOR}",
  "https://www.rsssf.org/tabless/soed2021.html", "media", "coleta-africa", "aberto")
a("SDN1-005", "sdn-1", "C placar em dúvida", "2009", "Al-Ahli de Wad Medani; Hay Al-Arab; Al-Hilal de Kaduqli",
  "2009-08-19 Al-Ahli de Wad Medani 1-1 Hay Al-Arab (RSSSF); 2009-03-14 Al-Hilal de Kaduqli 3-2 Hay Al-Arab.",
  "Wikipédia en (2009 Sudan Premier League, matriz) dá 1-0 e 3-0; o ogol também dá 1-0 no primeiro (relatório da coleta). A tabela da RSSSF fecha com os placares do pacote; os outros 115 dos 117 jogos da matriz batem | SUGESTÃO: manter a RSSSF e anotar a divergência na observação dos dois jogos; fonte: https://en.wikipedia.org/wiki/2009_Sudan_Premier_League ; mexer em: coleta/sdn-1/explicacoes.py (nota)",
  "https://en.wikipedia.org/wiki/2009_Sudan_Premier_League", "media", "coleta-africa", "aberto")
a("SDN1-006", "sdn-1", "F nome da edição", "1962-1998", "—",
  "Nome das edições até 1998: 'Championnat du Soudan (Shield)', em francês.",
  "O Sudão usa árabe e inglês; a RSSSF fala em 'Shield' | SUGESTÃO: 'Sudan Championship (Shield)' ou 'Campeonato Sudanês (Shield)'; fonte: https://www.rsssf.org/tabless/soedchamp.html ; mexer em: coleta/sdn-1/edicoes.py (nome_oficial)",
  "https://www.rsssf.org/tabless/soedchamp.html", "baixa", "coleta-africa", "aberto")
# ---------------- mli-1
a("MLI1-001", "mli-1", "F edição sem campeão some do painel", "1990/91", "—",
  "Site: 55 edições; 1990/91 (anulada pelo golpe de Estado, sem jogos e sem classificação) não aparece. Pacote e banco: 56.",
  "Mesmo defeito de BRASC1-008 | SUGESTÃO: mostrar a edição sem campeão (com o aviso) ou dizer no cartão que ela foi anulada; fonte: data/coleta/mli-1/pacote/edicoes.csv ; mexer em: gerar_dashboard_v2.py (ED/EDS de edição sem classificação)",
  "https://clubeanalitico.pages.dev/?c=mli-1#historia/podio", "baixa", "banco-painel", "aberto")
a("MLI1-002", "mli-1", "C datas (ano errado)", "1999/00; 2007/08; 2013/14; 2014/15", "Stade Malien; AS Réal e outros",
  "Jogos do fim da temporada com o ano do começo: 1999/00, 13 jogos da rodada 20 em julho de 1999 (a rodada 1 é de 1999-12-26; ex.: Stade Malien 1-1 Centre Salif Keita em 1999-07-23); 2007/08, 4 jogos da rodada 26 em 2007-09-01 (ex.: Onze Créateurs 0-4 Stade Malien); 2013/14, 19 jogos das rodadas 19 a 30 em setembro de 2013 (ex.: AS Police 0-6 AS Réal em 2013-09-08); 2014/15, 9 jogos das rodadas 25 e 26 em setembro de 2014.",
  f"RSSSF mali2000, mali08, mali2014 e mali2015 (rodadas em ordem; jogos do fim da temporada) | SUGESTÃO: esses meses no ano de fim (2000, 2008, 2014, 2015); fonte: https://www.rsssf.org/tablesm/mali2014.html ; mexer em: {ANOS}",
  "https://www.rsssf.org/tablesm/mali2014.html", "media", "coleta-africa", "aberto")
a("MLI1-003", "mli-1", "A títulos de 1990/91 e 1993/94", "1990/91; 1993/94", "AS Réal; Stade Malien",
  "1990/91 sem campeão (anulado pelo golpe de Estado) e 1993/94 sem campeonato, como a RSSSF (escopo aprovado em 02/12). Contagem no painel: Stade Malien 23 títulos até 2024/25, AS Réal 6 até 2022/23.",
  "Prova nova: a FIFA (FIFA+, 'The path of Stade Malien to the Ligue 1 Pro Orange 2024/25 title', vista pelo resultado de busca; a página deu 503) chama o título de 2024/25 de 24º do Stade Malien, empatado com o Djoliba (24 até 2023/24, o que bate com o pacote): só fecha com 1993/94. A Wikipédia fr (artigo da Ligue 1 2022-2023: 'titre=7' do AS Real) e a en contam 1990/91 para o AS Réal e 1993/94 para o Stade Malien | SUGESTÃO (decisão D-AFC-04): reconhecer o título de 1993/94 do Stade Malien (edição sem jogos, só o campeão) se o Guilherme aceitar a contagem da FIFA; 1990/91 continua sem campeão ou entra com aviso; fonte: https://www.plus.fifa.com/en/showcase/b77003a0-2dd0-4000-880d-dcf126217b34 ; https://fr.wikipedia.org/wiki/Championnat_du_Mali_de_football ; mexer em: coleta/mli-1/edicoes.py (1993/94 e 1990/91)",
  "https://fr.wikipedia.org/wiki/Championnat_du_Mali_de_football", "alta", "coleta-africa", "aberto")
a("MLI1-004", "mli-1", "D artilheiros", "2002/03; 2007; 2008/09; 2021/22", "—",
  "artilheiros.csv vazio.",
  "A RSSSF tem 'Topscorer' em mali03, mali07, mali09 e mali2022 | SUGESTÃO: preencher artilheiros.csv onde a fonte tem; fonte: https://www.rsssf.org/tablesm/mali2022.html ; mexer em: coleta/mli-1/importar.py",
  "https://www.rsssf.org/tablesm/mali2022.html", "baixa", "coleta-africa", "aberto")

with open(SCR + "/achados_AFC.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
                "quem_corrige", "situacao"])
    for r in L:
        assert len(r) == 11, r[0]
        w.writerow(r)
print(len(L), Counter((r[1].split(';')[0], r[8], r[10]) for r in L))
