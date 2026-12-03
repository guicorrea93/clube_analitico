"""Grava SCRATCH/achados_EUD.csv (grupo EUD: nor-1, den-1, sui-1, aut-1). Uso: python -I revisao/EUD/escrever_achados.py <arquivo>"""
import csv
import sys

C = ["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"]
A = []


def a(*v):
    A.append(dict(zip(C, v)))


# ---------------- nor-1 ----------------
a("NOR1-001", "nor-1", "B/C jogo decidido fora de campo", "1996", "Kongsvinger; Vålerenga",
  "Vålerenga x Kongsvinger (08/09/1996) como empate 0-0 comum. Tabela: Kongsvinger 9-7-10, 34 pts; Vålerenga 6-10-10, 28 pts (a posição não muda: 7º e 13º).",
  "O jogo terminou 1-1; a NFF aceitou o protesto do Kongsvinger (Vålerenga escalou Juro Kuvicek), pôs o resultado em 0-0 e deu os 3 pontos ao Kongsvinger; a tabela oficial dá Kongsvinger 10-6-10, 36 pts, e Vålerenga 6-9-11, 27 pts (rsssf.no: '0-0, B (*) Kongsvinger won by NFF decision, Vålerenga used an ineligible player in original 1-1 draw'; no.wikipedia Tippeligaen 1996 igual) | SUGESTÃO: resultado_especial 'awd' (vitória do Kongsvinger), placar de campo 1-1 na observação; na classificação Kongsvinger 10-6-10 36 e Vålerenga 6-9-11 27; fonte: http://www.rsssf.no/1996/Premier.html (rodada 22) e https://no.wikipedia.org/wiki/Tippeligaen_1996 ; mexer em: coleta/nor-1/importar.py (criar o dicionário DECIDIDOS, como no den-1)",
  "http://www.rsssf.no/1996/Premier.html ; https://no.wikipedia.org/wiki/Tippeligaen_1996", "media", "coleta-europa", "aberto")
a("NOR1-002", "nor-1", "B rebaixados (situacao)", "1980; 1983; 1987; 1988", "Molde; HamKam; Start; Djerv 1919",
  "Sem a marca 'rebaixado' (só no banco; a tela não mostra a marca): 1980 Molde (10º), 1983 HamKam (12º), 1987 HamKam (10º) e Start (12º), 1988 Djerv 1919 (12º). Nenhum deles está na temporada seguinte do pacote.",
  "rsssf.no 1980 marca o Molde 'Relegated' (10º); os 5 ficam fora da 1ª divisão no ano seguinte | causa: em coleta/nor-1/importar.py, clubes_de[t] junta os clubes de TODAS as tabelas do artigo da temporada seguinte (inclusive o play-off de acesso com clubes da 2ª divisão), então quem caiu e jogou esse play-off parece 'ficar' | SUGESTÃO: marcar os 5 como rebaixados; montar clubes_de só com a tabela da liga (fase regular), não com as do play-off; fonte: http://www.rsssf.no/1980/First.html (e 1983, 1987, 1988); mexer em: coleta/nor-1/importar.py (clubes_de, ~linha 564). O mesmo erro está em sui-1 e aut-1 (SUI1-001, AUT1-001).",
  "http://www.rsssf.no/1980/First.html ; revisao/EUD/nor1_rebaixados_sem_marca.txt", "alta", "coleta-europa", "aberto")
a("NOR1-003", "nor-1", "C mando trocado", "1971", "Hødd; Fredrikstad",
  "Hødd x Fredrikstad 0-0 em 25/04/1971 e Fredrikstad x Hødd 0-0 em 01/08/1971.",
  "rsssf.no: 25/4 Fredrikstad - Hødd 0-0 e 1/8 Hødd - Fredrikstad 0-0 (o mando está trocado nos dois; tabela não muda) | SUGESTÃO: trocar mandante e visitante dos dois jogos; fonte: http://www.rsssf.no/1971/First.html ; mexer em: coleta/nor-1/importar.py (CORRECOES / correção do ogol)",
  "http://www.rsssf.no/1971/First.html", "baixa", "coleta-europa", "aberto")
