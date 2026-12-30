"""Revisão KUW1/OMA1 (30/12/2026): procura datas fora do lugar no pacote extraído do commit: jogo com data a mais de 120
dias da mediana da sua rodada (ano errado em temporada que cruza o ano, data herdada) e data fora dos anos da temporada.
Só leitura. Uso (raiz): python -I revisao/KUW1/datas_rodada.py <pasta do pacote>"""
import collections, csv, datetime as dt, statistics, sys
sys.stdout.reconfigure(encoding='utf-8')
P = sys.argv[1].rstrip('/') + '/'
g = collections.defaultdict(list)
for j in csv.DictReader(open(P + 'partidas.csv', encoding='utf-8')):
    if j['data']:
        g[(j['temporada'], j['fase'], j['grupo'], j['rodada'])].append(j)
n = 0
for (tp, fa, gr, ro), js in sorted(g.items()):
    a = int(tp[:4]); anos = {a, a + 1} if '/' in tp else {a}
    for j in js:
        if int(j['data'][:4]) not in anos | {a + 2}:
            print(f'{tp} {fa} r{ro}: fora dos anos da temporada: {j["id"]} {j["data"]} {j["mandante"]} x {j["visitante"]}'); n += 1
    if not ro or len(js) < 2:
        continue
    med = statistics.median_low(sorted(j['data'] for j in js))
    for j in js:
        d = abs((dt.date.fromisoformat(j['data']) - dt.date.fromisoformat(med)).days)
        if d > 120:
            print(f'{tp} {fa} {gr} r{ro}: {j["id"]} {j["data"]} (mediana da rodada {med}, {d} dias) {j["mandante"]} {j["gols_mandante"]}-{j["gols_visitante"]} {j["visitante"]} | {j["observacao"][:100]}'); n += 1
print('total', n)
# rodada inteira fora de ordem: a mediana da rodada r vem mais de 60 dias antes da mediana da rodada anterior
fs = collections.defaultdict(dict)
for (tp, fa, gr, ro), js in g.items():
    if ro.isdigit():
        fs[(tp, fa, gr)][int(ro)] = statistics.median_low(sorted(j['data'] for j in js))
for k, rs in sorted(fs.items()):
    ant = None
    for r in sorted(rs):
        if ant and (dt.date.fromisoformat(rs[ant]) - dt.date.fromisoformat(rs[r])).days > 60:
            print(f'{k[0]} {k[1]} {k[2]}: rodada {r} ({rs[r]}) antes da rodada {ant} ({rs[ant]})')
        ant = r
