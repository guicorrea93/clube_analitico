"""Revisão DOM1: lista os jogos do pacote citados nos achados (mando trocado e datas), com o fonte_id (chave do CORRIGE).
Uso (raiz): python -I revisao/DOM1/casos.py > revisao/DOM1/casos.txt"""
import csv, sys
sys.stdout.reconfigure(encoding='utf-8')
J = list(csv.DictReader(open('data/coleta/dom-1/pacote/partidas.csv', encoding='utf-8')))
MANDO = [('2015', '2015-03-08', 'Moca FC', 'Bauger FC', 'transfermarkt + Wikipédia es'),
         ('2015', '2015-05-17', 'Moca FC', 'Bauger FC', 'transfermarkt + Wikipédia es'),
         ('2016', '2016-05-28', 'Moca FC', 'Cibao FC', 'transfermarkt + Wikipédia es + mando repetido'),
         ('2016', '2016-06-19', 'Moca FC', 'Atlético Pantoja', 'transfermarkt + Wikipédia es + mando repetido'),
         ('2018', '2018-04-15', 'Universidad O&M', 'Atlético Pantoja', 'transfermarkt + mando repetido'),
         ('2018', '2018-05-27', 'Atlético Pantoja', 'Atlético San Francisco', 'transfermarkt + mando repetido'),
         ('2018', '2018-09-26', 'Universidad O&M', 'Atlético San Francisco', 'só transfermarkt (a conferir)'),
         ('2023', '2023-04-12', 'Atlético Pantoja', 'Atlético Vega Real', 'transfermarkt + Wikipédia es + mando repetido'),
         ('2023', '2023-08-05', 'Atlántico FC', 'Cibao FC', 'transfermarkt + Wikipédia es + mando repetido'),
         ('2023', '2023-08-12', 'Atlético Pantoja', 'Moca FC', 'transfermarkt + Wikipédia es'),
         ('2023', '2023-09-23', 'Moca FC', 'Atlético Pantoja', 'transfermarkt + Wikipédia es'),
         ('2024', '2024-03-09', 'Moca FC', 'Universidad O&M', 'transfermarkt + Wikipédia es + mando repetido')]
DATAS = [('2018', '', 'Atlético San Francisco', 'Atlético Vega Real', '2018-09-16'),
         ('2018', '2018-09-17', 'Atlético Pantoja', 'Moca FC', '2018-09-18'),
         ('2024', '2024-05-04', 'Atlético Pantoja', 'Cibao FC', '2024-05-05'),
         ('2024', '2024-05-04', 'Atlético Vega Real', 'Moca FC', '2024-05-05')]
print('MANDO TROCADO (pacote = RSSSF; certo = visitante em casa)')
for t, d, a, b, prova in MANDO:
    for j in J:
        if j['temporada'] == t and j['data'] == d and {j['mandante'], j['visitante']} == {a, b}:
            print(f'  {t}\t{j["fase"]}\t{d}\t{j["mandante"]} {j["gols_mandante"]}-{j["gols_visitante"]} {j["visitante"]}\t-> certo: {j["visitante"]} {j["gols_visitante"]}-{j["gols_mandante"]} {j["mandante"]}\t{j["fonte_id"]}\t{prova}')
print('DATAS (chave { no lugar de [ na página da RSSSF)')
for t, d, a, b, certo in DATAS:
    for j in J:
        if j['temporada'] == t and j['data'] == d and j['mandante'] == a and j['visitante'] == b:
            print(f'  {t}\t{j["fase"]}\t{j["data"] or "(sem data)"}\t{a} {j["gols_mandante"]}-{j["gols_visitante"]} {b}\t-> {certo}\t{j["fonte_id"]}')