a("NOR1-004", "nor-1", "C datas", "1963-2018 (68 jogos)", "",
  "68 jogos com data 2+ dias diferente do rsssf.no (e 192 com 1 dia). Confirmados por duas fontes (rsssf.no e transfermarkt): 1987, rodada de 15/07 (5 jogos com 18/07 no pacote: Bryne x HamKam, Kongsvinger x Brann, Lillestrøm x Moss, Start x Molde, Tromsø x Vålerenga); 1995 Stabæk x Tromsø (12/07 no pacote; 05/07); 2018 Lillestrøm x Brann (30/05 no pacote; 21/05).",
  "Lista completa em revisao/EUD/nor1_datas_divergentes.txt. Bloco de 1982 (22/08 a 19/09, 30 jogos 7 dias depois do rsssf.no) e 1984 (troca de datas entre duas rodadas): o transfermarkt concorda com o pacote, fica como dúvida (2 x 1). | SUGESTÃO: corrigir os 7 confirmados; demais só com 3ª fonte (jornais, nb.no); fonte: http://www.rsssf.no/1987/First.html ; https://www.transfermarkt.com/eliteserien/gesamtspielplan/wettbewerb/NO1/saison_id/1986 ; mexer em: coleta/nor-1/importar.py (correção de data do ogol)",
  "http://www.rsssf.no/<ano>/First.html | Premier.html ; revisao/EUD/nor1_datas_divergentes.txt", "baixa", "coleta-europa", "aberto")
a("NOR1-005", "nor-1", "B ordem de empatados", "1973", "Mjøndalen; Raufoss",
  "Raufoss 8º e Mjøndalen 9º (os dois 7-7-8, 21-26, 21 pts).",
  "rsssf.no põe Mjøndalen 8º e Raufoss 9º (não muda queda nem vaga) | SUGESTÃO: conferir o critério da época (confronto direto) e seguir a NFF; fonte: http://www.rsssf.no/1973/First.html ; mexer em: coleta/nor-1/importar.py (ordem oficial da temporada)",
  "http://www.rsssf.no/1973/First.html", "baixa", "coleta-europa", "aberto")
a("NOR1-006", "nor-1", "D artilheiros em dúvida", "1982; 2012; 2014", "",
  "1982: dois artilheiros com 11 (Granerud, HamKam, e Trygve Johannessen, Viking); 2012: dois com 14 (Kovács e Ondrášek); 2014: Kjartansson 25.",
  "it.wikipedia (Eliteserien, Capocannonieri): 1982 só Granerud (11); 2012 Kovács 12; 2014 Kjartansson 24 | SUGESTÃO: 3ª fonte (NFF/fotball.no ou rsssf.no 'toppscorere') antes de mexer; fonte: https://it.wikipedia.org/wiki/Eliteserien ; mexer em: coleta/nor-1/importar.py (artilheiros da RSSSF)",
  "https://it.wikipedia.org/wiki/Eliteserien", "baixa", "coleta-europa", "aberto")
a("NOR1-007", "nor-1", "F cartão de pontos", "1987", "",
  "Cartão 'Pontos por vitória 3 · empate vale 1'; em 1987 o empate ia aos pênaltis (2 pontos ao vencedor, 1 ao perdedor). A observação da edição não aparece na tela (os pontos estão certos, pelo ajuste).",
  "Pacote (edicoes.csv 1987, observação) e Wikipédia en 1987 1. divisjon | SUGESTÃO: mostrar a observação da edição (ou um texto curto: 'empate decidido nos pênaltis: 2 pontos ao vencedor') quando houver ajuste por pênaltis; mexer em: gerar_dashboard_v2.py (notas/NOTAS) e painel/index.html (cp-nota)",
  "https://clubeanalitico.pages.dev/?c=nor-1#campeonato/classificacao/1987", "baixa", "banco-painel", "aberto")
a("NOR1-008", "nor-1", "E escudos", "", "Sandefjord BK; 76 clubes",
  "76 dos 128 clubes sem escudo (quase todos da Norgesserien, com até 4 temporadas; os com mais temporadas: Sparta Sarpsborg 10, Asker 8, Årstad 7, Fram Larvik 6, Freidig 5). Sandefjord BK (até 1998) com o escudo do Sandefjord Fotball (o ogol junta os dois num código).",
  "Folha de contato: SCRATCH/EUD/folha_escudos.png | SUGESTÃO: escudo próprio do Sandefjord BK (Wikipédia no 'Sandefjord Ballklubb') ou nenhum; os da Norgesserien só se houver fonte; mexer em: baixar_escudos.py / data/escudos/",
  "https://no.wikipedia.org/wiki/Sandefjord_Ballklubb", "baixa", "banco-painel", "aberto")

