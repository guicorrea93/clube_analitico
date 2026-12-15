"""RC6 / CC4: grava SCRATCH/RC6/reconf_CC4.csv e SCRATCH/RC6/novos_CC4.csv (notas da reconferência de 15/12).
Uso: python revisao/RC6/CC4/gravar_saidas.py"""
import csv
import os

SCRATCH = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC6"
F = "banco/site: falta recarga"

RECONF = [
    ("HON1-005", "corrigido", "pacote: 1974 com ajuste_pontos = pontos - 3V - E e a nota 'pontos dos pênaltis nos empates' em cada linha "
     "(Real España 3x12+15+7 = 58, Motagua 54+15+2 = 71, Olimpia +10); pontos e posições iguais à tabela da hondhist; " + F),
    ("CRC1-012", "corrigido", "pacote: Clausuras de 2008 a 2026 pela Aggregate Table e agora 2012 Clausura Orión (cos2012 'Orión lost "
     "promotion/relegation playoff to Carmelita and were relegated') e 2021 Clausura Limón FC (cos2021 'NB: Limón relegated'); "
     "nenhum rebaixado de 773deb0b sumiu na crc-1; à parte, regra nova marcou errado 1949 La Libertad (ver CC4-N03); " + F),
    ("GUA1-001", "corrigido", "pacote: 2011 Apertura vice Comunicaciones (2º) e 2012 Clausura vice Municipal (2º), pelas finais da "
     "guat2012; os outros 21 seguem certos (2023 Apertura Guastatoya, 2024 Clausura Mixco, 2024 Apertura Cobán Imperial); " + F),
    ("GUA1-005", "corrigido", "pacote: 2005 Clausura, final, Municipal 4-2 Suchitepéquez ('Second Leg' sem data) agora sem data; a ida "
     "segue 2005-06-22; a varredura 'jogo repetido' de 2005 Clausura sumiu; " + F),
    ("GUA1-007", "corrigido", "pacote: todos os que faltavam: 2000 Clausura Sacachispas e Escuintla, 2001 Clausura Santa Lucía "
     "Cotzumalguapa e Achuapa, 2004 Clausura Teculután, 2006 Clausura Cobán Imperial, 2011 Clausura USAC e Xinabajul, 2012 "
     "Clausura Zacapa e Juventud Retalteca, 2025 Clausura Zacapa (entra 12º sem números: desistiu, guat2025 'Relegated: "
     "Xinabajul, Zacapa'); à parte, marcou errado 2008 Clausura Heredia (CC4-N04); " + F),
    ("SLV1-005", "corrigido", "pacote: 2000 Clausura semifinais 2000-06-22 (Firpo 2-2 Águila, FAS 2-0 ADET) e 2000-06-23; 1996/97 "
     "Disputa do 3º lugar Atlético Marte 2-1 Águila 1997-07-20; 2002 Clausura Desempate do 4º lugar Isidro Metapán 0-2 FAS "
     "2002-05-08 (todas pela data depois do lugar no colchete); " + F),
    ("SLV1-006", "corrigido", "pacote: 2004 Clausura Chalatenango, 2005 Clausura Municipal Limeño, 2008 Clausura San Salvador FC, 2010 "
     "Clausura Municipal Limeño, 2011 Clausura Atlético Balboa, 2012 Clausura Vista Hermosa, 2018 Clausura Dragón, cada um com "
     "a frase da página; à parte, a regra nova marcou errado 1981 Águila e 1989/90 Cojutepeque, CD Metapán e Dragón "
     "(CC4-N01, CC4-N02); " + F),
    ("USA1-008", "corrigido", "pacote: D-02 a partir dos pontos da tabela publicada + jogos a mais: 1999 DC United 70 (57 + 13), LA "
     "Galaxy 67; 1996 DC United 62 (46 + 16), Tampa 64; 2002 igual (LA 66); os outros anos iguais a 773deb0b (só 1996 e 1999 "
     "mudaram); empate de shootout nos playoffs vale 1 (2 jogos de 1999 sem os pênaltis na página: aceitável). D-02 aplicada: "
     "sim; " + F),
    ("USA1-010", "corrigido", "pacote: 1996 Roy Lassiter 27, 1997 Jaime Moreno 16, 1998 Stern John 26, 1999 Stern John, Roy "
     "Lassiter e Jason Kreis 18, 2000 Diallo 26, 2001 Pineda Chacón 19, 2002 Carlos Ruiz 24, 2006 Cunningham 16, 2007 Luciano "
     "Emilio 20; 2003-2025 seguem a contagem da fase regular. Escolha da coleta (páginas de temporada, não a Golden Boot) "
     "confirmada: en '1997 Major League Soccer season' top_goalscorer Jaime Moreno 16 e en '1999 ...' Stern John, Lassiter, "
     "Kreis 18 (cache data/cache/revisao/RC6/CC4/), e a Golden Boot até 2004 soma assistências. D-33 aplicada: sim; " + F),
    ("MEX1-004", "corrigido", "pacote: 1968/69 Oro x Jabatos (06/03, 09/03, 13/03) em 'Desempate do rebaixamento' (a fase "
     "'Desempate do título' de 1968/69 saiu); a classificação calculada não soma as fases 'Desempate': 1971/72 Veracruz, "
     "Torreón, Necaxa e Irapuato com 34 J, 1970/71 Pachuca e Atlas 34 J; 14 edições com 'Desempate do rebaixamento'; " + F),
    ("CAN1-007", "corrigido", "pacote: 28 jogos de 2026 com a data local das páginas dos clubes (Wikipédia en), entre eles os 4: "
     "Vancouver FC x HFX 04/04, Vancouver FC x Forge 12/04, Inter Toronto x Atlético Ottawa 01/05, Forge x Vancouver FC 07/08; "
     "playoffs de 2025 com data. Escolha da coleta no HFX 0-0 Forge (02/08, do ogol) aceita pela prova: a página do HFX tem "
     "o jogo marcado para '2 Aug. 2026 19:00 ADT' (sem placar) e a do Forge dá 'August 3, 3:00 pm', mas a referência do "
     "público na própria página do Forge (FotMob) é de 'August 2, 2026': 2 contra 1, fica 02/08 com a nota; " + F),
    ("RC5-055", "aberto", "pacote: 8 dos 9 marcados (1932 M.S.Z., 1969/70 Wacker, 1976 Dep. Portugués, 2003/04 Inter Willemstad, "
     "2004/05 Santa Cruz, 2014 Vesta, 2015 Sithoc, 2016 Jong Colombia; e mais 1974/75 Veendam e Victory Boys, 1998/99 Vesta, "
     "com a frase). Falta 2001/02 Hubentut Fortuna, que a coleta deixou sem marca ('a página não decide'); prova nova: "
     "nedant03 (página de 2002/03) l.494 'Hubentut Fortuna won the 2nd level and qualified for the promotion playoff' e l.501 "
     "'Jong Holland remain at 1st level, Hubentut Fortuna at 2nd level': o Hubentut jogou a 2ª divisão em 2002/03, logo caiu em "
     "2001/02 (e a 1ª de 2002/03 no pacote não o tem; entrou o Inter Willemstad); no ar: sim"),
    ("RC5-056", "corrigido", "pacote: 'rebaixado' em 1968/69 Jabatos de Nuevo León (mex69 'Jabatos Nuevo León relegated'), 1970/71 "
     "Atlas (mex71 'Atlas relegated'), 1982/83 Zacatepec (mex83) e também 1976/77 Zacatepec (mex77 'Zacatepec relegated'); "
     "1932/33: o Asturias ganhou a repescagem do Leones (6-2 e 9-3), ninguém cai, certo. Obs.: 1968/69 é a tabela publicada, "
     "Jabatos 15º e Oro 16º empatados com 21; " + F),
    ("RC5-057", "corrigido", "pacote: 1959/60 de 1959-06-28 a 1959-12-27, 1962/63 de 1962-06-28 a 1962-12-23, 1964/65 de "
     "1964-06-04 a 1964-12-27, 1965/66 de 1965-05-27 a 1965-12-19 (844 jogos, ano de início; mex60 '[Jun 28]'); acabaram os 2 "
     "jogos no mesmo dia de 1963; 'clube com 2 jogos no dia' da mex-1 igual a 773deb0b (8 casos antigos); " + F),
    ("RC5-058", "corrigido", "pacote: 1930 J&P Coats 31 J, 9 V, 8 E, 14 D, 54-26, 26 pts, ajuste 0 (tabelas_publicadas também 9 V; nota "
     "da edição explica 'a página traz 0 V'); " + F),
    ("RC5-059", "corrigido", "pacote: 2003/04 Jong Holland 0-0 Inter Willemstad (rodada 18, 'inferred') sem data; Centro Dominguito "
     "1-0 Inter segue 2004-04-02; regra geral: 56 datas com '?' vazias na cuw-1, 15 na crc-1, 2 na hon-1, 19 na gua-1, 2 na "
     "slv-1 (todas conferidas: '[Apr 2?]', '[Dec 3?]', '[dates?]', '[date?]'); " + F),
    ("RC5-060", "corrigido", "pacote: 1955 UCR (perdeu a repescagem para o Uruguay, 2-1 e 0-3; não joga 1957), 1966 Turrialba "
     "(Uruguay 4-0 e 0-0; fora de 1967), 1999/00 Goicoechea (cos00 'Goicochea relegated.'; o Limonense errado não volta), 2021 "
     "Clausura Limón FC; " + F),
    ("RC5-061", "corrigido", "pacote: 1961/62 Zacapa (guat62 liguilla 'Relegated'), 1965/66 Cobán Imperial, 1970/71 América, 1971 Fegua "
     "('Juca promoted, Fegua relegated'), 1994/95 Chiquimulilla ('Chiquimulilla are relegated.'); nenhum dos de 773deb0b saiu; " + F),
    ("RC5-062", "corrigido", "pacote: 1991/92 CD Metapán (elsal92 'Relegated: Metapán'), 1997/98 El Roble ('El Roble relegated'), "
     "1998/99 Sonsonate FC ('Sonsonate are relegated.'); mas a mesma regra marcou errado o Metapán (e Cojutepeque e Dragón) em "
     "1989/90 (CC4-N01); " + F),
]

