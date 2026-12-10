# grava SCRATCH/RC5/reconf_EU2.csv e novos_EU2.csv (RC5, subagente EU2)
import sys; sys.stdout.reconfigure(encoding="utf-8")
import csv, collections
S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5"
F = "banco/site: falta recarga"
R = [
("FR-009", "aberto", "os 41 de 3+ dias estão com a data do transfermarkt/ogol (ex.: 1969/70 Angers x Saint-Étienne 1969-12-28; 2 casam como 'Toulouse FC (1937)'); faltam os 99 de 1-2 dias (1996/97 39, 1997/98 26, 1960/61 8...): a coleta deixou aberto; 3ª fonte tentada: Wikipédia fr 1996-97 (infobox) dá início em 11/08/1996, como a base, contra TM/ogol 09-10/08: fontes divididas, só jornal; script revisao/RC5/EU2/fr009.py; no ar: não (o site não publica datas)"),
("FR-013", "corrigido", "1945/46 Lyon com observação 'Lyon OU (Lyon olympique universitaire); o OL nasceu em 1950...' e nomes_fonte ogol:Lyon OU:1945; SO Montpellier segue à parte, como sugerido; " + F),
("FR-017", "aberto", "anotado em EXPLICACOES (ficha fra-1: 1935/36, 1937/38, 1945/46, 1950/51) e fonte nova (pari-et-gagne.com = Wikipédia fr); placares da base mantidos (ex.: 1937/38 Excelsior 4-0 e Valenciennes 1-1 Excelsior); falta o jornal da época (Gallica); no ar: sim (placar em dúvida)"),
("DE-009", "corrigido", "nenhum dos 15 nomes da ESPN no gols.csv; agora Aílton 99, Marcelinho 67, Ewerthon 48, Cacau 88, França 21, Lincoln 32, Jiří Štajner 43, Antonio Di Salvo 17, Marcelo Bordon 26; " + F),
("DE-010", "aberto", "de 36 jogos sem autor (2001/02+) restam 10: 2001/02 Wolfsburg x M'gladbach 3-1; 2005/06 Leverkusen x Stuttgart, Hertha x Bielefeld, Leverkusen x Nuremberg; 2007/08 Nuremberg x Wolfsburg; 2011/12 Wolfsburg x Mainz, Leverkusen x Mainz; 2012/13 Hannover x Schalke; 2019/20 Augsburg x Hoffenheim; 2024/25 Union Berlin x Bochum 0-2 (+63 em 1999/00-2000/01); a coleta deixou aberto (transfermarkt respondeu 405); no ar: sim"),
("PT-010", "aberto", "corrigidos 1979/80 Marítimo x Portimonense 1979-12-16, 1993/94 Sporting x Famalicão 1994-05-25, 1997/98 Leça x Boavista 1998-05-10; faltam 1938/39 Belenenses x Sporting (ainda 1939-02-06, R6) e 1939/40 Académico do Porto com 2 jogos em 1940-02-04 (R2 e R3); a coleta deixou aberto por falta de fonte; 3ª fonte tentada: Wikipédia pt 1938-39 e 1939-40 (só início/fim da temporada, sem data por jogo); no ar: não (o site não publica datas)"),
("PT-019", "corrigido", "100% dos gols com autor de 1999/00 a 2006/07 e em 2010/11 (ex.: 2000/01 807 de 807; 2010/11 584 de 584; nenhum jogo com gols sem autor); " + F),
("PT-020", "aberto", "árbitro em 0 de 20.978 jogos; a coleta deixou aberto por volume (~11 mil fichas do transfermarkt): a fonte existe, falta baixar; no ar: sim (campo vazio)"),
("RC4-004", "corrigido", "edicoes.vice: 1901 Genoa, 1902 Milan, 1921/22 (CCI) Fortitudo, 1923/24 Savoia (antes Juventus, FC Torinese, Ancona, Alba Roma); " + F),
("RC4-005", "corrigido", "pares com o mesmo mando 2+ vezes na fase/grupo: 2.401 -> 12 (revisao/RC4/ita_pares.py); os 12 seguem a it.wikipedia ao pé da letra (ex.: 1921/22 CCI '26 mar. Pro Roma-Lazio 1-6') ou são jogos extras; 848 linhas de calendário de dois lados conferidas sem nenhuma volta invertida (revisao/RC5/EU2/ita_mando.py); ex.: 1914/15 Acqui 0-16 Genoa e Genoa 12-0 Acqui; 1922/23 Inter 1-1 Casale e Casale 1-0 Inter; " + F),
("RC4-006", "corrigido", "1912/13: 171 jogos (eram 177), nenhum jogo repetido em duas fases; 'Verona' saiu da tabela (34 clubes, só 'Hellas Verona (1907)'); " + F),
("RC4-007", "aberto", "713 -> 138 jogos sem data; mas ~105 dos 138 têm data na it.wikipedia em linhas com o modelo {{TA|Mandante-Visitante}} (1919/20 semifinais Centro-Sul 12; 1921/22 CCI Liga Sul 63; 1923/24 Liga Sul 30), que limpar() apaga (re.sub de '{{...}}'), ex. 1923/24 '25 nov. || 3-1 || {{TA|Bagnolese-Cavese}} || 1-3 || 24 feb.'; os 2-0 'a tav.' sem data estão certos; mexer em coleta/ita-1/wiki_antigo.py (limpar/_modelo: ler {{TA|x}}); no ar: não (o site não publica datas)"),
("RC4-008", "corrigido", "fases do ita-1 antigo em português (Eliminatórias lígures, 1º/2º turno, pré-campeonato, interdivisionais) e nenhuma edição com fase fora da ordem das datas; " + F),
("RC4-015", "corrigido", "nenhum par 'igual sem acento' no mesmo clube com as grafias do achado: Aílton (Werder 82), Élber (Bayern 50), Kevin Kurányi (Schalke 71), Liédson (Sporting 88), Achille Emaná (Toulouse 23); restam variações de espaço/apóstrofo e nome da ESPN fora de ordem, fora do critério do achado (ver EU2-N04 e EU2-N05); " + F),
("RC4-016", "corrigido", "artilheiros: por-1 Pinga, Matateu, Paulinho Cascavel, Nenê (2008/09), Hulk (2010/11); fra-1 Sonny Anderson (3x), Josef Humpal, Nenê (2011/12); ger-1 Klaas-Jan Huntelaar; nenhum nome com aspas; " + F),
("RC4-017", "corrigido", "1992/93 Marseille e Valenciennes: observação 'Valenciennes x Marseille (20/05/1993) declarado perdido para os dois (caso VA-OM); sem desconto de pontos', ajuste 0; " + F),
("PN4-013", "corrigido", "tur-1: nenhuma fase em inglês; 1949/1951 'Eliminatória · Primeira fase/Semifinal/Final', 1957/58 'Primeira fase', 'Segunda fase'; " + F),
("CL4-014", "corrigido", "cyp-1 usa 'Omonia Nicosia' (o mesmo cadastro do gre-1 1972/73); Omonia Aradippou e Omonia 29M à parte; " + F),
("CL4-015", "corrigido", "tch-1 1925, 1934/35, 1935/36 com 'DFC Praga' (cadastro do ger-1); 'DFC Prag' sumiu; " + F),
("CL4-017", "corrigido", "'FC Nancy (1935)' em 1946/47-1962/63 (ogol FC Nancy/AS Lorraine) e 'Nancy' (AS Nancy-Lorraine) desde 1970/71; D-64 a aplicada: sim; " + F),
("CL4-023", "corrigido", "1960/61-1963/64: 182 jogos por temporada (eram 208), todos os clubes com 26; LASK 7º/2º/5º/3º e SVS Linz 9º/8º/11º/12º com 26 jogos; nenhum 'SVS Linz x SVS Linz'; " + F),
("CL4-024", "corrigido", "1978/79: APOEL 4-1 Apollon Limassol e Apollon Limassol 0-2 APOEL; nenhum jogo de clube contra ele mesmo no cyp-1; " + F),
("CL4-036", "aberto", "não há data/cache/ogol-gdr-1 nem páginas de clubes da RDA em PAGINAS do baixar_escudos.py; a coleta só repassou ('escudos já pedidos'); no ar: sim"),
("CL4-037", "corrigido", "clubes.csv: LASK só com nomes do LASK (rsssf:LASK Linz:1996/97-2025/26) e Red Bull Salzburg só com RB/Austria Salzburg; os nomes trocados de 2019/20 sumiram; " + F),
("AUT1-001", "corrigido", "'rebaixado' em 1984/85 Wiener Sport-Club, Spittal/Drau, First Vienna; 1985/86 DSV Leoben; 1990/91 Wiener Sport-Club; 1991/92 DSV Leoben; 1993/94 St. Pölten e Wiener Sport-Club; " + F),
("AUT1-002", "corrigido", "Wacker Innsbruck sem 'rebaixado' em 1985/86 (3º), 1991/92 (3º), 1992/93 (5º), agora num clube só; Mattersburg 2019/20 'rebaixado' com observação da falência; D-29 h aplicada: sim; " + F),
("AUT1-003", "corrigido", "'1. Wiener Neustädter SC' em 1950/51-1966/67 (inclui 1964/65) e 'SC Wiener Neustadt' em 2009/10-2014/15; 'Wiener Neustadt' e 'Wiener Neustädter SC (1908)' sumiram; " + F),
("AUT1-004", "corrigido", "1926/27 R13 com 1926-08-22/10-02/12-12; 1943/44 Wiener Sport-Club x First Vienna 1944-01-30; 1995/96 Salzburg x LASK 1996-04-30, Admira x LASK, Austria x Salzburg e Steyr x Innsbruck 1996-05-04, Grazer AK x Innsbruck 1995-09-02; " + F),
("AUT1-005", "corrigido", "1911/12-1919/20 pela Wikipédia de (ex.: 1911/12 Schwarz, First Vienna 22; 1913/14 Neumann, Wiener AC 25); 1969/70 Kaltenbrunner pelo Wiener Sport-Club 22; 1996/97 Wagner 21 (RSSSF e Wikipédia en contra os 28 da de); " + F),
("AUT1-006", "corrigido", "formato 1985/86-1987/88 'somando os pontos da fase regular' (sem 'metade'); 2018/19-2025/26 'pontos da fase regular divididos ao meio' em vez de 'punições'; " + F),
("AUT1-007", "corrigido", "Wacker Innsbruck com 10 títulos (Swarovski Tirol e Tirol Innsbruck juntos, o de 2002 à parte); Red Bull Salzburg 17 com o Austria Salzburg; Admira como está (Wacker Viena à parte); D-29 h e D-64 b aplicadas: sim; " + F),
("NED1-001", "corrigido", "1892/93 Koninklijke HFC e 1896/97 RAP Amsterdam campeões, com observação (D-40); 1888/89 e 1889/90 sem campeão; RAP 5, HFC 2; D-40 aplicada: sim; " + F),
("NED1-003", "corrigido", "1969/70 Telstar 0-1 PSV 1969-08-17 (R2) e PSV 3-1 Telstar 1969-12-28 (R19); 1979/80 Twente 1-0 PEC Zwolle 1980-02-20; nenhum clube com 2 jogos no mesmo dia no ned-1; " + F),
("NED1-004", "corrigido", "sugestão era não mudar sem 3ª fonte: anotado como limite na ficha ned-1 (1975/76 56, 1979/80 ~120, 1984/85 95, 1993/94 83 jogos com 1 dia de diferença); " + F),
("NED1-005", "corrigido", "Coen Dillen, Johan Cruijff, Ruud van Nistelrooij, Dirk Kuijt, Nicolai Jørgensen, Pierre Kerkhofs; nenhum 'ĳ'; " + F),
("NED1-006", "corrigido", "1957/58 Elinkwijk 16º e GVAV 17º 'rebaixado'; nota 'DOS e SC Enschede empatados... o rebaixamento também (Elinkwijk 2-1 GVAV)'; " + F),
("SCO1-001", "corrigido", "ano 0000: 674 -> 0 (ex.: Celtic 2-0 Cowlairs 1891-03-14; Hearts 4-0 Celtic 1895-02-16, fitbastats); 2 jogos de 1890/91 sem data (Abercorn x Cowlairs, Cambuslang x Abercorn: sem fonte, anotado); a trava de ano 0000 sugerida para o teste de carga não entrou no comum-europa (ver EU2-N06); " + F),
("SCO1-002", "corrigido", "todas as datas da sugestão no pacote (1891-11-14, 1891-12-26, 1891-12-19, 1895-03-16, 1976-10-30, 1977-08-20, 1979-04-11, 1979-10-06, 9 jogos de 1983/84, 2008-05-19); restam 3 casos de 2 jogos no dia (1916/17 Clyde, 1923/24 Ayr e Falkirk, 1924/25 Airdrieonians) confirmados pelo fitbastats e anotados; " + F),
("SCO1-003", "corrigido", "1920/21 Celtic 66 pontos e 1997/98 Dunfermline 37, ajuste 0; " + F),
("SCO1-004", "corrigido", "2011/12 Rangers (2º) sem 'rebaixado', observação da liquidação de 2012; só o Dunfermline 'rebaixado'; " + F),
("SCO1-005", "corrigido", "1938/39: 'rebaixado' só Queen's Park (19º) e Raith Rovers (20º), com nota de 1946; St Johnstone, Ayr, Albion Rovers e Arbroath com 'não caiu'; D-62 aplicada: sim; " + F),
("SCO1-007", "corrigido", "sugestão era não mudar e anotar: EXPLICACOES de 1891/92, 1924/25 e 1938/39 na ficha (fica o placar do ogol até um jornal); " + F),
("GDR1-001", "corrigido", "nenhuma rodada com a data da anterior; 1976/77 R18 1977-03-12, 1958 R2/R4/R5/R6 09/03, 23/03, 30/03, 13/04, R25 1958-11-16; 1952/53 R22-28 24/03 a 05/05/1953; 1971/72 R16 com 3 jogos sem data (sem linha); clube com 2 jogos no dia 479 -> 2 (Chemie Leipzig 1951/52, datas da própria RSSSF); " + F),
("GDR1-002", "corrigido", "1967/68 Erzgebirge Aue 22 pontos, 1990/91 BFC Dynamo 22, 1966/67 Wismut Gera 12, ajuste 0; as punições reais (Aue 1961/62, Vorwärts 1967/68, Stahl Riesa 1973/74, -2) ficam; " + F),
("GDR1-003", "corrigido", "5 jogos extras fora da tabela: 1949/50 Altenburg 3-2 Motor Wismar, 1950/51 Erfurt 0-2 Chemie Leipzig, 1952/53 Dynamo Dresden 3-2 Aue (prorr.), 1983/84 Union 1-1 Chemie e Chemie 2-1 Union (sem data); " + F),
("GDR1-004", "corrigido", "SG Planitz no 'FSV Zwickau' no gdr-1 1948 e no ger-1 (1941/42 e 1947/48); 'Planitzer SC' sumiu; D-64 e aplicada: sim; " + F),
("GDR1-005", "corrigido", "Waggonbau/Motor Dessau no 'Dessau 05' (1949/50-1953/54, o cadastro do ger-1); SG Friedrichstadt à parte do Dresdner SC; D-64 f aplicada: sim; " + F),
("GDR1-006", "nao-e-erro", "D-29 c (A, como está): Empor Lauter/Hansa Rostock e Vorwärts Leipzig/Berlim/Frankfurt num cadastro cada, e a D-29 a fez da mudança de cidade = mesmo clube a regra geral; D-29 c aplicada: sim"),
("GDR1-007", "corrigido", "1949/50 Erfurt x Stendal e 1953/54 Chemie x Thale 'awd' com o 0-0 de campo na observação, ajuste 0 (Erfurt 15-5-6, Thale 4-7-17); SG Friedrichstadt sem 'rebaixado' ('dissolvido'); " + F),
("GDR1-008", "corrigido", "1951/52 Rudolf Krause (Chemie Leipzig) e Kurt Weißenfels (Lokomotive Stendal), 27 cada; " + F),
("GDR1-009", "nao-e-erro", "D-64 g (como está, com nota): SC Lokomotive Leipzig 1954-63 no VfB Leipzig; nota em clubes_gdr.py e na ficha gdr-1; D-64 g aplicada: sim"),
("TCH1-001", "corrigido", "1961/62 'Desempate do rebaixamento' Sparta Praga 2-0 Žilina (fora da tabela); Sparta 11º, Žilina 12º 'rebaixado'; 'Dynamo Zilina' no Žilina e 'Spartak Praha Sokolovo' no Sparta; " + F),
("TCH1-002", "corrigido", "artilheiros em 67 de 68 edições pela Wikipédia cs (ex.: 1925 Jan Vaník 13; 1992/93 Peter Dubovský 24); falta só o outono de 1948 (não oficial; a lista não traz); " + F),
("CZE1-001", "corrigido", "1993/94 pontos_vitoria 2 e ajuste 0 (Sparta 18-9-3 = 45); " + F),
("CZE1-002", "aberto", "598 datas trocadas pela RSSSF (ex.: 1995/96 R1 Olomouc x Slavia 1995-07-28), mas o leitor lê a linha de autor de um gol só como data ('[Janda 82]' -> jan 82, '[Mares 69]' -> mar 69): 20 jogos com data impossível (1999/00 R8 '2000-01-82' x4; 2000/01 '2001-03-69' x1 e '2001-06-50' x3; 2001/02 '2002-01-69' x5, '2002-03-90' x4, '2002-06-35' x3), que em 03/12 tinham data válida (ver EU2-N01); no ar: não (o site não publica datas)"),
("CZE1-003", "corrigido", "'awd' com o placar de campo na observação: 1993/94 Drnovice 0-3 Plzeň, 1995/96 Slavia 3-0 Opava, 2002/03 Bohemians 0-3 Sparta, 2009/10 Bohemians 1905 3-0 Střížkov; " + F),
("CZE1-004", "nao-e-erro", "prova nova: Wikipédia en (2018–19 e 2024–25 Czech First League, Top scorers): Komlichenko 29 e Kliment 18, como o pacote e a RSSSF (tsjetops); a coleta cita também o eurofotbal.cz; páginas em data/cache/revisao/RC5/EU2/"),
]
N = [
("EU2-N01", "cze-1", "C datas impossíveis (regressão do CZE1-002)", "1999/00; 2000/01; 2001/02", "vários",
 "pacote: 20 jogos com data que não existe: 1999/00 R8 Drnovice x Slavia, Jablonec x Hradec, Opava x Liberec, Teplice x Ostrava '2000-01-82'; 2000/01 R2 Drnovice x Slovácko '2001-03-69', R25 Ostrava x Liberec, Žižkov x Budějovice, Brno x Slavia '2001-06-50'; 2001/02 R16 5 jogos '2002-01-69', R5 4 jogos '2002-03-90', R30 3 jogos '2002-06-35'. Em 03/12 (fd10782e) esses jogos tinham a data do ogol (1999-09-26, 2000-08-06, 2001-04-21, 2001-12-02, 2001-08-26, 2002-05-10)",
 "RSSSF tsje00.html, Round 8 [Sep 24-26]: depois de 'C.Budejovice 1-0 Brno' vem a linha de autor '[Janda 82]', que a regex de data de rsssf_cze.jogos (^\\[([A-Za-z]{3})\\w*\\s+(\\d{1,2})\\]$) aceita como 'Jan 82' e passa aos jogos seguintes da rodada (idem '[Mares 69]', '[Mares 90]', '[Janousek 69]'); o importador troca a data do ogol pela da RSSSF sem validar; lista: python -I revisao/RC5/EU2/datas_invalidas.py cze-1 e revisao/RC5/EU2/cze_datas_autor.py | SUGESTÃO: data da RSSSF só se a palavra for o nome do mês ('[Sep 26]', '[September 26]') e a data existir; nesses 20 jogos voltar à data do ogol (ou à da rodada na RSSSF); fonte: https://www.rsssf.org/tablest/tsje00.html ; mexer em: coleta/cze-1/rsssf_cze.py (jogos(): regex de data) e coleta/cze-1/importar.py (validar a data antes de trocar, perto da linha 465)",
 "https://www.rsssf.org/tablest/tsje00.html", "media", "coleta-europa", "aberto"),
("EU2-N02", "ned-1; ita-1; fra-1", "A vice em edição sem campeão (D-31)", "ned-1 2019/20; ita-1 2004/05; fra-1 1992/93", "AZ Alkmaar; Milan; PSG",
 "pacote: edicoes.csv com campeao vazio e vice preenchido: ned-1 2019/20 vice 'AZ Alkmaar' (temporada cancelada); ita-1 2004/05 vice 'Milan' (título não atribuído); fra-1 1992/93 vice 'PSG' (título não atribuído). No mesmo pacote, ita-1 1926/27 e ger-1 1903/04 e 1921/22 já estão com vice vazio",
 "D-31 (A, respondida 04/12): edição sem campeão não tem vice nem pódio, só a nota da edição (regra do painel e das coletas); NED1-002 e RC4-018 cuidam do painel | SUGESTÃO: vice vazio nas 3 edições (a observação da edição fica); fonte: docs/revisao/decisoes-guilherme.md (D-31); mexer em: coleta/ned-1/importar.py (~linha 916: 'vice' vazio quando sem_titulo), coleta/ita-1/importar.py e coleta/fra-1/importar.py (mesma regra)",
 "docs/revisao/decisoes-guilherme.md (D-31)", "media", "coleta-europa", "aberto"),
("EU2-N03", "gdr-1", "C número de rodada (rodadas juntadas)", "1952/53; 1964/65; 1968/69; 1973/74; 1977/78", "",
 "pacote: uma rodada com 16 ou 14 jogos e a seguinte faltando: 1952/53 R19 com 16 jogos (03/03 e 10/03/1953; sem R20); 1964/65 R14 com 14 (sem R15); 1968/69 R17 com 14 (sem R18); 1973/74 R12 com 14 (sem R13); 1977/78 R19 com 14 (sem R20). As datas de cada jogo estão certas",
 "RSSSF: o cabeçalho da rodada foge do padrão 'ROUND N': ddr53.html '20.ROUND', ddr65.html '5ROUND 15', ddr74.html '13.ROUND' (1968/69 e 1977/78 a conferir); o leitor não reconhece e soma os jogos à rodada anterior | SUGESTÃO: aceitar 'N.ROUND' e 'ROUND N' com lixo antes; rodadas 20 (1952/53), 15 (1964/65), 18 (1968/69), 13 (1973/74), 20 (1977/78); fonte: https://www.rsssf.org/tablesd/ddr53.html ; mexer em: coleta/gdr-1/rsssf_gdr.py (regex de 'ROUND')",
 "https://www.rsssf.org/tablesd/ddr53.html", "baixa", "coleta-europa", "aberto"),
("EU2-N04", "ger-1; por-1; fra-1", "D nomes de jogadores com caractere quebrado ou duas grafias", "ger-1 1999/00-2001/02; por-1 2004/05-2005/06", "Bayern de Munique; Bayer Leverkusen; Wolfsburg; Penafiel; Belenenses",
 "pacote gols.csv: ger-1 (ogol, fichas 1999-2001) 'Hasan Salihamid\\x9eić' (8 gols, Bayern), 'Boris \\x8eivković' (3), 'Marino Bili\\x9akov' (2), 'Sa\\x9aa Ćirić', 'D\\x9eoni Novak', 'Brian O\\x92Neill'; por-1 (RSSSF) 'N\\x92Doye' (3: Penafiel, Estoril) e '(Meyong' (2, Belenenses, ao lado de 'Meyong' 13). Restam também grafias do mesmo jogador no mesmo clube só por espaço/apóstrofo: ger-1 'G.Müller' 343 + 'G. Müller' 2, 'D.Müller' 146 + 'D. Müller' 2, 'H-G.Bruns' + 'H-G. Bruns', 'K-H.Förster' + 'K.H-Förster'; por-1 \"Dame N'Doye\" + 'Dame N´Doye', \"Serge N'gal\" + 'Serge Ngal'; fra-1 \"Momar N'Diaye\" + 'Momar NDiaye'. Já estavam no pacote de 03/12",
 "códigos de controle do cp1252 lidos como latin-1 (\\x9e = ž, \\x8e = Ž, \\x9a = š, \\x92 = ’); varredura: python -I revisao/RC5/EU2/nomes_pares.py ger-1 por-1 fra-1 | SUGESTÃO: Hasan Salihamidžić, Boris Živković, Marino Biliškov, Saša Ćirić, Džoni Novak, Brian O'Neill, N'Doye, Meyong; uma grafia por jogador também quando a diferença é espaço depois do ponto ou apóstrofo; fonte: https://de.wikipedia.org/wiki/Hasan_Salihamid%C5%BEi%C4%87 ; mexer em: leitura das fichas do ogol do ger-1 (decodificar cp1252), leitura da RSSSF do por-1 e coleta/comum-europa/nomes_jogadores.py (chave sem espaço/apóstrofo)",
 "https://de.wikipedia.org/wiki/Hasan_Salihamid%C5%BEi%C4%87", "baixa", "coleta-europa", "aberto"),
("EU2-N05", "por-1", "D nomes da ESPN fora de ordem", "2001/02 a 2010/11", "Sporting; Belenenses; Braga e outros",
 "pacote gols.csv (fonte ESPN): 'Da Silva Muniz Liedson' 27 gols no Sporting, ao lado de 'Liédson' 88; 'Salazar Alves Jose Pedro' 16 (Belenenses); 'Eduardo Fernando Pereira Dady' 11; 'Santos de Andrade Weldon' 11; 'Wenderson Arruda Said Wender' 10 (Braga); 'Yanick dos Santos Abreu Djalo' 10 (Sporting); 'Nobre de Jesus Edson' 9; 'Claudio Zelito da Fonseca Aguiar Lito' 9 e outros (180 nomes com 4+ palavras). Já estava no pacote de 03/12",
 "mesmo problema do DE-009 (ger-1, corrigido) e do ES-006 (esp-1) | SUGESTÃO: Liédson, José Pedro, Dady, Weldon, Wender, Yannick Djaló, Edson, Lito...; dicionário NOMES_ESPN + nome_espn() como em coleta/ger-1/importar.py; fonte: https://pt.wikipedia.org/wiki/Li%C3%A9dson ; mexer em: coleta/por-1/importar.py (gols da ESPN)",
 "https://pt.wikipedia.org/wiki/Li%C3%A9dson", "baixa", "coleta-europa", "aberto"),
("EU2-N06", "várias (coleta Europa)", "código: teste de carga sem trava de data", "todas", "",
 "pacote: o teste de carga da Europa passou 'OK' no cze-1 com 20 datas que não existem (EU2-N01); coleta/comum-europa/testar_carga.py não confere a data (sem 'ano 0000', 'data que não existe' nem 'data fora da temporada')",
 "coleta/comum/testar_carga.py (Brasil) já trava: 'data com ano \"0000\", data que não existe (29/02...), data fora da temporada'; o SCO1-001 pedia barrar o ano 0000 no pacote/teste | SUGESTÃO: levar as travas de data do coleta/comum/testar_carga.py para o coleta/comum-europa/testar_carga.py e rodar nas ligas europeias; fonte: coleta/comum/testar_carga.py (linhas 53-66); mexer em: coleta/comum-europa/testar_carga.py",
 "coleta/comum/testar_carga.py", "media", "coleta-europa", "aberto"),
]
ids = [r["id"] for r in csv.DictReader(open(S + r"\abertos_EU2.csv", encoding="utf-8"))]
assert sorted(ids) == sorted(x[0] for x in R), (set(ids) ^ {x[0] for x in R})
assert len(R) == len({x[0] for x in R})
with open(S + r"\reconf_EU2.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "situacao_nova", "nota"])
    for i in ids:
        w.writerow(next(r for r in R if r[0] == i))
with open(S + r"\novos_EU2.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade", "quem_corrige", "situacao"])
    for x in N: w.writerow(x)
comp = {r["id"]: r["competicao"] for r in csv.DictReader(open(S + r"\abertos_EU2.csv", encoding="utf-8"))}
t = collections.defaultdict(collections.Counter)
for i, s, _ in R: t[comp[i]][s] += 1
for c, v in sorted(t.items()): print(c, sum(v.values()), dict(v))
print("total", len(R), collections.Counter(x[1] for x in R))