# ---------------- den-1 ----------------
a("DEN1-001", "den-1", "B/C jogos anulados pela DBU", "1951/52; 1965", "AB; Skovshoved; B 1903; B 1913; B 1909",
  "1951/52: AB 1-0 Skovshoved e um resultado inventado entre Skovshoved e B 1903 (placares que não existiram); classificação AB 41-21, Skovshoved 36-36, B 1903 27-34. 1965: B 1913 2-1 B 1909; classificação B 1909 37-48 e B 1913 33-39.",
  "1951/52: a DBU anulou AB 3-3 Skovshoved (26/8/1951) e Skovshoved 2-2 B 1903 (29/8/1951) e deu 2 pontos a AB e B 1903 (jogador irregular do Skovshoved). 1965: anulou B 1909 2-1 B 1913 (29/4/1965) e deu 2 pontos ao B 1913 (John Danielsen). As tabelas oficiais não contam os gols: AB 40-21, Skovshoved 36-34, B 1903 26-34; B 1909 36-46, B 1913 31-38 (haslund.info marca 'UHT'; da.wikipedia e RSSSF iguais) | SUGESTÃO: os 3 jogos com resultado_especial 'awd' e gols vazios (vitória dada fora de campo), placar de campo e motivo na observação; classificação com os números oficiais; fonte: https://www.haslund.info/10_danmark/30_danmarksturneringen/1951_1952/division_1.asp e .../1965/division_1.asp ; https://da.wikipedia.org/wiki/1._division_1951-52_(fodbold) ; https://da.wikipedia.org/wiki/1._division_1965_(fodbold) ; mexer em: coleta/den-1/importar.py (DECIDIDOS)",
  "https://www.haslund.info/10_danmark/30_danmarksturneringen/1965/division_1.asp ; https://da.wikipedia.org/wiki/1._division_1965_(fodbold)", "media", "coleta-europa", "aberto")
a("DEN1-002", "den-1", "D artilheiros com clube errado", "1936/37-1989 (22 temporadas); 1963", "Copenhague; OB",
  "No ar (aba Artilharia): 24 artilheiros de KB, B 1903, B 93, Frem e AB aparecem pelo 'Copenhague' (FC København, fundado em 1992): 1936/37, 1937/38, 1938/39, 1939/40, 1945/46, 1947/48, 1949/50, 1950/51 (2), 1954/55, 1956/57, 1959, 1961, 1964, 1965, 1967, 1968, 1969, 1970, 1971, 1974, 1975, 1980, 1989. Em 1963, Mogens Haastrup aparece pelo OB.",
  "RSSSF (dentops.html) escreve o clube com a cidade: 'Frem Kobenhavn', 'B 1903 Kobenhavn', 'B 1909 Odense'; o casamento de nomes pegou a cidade. da.wikipedia (Topscorere i Danmarksturneringen) dá Frem, B 1903, B 93, KB, AB e, em 1963, B 1909 | SUGESTÃO: casar pelo nome do clube sem a cidade (KB, B 1903, B 93, Frem, AB, B 1909...); fonte: https://da.wikipedia.org/wiki/Topscorere_i_Danmarksturneringen_i_fodbold ; mexer em: coleta/den-1/importar.py (leitura de dentops.html / artilheiros)",
  "https://clubeanalitico.pages.dev/?c=den-1#campeonato/artilharia/1965 ; https://www.rsssf.org/tablesd/dentops.html", "media", "coleta-europa", "aberto")
a("DEN1-003", "den-1", "D artilheiros faltando e em dúvida", "1931/32-1935/36; 1940/41-1944/45; 1953/54; 1956/57; 1989; 2013/14", "",
  "Sem artilheiro em 11 temporadas (1931/32 a 1935/36, 1940/41 a 1944/45, 1953/54). 1956/57: Søren Andersen 27; 1989: três com 14; 2013/14: Dalgaard 18.",
  "da.wikipedia tem as 11 temporadas (ex.: 1931/32 Wilhelm Nielsen, KB, 19; 1941/42 B 1909, 24) e dá 1956/57 = 26, 1989 = Miklos Molnar (Frem) 14 sozinho, 2013/14 = 17 | SUGESTÃO: completar as 11 pela da.wikipedia; as 3 em dúvida só com 3ª fonte (DBU/haslund 'topscorere'); fonte: https://da.wikipedia.org/wiki/Topscorere_i_Danmarksturneringen_i_fodbold ; mexer em: coleta/den-1/importar.py (artilheiros)",
  "https://da.wikipedia.org/wiki/Topscorere_i_Danmarksturneringen_i_fodbold", "baixa", "coleta-europa", "aberto")
a("DEN1-004", "den-1", "C datas (buraco de cobertura)", "1945/46-1990", "",
  "Nenhum jogo de 1945/46 a 1990 tem data (só as matrizes da Wikipédia).",
  "haslund.info tem a tabela cruzada de cada temporada com DATA e placar (uma página por temporada, ex. .../1965/division_1.asp). Amostra de 8 temporadas (1945/46, 1951/52, 1960, 1965, 1970, 1975, 1983, 1988): 731 de 733 placares iguais (os 2 que diferem são os anulados do DEN1-001) | SUGESTÃO: baixar as ~46 páginas (1945/46-1990) e preencher a data; fonte: https://www.haslund.info/10_danmark/30_danmarksturneringen/1965/division_1.asp ; mexer em: coleta/den-1/baixar.py e importar.py",
  "https://www.haslund.info/10_danmark/30_danmarksturneringen/forside.asp", "baixa", "coleta-europa", "aberto")
