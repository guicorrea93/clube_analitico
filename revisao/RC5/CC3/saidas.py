# RC5 / CC3: grava SCRATCH/RC5/reconf_CC3.csv e novos_CC3.csv (só as saídas do revisor).
import csv

S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5"
FR = "banco/site: falta recarga"

R = [
    ("CL4-006", "corrigido", f"pacote sur-1 clubes.csv: 'Nautico de Paramaribo' (rsssf:Nautico:1963-1966; clubes_sur.py REGRAS); o nome já não casa com nautico.png; {FR}"),
    ("CL4-035", "corrigido", f"calendários do ogol guardados em data/cache/ogol-<slug> (hai 90, jam 188, pan 85, sur 223, tri 150, cuw 183, can 48) e nomes do ogol no clubes.csv (hai 15/53, jam 34/55, pan 19/34, sur 28/103, tri 21/60, cuw 13/50, can 10/28; os clubes antigos não estão no ogol); falta só o agente 1 rodar baixar_escudos.py --ogol; {FR}"),
    ("PAN1-001", "corrigido", f"Sporting San Miguelito na classificação das 7 edições (1997/98 9º 14j 17pts; 1998/99 7º; 2000/01 8º; 2005 Ap 8º 18j 17pts; 2005 Cl 8º; 2006 Ap 4º; 2006 Cl 8º); {FR}"),
    ("PAN1-002", "corrigido", f"1998/99 sem o Árabe Unido 1-0 San Francisco (UNCAF): 110 jogos; final Árabe Unido 3-0 Tauro em 1999-02-07; {FR}"),
    ("PAN1-003", "corrigido", f"2023 Apertura San Francisco 2-1 CD Universitario em 2023-03-31 (rodada 12); {FR}"),
    ("PAN1-004", "corrigido", f"mata-mata com a data do título da perna e sem rodada (2025 Apertura: semis 17/18 e 23/24/05, final 2025-05-31); datas herdadas saíram onde a página não dá data (2004 Apertura semis vazias, final 23/05); varreduras pan-1: 150 -> 3 (2 jogos repetidos e 1 clube com 2 jogos no dia, já em 03/12); {FR}"),
    ("PAN1-005", "aberto", "14 rebaixados marcados (eram 2: 1997/98, 2004 Cl, 2006 Cl, 2010 Cl, 2013 Cl, 2016-2019 Cl, 2022 Cl, 2023 Cl...); faltam 2012 Clausura Colón C-3 (panama2012 linha 117 'Relegated'; no pacote 9º sem situação), 2014 Clausura Río Abajo e 2015 Clausura CAI La Chorrera (vice do torneio e 10º da tabela agregada 'Relegated': a coluna situação só tem 'vice'; pôr o rebaixamento na observação ou pedir ao agente 1); no ar: sim"),
    ("PAN1-006", "corrigido", f"gols.csv do pan-1 sem nenhum autor com placar, minuto, '?' ou nota (varredura por regex: 0; 1.665 gols); {FR}"),
    ("PAN1-007", "corrigido", f"artilheiros.csv sem LINFUNA 1994/95 e 1995/96; {FR}"),
    ("PAN1-008", "aberto", "2024 Apertura trocados (Alianza 0-2 Plaza Amador 2024-02-03; Plaza Amador 1-1 Alianza 2024-04-14; ogol 182028) e 2014 fica como a RSSSF (Tauro e Alianza com um mando cada: ok); falta 2017 Clausura: o pacote põe CD Universitario mandante nos DOIS jogos com o Atlético Veragüense (03-04 e 04-30, ambos 1-1); a Wikipédia en '2016–17 Liga Panameña de Fútbol season' (matriz do Clausura) dá um mando a cada um, ambos 1-1: com o transfermarkt o de 30/04 é Atlético Veragüense x CD Universitario (3ª fonte achada); no ar: sim"),
    ("JAM1-001", "corrigido", f"1998/99 Olympic Gardens 7º (22j 8-4-10 25-33 28), Constant Spring 8º ... Legend 12º (12 clubes); {FR}"),
    ("JAM1-002", "aberto", "corrigidos 2009/10 (3º Waterhouse, 4º Saint George's), 2018/19 (Cavalier, Mount Pleasant), 2021 (Tivoli, MP), 2022 (Cavalier, Waterhouse), 2023/24 (Arnett, Waterhouse), 1999/00 Tivoli 3º e 2017/18 Cavalier 3º; 2012/13 piorou: 3º Boys' Town 60 (39j, soma o jogo de 'Desempate - final de turno'), 4º Portmore 58, 5º Arnett 58; a tabela do Championship Playoff (jam2013) e a Wikipédia dão 3º Portmore 58, 4º Arnett 58, 5º Boys' Town 57 (ver CC3-N01); no ar: sim (na versão antiga, 4º Boys' Town)"),
    ("JAM1-003", "corrigido", f"1997/98 pela D-02: Waterhouse, Montego Bay United (vice; = Seba), Arnett 54 e Tivoli 49, depois a tabela só com pontos até Brazil 4 (14 clubes); Waterside e o 'Constant 3-0 Waterside' saíram (falta só o Gleaner, como a coleta diz); {FR}"),
    ("JAM1-004", "corrigido", f"1997/98: liga na 'Primeira fase'; playoff 1 vez (6 jogos, 15 e 22/04, 25/04 e 03/05/1998); o Mid-season Final ficou em 'Desempate - final de turno', sem placar e fora da tabela (escolha da coleta coerente com o plano 2.2), mas com data e rodada herdadas (CC3-N02); {FR}"),
    ("JAM1-005", "corrigido", f"2000/01 sem a Jackie Bell: 146 jogos, termina na final Arnett x Waterhouse (09 e 13/05/2001); Bull Bay, Cooreville, Real Mona, Shortwood e Whitfield fora; {FR}"),
    ("JAM1-006", "corrigido", f"0 datas fora da temporada no jam-1 (eram 597); 596 de 624 = data_proposta do CCC, as 28 outras são o dia do título do mata-mata (2018/19, 2023/24, 2025/26: 2026-05-10 a 05-24), como a coleta explicou; {FR}"),
    ("JAM1-007", "corrigido", f"mata-mata com data do título e sem rodada (2022: quartas 20 e 23/06, semis 26 e 29/06, 3º e final 03/07; 2015/16 final 2016-05-01; 2025/26 em 05/2026); as 62 linhas do CCC com data nova; {FR}"),
    ("JAM1-008", "corrigido", f"fase renomeada 'Desempate - final de turno' (24 jogos); efeito colateral: a classificação passou a somar esses jogos (regressão CC3-N01); {FR}"),
    ("JAM1-009", "corrigido", f"2011/12 com 228 jogos do ogol (fonte_id ogol:<id>), conferência 0 divergências, campeão Portmore como antes; {FR}"),
    ("JAM1-011", "corrigido", f"fases.csv de 2000/01 e 2004/05: Primeira, Desempate - final de turno, Segunda, Terceira, Semifinal, Final; {FR}"),
    ("HAI1-001", "corrigido", f"2005/06 Ouverture 2005-11-04 a 2006-02-19, Troisième phase 2006-08-18 a 2006-11-26, 2025/26 Ouverture 2025-11-08 a 2026-02-14; 214 de 232 = proposta do CCC, as 18 outras (2025/26 Ouverture em nov/2025, não 2026) seguem a temporada: a coleta está certa; {FR}"),
    ("HAI1-002", "corrigido", f"as 28 linhas do CCC com data nova (2017 Ouverture: quartas 07 e 11/06, semis 14 e 18/06, final 21 e 25/06/2017); {FR}"),
    ("HAI1-003", "corrigido", f"edição '2025/26 Clôture' (Violette campeão, Baltimore vice, sem jogos; fontes Wikipédia en e HaitiLibre); 2ª fonte conferida: HaitiLibre news-47495 'Violette crowned closing series champions against Baltimore [4-0]' (11/05/2026); D-30 aplicada: sim; {FR}"),
    ("HAI1-004", "corrigido", f"1996 Aigle Noir, com a divergência (Racing FC Gonaïves pela Wikipédia en/fr; nota [*2] da RSSSF) na observação da edição; D-42 aplicada: sim; {FR}"),
    ("HAI1-005", "nao-e-erro", "D-29 a (regra 1: mudança de cidade do mesmo clube = mesmo clube, com a cidade da época na observação): um cadastro 'Victory'; a coleta não achou fonte de que o de Jacmel seja outro clube; a nota está no relatório (explicacoes 2013 e 2014 Ouverture), não na observação do clube; D-29 a aplicada: parcial (falta a cidade da época no cadastro)"),
    ("TRI1-001", "corrigido", f"W Connection na classificação de 1999 (3º), 2004 (2º), 2006 (2º), 2007 (3º), 2008 (2º), 2009 (4º), 2010/11 (4º); vice 2004, 2006 e 2008 = W Connection; {FR}"),
    ("TRI1-002", "corrigido", f"tabelas agregadas: 2006 todos do Big Six com 32j (Joe Public 65, W Connection 65); 2007 vice Joe Public 57, W Connection 3º 55, Caledonia 4º 55; 2008 San Juan 74, W Connection 72; 2009 'Aggregate Final Table' 25j; 2004 tabela do Top Six 26j; {FR}"),
    ("TRI1-003", "corrigido", f"1999 Final Table: Defence Force 28j 64, Joe Public 55 (vice), W Connection 55, San Juan 53 ... Point Fortin 8º (só pontos); resta detalhe: Point Fortin com situação 'rebaixado' (página: excluído) e Futgof 'rebaixado' sem a página dizer; {FR}"),
    ("TRI1-004", "corrigido", f"1908: 2º Casuals 11j 17, 3º Local Forces 10j 9 com GC vazio e ajuste 0; vice Casuals; {FR}"),
    ("TRI1-005", "corrigido", f"1976 FC Phoenix 6º em 2023/24 (20j 27), 9º em 2024/25 (18) e 9º em 2025/26 (19); {FR}"),
    ("TRI1-006", "corrigido", f"2023 sem o jogo da Tier 2 (132 jogos); Petit Valley/Diego Martin United saiu do clubes.csv; {FR}"),
    ("TRI1-007", "corrigido", f"1998 com as 12 posições (Joe Public 51, Caledonia AIA 45 vice, Queen's Park 44, San Juan 36, depois a ordem da página); {FR}"),
    ("TRI1-008", "corrigido", f"1982 e 1983 Defence Force (National League), vice Forest Reserve Estate Police, ASL Sports na observação; D-41 aplicada: sim; {FR}"),
    ("TRI1-009", "corrigido", f"2010/11 2010-04-23 a 2011-02-01; 2012/13, 2015/16 e 2025/26 dentro da temporada; 2003 vai a 2004-01-28 como a página (Round 26-36 em jan/2004, 'inferred'): 26 jogos 'fora da janela' só porque a edição tem ano_fim 2003 (a proposta 2005 do CCC estava errada); {FR}"),
    ("TRI1-010", "corrigido", f"vices de 1912 a 1997 pela Wikipédia en (54 novos; ex.: 1913 Clydesdale, 1946 Sporting Club, 1965 Shamrock, 1997 Joe Public); sem vice só onde a lista diz 'Unknown' e a RSSSF não tem o 2º (27 edições) e 1984 (fontes não fecham); {FR}"),
    ("TRI1-011", "corrigido", f"nome_oficial 'TT Premier Football League 2023', '2024/25', '2025/26'; {FR}"),
    ("SUR1-001", "corrigido", f"1966 sem vice e Robinhood 6º (posição da página), a 2ª opção da sugestão; o Leo Victor da Wikipédia segue sem 2ª fonte; {FR}"),
    ("SUR1-002", "aberto", "1999/00 SV Moengotapoe 8º e De Rest 14º (rebaixado) e 2025/26 Transvaal 7º entraram; falta a linha do Transvaal: o pacote copia o '8 5 10' da página e inventa ajuste +1 ('punição/bônus') para fechar 30 pts; os 24 jogos do próprio pacote dão 8-6-10, 31-32, 30 (sugestão: 8-6-10 sem ajuste, com a correção anotada); no ar: sim"),
    ("SUR1-003", "aberto", "1963/64 corrigido (9 clubes, Coronie Boys e N.A.K.S. rebaixados) e 1969 com 9; faltam: 1973/74 ainda com 5 (Transvaal, Robinhood e os 3 do triangular de acesso: Jai Hind 3º, Amarjoti 4º, Paramount 5º; a Final Table dá M.V.V. 3º 21, Tuna 20, Leo Victor 19, Voorwaarts 18, P.V.V. 14, Jai Hind 12, Coronie Boys e Funmakers rebaixados; ver CC3-N04); 1975/76 do 7º ao 10º pela tabela de 17/06 (8j: Fortuna, Shanti Del, Tuna, Santos) e não pela tabela final da 1ª fase (9j: Tuna 7, Fortuna 6, Shanti Del 5, Santos 2); 1961 De Ster com números errados (CC3-N03); 1956, 1957/58 e 1976/77 só com campeão/vice (a página tem a ordem dos 6 e a tabela de 10); no ar: sim"),
    ("SUR1-004", "corrigido", f"0 datas fora da temporada nas 4 edições (2006/07 2006-10-08 a 2007-06-08; 2007/08 até 2008-05-17; 2018/19 2018-11-01 a 2019-09-07; 2019/20 até 2020-03-13); 487 de 504 = proposta do CCC; nas 17 outras a coleta seguiu a página com razão (2018/19 começa em nov/2018); {FR}"),
    ("SUR1-006", "corrigido", f"1976/77 e 1977/78 sem os jogos do 'Wedstrijd van het Jaar' (nenhum dos de 66, 75-79, 83, 84 no pacote); final de 1977/78 em 1978-03-22 e 03-29: a coleta seguiu 1978 e a página sustenta (fase final em 05-12/03/1978 e o Wedstrijd de 1978 repete um jogo de dez/1977), não 1979; {FR}"),
]

