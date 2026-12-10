"""RC5/CC2: grava SCRATCH/RC5/reconf_CC2.csv e novos_CC2.csv (notas escritas à mão a partir das conferências desta pasta).
Uso: python -I revisao/RC5/CC2/gravar_saidas.py"""
import csv
import os
from collections import Counter

S = r"C:\Users\GUILHE~1\AppData\Local\Temp\claude\c--Users-guilhermecorrea-Downloads-Gui-GitHub\a75361b9-f474-4b01-be59-ef64c90aa262\scratchpad\RC5"
FR = "banco/site: falta recarga"
R = [
    ("HON1-001", "corrigido", "pacote: 0 pares de ida/volta do mata-mata na mesma data (eram 127); 1998 Clausura SF 03/10 e 11/10, final 18/10 e 25/10; 2015 Clausura final 20/05 e 24/05; 1996/97 final 22/06 e 29/06; título sem data agora fica vazio (2000 Clausura final). Restam 5 clubes com 2 jogos no dia, todos como a página (1997 Ap. r5 e 1998 Cl. r6/r7 na fase regular; 2010 Clausura: a hond2010 põe a volta da SF Motagua x Platense e a ida da final no mesmo 'May 2'). " + FR),
    ("HON1-002", "corrigido", "pacote: 'Final' com 2 jogos em 1996/97 (22/06 e 29/06) e em 1998 Clausura (18/10 e 25/10); saíram Platense 0-1 Olimpia (Super Copa 1997) e Motagua 1-0 Platense (Super Copa 1997-98); 5.389 jogos. " + FR),
    ("HON1-003", "corrigido", "pacote: rebaixado em toda a lista da Wikipédia es (1982 Independiente, 1989/90 Curaçao, 1995/96 Broncos, 1999 Real Maya, 2000 Cl Federal ... 2024 Cl Vida, 2025 Cl Real Sociedad, 2026 Cl Victoria); 1967/68 só San Pedro e 1985 só Universidad (Atlético Español e Tela Timsa saíram). Onde a coleta seguiu outra coisa há prova: Real Patepluma no 2003 Apertura (hond04: 'NB: Real Patepluma excluded because of financial difficulties', fora da tabela do Clausura 2004) e Palestino no 1998 Clausura (hond98, Overall table: 'Palestino 40 ... Relegated'; jogou o Clausura 1998, 9º). " + FR),
    ("HON1-004", "corrigido", "pacote: 1969/70 'Honduras Progreso' (10º, rebaixado); o cadastro 'Progreso de Honduras' sumiu (54 clubes). D-65 c aplicada: sim. " + FR),
    ("HON1-005", "aberto", "pacote: 1974 com pontos_vitoria 3 e sem o 'ajuste' falso (+11 a +23); a regra dos pênaltis ficou só na observação da edição. Falta o que a sugestão pedia: os pontos dos pênaltis em ajuste_pontos (ou pontos_empate 0); hoje 3V+E não fecha com os pontos (ex.: Motagua 3x18+15 = 69, tabela 71). A coleta cita a D-17, que é de artilheiros: escolha sem fonte nem decisão. no ar: sim"),
    ("HON1-006", "corrigido", "pacote: 0 autores com lixo (eram 'Denilson Costa (37', 'Pompilio Cacho 90+', '80 pen', 'Yerbi Hern?ez'); 'Yerbi Hernandez' sem acento, como a ESPN escreve nos outros jogos (com acento seria melhor; a fonte usada não traz). " + FR),
    ("CRC1-001", "corrigido", "pacote: classificação = tabela acumulada: 1999/00 Alajuelense 44 32 6 6 106-41 102; 2002/03 Alajuelense 44 29 12 3 96-38 99; 2001/02 e 2003/04 com a final somada (Alajuelense 46j 95; Saprissa 46j 108) e o vice da final em 2º (Santos 77; Herediano 90). " + FR),
    ("CRC1-002", "corrigido", "pacote: 2000/01 com 12 clubes e todos os jogos (Alajuelense 40j 95 ... Pérez Zeledón 7º 38j, Limonense 10º 38j, Puntarenas 12º rebaixado). " + FR),
    ("CRC1-003", "corrigido", "pacote: 1995/96 com 12 clubes e num_clubes 12; saíram os 9 da Segunda División e Naranjeña, Orotinense, Quepos e Vecinos do clubes.csv. " + FR),
    ("CRC1-004", "corrigido", "pacote: 1932 vice Orión; tabela na ordem publicada (Herediano 20, Orión 18, Gimnástica Española 17, La Libertad 16). " + FR),
    ("CRC1-005", "corrigido", "pacote: 1998/99 com 264 jogos (eram 266) e num_clubes 12; Ciudad Colón e Tournón saíram do pacote. " + FR),
    ("CRC1-006", "corrigido", "pacote: Guadalupe 9º no 2025 Apertura (18 2 7 9 17-32 13) e 10º no 2026 Clausura (18 3 5 10 13-37 14); 10 clubes. " + FR),
    ("CRC1-007", "corrigido", "pacote: 0 datas fora do ano em 1999/00 (1999-08-08 a 2000-05-14) e 2003/04 (2003-08-17 a 2004-05-20); Carmelita 0-1 Alajuelense 2000-01-09; San Carlos 1-1 Carmelita 2004-02-01; Puntarenas 2-0 Santa Bárbara 1999-12-23; Herediano 1-2 Pérez Zeledón 2003-12-27. " + FR),
    ("CRC1-008", "corrigido", "pacote: 0 clubes com 2 jogos no mesmo dia (eram 193) e 0 pares de ida/volta na mesma data (eram 96); 2023 Apertura final 14/12 e 17/12; 2018 Apertura final 02/12 e 09/12 e grande final 16/12 e 23/12. " + FR),
    ("CRC1-009", "corrigido", "pacote: 2010 Apertura quartas em 13 a 21/11/2010 e 2011 Apertura semifinais e final de 27/11 a 18/12/2011, com a ESPN do mesmo dia (final 1-1 e 1-1, 4-5 pen, como a RSSSF cos2012; a Wikipédia es diz 6-5). " + FR),
    ("CRC1-010", "corrigido", "pacote: 1971 a 1979 com a Aggregate Table (8 a 12 clubes, num_clubes igual) e 1992/93 com a First Stage (12 clubes); rebaixados das páginas (1971 Rohrmoser, 1972 Puntarenas, 1973 Turrialba, 1977 San Carlos/Turrialba/UCR, 1978 Guanacasteca, 1979 Barrio México). " + FR),
    ("CRC1-011", "corrigido", "pacote: fase 'Grande final' (mata_mata, 2 jogos) em 1997/98, 2018 Ap, 2019 Ap, 2021 Ap, 2022 Cl, 2022 Ap, 2023 Cl e 2024 Ap; campeão e vice iguais. " + FR),
    ("CRC1-012", "aberto", "pacote: Clausuras de 2008 a 2026 marcados pela Aggregate Table (2008 Santos, 2009 Carmelita, 2010 Ramonense, 2011 UCR, 2013 San Carlos ... 2024 Grecia, 2025 Santa Ana; saíram os errados 2020 Apertura Grecia e Sporting). Falta 2012 Clausura Orión (cos2012: 'Orión lost promotion/relegation playoff to Carmelita and were relegated') e 2021 Clausura Limón FC (cos2021: 'NB: Limón relegated'), que estava marcado em 03/12 e saiu (regressão, ver CC2-N01). no ar: não (só no banco)"),
    ("CRC1-013", "corrigido", "pacote: nome_oficial 'Primera División de Costa Rica Invierno 2007' ... 'Verano 2017' (D-03); de 2017 Apertura em diante 'Apertura'. " + FR),
    ("CRC1-014", "corrigido", "pacote: 0 autores com minuto/'+'/'peb' no nome (Alexander Madrigal, John Jairo García, Johnny Woodly). " + FR),
    ("GUA1-001", "aberto", "pacote: 21 dos 23 vices certos (2023 Apertura Guastatoya, 2024 Clausura Mixco, 2024 Apertura Cobán Imperial...), classificação por fase alcançada (D-02). Falta 2011 Apertura vice Comunicaciones (pacote: Suchitepéquez) e 2012 Clausura vice Municipal (pacote: Comunicaciones): são edições 'só a tabela', e a guat2012 traz as finais (Municipal 2-0 e 2-0 Comunicaciones; Xelajú 2-1 Municipal aet, 3-1 pen); igual a 03/12. no ar: sim"),
    ("GUA1-002", "corrigido", "pacote: os 14 vices da fase final (1957/58 Municipal, 1969/70 Aurora, 1975 Comunicaciones, 1977 Municipal, 1979/80 Cobán Imperial, 1980 Juventud Retalteca, 1981 Xelajú MC, 1985/86 Juventud Retalteca, 1989/90 Suchitepéquez, 1990/91 Municipal, 1992/93 Comunicaciones, 1993/94 Escuintla, 1994/95 Aurora, 1998/99 Municipal), com a fase final no topo. " + FR),
    ("GUA1-003", "corrigido", "pacote: 1998/99 os 3 jogos na fase 'Desempate do rebaixamento' (mata_mata); sem data, como a página (o 1999-05-23 de 03/12 era herdado). " + FR),
    ("GUA1-004", "corrigido", "pacote: 'Fundazúcar' sumiu; 1996/97 Izabal JC 1-1 Azucareros (rodada 1) e Azucareros com 32 jogos. " + FR),
    ("GUA1-005", "aberto", "pacote: 99 dos 100 pares de ida/volta na mesma data resolvidos. Falta 2005 Clausura, final: a volta Municipal 4-2 Suchitepéquez ('Second Leg' sem data, guat05) herdou 2005-06-22 da ida ('First Leg [Jun 22]'); deve ficar sem data. no ar: sim"),
    ("GUA1-006", "corrigido", "pacote: 1997/98 com 'Fase final' (liga, o hexagonal de 30 jogos) no lugar de 'Final'. " + FR),
    ("GUA1-007", "aberto", "pacote: rebaixados dos Clausuras que a página põe em 'Relegated' na tabela anual ou em 'Relegated: A, B' (2000 Suchitepéquez ... 2024 Coatepeque). Falta: 2000 Clausura Sacachispas e Escuintla (guat00 'Relegated in playoffs: Sacachispas, Escuintla.'), 2001 Clausura Santa Lucía Cotzumalguapa e Achuapa (guat01 '... Santa Lucía Cotzumalguapa and Achuapa relegated'), 2004 Clausura Teculután (guat04 'Heredia promoted, Teculután relegated'), 2006 Clausura Cobán Imperial (guat06 'Cobán relegated'), 2011 Clausura USAC e Xinabajul e 2012 Clausura Zacapa e Juventud Retalteca (Tabla Anual 'Relegated'; edições 'só a tabela'), 2025 Clausura Zacapa (guat2025 'Relegated: Xinabajul, Zacapa'). no ar: não (só no banco)"),
    ("GUA1-008", "corrigido", "pacote: 0 autores quebrados; 'Transito Montepeque' e 'Miguel Fernandez' sem acento, como a ESPN escreve nos outros gols deles (com acento seria melhor; a fonte usada não traz); sai 'Feb 4] players simultaneously'. Resta ' Alfred Lopez' com espaço no início (2013 Apertura, já em 03/12). " + FR),
    ("GUA1-009", "corrigido", "pacote: num_clubes = clubes da classificação em todas as edições (1961/62 12, 1965/66 12, 1969/70 10, 1970/71 10, 1971 10, 1978 12, 1988/89 12, 1996/97 12, 1998/99 12). " + FR),
    ("SLV1-001", "corrigido", "pacote: 2020 Clausura sem campeão e sem vice, classificação sem 'campeao'/'vice', nota do El Gráfico. D-43 aplicada: sim. " + FR),
    ("SLV1-002", "corrigido", "pacote: 1987/88 vice FAS; classificação Águila, FAS, Firpo, Acajutla. " + FR),
    ("SLV1-003", "corrigido", "pacote: Independiente de San Vicente 10º no 2006 Apertura (18 4 3 11 13-32 15) e no 2007 Clausura (rebaixado). " + FR),
    ("SLV1-004", "corrigido", "pacote: 2020 Apertura e 2021 Clausura com todos os jogos (16 a 21 por clube), por fase alcançada. " + FR),
    ("SLV1-005", "aberto", "pacote: 0 pares de ida/volta na mesma data (eram 43). Falta: 2000 Clausura, as 4 semifinais sem data (elsal00 '[Estadio Cuscatlán (San Salvador), Jun 22]' e 'Jun 23': local antes da data, o leitor não lê); 1996/97 'Disputa do 3º lugar' Atlético Marte 2-1 Águila com 1997-07-05 herdado (página: 'Third Place Match [one match, Jul 20]'); 2002 Clausura 'Desempate do 4º lugar' sem data (página: '[San Salvador, May 8]'). no ar: sim"),
    ("SLV1-006", "aberto", "pacote: Clausuras marcados pela Tabla Anual (2002 Marte, 2003 Dragón, 2004 Arcense, 2005 Once Lobos ... 2024 Santa Tecla). Falta: 2004 Clausura Chalatenango (elsal04 'Chalatenango relegated'), 2005 Clausura Municipal Limeño ('Coca Cola promoted, Municipal Limeño relegated'), 2008 Clausura San Salvador FC ('NB: San Salvador relegated'), 2010 Clausura Municipal Limeño ('Limeño relegated'), 2011 Clausura Atlético Balboa ('Atlético Balboa relegated for failing to settle debts'), 2012 Clausura Vista Hermosa (elsal2012 '10.Vista Hermosa ... Relegated'), 2018 Clausura Dragón ('NB: Dragón relegated'). no ar: não (só no banco)"),
    ("SLV1-007", "corrigido", "pacote: 0 autores com estádio/notas; 'Victor Velasquez' sem acento, como a ESPN nos outros jogos (com acento seria melhor; a fonte usada não traz); Mauricio Do Santos e Manuel Martínez com o nome limpo. " + FR),
    ("SLV1-008", "corrigido", "pacote: 2022 Apertura com grupos 'A' e 'B' (30 jogos cada). " + FR),
    ("SLV1-009", "corrigido", "pacote: clube novo 'CD Hércules' no 2025 Apertura (11º) e 2026 Clausura (10º); 'Hércules de El Salvador' só 1927 a 1929/30. D-29 g aplicada: sim. " + FR),
    ("SLV1-010", "corrigido", "pacote: 'Ferrocarril de Santa Ana' (1938 a 1950/51, vice 1943); 'Ferrocarril' sumiu. " + FR),
]