a("DEN1-005", "den-1", "E escudos", "", "KB; Nykøbing FC; B 1913; Randers Freja; 35 outros",
  "39 dos 72 clubes sem escudo, entre eles o KB (15 títulos, 71 temporadas), Nykøbing FC/B 1901 (38), B 1913 (19), Randers Freja (17), Skovshoved (15), Østerbro BK (14), Brønshøj (14).",
  "Folha de contato: SCRATCH/EUD/folha_escudos.png | SUGESTÃO: escudos pela Wikipédia da ('Kjøbenhavns Boldklub', 'Boldklubben 1913', 'Randers Freja'); mexer em: baixar_escudos.py (PAGINAS)",
  "https://da.wikipedia.org/wiki/Kj%C3%B8benhavns_Boldklub", "baixa", "banco-painel", "aberto")
a("DEN1-006", "den-1", "E identidade (clube de base x overbygning)", "1912/13-2025/26", "Nykøbing FC; AC Horsens; SønderjyskE; FC Helsingør; Nordsjælland",
  "Um cadastro só para: B 1901 e Nykøbing FC (B 1901 aparece como 'Nykøbing FC' nos vices de 1912/13, 1918/19, 1919/20, 1921/22 e 1925/26); Horsens fS e AC Horsens; Haderslev e SønderjyskE; Helsingør IF e FC Helsingør. Já KB, B 1903 e FC København (a overbygning de 1992) ficam separados.",
  "da.wikipedia: AC Horsens foi criado em 1994 como overbygning de Horsens fS e FC Horsens; SønderjyskE em 2004 como overbygning (Haderslev FK e outros); FC Helsingør em 2005 (Elite 3000, overbygning de ~10 clubes, entre eles o Helsingør IF); Nykøbing FC em 2013, fusão de B.1901 e B.1921 (overbygning desde 1994). A lista de medalhas da da.wikipedia escreve 'B 1901' nos anos antigos | DECISÃO DO GUILHERME (ver decisoes_EUD.md): separar como o FC København, ou manter juntos com o nome da época (D-03); fonte: https://da.wikipedia.org/wiki/Nyk%C3%B8bing_FC ; https://da.wikipedia.org/wiki/AC_Horsens ; mexer em: coleta/comum-europa/clubes_den.py",
  "https://da.wikipedia.org/wiki/Danmarksmesterskab_(fodbold)", "baixa", "coleta-europa", "aberto")

# ---------------- sui-1 ----------------
a("SUI1-001", "sui-1", "B rebaixados (situacao)", "1943/44-2001/02 (~105 casos)", "vários",
  "Quase nenhum rebaixado marcado de 1943/44 a 2001/02 (só no banco; a tela não mostra a marca): a ficha diz 79 rebaixamentos; faltam ~105 (dois por temporada em quase todas, ex.: 1955/56 Grenchen e Fribourg, 1986/87 Vevey, Wettingen, Locarno e La Chaux-de-Fonds, 1987/88 Basel e Zürich). Lista em revisao/EUD/sui1_rebaixados_sem_marca.txt.",
  "Nenhum desses clubes está na temporada seguinte do pacote | causa: clubes_de[t] (coleta/sui-1/importar.py, linha 791) junta os clubes de TODAS as tabelas do artigo da Wikipédia da temporada seguinte (Nationalliga B, grupo de acesso), e quem caiu aparece lá | SUGESTÃO: montar clubes_de só com a tabela da 1ª divisão; 2001/02 Lugano, Sion e Lausanne-Sport (sem licença) com 'rebaixado' e observação (D-18); fonte: https://it.wikipedia.org/wiki/Albo_d%27oro_del_campionato_svizzero_di_calcio e as temporadas do transfermarkt; mexer em: coleta/sui-1/importar.py (clubes_de)",
  "revisao/EUD/sui1_rebaixados_sem_marca.txt", "alta", "coleta-europa", "aberto")
a("SUI1-002", "sui-1", "C datas erradas (leitor da RSSSF)", "1906/07; 1918/19; 1925/26; 1931/32; 1932/33", "Basel; Old Boys Basel; Servette; Grasshopper; Lausanne-Sport; Zürich",
  "Jogos extras do título com o ano errado: 1925/26 Servette x Grasshopper em 04/07/1925, 1931/32 Lausanne-Sport x Zürich em 03/07/1931, 1932/33 Servette x Grasshopper em 02/07/1932 (antes do grupo final). 1906/07: os 3 jogos Basel x Old Boys (play-off, replay e 2º replay) todos em 07/04/1907. 1918/19, grupo Centro: 10 W.O. da tabela cruzada com a data 22/06/1919 inventada (a RSSSF não dá data).",
  "RSSSF: 'Playoff for Title [July 3 at Neufeld]' 1932 e '[July 2]' 1933 (zwit32, zwit33), 1926 idem; 1906/07 'Replay [April 14]' e '2nd Replay [April 21]' (zwit1907); 1918/19 Centro só tem a tabela cruzada com 'F' (zwit1919) | SUGESTÃO: 04/07/1926, 03/07/1932, 02/07/1933; 14/04/1907 e 21/04/1907; data vazia nos W.O. do Centro 1918/19; fonte: https://www.rsssf.org/tabless/zwit32.html ; https://www.rsssf.org/tabless/zwit1907.html ; mexer em: coleta/sui-1/rsssf_sui.py (ano dos jogos de julho; data entre colchetes depois de 'Replay'; data dos jogos da tabela cruzada)",
  "https://www.rsssf.org/tabless/zwit33.html ; https://www.rsssf.org/tabless/zwit1919.html", "media", "coleta-europa", "aberto")