NOVOS = [
    ("CC4-N01", "slv-1", "B rebaixados (regra nova; regressão)", "1989/90", "Cojutepeque; CD Metapán; Dragón",
     "pacote: 1989/90 com 4 rebaixados: Chalatenango (certo) e também Cojutepeque (4º), CD Metapán (5º) e Dragón (9º); os três jogam "
     "1990/91 (elsal91). Não está no site (773deb0b só tinha o Chalatenango).",
     "elsalhist, seção 1989/90 (l.1546-1587): só '10.Chalatenango ... Relegated'. A 1989/90 é a última edição lida da elsalhist "
     "(1990/91 em diante têm página própria) e rebaixados_do_ano() lê 'o resto da página' até um título de 2ª divisão, que a "
     "elsalhist não tem: pegou 1990/91 l.1610 ' 5.Dragón ... Relegated', 1991/92 l.1671 'Relegated: Metapán.' e 1994/95 l.1765 "
     "'10.Cojutepeque ... Relegated'. | SUGESTÃO: 1989/90 só Chalatenango rebaixado; em página de várias temporadas, o 'resto da "
     "página' da última edição para no próximo título de temporada; fonte: https://www.rsssf.org/tablese/elsalhist.html ; mexer em: "
     "coleta/comum-concacaf/classificacao_comum.py rebaixados_do_ano() (fim2 quando 'ultima') ou coleta/slv-1/edicoes.py (trecho "
     "com fim explícito da secoes_hist)",
     "https://www.rsssf.org/tablese/elsalhist.html", "media", "coleta-concacaf", "aberto"),
    ("CC4-N02", "slv-1", "B rebaixados (regra nova; frase negada)", "1981", "Águila",
     "pacote: 1981 Águila 9º 'rebaixado'; o Águila joga 1982 (3º, -3 pontos). Não está no site.",
     "elsalhist l.1200-1201: 'CD Águila and Luis Àngel Firpo to be relegated but reprieved after accepting a points deduction for "
     "the 1982 season'; 1982 l.1251 'CD Àguila and Luis Ángel Firpo accepted a points deduction in order not to be relegated'. A "
     "frase '... to be relegated but reprieved' virou rebaixado (o Firpo escapou só porque o nome ficou 'Luis Àngel Firpo to be'). | "
     "SUGESTÃO: 1981 sem rebaixado (ou nota 'escapou com perda de pontos em 1982'); não contar 'to be relegated', 'reprieved', "
     "'escaping relegation', 'readmitted'; fonte: https://www.rsssf.org/tablese/elsalhist.html ; mexer em: "
     "coleta/comum-concacaf/classificacao_comum.py _nomes_rebaixados() / _REL_FRASE",
     "https://www.rsssf.org/tablese/elsalhist.html", "media", "coleta-concacaf", "aberto"),
    ("CC4-N03", "crc-1", "B rebaixados (perdedor da repescagem readmitido)", "1949", "La Libertad",
     "pacote: 1949 La Libertad 8º 'rebaixado' (perdedor da repescagem); o La Libertad joga 1950 (5º). Não está no site.",
     "cos49 l.41-52: repescagem La Libertad 1-0 Uruguay, Uruguay 4-3 e 4-2 no desempate, e 'NB: Uruguay promoted; La Libertad "
     "were readmitted to the first level'. A regra do perdedor sem frase (_perdedor_playoff) não olha a nota. | SUGESTÃO: 1949 sem "
     "rebaixado; não marcar o perdedor quando o trecho diz 'readmitted' / 'remain' / 'reprieved'; fonte: "
     "https://www.rsssf.org/tablesc/cos49.html ; mexer em: coleta/comum-concacaf/classificacao_comum.py rebaixados_do_ano() "
     "(perdedores)",
     "https://www.rsssf.org/tablesc/cos49.html", "media", "coleta-concacaf", "aberto"),
    ("CC4-N04", "gua-1", "B rebaixados (escapou no tribunal)", "2008 Clausura", "Heredia",
     "pacote: 2008 Clausura Heredia 9º 'rebaixado'; o Heredia joga 2008 Apertura (7º). Não está no site.",
     "guat08 l.494-497: 'NB: Universidad promoted, Heredia relegated; however, Heredia had protested against Universidad's use of "
     "two suspended players in the first leg and had it awarded 3-0 to them, thereby escaping relegation; they were renamed "
     "Heredia-Jaguares for 2008/09'. | SUGESTÃO: 2008 Clausura sem o Heredia rebaixado (fica só o Malacateco); fonte: "
     "https://www.rsssf.org/tablesg/guat08.html ; mexer em: coleta/comum-concacaf/classificacao_comum.py _nomes_rebaixados() "
     "(frase seguida de 'however ... escaping relegation') ou coleta/gua-1/explicacoes.py",
     "https://www.rsssf.org/tablesg/guat08.html", "media", "coleta-concacaf", "aberto"),
    ("CC4-N05", "gua-1", "B classificação (grupo do rebaixamento fora da soma; regressão)", "1998/99",
     "Xelajú MC; Escuintla; Sacachispas; Carchá; Cobán Imperial; Suchitepéquez",
     "pacote: os 6 de baixo só com os 22 jogos da 1ª fase: 8 Carchá 22 J 27, 9 Cobán 26, 10 Xelajú MC 24 'rebaixado', 11 Escuintla "
     "23, 12 Sacachispas 20 (o rebaixado acima de dois que ficaram). Em 773deb0b (no site) eram 33-35 J com Xelajú 12º. Causa: a "
     "fase 'Desempate do rebaixamento' (56 linhas) é o grupo do rebaixamento de 10 rodadas e saiu da soma pela regra nova "
     "(_sem_desempates, RC5-063).",
     "guat99 l.316-388 'Relegation Playoff', tabela acumulada de 32 jogos: 7.Cobán 44, 8.Escuintla 40, 9.Carchá 38, 10.Sacachispas "
     "37, 11.Suchitepéquez 34, 12.Xelajú MC 26 Relegated. À parte (já em 773deb0b): a fase 'Semifinal' tem 2 jogos da Copa "
     "('Guatemala Cup [\"Aqua Cup\"] 1998/99', l.427-509: Municipal 0-0 Comunicaciones e Aurora 0-0 Suchitepéquez), e por isso o "
     "Suchitepéquez aparece 4º. | SUGESTÃO: chamar a fase de 'Grupo do rebaixamento' (não começa por 'Desempate') ou usar a tabela "
     "acumulada publicada para 7º a 12º (Xelajú 12º); cortar o trecho no título 'Guatemala Cup'; fonte: "
     "https://www.rsssf.org/tablesg/guat99.html ; mexer em: coleta/gua-1/ler_rsssf.py (FASES) e coleta/gua-1/edicoes.py (fim do "
     "trecho de 1998/99)",
     "https://www.rsssf.org/tablesg/guat99.html", "media", "coleta-concacaf", "aberto"),
    ("CC4-N06", "mex-1", "B rebaixados (caiu em campo e ficou pela franquia)", "1987/88; 2013 Clausura",
     "Correcaminos UAT; Querétaro",
     "pacote: 1987/88 Correcaminos UAT e 2013 Clausura Querétaro 'rebaixado', e os dois jogam a temporada seguinte (1988/89; 2013 "
     "Apertura). Não está no site.",
     "mex88 l.2200-2206: 'Relegated from first level: U.A.Tamaulipas' e 'NB: U.A. Tamaulipas had been relegated, however bought "
     "the franchise of Deportivo Neza and remains at first level'; mex2013 l.1060 'Querétaro 1.0196 Relegated' e mex2014 l.29 "
     "'Jaguares Chiapas moved to Querétaro'. A queda em campo é certa, mas o site vai mostrar 'rebaixado' para quem segue na 1ª; "
     "em hon-1 2012 Clausura a coleta seguiu a página e marcou o Necaxa (quem vendeu a licença). | SUGESTÃO: manter 'rebaixado' "
     "com a nota 'caiu em campo; ficou na 1ª pela franquia do Deportivo Neza / do Jaguares' na observação (ou decisão do "
     "Guilherme, regra única para mex 1987/88, mex 2013 e hon 2012); fonte: https://www.rsssf.org/tablesm/mex88.html ; mexer em: "
     "coleta/mex-1/explicacoes.py",
     "https://www.rsssf.org/tablesm/mex88.html; https://www.rsssf.org/tablesm/mex2013.html", "baixa", "coleta-concacaf", "aberto"),
]

with open(os.path.join(SCRATCH, "reconf_CC4.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(RECONF)
with open(os.path.join(SCRATCH, "novos_CC4.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte", "gravidade",
                "quem_corrige", "situacao"])
    w.writerows(NOVOS)
print(len(RECONF), "ids;", len(NOVOS), "novos")