with open(os.path.join(S, "abertos_CC2.csv"), encoding="utf-8", newline="") as f:
    ids = [r["id"] for r in csv.DictReader(f)]
assert sorted(ids) == sorted(r[0] for r in R), set(ids) ^ {r[0] for r in R}
ordem = {i: n for n, i in enumerate(ids)}
R.sort(key=lambda r: ordem[r[0]])
with open(os.path.join(S, "reconf_CC2.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "situacao_nova", "nota"])
    w.writerows(R)

MX = ("mexer em: coleta/comum-concacaf/classificacao_comum.py rebaixados_do_ano() (ler também 'X relegated', "
      "'A and B relegated', 'X are relegated', 'Relegated in playoffs: ...' e as linhas 'Relegated' da tabela da "
      "repescagem/liguilla do trecho)")
N = [
    ("CC2-N01", "crc-1", "B rebaixados (perdedor da repescagem; regressão)", "1955; 1966; 1999/00; 2021 Clausura",
     "Universidad de Costa Rica; Turrialba; Goicoechea; Limón FC",
     "pacote: sem 'rebaixado' em 1955 (UCR), 1966 (Turrialba), 1999/00 (ninguém) e 2021 Clausura (ninguém). Em 03/12 UCR, Turrialba e Limón FC estavam marcados (junto com os vencedores da repescagem, o que era errado); a regra nova tirou todos.",
     "cos55: 'Relegation Playoff Uruguay 2-1 UCR, UCR 0-3 Uruguay' e a UCR não joga 1957 (1956 não disputado); cos66: 'Uruguay 4-0 Turrialba, Turrialba 0-0 Uruguay', 'Promoted: Barrio México', Turrialba fora de 1967; cos00: 'Goicochea relegated.' (03/12 marcava Limonense, errado); cos2021: 'NB: Limón relegated'. | SUGESTÃO: rebaixado 1955 UCR, 1966 Turrialba, 1999/00 Goicoechea, 2021 Clausura Limón FC; fonte: https://www.rsssf.org/tablesc/cos66.html; https://www.rsssf.org/tablesc/cos00.html; https://www.rsssf.org/tablesc/cos2021.html; " + MX,
     "https://www.rsssf.org/tablesc/cos55.html; https://www.rsssf.org/tablesc/cos66.html; https://www.rsssf.org/tablesc/cos00.html; https://www.rsssf.org/tablesc/cos2021.html",
     "media"),
    ("CC2-N02", "gua-1", "B rebaixados (perdedor da repescagem; regressão)", "1961/62; 1965/66; 1970/71; 1971; 1994/95",
     "Zacapa; Cobán Imperial; América de Guatemala; Fegua; Chiquimulilla",
     "pacote: sem 'rebaixado' para Zacapa (1961/62), Cobán Imperial (1965/66), América (1970/71) e Fegua (1971), que estavam marcados em 03/12 (junto com outros, errados) e saíram; Chiquimulilla (1994/95, 12º) nunca marcado.",
     "guat62 'Liguilla No Descenso ... 11.Zacapa ... Relegated'; guat65 repescagem '4.Cobán ... Relegated'; guat71a 'Repechaje ... 5.America ... Relegated'; guat71 'Juca promoted, Fegua relegated'; guat95 'Chiquimulilla are relegated.' | SUGESTÃO: rebaixado nesses 5; fonte: https://www.rsssf.org/tablesg/guat62.html; https://www.rsssf.org/tablesg/guat71.html; https://www.rsssf.org/tablesg/guat95.html; " + MX,
     "https://www.rsssf.org/tablesg/guat62.html; https://www.rsssf.org/tablesg/guat65.html; https://www.rsssf.org/tablesg/guat71.html; https://www.rsssf.org/tablesg/guat95.html",
     "media"),
    ("CC2-N03", "slv-1", "B rebaixados (perdedor da repescagem; regressão)", "1991/92; 1997/98; 1998/99",
     "CD Metapán; El Roble; Sonsonate FC",
     "pacote: 1991/92 sem rebaixado (em 03/12: CD Metapán e Cojutepeque; o Cojutepeque ganhou a repescagem e saiu certo, o Metapán saiu junto); 1997/98 El Roble e 1998/99 Sonsonate FC nunca marcados.",
     "elsalhist/elsal92 'Relegation Playoff Cojutepeque 2-1 Metapán ... Relegated: Metapán.'; elsal98 'El Roble relegated (worst overall record).'; elsal99 'Sonsonate are relegated.' | SUGESTÃO: rebaixado 1991/92 CD Metapán, 1997/98 El Roble, 1998/99 Sonsonate FC; fonte: https://www.rsssf.org/tablese/elsalhist.html; https://www.rsssf.org/tablese/elsal98.html; https://www.rsssf.org/tablese/elsal99.html; " + MX,
     "https://www.rsssf.org/tablese/elsalhist.html; https://www.rsssf.org/tablese/elsal98.html; https://www.rsssf.org/tablese/elsal99.html",
     "media"),
]
with open(os.path.join(S, "novos_CC2.csv"), "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["id", "competicao", "item", "edicao", "clube", "o_que_esta_no_painel", "o_que_a_fonte_diz", "fonte",
                "gravidade", "quem_corrige", "situacao"])
    for n in N:
        w.writerow(list(n) + ["coleta-concacaf", "aberto"])
print(len(R), sorted(Counter((r[0][:4], r[1]) for r in R).items()))