a("SUI1-003", "sui-1", "C datas de jogos adiados", "2004/05; 2014/15", "Aarau; Zürich; Grasshopper; St. Gallen; Schaffhausen; Young Boys; Sion; Luzern",
  "2004/05, rodada 21: Aarau x Zürich, Grasshopper x St. Gallen e Schaffhausen x Young Boys em 02/03/2005. 2014/15: Sion 3-1 Luzern (rodada 11) em 01/03/2015, mesma data do Sion 2-2 Luzern da rodada 22 (a varredura acusa 'jogo repetido').",
  "RSSSF zwit05: 'Round 21 [ppd from Mar 2] [Apr 6]'; transfermarkt: 06/04/2005 nos três; Sion 3-1 Luzern em 05/10/2014 (transfermarkt) | SUGESTÃO: 06/04/2005 nos 3 jogos; 05/10/2014 no Sion 3-1 Luzern; fonte: https://www.rsssf.org/tabless/zwit05.html ; https://www.transfermarkt.com/super-league/gesamtspielplan/wettbewerb/C1/saison_id/2014 ; mexer em: coleta/sui-1/importar.py (CORRIGE_OGOL: o ogol grava a data marcada, não a do jogo adiado)",
  "https://www.transfermarkt.com/super-league/gesamtspielplan/wettbewerb/C1/saison_id/2004", "baixa", "coleta-europa", "aberto")
a("SUI1-004", "sui-1", "C rodadas no mesmo dia", "1952/53; 1953/54; 1954/55; 1958/59", "vários",
  "Rodadas inteiras com dois jogos de cada clube no mesmo dia: 14/12/1952 e 10/05/1953 (14 clubes), 27/12/1953 (12), 22/05/1955 (8), 23/11/1958 (14).",
  "O transfermarkt tem as mesmas datas (mesma linhagem do ogol nessas temporadas, não serve de 3ª fonte) | SUGESTÃO: conferir as datas dessas rodadas na RSSSF (zwit53, zwit54, zwit55, zwit59) ou em jornal (e-newspaperarchives.ch) e corrigir; até lá, limite de fonte; mexer em: coleta/sui-1/importar.py (CORRIGE_OGOL)",
  "https://www.transfermarkt.com/super-league/gesamtspielplan/wettbewerb/C1/saison_id/1952", "baixa", "coleta-europa", "aberto")
a("SUI1-005", "sui-1", "A vice dividido", "1902/03; 1904/05", "Zürich; Neuchâtel Xamax; La Chaux-de-Fonds; Young Boys",
  "1902/03: vice Zürich (3º 'Neuchâtel Xamax'); 1904/05: vice La Chaux-de-Fonds (3º Young Boys).",
  "RSSSF: 1902/03, grupo final com Zürich e FC Neuchâtel empatados em 2º (0 pontos; Zürich x Neuchâtel não disputado); 1904/05, Young Boys e La Chaux-de-Fonds empatados com 1 ponto; it.wikipedia dá os dois em 1902/03 e o Young Boys em 1904/05 | SUGESTÃO: observação na edição ('2º lugar dividido') e, se o painel aceitar, os dois como vice; fonte: https://www.rsssf.org/tabless/zwit1903.html ; https://www.rsssf.org/tabless/zwit1905.html ; mexer em: coleta/sui-1/importar.py (observação da edição)",
  "https://it.wikipedia.org/wiki/Albo_d%27oro_del_campionato_svizzero_di_calcio", "baixa", "coleta-europa", "aberto")