N = [
    ("CC3-N01", "jam-1", "C classificação soma jogos fora da tabela (regressão)", "2000/01 a 2012/13 (10 edições)", "Harbour View; Boys' Town; Portmore United; Arnett Gardens",
     "pacote: 26 linhas da classificação contam os jogos da fase 'Desempate - final de turno' (fonte 'RSSSF (jamAA + jogos da fase final)'): 2012/13 Harbour View 40j 76, Boys' Town 39j 60 (3º), Portmore 4º 58, Arnett 5º 58; 2000/01 Arnett 33j, Harbour View 31j; 2007/08 Tivoli 40j... Em 03/12 (fd10782e) eram os J da página (2012/13: Harbour View 33j).",
     "RSSSF jam2013, Championship Playoff Final Table: Harbour View 38j 73, Waterhouse 65, Portmore 58 (+15), Arnett 58 (+1), Boys' Town 57; as finais de turno não estão na tabela (plano 2.2: fase 'Desempate' fica fora da tabela; nas temporadas 2000/01-2004/05 o bônus já está no ajuste). Muda o pódio de 2012/13 (bronze) | SUGESTÃO: na soma da D-02 não contar as fases que começam por 'Desempate' (nem só o 'final de turno'): 2012/13 3º Portmore 58, 4º Arnett 58, 5º Boys' Town 57; J da página nas 26 linhas; fonte: https://www.rsssf.org/tablesj/jam2013.html; mexer em: coleta/comum-concacaf/classificacao_comum.py d02() (calc sem as fases _FASES_FORA_DA_LIGA 'Desempate') e o calc de coleta/jam-1/importar.py",
     "https://www.rsssf.org/tablesj/jam2013.html", "alta", "coleta-concacaf"),
    ("CC3-N02", "jam-1", "C data herdada", "1997/98", "Arnett Gardens; Waterhouse",
     "pacote: 'Mid-season Final' Arnett Gardens x Waterhouse (abandonado) em 1997-12-21, rodada 13, no mesmo dia em que os dois jogam pela liga (Waterhouse 1-0 Constant Spring; Arnett 2-2 Wadadah)",
     "RSSSF jam98 linhas 156-157: 'Mid-season Final [not league match] / Arnett abd Waterhouse [abandoned at 0-2 in 55']' sem data; a data e a rodada vêm do 'Round 13 [Dec 21]' de cima | SUGESTÃO: data e rodada vazias nesse jogo; fonte: https://www.rsssf.org/tablesj/jam98.html; mexer em: coleta/jam-1/ler_rsssf.py (título 'Mid-season Final' zera data e rodada, como no mata-mata)",
     "https://www.rsssf.org/tablesj/jam98.html", "baixa", "coleta-concacaf"),
    ("CC3-N03", "sur-1", "B classificação (linha errada)", "1961", "De Ster",
     "pacote: 1961 9º De Ster 8j 0-1-7 11-29 1 pt, sem situação ('RSSSF (suri61, tabela de outro momento)')",
     "RSSSF suri61 linha 30: ' 9.De Ster 16 0 1 15 16-72 -1 [-2] Relegated' (o leitor comum não lê ponto negativo; a coleta deixou como pendência) | SUGESTÃO: De Ster 16j 0-1-15 16-72, -1 pt com ajuste -2, rebaixado; fonte: https://www.rsssf.org/tabless/suri61.html; mexer em: coleta/comum-concacaf/rsssf_concacaf.py linha_tabela() (pontos negativos e '[-2]') ou coleta/sur-1/explicacoes.py CORRECOES",
     "https://www.rsssf.org/tabless/suri61.html", "media", "coleta-concacaf"),
    ("CC3-N04", "sur-1", "C/A jogos de outra competição e pódio", "1973/74", "Jai Hind; Amarjoti; Paramount; M.V.V. de Paramaribo",
     "pacote: os 3 jogos do 'Triangular Qualification Tournament' (Amarjoti 4-4 Jai Hind, Amarjoti 3-1 Paramount, Jai Hind 4-0 Paramount, abr/1973) na 'Fase única' da liga, e a classificação com Jai Hind 3º, Amarjoti 4º e Paramount 5º (tabela do triangular); M.V.V., Tuna, Leo Victor, Voorwaarts, P.V.V., Coronie Boys e Funmakers fora. Igual em 03/12.",
     "RSSSF suri73: o triangular decide a vaga (Jai Hind 'Promoted'); 'Final Table: 1.Transvaal 31 Champions, 2.Robinhood 23, 3.M.V.V. 21, 4.Tuna 20, 5.Leo Victor 19, 6.Voorwaarts 18, 7.P.V.V. 14, 8.Jai Hind 12 Relegation Playoff, 9.Coronie Boys 11 Relegated, 10.Funmakers 10 Relegated' (Amarjoti e Paramount não jogam a liga) | SUGESTÃO: tirar os 3 jogos do triangular (ou fase à parte fora da tabela) e a classificação de 10 pela Final Table (só pontos do 3º ao 10º): 3º M.V.V.; fonte: https://www.rsssf.org/tabless/suri73.html; mexer em: coleta/sur-1/edicoes.py (início do trecho depois de 'Triangular Qualification Tournament') e importar.py classificacao()",
     "https://www.rsssf.org/tabless/suri73.html", "alta", "coleta-concacaf"),
    ("CC3-N05", "sur-1", "A pódio (3º lugar)", "1969", "Leo Victor; Robinhood",
     "pacote: 1969 3º Robinhood (17j 10-2-5 22), 4º Leo Victor (17j 9-4-4 22); o 'Third Place Playoff' Leo Victor 4-2 Robinhood (1969-11-30) está na 'Terceira fase' como jogo de liga. Igual em 03/12.",
     "RSSSF suri69 linhas 158-167: 'Final Table (Nov 27): 3.Leo Victor 17 9 4 4 35-18 22 / Robinhood 17 10 2 5 38-20 22' e 'Third Place Playoff [Nov 30] Leo Victor 4-2 Robinhood' | SUGESTÃO: 3º Leo Victor, 4º Robinhood (bronze no Pódio); o jogo de 30/11 na fase 'Disputa do 3º lugar' (fora da tabela da Terceira fase); fonte: https://www.rsssf.org/tabless/suri69.html; mexer em: coleta/sur-1/ler_rsssf.py FASES ('Third Place Playoff') e importar.py",
     "https://www.rsssf.org/tabless/suri69.html", "alta", "coleta-concacaf"),
    ("CC3-N06", "sur-1", "C jogos de outra competição", "1953; 1960", "N.A.K.S.; Sonny Boys; Leo Victor; Robinhood",
     "pacote: 1953 tem N.A.K.S. 4-1 Sonny Boys em 1954-02-07 (dois clubes que não jogam a S.V.B. 1953); 1960 tem Leo Victor 7-2 Robinhood em 1961-01-14, que entra na classificação calculada de 1960 (Leo Victor 6j 8 pts, Robinhood 7j 8 pts). Em 03/12 os dois já estavam, com data errada (1953-11-08 e 1960-08-23).",
     "RSSSF suri53 linhas 75-80: 'N.G.V.B. 1953/54 / Final Match [Feb 7, 1954] N.A.K.S. 4-1 Sonny Boys / Champions: N.A.K.S.' (outra federação); suri60 linhas 73-74: 'Friendly Match [Jan 14, 1961] Leo Victor 7-2 Robinhood' | SUGESTÃO: tirar os dois jogos e recalcular 1960; fonte: https://www.rsssf.org/tabless/suri60.html e https://www.rsssf.org/tabless/suri53.html; mexer em: coleta/sur-1/edicoes.py (fim do trecho nos títulos 'N.G.V.B.' e 'Friendly Match')",
     "https://www.rsssf.org/tabless/suri60.html", "media", "coleta-concacaf"),
    ("CC3-N07", "sur-1", "C jogos anulados e de outra competição", "1955/56", "Robinhood; Leo Victor; Sonny Boys; Transvaal de Paramaribo",
     "pacote: 1955/56 tem 8 jogos da 'S.V.B. Eerste Klasse 1955' na 'Primeira fase' e os 3 da 'Knock-out competitie 1955' (semis Robinhood 5-2 Sonny Boys, Leo Victor 3-1 Transvaal; final Robinhood 6-0 Leo Victor) como Semifinal/Final; os 31 jogos do Stadskampioenschap (a liga de 10, que decide o título) ficam na fase 'Final' (tipo mata_mata, ida_volta); 2 observações com lixo da página ('Aug 14] Robinhood also played with 9'). Igual em 03/12.",
     "RSSSF suri55: Eerste Klasse 1955 'NB: competition abandoned ... all results annulled'; 'Knock-out competitie 1955' é torneio à parte (NB da página: a final não é 'championship playoff'); 'Stadskampioenschap 1955/56' com 10 participantes = o campeonato | SUGESTÃO: só os jogos do Stadskampioenschap, numa fase de liga ('Fase única'); tirar os anulados e o knock-out; limpar a observação; fonte: https://www.rsssf.org/tabless/suri55.html; mexer em: coleta/sur-1/edicoes.py (trecho começa em 'Stadskampioenschap') e ler_rsssf.py",
     "https://www.rsssf.org/tabless/suri55.html", "media", "coleta-concacaf"),
    ("CC3-N08", "jam-1; tri-1; sur-1; hai-1", "D nomes dos autores (aparecem na Artilharia)", "várias", "vários",
     "pacote: autores com placar, minuto, data ou nota no nome: jam-1 40 (ex.: 'NB: home/away not sure', 'Ian McAnuff 77; red card: McDonald (I', 'Christopher Harvey 88 date?; inferred'), tri-1 4 ('date?', 'dates unknown', 'Collie Hercules 90+pen'), sur-1 91 ('NB: first match Atlas in A-Klasse', 'Mar 16] fighting', 'Garvin Grant 1-1'), hai-1 126 ('Apr 6] postponement', 'Ultéguens Saint-Victor 2-1', 'Ricardo Charles ~60'). Iguais em 03/12.",
     "gols.csv dos 4 pacotes (varredura por regex em revisao/RC5/CC3) | SUGESTÃO: a mesma limpeza do PAN1-006/MEX1-008 (placar parcial e minuto saem; notas não viram autor; '90+', '~60', 'pen' viram minuto/tipo); fonte: data/coleta/<slug>/pacote/gols.csv; mexer em: o leitor de autores de cada liga (coleta/<slug>/ler_rsssf.py ou um autores.py como o do pan-1)",
     "data/coleta/sur-1/pacote/gols.csv", "baixa", "coleta-concacaf"),
    ("CC3-N09", "pan-1", "B classificação (D-02, fase alcançada)", "1996/97", "San Francisco; Árabe Unido",
     "pacote: 1996/97 4º Árabe Unido (não foi à semifinal), 5º San Francisco (semifinalista: Euro Kickers 2-1 e 1-2 San Francisco, 19 e 25/01/1997); a classificação é a tabela de 22 jogos da página. Igual em 03/12.",
     "partidas do próprio pacote: semifinais Plaza Amador x Tauro e Euro Kickers x San Francisco (jan/1997) | SUGESTÃO: D-02: 3º e 4º os semifinalistas (Plaza Amador e San Francisco), Árabe Unido 5º; fonte: https://www.rsssf.org/tablesp/panama97.html; mexer em: coleta/pan-1/importar.py (nível 'Semifinal' na D-02 desta edição)",
     "https://www.rsssf.org/tablesp/panama97.html", "baixa", "coleta-concacaf"),
]

ent = [r["id"] for r in csv.DictReader(open(S + r"\abertos_CC3.csv", encoding="utf-8"))] if False else None
with open(S + r"\reconf_CC3.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    for r in R:
        w.writerow(r)
with open(S + r"\novos_CC3.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"])
    for n in N:
        w.writerow(list(n) + ["aberto"])
print(len(R), len(N))