a("SUI1-006", "sui-1", "D artilheiros em dúvida", "15 temporadas (1936/37-2022/23)", "",
  "Gols do artilheiro diferem em 1 da de.wikipedia em 1936/37 (22), 1939/40 (23), 1941/42 (25), 1943/44 (24), 1944/45 (25), 1946/47 (18), 1953/54 (30), 1955/56 (32), 1956/57 (30), 1958/59 (23), 1959/60 (26), 1977/78 (20), 1981/82 (22), 2018/19 (24), 2022/23 (21).",
  "de.wikipedia (Liste der Fussball-Torschützenkönige (Schweiz)): 23, 22, 23, 23, 26, 19, 29, 33, 29, 24, 25, 21, 23, 23, 20 (mesmo jogador) | SUGESTÃO: 3ª fonte (SFL / transfermarkt nas recentes) antes de mexer; fonte: https://de.wikipedia.org/wiki/Liste_der_Fussball-Torsch%C3%BCtzenk%C3%B6nige_(Schweiz) ; mexer em: coleta/sui-1/importar.py (artilheiros)",
  "https://de.wikipedia.org/wiki/Liste_der_Fussball-Torsch%C3%BCtzenk%C3%B6nige_(Schweiz)", "baixa", "coleta-europa", "aberto")
a("SUI1-007", "sui-1", "E identidade (FC Neuchâtel 1898-1906)", "1898/99-1904/05", "Neuchâtel Xamax",
  "O 'FC Neuchâtel' (1898/99 a 1904/05, vice em 1902/03 pela RSSSF empatado) está no cadastro do Neuchâtel Xamax, junto do Cantonal (1906-1970) e do Xamax.",
  "fr.wikipedia 'FC Cantonal Neuchâtel': 'créé le 4 septembre 1906 par la fusion du FC Vignoble et du FC Neuchâtel' (o FC Neuchâtel tem artigo próprio); o CL4-040 só tratou do Cantonal + Xamax | DECISÃO DO GUILHERME (ver decisoes_EUD.md): separar o FC Neuchâtel (fusão = clube novo, como o Elvas na D-24 d) ou manter; fonte: https://fr.wikipedia.org/wiki/FC_Cantonal_Neuch%C3%A2tel ; mexer em: coleta/comum-europa/clubes_sui.py",
  "https://fr.wikipedia.org/wiki/FC_Cantonal_Neuch%C3%A2tel", "baixa", "coleta-europa", "aberto")
a("SUI1-008", "sui-1", "B clube excluído com números", "2011/12", "Neuchâtel Xamax",
  "No ar: Xamax em 10º (último) com 26 pontos e números (18 J, 7-5-6, 22-22), mais pontos que o Sion (17), 9º.",
  "O próprio pacote diz na observação 'ele fica sem números na tabela' (Wikipédia en: excluído em janeiro de 2012, sem números) | SUGESTÃO: linha parcial (números vazios, como as linhas 'parciais' da fonte) e a observação na tela; mexer em: coleta/sui-1/importar.py (linha do Xamax 2011/12)",
  "https://clubeanalitico.pages.dev/?c=sui-1#campeonato/classificacao/2011/12", "baixa", "coleta-europa", "aberto")
a("SUI1-009", "sui-1", "E escudos e texto de punição", "", "Old Boys Basel; Étoile-Sporting; Brühl St. Gallen; 19 outros",
  "22 dos 65 clubes sem escudo, entre eles Old Boys Basel (33 temporadas), Étoile-Sporting (22, campeão 1918/19), Brühl St. Gallen (20, campeão 1914/15), Anglo-American Zürich (campeão 1898/99). No banco, a observação das edições 1995/96 a 2002/03 chama de 'punições: Grasshopper +22 pontos...' os pontos de partida do grupo final.",
  "Folha de contato SCRATCH/EUD/folha_escudos.png; edicoes.csv do pacote | SUGESTÃO: escudos pela Wikipédia de; trocar 'punições' por 'pontos de partida do grupo final' na observação; mexer em: baixar_escudos.py (PAGINAS) e coleta/sui-1/importar.py (texto da observação)",
  "data/coleta/sui-1/pacote/edicoes.csv", "baixa", "banco-painel", "aberto")

# ---------------- aut-1 ----------------
a("AUT1-001", "aut-1", "B rebaixados (situacao)", "1984/85; 1985/86; 1990/91; 1991/92; 1993/94", "Wiener Sport-Club; Spittal/Drau; First Vienna; DSV Leoben; St. Pölten",
  "Sem 'rebaixado' (só no banco): 1984/85 Wiener Sport-Club (12º), Spittal/Drau (13º), First Vienna (16º); 1985/86 DSV Leoben (11º); 1990/91 Wiener Sport-Club (9º); 1991/92 DSV Leoben (12º); 1993/94 St. Pölten (9º) e Wiener Sport-Club (10º). Nenhum está na temporada seguinte.",
  "RSSSF oost86: DSV Leoben (Donawitz) 5º no 'Mittlere Playoff' 1985/86, fora da 1ª divisão em 1986/87 | causa: a mesma do NOR1-002 (clubes_de com as tabelas do grupo intermediário e da 2ª divisão do artigo seguinte) | SUGESTÃO: marcar os 8; fonte: https://www.rsssf.org/tableso/oost86.html ; mexer em: coleta/aut-1/importar.py (clubes_de, linha 582)",
  "revisao/EUD/aut1_rebaixados_sem_marca.txt", "alta", "coleta-europa", "aberto")
a("AUT1-002", "aut-1", "B rebaixados que não caíram (Innsbruck)", "1985/86; 1991/92; 1992/93; 2019/20", "Wacker Innsbruck; Swarovski Tirol; Mattersburg",
  "'rebaixado' (só no banco) para Wacker Innsbruck 3º em 1985/86, Swarovski Tirol 3º em 1991/92 e Wacker Innsbruck 5º em 1992/93; Mattersburg 2019/20 sem observação.",
  "Não caíram em campo: em 1986, 1992 e 1993 a vaga de Innsbruck passou de um nome/sociedade a outro (FC Wacker Innsbruck -> FC Swarovski Tirol -> FC Wacker Innsbruck -> FC Tirol Innsbruck), e a de.wikipedia conta os 10 títulos num clube só, 'FC Wacker Innsbruck'; o Mattersburg faliu em 2020 | SUGESTÃO: depende da decisão AUT1-007; se ficarem separados, NAO_REBAIXADOS com o motivo (troca de licença); Mattersburg com 'rebaixado' e observação (D-18); fonte: https://de.wikipedia.org/wiki/%C3%96sterreichischer_Meister_(Fu%C3%9Fball) ; mexer em: coleta/aut-1/importar.py (NAO_REBAIXADOS)",
  "https://de.wikipedia.org/wiki/FC_Wacker_Innsbruck", "alta", "coleta-europa", "aberto")
a("AUT1-003", "aut-1", "E clubes juntados e separados (Wiener Neustadt)", "1950/51-1966/67; 1964/65; 2009/10-2014/15", "Wiener Neustadt; Wiener Neustädter SC (1908)",
  "'Wiener Neustadt' junta o 1. Wiener Neustädter SC (1950/51, 1959/60-1963/64, 1965/66, 1966/67) e o SC Wiener Neustadt (2009/10-2014/15, ex-FC Magna, criado em 2008), com o escudo do clube de 2008; e o mesmo 1. Wiener Neustädter SC está à parte em 1964/65 como 'Wiener Neustädter SC (1908)'.",
  "clubes.csv: 'Wiener Neustadt' tem ogol '1. Wiener Neustädter' 1950/51-1966/67 e 'SC Wiener Neustadt' 2009/10-2014/15; 'Wiener Neustädter SC (1908)' tem o mesmo '1. Wiener Neustädter' 1964/65 | SUGESTÃO: todas as temporadas de 1950/51 a 1966/67 no 'Wiener Neustädter SC (1908)' (ou '1. Wiener Neustädter SC'); 2009/10-2014/15 num cadastro próprio ('SC Wiener Neustadt'); fonte: https://de.wikipedia.org/wiki/1._Wiener_Neust%C3%A4dter_SC ; https://de.wikipedia.org/wiki/SC_Wiener_Neustadt ; mexer em: coleta/comum-europa/clubes_aut.py",
  "data/coleta/aut-1/pacote/clubes.csv", "media", "coleta-europa", "aberto")
a("AUT1-004", "aut-1", "C datas impossíveis", "1926/27; 1943/44; 1995/96", "vários",
  "1926/27: 6 jogos da rodada 13 com datas de ago-dez/1927 (depois do fim da temporada); 1943/44: Wiener Sport-Club x First Vienna em 30/01/1943 (antes do início); 1995/96: LASK com 2 jogos em 02/05/1996 (Red Bull Salzburg x LASK e Admira x LASK) e Grazer AK x Tirol em 02/08/1995.",
  "transfermarkt 1995/96: Red Bull Salzburg x LASK 30/04/1996, Admira x LASK, Austria x Red Bull Salzburg e Vorwärts Steyr x Tirol 04/05/1996, Grazer AK x Tirol 02/09/1995. 1926/27 e 1943/44: ano errado no ogol (o mais provável é 1926 e 1943-08/1944) | SUGESTÃO: datas do transfermarkt em 1995/96; 1926/27 e 1943/44 a conferir no austriasoccer.at ou jornal (ANNO); fonte: https://www.transfermarkt.com/bundesliga/gesamtspielplan/wettbewerb/A1/saison_id/1995 ; mexer em: coleta/aut-1/importar.py (correção de datas do ogol)",
  "https://www.transfermarkt.com/bundesliga/gesamtspielplan/wettbewerb/A1/saison_id/1995", "media", "coleta-europa", "aberto")
a("AUT1-005", "aut-1", "D artilheiros", "1911/12-1919/20; 1969/70; 1996/97", "",
  "Sem artilheiro de 1911/12 a 1919/20 (a ficha diz que não há fonte). 1969/70 Kaltenbrunner pelo Rapid; 1996/97 R. Wagner 21.",
  "de.wikipedia (Liste der Fußball-Torschützenkönige (Österreich)) tem os 9 anos (ex.: 1911/12 Vienna 22, 1913/14 WAC 25, 1915/16 Rapid 24) e dá 1969/70 Kaltenbrunner pelo Sport-Club, 1996/97 René Wagner 28 | SUGESTÃO: completar 1911/12-1919/20 pela de.wikipedia; 1969/70 e 1996/97 com 3ª fonte; fonte: https://de.wikipedia.org/wiki/Liste_der_Fu%C3%9Fball-Torsch%C3%BCtzenk%C3%B6nige_(%C3%96sterreich) ; mexer em: coleta/aut-1/importar.py (artilheiros)",
  "https://de.wikipedia.org/wiki/Liste_der_Fu%C3%9Fball-Torsch%C3%BCtzenk%C3%B6nige_(%C3%96sterreich)", "baixa", "coleta-europa", "aberto")
a("AUT1-006", "aut-1", "A/B textos do formato e das punições", "1985/86-1987/88; 2018/19-2025/26", "",
  "Formato de 1985/86 a 1987/88 diz 'grupo do título com a metade dos pontos', mas os pontos são inteiros (Austria Viena 1985/86: 26 V, 6 E = 58, certo). Observação das edições 2018/19 a 2025/26 (banco) chama a divisão dos pontos de 'punições: Red Bull Salzburg -28 pontos...'.",
  "RSSSF oost86: 'Meisterplayoff' com os pontos somados (58, 56, 39...); a divisão só começa em 1988/89 | SUGESTÃO: formato sem 'metade dos pontos' até 1987/88; observação 'pontos divididos ao meio' em vez de 'punições'; fonte: https://www.rsssf.org/tableso/oost86.html ; mexer em: coleta/aut-1/importar.py (texto do formato e da observação)",
  "data/coleta/aut-1/pacote/edicoes.csv", "baixa", "coleta-europa", "aberto")
a("AUT1-007", "aut-1", "E identidade (Innsbruck, Salzburg, Admira)", "1964/65-2018/19; 1953/54-2025/26; 1919/20-2021/22", "Wacker Innsbruck; Swarovski Tirol; Tirol Innsbruck; Red Bull Salzburg; Admira Wacker",
  "Innsbruck em 4 cadastros (Wacker Innsbruck 5 títulos, Swarovski Tirol 2, Tirol Innsbruck 3, Wacker Innsbruck (2002)); Austria Salzburg (1953-2005) no Red Bull Salzburg; SK Admira (Viena) + Admira/Wacker + Admira Wacker Mödling num cadastro, com Wacker Viena e VfB Mödling à parte.",
  "de.wikipedia (Österreichischer Meister, tabela por clube, coluna 'ÖFB + NSRL', que dá os mesmos 114 títulos do pacote): 'FC Wacker Innsbruck 10' e 'FC Red Bull Salzburg (inklusive 3 Titel von SV Austria Salzburg) 17'; a Bundesliga conta assim | DECISÃO DO GUILHERME (ver decisoes_EUD.md); fonte: https://de.wikipedia.org/wiki/%C3%96sterreichischer_Meister_(Fu%C3%9Fball) ; mexer em: coleta/comum-europa/clubes_aut.py",
  "https://de.wikipedia.org/wiki/%C3%96sterreichischer_Meister_(Fu%C3%9Fball)", "baixa", "coleta-europa", "aberto")
a("AUT1-008", "aut-1", "E escudos e nomes de época", "", "Nicholson Viena; Reichsbahn Viena; Ostbahn XI; Red Bull Salzburg",
  "Nicholson Viena com o escudo do FC Wien; Reichsbahn Viena e Ostbahn XI com o mesmo escudo; 3 clubes sem escudo (Libertas Viena, FC Ostmark, Wiener Neustädter SC (1908)). As telas de edição mostram o nome de hoje: 'Red Bull Salzburg' de 1953/54 a 2004/05 (era Austria Salzburg), 'Austria Viena' e 'Wacker Innsbruck' nos títulos das SpG de 1969/70 a 1976/77.",
  "Folha SCRATCH/EUD/folha_escudos.png; D-03 (nome da época nas telas de edição, aceita em 22/11, ainda não feita; ver ES-013) | SUGESTÃO: escudo próprio do Nicholson ou nenhum; nome da época pelo clube_nome; mexer em: baixar_escudos.py e gerar_dashboard_v2.py / painel/index.html (D-03)",
  "https://clubeanalitico.pages.dev/?c=aut-1#historia/podio", "baixa", "banco-painel", "aberto")

with open(sys.argv[1], "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=C)
    w.writeheader()
    for x in A:
        w.writerow(x)
print(len(A), "achados")
from collections import Counter
print(Counter((x["competicao"], x["gravidade"]) for x in A))
